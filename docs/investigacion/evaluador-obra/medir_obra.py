"""Mide los rasgos de forma de las obras enteras, de las sondas y de nuestras obras y versiones.

    python -I docs/investigacion/evaluador-obra/medir_obra.py corpus     # → datos/rasgos.json (entrenamiento + sondas)
                                                                         #   y datos/rasgos-prueba.json (no se mira)
    python -I docs/investigacion/evaluador-obra/medir_obra.py nuestras   # → datos/nuestras.json

**Sondas de Goodhart** (solo de las obras de entrenamiento; cada una lleva la obra de la que sale, para que en la
validación cruzada solo entrene a los modelos que no ven esa obra):
- `bucle8`, `bucle4`: los 8 (4) primeros compases con melodía en bucle hasta la longitud de la obra (todas las capas);
- `todo`: cada regreso conserva el perfil de la melodía (transportado en bloque) y cambia todo lo de debajo;
- `sin`: nada vuelve igual (cada compás de la melodía transportado al azar, el acompañamiento de otro compás).
- `bmel` (solo validación, no entrena): la melodía de 8 c. en bucle con el acompañamiento de otro compás en cada
  vuelta: el ataque a `ident_cambio` (identidad con cambio debajo, sin techo).

Lee piezas descargadas: se ejecuta con `python -I`.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tomllib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import forma as F  # noqa: E402
import grupos_obra as G  # noqa: E402

RAIZ = F.RAIZ
DATOS = AQUI / "datos"
NUESTRAS_DIR = AQUI / "nuestras"
SOLISTAS = ["violin", "cello", "viola"]

SONDAS = {
    "bucle8": lambda p: F.sonda_bucle(p, 8),
    "bucle4": lambda p: F.sonda_bucle(p, 4),
    "todo": lambda p: F.sonda_todo_cambia(p, 0),
    "sin": lambda p: F.sonda_sin_identidad(p, 0),
    "bmel": lambda p: F.sonda_bucle_melodia(p, 8, 0),   # solo validación: no entra en el entrenamiento
}


def medir_corpus() -> None:
    its, prueba = G.cargar()
    filas, filas_prueba, fallos = [], [], []
    for x in its:
        try:
            p = F.Pieza.de_id(x["id"])
            r = F.rasgos(p)
        except Exception as e:  # noqa: BLE001
            fallos.append((x["id"], f"{type(e).__name__}: {e}"))
            continue
        fila = {k: x[k] for k in ("id", "grupo", "compositor", "caracter", "pulso", "grupos")} | {"rasgos": r}
        if x["prueba"]:
            filas_prueba.append(fila)
            continue
        fila["tipo"] = "obra"
        filas.append(fila)
        for nom, f in SONDAS.items():
            try:
                rs = F.rasgos(f(p))
            except Exception as e:  # noqa: BLE001
                fallos.append((f"{x['id']}~{nom}", f"{type(e).__name__}: {e}"))
                continue
            filas.append({**{k: fila[k] for k in ("id", "grupo", "compositor", "caracter", "pulso", "grupos")},
                          "tipo": nom, "rasgos": rs})
    DATOS.mkdir(exist_ok=True)
    (DATOS / "rasgos.json").write_text(json.dumps({"filas": filas, "fallos": fallos}, ensure_ascii=False),
                                      encoding="utf-8")
    (DATOS / "rasgos-prueba.json").write_text(json.dumps({"filas": filas_prueba}, ensure_ascii=False),
                                             encoding="utf-8")
    print(f"entrenamiento: {sum(f['tipo'] == 'obra' for f in filas)} obras, {len(filas)} filas con sondas; "
          f"prueba: {len(filas_prueba)} (no se mira); fallos: {len(fallos)}")
    for f in fallos:
        print("  fallo", *f)


# --------------------------------------------------------------------------- nuestras obras

def _plan(texto: str) -> dict:
    try:
        return tomllib.loads(texto)
    except Exception:  # noqa: BLE001
        return {}


def config_plan(plan: dict) -> tuple[list[str], str, str]:
    obra = plan.get("obra", {})
    return SOLISTAS, str(obra.get("unidad_tempo", "4")), str(obra.get("caracter", ""))


def _git(rev: str, ruta: str) -> str | None:
    p = subprocess.run(["git", "show", f"{rev}:{ruta}"], cwd=RAIZ, capture_output=True)
    return p.stdout.decode("utf-8") if p.returncode == 0 else None


def copia(nombre: str, texto: str) -> Path:
    NUESTRAS_DIR.mkdir(exist_ok=True)
    ly = NUESTRAS_DIR / f"obra-{nombre}.ly"
    if not ly.exists() or ly.read_text(encoding="utf-8") != texto:
        ly.write_text(texto, encoding="utf-8")
    return ly


OBRAS = [  # carpeta, slug
    ("2026-12-13-arioso-en-re", "arioso-en-re"), ("2026-12-13-intermezzo-primera-luz", "intermezzo-primera-luz"),
    ("2026-12-13-lamento-camino-alto", "lamento-camino-alto"), ("2026-12-13-largo-en-do", "largo-en-do"),
    ("2026-12-13-romanza-en-sol", "romanza-en-sol"), ("2026-12-13-romanza-en-vela", "romanza-en-vela"),
    ("2026-12-14-humoresque-en-fa", "humoresque-en-fa"), ("2026-12-14-rondo-brillante", "rondo-brillante"),
    ("2026-12-14-tarantela-en-mi", "tarantela-en-mi"), ("2026-12-14-csardas", "csardas"),
]
VERSIONES_FICHERO = {  # serie: [(clave, ruta relativa a obras/<carpeta>/)], en orden
    "largo-en-do": ["largo-en-do-v1.ly", "largo-en-do-v3-1.ly", "largo-en-do-v4.ly", "largo-en-do-v5.ly"],
    "romanza-en-sol": ["romanza-en-sol-v1.ly", "romanza-en-sol-v2-1.ly", "romanza-en-sol-v3.ly", "romanza-en-sol-v4.ly",
                       "romanza-en-sol-v5.ly", "romanza-en-sol-v6.ly", "romanza-en-sol-v7.ly", "romanza-en-sol-v8.ly",
                       "romanza-en-sol-v9.ly"],
    "arioso-en-re": ["arioso-en-re-v1.ly", "arioso-en-re-v2.ly", "arioso-en-re-v3.ly", "arioso-en-re-v3-1.ly"],
    "rondo-brillante": ["rondo-brillante-v1.ly"],
}


def a_medir() -> list[dict]:
    """(clave, ly, plan, serie) de lo que se mide: las obras en HEAD, sus versiones, el Scherzo y las particellas."""
    o = []
    for carpeta, slug in OBRAS:
        txt = _git("HEAD", f"obras/{carpeta}/{slug}.ly")
        plan = _git("HEAD", f"obras/{carpeta}/plan.toml") or ""
        if txt:
            o.append({"clave": slug, "ly": copia(slug, txt), "plan": plan, "serie": "obras"})
        for f in VERSIONES_FICHERO.get(slug, []):
            ruta = RAIZ / "obras" / carpeta / f
            if ruta.exists():
                o.append({"clave": f[:-3], "ly": copia(f[:-3], ruta.read_text(encoding="utf-8")), "plan": plan,
                          "serie": slug})
    # Primera luz: sus revisiones de git
    carpeta, slug = "2026-12-13-intermezzo-primera-luz", "intermezzo-primera-luz"
    revs = subprocess.run(["git", "log", "--format=%h", "--reverse", "--", f"obras/{carpeta}/{slug}.ly"], cwd=RAIZ,
                          capture_output=True, text=True).stdout.split()
    for k, rev in enumerate(revs):
        txt = _git(rev, f"obras/{carpeta}/{slug}.ly")
        if txt:
            o.append({"clave": f"{slug}@{rev}", "ly": copia(f"{slug}-{rev}", txt), "orden": k,
                      "plan": _git(rev, f"obras/{carpeta}/plan.toml") or "", "serie": slug})
    sch = RAIZ / "obras" / "2026-12-15-scherzo-del-reloj"
    plan_s = (sch / "plan.toml").read_text(encoding="utf-8")
    for clave, ruta, plan in (("scherzo-v1", sch / "candidatos" / "version-1.ly", plan_s),
                              ("scherzo-v2", sch / "scherzo-del-reloj.ly", plan_s),
                              ("scherzo-v3", sch / "scherzo-del-reloj-v3.ly", (sch / "plan-v3.toml").read_text(encoding="utf-8")),
                              ("rondo-ref-scherzo", sch / "referencias" / "referencia-rondo.ly", plan_s)):
        o.append({"clave": clave, "ly": copia(clave, ruta.read_text(encoding="utf-8")), "plan": plan, "serie": "scherzo"})
    P = RAIZ / "docs" / "investigacion" / "metodo-2-1" / "particellas"
    for x in "abc":
        plan = (P / f"plan-{x}.toml").read_text(encoding="utf-8")
        for tipo in ("variante", "particella"):
            o.append({"clave": f"{tipo}-{x}", "ly": copia(f"{tipo}-{x}", (P / f"{tipo}-{x}.ly").read_text(encoding="utf-8")),
                      "plan": plan, "serie": "particellas" if tipo == "particella" else "particellas (obra)"})
    return o


def medir_nuestras() -> None:
    res = {}
    for x in a_medir():
        plan = _plan(x["plan"])
        mel, pulso, car = config_plan(plan)
        try:
            p = F.Pieza.de_ly(x["ly"], mel, ["piano-izq"], pulso, id=x["clave"])
            r = F.rasgos(p)
        except BaseException as e:  # noqa: BLE001  (SystemExit si no compila)
            print("no se mide", x["clave"], type(e).__name__, e)
            continue
        res[x["clave"]] = {"serie": x["serie"], "orden": x.get("orden"), "ly": str(x["ly"].relative_to(RAIZ)),
                           "caracter_plan": car, "pulso": pulso, "rasgos": r}
        print("medida", x["clave"], r["compases"], "c.", flush=True)
    (DATOS / "nuestras.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if argv[:1] == ["corpus"]:
        medir_corpus()
    elif argv[:1] == ["nuestras"]:
        medir_nuestras()
    else:
        print(__doc__)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
