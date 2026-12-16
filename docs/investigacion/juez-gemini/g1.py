# -*- coding: utf-8 -*-
"""Juez de texto G1 (Antigravity CLI, familia Gemini) para el examen fijo: lanzar, registrar y analizar.

    python docs/investigacion/juez-gemini/g1.py lote anclaje|m24            # escribe lote-<fase>.json
    python docs/investigacion/juez-gemini/g1.py correr anclaje|m24 [--paralelo 3] [--variante 1|2]
    python docs/investigacion/juez-gemini/g1.py analizar                    # fase 2 y m24 (G1 frente a J2)

- Cada juicio va en `tools/kit-gemini/<ficha>/qNN/` con solo A.md y B.md (copia de A-completa.md y B-completa.md
  del kit del examen), sin rutas con «examen», «m24» ni «anclaje»; agy se lanza desde esa carpeta, en sesión nueva.
- El texto es el del kit tal cual: si la clave dice `normalizado = true` (kits montados desde el 16-12-2026), ya va
  sin pistas de formato (`examen.normalizar_texto`; docs/investigacion/kit-sin-pistas.md) y no se toca; los kits
  viejos (sin el campo) van como se juzgaron. El lote lo anota en `normalizado`.
- La respuesta en bruto se guarda en `respuestas/<encargo>/<ronda>/pNN-oN[-v2].md` (junto a este script) y se anota
  en el registro común con `herramientas.juicios anotar` (juez G1, familia gemini, modelo agy, pregunta examen).
- Si agy responde «quota», se para todo y se anota lo que falta.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent.parent
sys.path.insert(0, str(RAIZ))
from herramientas import juicios as J  # noqa: E402

AGY = RAIZ / "tools" / "agy" / "bin" / "agy.exe"
KITS = RAIZ / "tools" / "kit-gemini"
CLAVES = RAIZ / "examen" / "claves"
PROMPTS = {1: AQUI / "prompt.md", 2: AQUI / "prompt-v2.md"}
JUEZ = {1: "G1", 2: "G1b"}
RONDAS_BASE = ("anclaje", "humo", "m24-r1")  # lo que juzgó J2 para la línea base (examen-m24-linea-base.md)
ENCARGOS = ["lento-chelo", "lento-violin", "danza-compuesta", "vals", "rapido-brillante", "neoclasico"]

_parar = threading.Event()
_lock = threading.Lock()


def refs() -> dict:
    t = tomllib.loads((RAIZ / "examen" / "referencias.toml").read_text(encoding="utf-8"))["referencia"]
    return {(r["encargo"], r["id"]): r for r in t}


def encargo_juez(enc: str) -> str:
    t = tomllib.loads((RAIZ / "examen" / "encargos.toml").read_text(encoding="utf-8"))
    for e in t.get("encargo", []):
        if e.get("id") == enc:
            return e["juez"]
    if enc in t:
        return t[enc]["juez"]
    raise KeyError(enc)


def lote(fase: str, un_orden: bool = False) -> list[dict]:
    R = refs()
    out = []
    for enc in ENCARGOS:
        for f in sorted((CLAVES / enc).glob("*.json")):
            k = json.loads(f.read_text(encoding="utf-8"))
            if fase == "anclaje" and not k["ronda"].startswith("anclaje"):
                continue
            if fase != "anclaje" and k["ronda"] != f"{fase}-r1":
                continue
            for par, v in k["pares"].items():
                a, b = v["A"], v["B"]
                if fase == "anclaje":
                    ra, rb = R.get((enc, a)), R.get((enc, b))
                    if not ra or not rb or ra["estado"] != "listo" or rb["estado"] != "listo":
                        continue
                    if {ra["papel"], rb["papel"]} != {"maestro", "menor"}:
                        continue
                out.append({"encargo": enc, "ronda": k["ronda"], "kit": k["kit"], "par": par,
                            "orden": v["orden"], "A": a, "B": b, "src": str(RAIZ / k["carpeta"] / par),
                            "normalizado": bool(k.get("normalizado", False))})
    if un_orden:          # un juicio por par, alternando el orden (G1 es coherente en el 94 %: ahorra cuota)
        vistos, sel = {}, []
        for j in out:
            clave = (j["kit"], j["par"].split("/")[0])
            n = len(vistos)
            if clave not in vistos:
                vistos[clave] = n
            if j["par"].endswith(f"/o{1 + vistos[clave] % 2}"):
                sel.append(j)
        out = sel
    for i, j in enumerate(out, 1):
        j["q"] = f"q{i:02d}"
    return out


def ruta_lote(fase: str) -> Path:
    return AQUI / f"lote-{fase}.json"


def texto_prompt(variante: int, enc: str) -> str:
    t = PROMPTS[variante].read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    return t.replace("{encargo}", encargo_juez(enc))


def ruta_respuesta(j: dict, variante: int) -> Path:
    p, o = j["par"].split("/")
    suf = "" if variante == 1 else f"-v{variante}"
    return AQUI / "respuestas" / j["encargo"] / j["ronda"] / f"{p}-{o}{suf}.md"


def registrado(j: dict, variante: int) -> bool:
    jid = f"{j['kit']}#orden{j['orden']}/{JUEZ[variante]}-{j['par'].split('/')[0]}"
    return any(x["id"] == jid for x in J.leer())


def lanzar(carpeta: Path, prompt: str, segundos: int) -> tuple[str, str, object, int]:
    t0 = time.time()
    with open(carpeta / "salida.txt", "w", encoding="utf-8") as fo, \
            open(carpeta / "error.txt", "w", encoding="utf-8") as fe:
        p = subprocess.Popen([str(AGY), "-p", prompt], cwd=carpeta, stdout=fo, stderr=fe, stdin=subprocess.DEVNULL)
        try:
            rc = p.wait(timeout=segundos)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
            rc = "tiempo"
    sal = (carpeta / "salida.txt").read_text(encoding="utf-8", errors="replace")
    err = (carpeta / "error.txt").read_text(encoding="utf-8", errors="replace")
    return sal, err, rc, round(time.time() - t0)


def uno(j: dict, base: Path, variante: int, segundos: int) -> dict:
    if _parar.is_set():
        return {**j, "estado": "pendiente (cuota)"}
    if registrado(j, variante):
        return {**j, "estado": "ya registrado"}
    d = base / j["q"]
    d.mkdir(parents=True, exist_ok=True)
    # tal cual: el kit normalizado (j["normalizado"]) ya va sin pistas; los viejos, como los leyó J2
    shutil.copyfile(Path(j["src"]) / "A-completa.md", d / "A.md")
    shutil.copyfile(Path(j["src"]) / "B-completa.md", d / "B.md")
    prompt = texto_prompt(variante, j["encargo"])
    r = {"mejor": None}
    for intento in range(2):
        if _parar.is_set():
            return {**j, "estado": "pendiente (cuota)"}
        sal, err, rc, s = lanzar(d, prompt, segundos)
        if re.search(r"quota", sal + err, re.I):
            _parar.set()
            print(j["q"], "CUOTA:", (sal + err).strip()[-300:], flush=True)
            return {**j, "estado": "pendiente (cuota)"}
        r = J.leer_respuesta(sal)
        print(j["q"], j["encargo"], j["par"], rc, f"{s} s", r["mejor"], r["confianza"], flush=True)
        if r["mejor"]:
            break
        shutil.copyfile(d / "salida.txt", d / f"salida-fallida-{intento}.txt")
    dst = ruta_respuesta(j, variante)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(d / "salida.txt", dst)
    if not r["mejor"]:
        return {**j, "estado": "sin respuesta"}
    with _lock:
        cmd = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ[variante],
               "--familia", "gemini", "--modelo", "agy", "--pregunta", "examen", "--nivel", "obra",
               "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
               "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ[variante]}-{j['par'].split('/')[0]}"]
        p = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if p.returncode:
            print("ERROR al anotar", j["q"], p.stdout, p.stderr, flush=True)
            return {**j, "estado": "error al anotar"}
    return {**j, "estado": "registrado", "mejor": r["mejor"]}


def correr(fase: str, paralelo: int, variante: int, segundos: int) -> None:
    js = json.loads(ruta_lote(fase).read_text(encoding="utf-8"))
    base = KITS / hashlib.sha1(f"g1-{fase}-v{variante}".encode()).hexdigest()[:8]
    print(len(js), "juicios en", base, flush=True)
    with ThreadPoolExecutor(paralelo) as ex:
        res = list(ex.map(lambda j: uno(j, base, variante, segundos), js))
    from collections import Counter
    print(dict(Counter(r["estado"] for r in res)))
    (AQUI / f"estado-{fase}-v{variante}.json").write_text(
        json.dumps([{k: r[k] for k in ("q", "encargo", "ronda", "par", "A", "B", "estado")} for r in res],
                   ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------------------------------------------- análisis

def juicios_de(juez: str, ronda_pref: str | None = None) -> list[dict]:
    out = []
    for j in J.leer():
        if j["pregunta"] != "examen" or j["juez"] != juez:
            continue
        if ronda_pref and not j["kit"].split("/")[-1].startswith(ronda_pref):
            continue
        out.append(j)
    return out


def fase2(juez: str = "G1") -> str:
    R = refs()
    js = [j for j in juicios_de(juez, "anclaje")]
    L = []
    por_par = {}
    for j in js:
        enc = j["kit"].split("/")[1]
        clave = (enc, j["kit"], frozenset((j["a"], j["b"])))
        por_par.setdefault(clave, []).append(j)
    filas = {}
    tot = {"juicios": 0, "maestro": 0, "eligeA": 0, "pares": 0, "pares2": 0, "coh": 0, "coh_maestro": 0,
           "reconoce": 0}
    for (enc, kit, _), v in sorted(por_par.items(), key=lambda x: (ENCARGOS.index(x[0][0]), x[0][1])):
        f = filas.setdefault(enc, {"juicios": 0, "maestro": 0, "eligeA": 0, "pares2": 0, "coh": 0,
                                   "coh_maestro": 0, "reconoce": 0})
        for j in v:
            if j["ganador"] == "empate":
                continue
            maestro = R[(enc, j["ganador"])]["papel"] == "maestro"
            for d in (f, tot):
                d["juicios"] += 1
                d["maestro"] += maestro
                d["eligeA"] += j["ganador"] == j["a"]
                d["reconoce"] += j["motivo"] in ("reconoce una obra", "atribuye una obra")
        vv = [j for j in v if j["ganador"] != "empate"]
        if len(vv) >= 2:
            g = {j["ganador"] for j in vv}
            for d in (f, tot):
                d["pares2"] += 1
                if len(g) == 1:
                    d["coh"] += 1
                    d["coh_maestro"] += R[(enc, vv[0]["ganador"])]["papel"] == "maestro"
    L.append("| Encargo | Juicios | Elige al maestro | Pares en los dos órdenes | Coherentes | Coherentes con el maestro | Elige A | Nombra una obra |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|")

    def pc(a, b):
        return f"{a}/{b} ({100 * a / b:.0f} %)" if b else "—"

    for enc in ENCARGOS:
        if enc not in filas:
            continue
        f = filas[enc]
        L.append(f"| {enc} | {f['juicios']} | {pc(f['maestro'], f['juicios'])} | {f['pares2']} | "
                 f"{pc(f['coh'], f['pares2'])} | {pc(f['coh_maestro'], f['coh'])} | {pc(f['eligeA'], f['juicios'])} | "
                 f"{f['reconoce']} |")
    f = tot
    L.append(f"| **total** | {f['juicios']} | {pc(f['maestro'], f['juicios'])} | {f['pares2']} | "
             f"{pc(f['coh'], f['pares2'])} | {pc(f['coh_maestro'], f['coh'])} | {pc(f['eligeA'], f['juicios'])} | "
             f"{f['reconoce']} |")
    sin = [j for j in js if j["ganador"] != "empate" and j["motivo"] not in ("reconoce una obra", "atribuye una obra")]
    sm = sum(R[(j["kit"].split("/")[1], j["ganador"])]["papel"] == "maestro" for j in sin)
    L += ["", f"Sin los juicios que nombran una obra (modo estricto): elige al maestro en {sm} de {len(sin)}."]
    return "\n".join(L)


def escala(js: list[dict], enc: str, estricto: bool = True) -> dict | None:
    from herramientas import escala_bt as BT
    from herramientas import examen as EX
    js = BT.filtrar(js, pregunta="examen", estricto=estricto)
    if not js:
        return None
    aj = BT.ajustar(js)
    R = refs()
    obra = f"examen-{enc}@m24"
    if obra not in aj.piezas:
        return None
    maestros = [p for p in aj.piezas if R.get((enc, p), {}).get("papel") == "maestro"
                and aj.componente[p] == aj.componente[obra]]
    menores = [p for p in aj.piezas if R.get((enc, p), {}).get("papel") == "menor"
               and aj.componente[p] == aj.componente[obra]]
    gan = sum(1 for j in js if obra in (j["a"], j["b"]) and j["ganador"] == obra)
    n = sum(1 for j in js if obra in (j["a"], j["b"]))
    return {"ganados": gan, "n": n,
            "maestros": EX.posicion(aj, obra, maestros) if maestros else None,
            "menores": EX.posicion(aj, obra, menores) if menores else None}


def _f(x):
    return "—" if x is None else f"{x[0]:+.2f} ({x[1]:+.2f} a {x[2]:+.2f})"


def spearman(x: list[float], y: list[float]) -> float:
    def rangos(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        for k, i in enumerate(o):
            r[i] = k + 1
        return r
    rx, ry = rangos(x), rangos(y)
    n = len(x)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def m24(juez: str = "G1") -> str:
    todos = J.leer()
    L = ["| Encargo | G1: ganados (m24-r1) | G1: frente a los maestros (solo m24-r1) | G1: frente a los maestros (con su anclaje) | G1: frente al menor | J2: ganados (m24-r1) | J2: frente a los maestros | J2: frente al menor |",
         "|---|---:|---|---|---|---:|---|---|"]
    xs, ys, zs = [], [], []
    for enc in ENCARGOS:
        ex = [j for j in todos if j["pregunta"] == "examen" and j["kit"].startswith(f"examen/{enc}/")]
        g_m24 = [j for j in ex if j["juez"] == juez and j["kit"].endswith("/m24-r1")]
        g_todo = [j for j in ex if j["juez"] == juez]
        j2 = [j for j in ex if j["juez"] == "J2" and j["kit"].split("/")[-1].startswith(RONDAS_BASE)]
        a = escala(g_m24, enc)
        b = escala(g_todo, enc)
        c = escala(j2, enc)
        c1 = escala([j for j in j2 if j["kit"].endswith("/m24-r1")], enc)
        L.append(f"| {enc} | {a['ganados'] if a else '—'} de {a['n'] if a else '—'} | {_f(a and a['maestros'])} | "
                 f"{_f(b and b['maestros'])} | {_f(b and b['menores'])} | {c1['ganados'] if c1 else '—'} de {c1['n'] if c1 else '—'} | "
                 f"{_f(c and c['maestros'])} | {_f(c and c['menores'])} |")
        if b and c and b["maestros"] and c["maestros"]:
            xs.append(b["maestros"][0])
            ys.append(c["maestros"][0])
            zs.append(enc)
    if len(xs) >= 3:
        L += ["", f"Correlación de rangos (Spearman) de la posición frente a los maestros, G1 frente a J2, en "
                  f"{len(xs)} encargos: ρ = {spearman(xs, ys):+.2f}.",
              "Orden de peor a mejor: G1 " + " < ".join(e for _, e in sorted(zip(xs, zs))) +
              "; J2 " + " < ".join(e for _, e in sorted(zip(ys, zs))) + "."]
    return "\n".join(L)


def sesgo(juez: str = "G1") -> str:
    js = [j for j in J.leer() if j["juez"] == juez and j["pregunta"] == "examen" and j["ganador"] != "empate"]
    eA = sum(j["ganador"] == j["a"] for j in js)
    por = {}
    for j in js:
        por.setdefault((j["kit"], frozenset((j["a"], j["b"]))), []).append(j["ganador"])
    pares = [v for v in por.values() if len(v) >= 2]
    coh = sum(len(set(v)) == 1 for v in pares)
    rec = [j for j in js if j["motivo"] in ("reconoce una obra", "atribuye una obra", "reconocimiento dudoso")]
    s = [f"{juez}: {len(js)} juicios con veredicto; elige A en {eA} ({100 * eA / max(1, len(js)):.0f} %); "
         f"coherentes entre órdenes {coh} de {len(pares)} pares ({100 * coh / max(1, len(pares)):.0f} %)."]
    m = [j for j in js if j["kit"].endswith("/m24-r1")]
    mo = sum(1 for j in m if j["ganador"].startswith("examen-"))
    s.append(f"En m24-r1: la obra del método gana {mo} de {len(m)}.")
    s.append(f"Nombra una obra en {len(rec)} juicios: " + "; ".join(
        f"{j['id']} [{j['motivo']}]: {j['reconoce']}" for j in rec))
    return "\n\n".join(s)


def reanotar(fase: str, variante: int = 1) -> None:
    """Anota desde la respuesta guardada los juicios que falten en el registro (p. ej. por una escritura concurrente)."""
    js = json.loads(ruta_lote(fase).read_text(encoding="utf-8"))
    n = 0
    for j in js:
        dst = ruta_respuesta(j, variante)
        if not dst.exists() or registrado(j, variante) or not J.leer_respuesta(dst.read_text(encoding="utf-8"))["mejor"]:
            continue
        cmd = [sys.executable, "-m", "herramientas.juicios", "anotar", "--kit", j["kit"], "--juez", JUEZ[variante],
               "--familia", "gemini", "--modelo", "agy", "--pregunta", "examen", "--nivel", "obra",
               "--orden", str(j["orden"]), "--a", j["A"], "--b", j["B"], "--respuesta", str(dst),
               "--fecha", time.strftime("%Y-%m-%d"), "--sufijo", f"{JUEZ[variante]}-{j['par'].split('/')[0]}"]
        subprocess.run(cmd, cwd=RAIZ, check=True, capture_output=True)
        n += 1
    print(n, "juicios reanotados")


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    a1 = sub.add_parser("lote")
    a1.add_argument("fase", help="anclaje o una versión (m24, m25…)")
    a1.add_argument("--un-orden", action="store_true", help="un juicio por par, alternando el orden")
    a2 = sub.add_parser("correr")
    a2.add_argument("fase", help="anclaje o una versión (m24, m25…)")
    a2.add_argument("--paralelo", type=int, default=3)
    a2.add_argument("--variante", type=int, default=1, choices=[1, 2])
    a2.add_argument("--segundos", type=int, default=420)
    a2.add_argument("--solo", default="", help="q01,q02… (para probar)")
    a4 = sub.add_parser("reanotar")
    a4.add_argument("fase", help="anclaje o una versión")
    a3 = sub.add_parser("analizar")
    a3.add_argument("--juez", default="G1")
    a = ap.parse_args(argv)
    if a.orden == "lote":
        js = lote(a.fase, a.un_orden)
        ruta_lote(a.fase).write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(js), "juicios →", ruta_lote(a.fase))
    elif a.orden == "correr":
        if a.solo:
            js = json.loads(ruta_lote(a.fase).read_text(encoding="utf-8"))
            sel = set(a.solo.split(","))
            tmp = AQUI / f"lote-{a.fase}-solo.json"
            base = KITS / hashlib.sha1(f"g1-{a.fase}-v{a.variante}".encode()).hexdigest()[:8]
            for j in js:
                if j["q"] in sel:
                    print(uno(j, base, a.variante, a.segundos)["estado"])
            return 0
        correr(a.fase, a.paralelo, a.variante, a.segundos)
    elif a.orden == "reanotar":
        reanotar(a.fase)
    else:
        print("## Fase 2\n")
        print(fase2(a.juez))
        print("\n## m24\n")
        print(m24(a.juez))
        print("\n## Sesgo y coherencia\n")
        print(sesgo(a.juez))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
