# -*- coding: utf-8 -*-
"""Evalúa los rellenos del AMT frente al piano original del Nocturno, con las herramientas del proyecto, sin jueces.

    python -X utf8 docs/investigacion/amt-relleno/evaluar.py <carpeta_ly> <salida.json>

Para cada .ly:
1. `analizar.py --plan plan-v2.toml`: errores y avisos por etiqueta.
2. `evaluador.py --plan plan-v2.toml --frente-a` el control O (el original por el mismo camino): texto entero.
3. Perfil frente a los 60 maestros lentos con `medir_perfil.medir` (copia del estudio de perfil fuera de banda): cuántas
   medidas quedan fuera de P10–P90 (maestros lentos de ×½–×2 compases) y el percentil de las medidas de textura.
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
OBRA = RAIZ / "obras" / "2026-12-15-nocturno-dos-orillas"
PLAN = OBRA / "plan-v2.toml"
MAESTROS = RAIZ / "salida" / "amt-relleno" / "maestros-lento.jsonl"

EXCLUIR = re.compile(   # el mismo filtro que tabla.py del estudio de perfil
    r"(n_compases|\.minutos$|\.comp$|\.min$|\.negras$|n_pares|n_frases|\.n_rep$|n_pasajes|\.n_cad|n_fuertes|n_saltos|"
    r"cad_n$|cad_todas$|\.frases$|tema_n$|tema_inicio|tema_fin|n_compases_mel|n_secciones$|\.materiales$|\.unicas$|"
    r"n_contrastes|tema_regresos|global\.total$|global\.(cad64|alberti|dim7|sexta|secuencia)$|"
    r"global\.(sin_cambio|sec_fr|sin_culm)$|eco\.(t_reg|marcas|base|acel|max_p)$|estilo\.exp_|redundantes|"
    r"rearm$|bajo\.clavado\.|bajo\.saltarin\.|paral\.nota|eco\.ideas_plan|global\.car|escr\.)")
TEXTURA = ["car.calco_pct", "car.figura_racha", "estilo.tex_ataques_acomp", "global.oompah", "global.socio",
           "gram.figura_piano", "oficio.figura_pct", "estilo.arm_disonancia_pulso", "estilo.tex_separacion",
           "estilo.arm_retardos_8", "bajo.b_cambia_pc", "bajo.m_contrario", "bajo.m_oblicuo"]


def pct(xs, v):
    return 100 * (sum(x < v for x in xs) + sum(x == v for x in xs) / 2) / len(xs)


def cargar_medir():
    spec = importlib.util.spec_from_file_location("medir_perfil", AQUI / "medir_perfil.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.medir


def analizar(ly: Path) -> dict:
    r = subprocess.run([sys.executable, "-X", "utf8", str(RAIZ / "herramientas" / "analizar.py"), str(ly),
                        "--plan", str(PLAN), "--json"], capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
    js = RAIZ / "salida" / ly.stem / "analisis.json"
    res = {"rc": r.returncode}
    if js.exists():
        d = json.loads(js.read_text(encoding="utf-8"))
        hall = d.get("hallazgos", d if isinstance(d, list) else [])
        res["errores"] = sum(1 for h in hall if h.get("nivel") == "error")
        res["avisos"] = dict(Counter(h.get("comprobacion", "?") for h in hall if h.get("nivel") != "error"))
        res["errores_txt"] = [f'{h.get("comprobacion")}: {h.get("mensaje", "")[:160]}'
                              for h in hall if h.get("nivel") == "error"][:8]
    else:
        res["salida"] = (r.stdout + r.stderr)[-600:]
    return res


def evaluador(ly: Path, control: Path) -> str:
    r = subprocess.run([sys.executable, "-X", "utf8", str(RAIZ / "herramientas" / "evaluador.py"), str(ly),
                        "--plan", str(PLAN), "--frente-a", str(control)],
                       capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
    return (r.stdout + r.stderr).strip()


def main() -> int:
    carpeta, salida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    lys = sorted(carpeta.glob("nocturno-amt-*.ly"))
    control = carpeta / "nocturno-amt-o-original.ly"
    plan = tomllib.loads(PLAN.read_text(encoding="utf-8"))["obra"]
    medir = cargar_medir()
    mae = [json.loads(l) for l in MAESTROS.read_text(encoding="utf-8").splitlines() if l.strip()]
    nuestra = [f for f in mae if f["grupo"] == "nuestra"]
    mae = [f for f in mae if f["grupo"] == "maestro"]
    res = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else {}
    for ly in lys + [OBRA / "nocturno-dos-orillas-v2.ly"]:
        clave = ly.stem
        if clave in res:
            continue
        r = {}
        if ly.parent == carpeta:
            r["analizar"] = analizar(ly)
            if ly != control:
                r["evaluador"] = evaluador(ly, control)
        p = {"id": clave, "grupo": "nuestra", "ly": ly.relative_to(RAIZ).as_posix(), "melodia": ["cello"],
             "bajo": ["piano-izq"], "pulso": "4.", "tempo_negra": None, "tonalidad": plan.get("tonalidad"),
             "tipo": plan.get("caracter"), "estilo_plan": plan.get("estilo"), "compositor": None, "etiqueta": "lento"}
        f = medir(p) if ly.parent == carpeta else nuestra[0]
        n = f["n_compases"]
        fuera, textura = [], {}
        claves = [k for k in f["m"] if not EXCLUIR.search(k)]
        for k in claves:
            xl = [g["m"][k] for g in mae if k in g["m"] and n / 2 <= g["n_compases"] <= n * 2]
            if len(xl) < 12:
                xl = [g["m"][k] for g in mae if k in g["m"]]
            if len(xl) < 12 or f["m"][k] is None:
                continue
            pc = pct(xl, f["m"][k])
            if pc < 10 or pc > 90:
                fuera.append((k, round(pc)))
            if k in TEXTURA:
                textura[k] = {"v": f["m"][k], "pct": round(pc)}
        r["perfil"] = {"n_medidas": len(claves), "fuera": len(fuera), "fuera_lista": sorted(fuera),
                       "textura": textura, "errores_medida": list(f.get("errores", {}))}
        res[clave] = r
        salida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(clave, r.get("analizar", {}).get("errores"), f"fuera {len(fuera)}/{len(claves)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
