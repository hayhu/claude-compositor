"""Calibra los avisos globales (cima reservada, fórmulas, línea larga) con el corpus y las obras.

    python -m herramientas.calibrar_global [obras/<a>/<a>.ly ...] [--md salida.md]

Mide cada pieza de `repertorio/corpus.toml` (con su melodía, su bajo, su `caracter` y su
`tempo_negra`) y las obras dadas (con su plan), y resume por carácter (lento o rápido) los
percentiles que fijan los umbrales de `herramientas/analisis_global.py`. Para recalibrar cuando
entren obras rápidas en el corpus basta con añadirlas a `corpus.toml` con `caracter = "rapido"` y
`tempo_negra` (negras por minuto de una interpretación de referencia) y repetir este comando.

En el corpus no hay plan: el clímax es el compás donde suena por primera vez la nota más aguda
de la melodía, y las frases son ventanas de 8 compases. En las obras se mide con su plan.

`[piano socio]` (`herramientas/analisis_piano.py`) se mide solo en las obras de cuerda y piano (las
de piano solo no cuentan), con el pulso de `pulso` del corpus o de `unidad_tempo` del plan:
columnas oompah, socio, formula, doblaje y masc, y su resumen por carácter al final.
"""
from __future__ import annotations

import argparse
import statistics
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_global as gl  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes  # noqa: E402

COLUMNAS = ["car", "negras", "min", "comp", "cima_antes", "cima_igual", "escalon", "cad64", "alberti",
            "dim7", "sexta", "secuencia", "total", "f_min", "f_100c", "f_100n", "frases", "sin_cambio", "sec_fr",
            "sin_culm", "cac_pct", "cad_todas", "cad_lit", "cad_n", "cad_rep", "cad_comun", "cad_arm",
            "oompah", "socio", "formula", "doblaje", "masc"]
PIANO = ("oompah", "socio", "formula", "doblaje", "masc")       # [piano socio], en %


def medir_piano(partes, eventos, plan: dict | None, pulso: str | None = None) -> dict:
    """Las medidas de [piano socio] (vacío si no es una obra de cuerda y piano)."""
    from herramientas import analisis_piano as ap
    if plan is None and pulso:
        plan = {"obra": {"unidad_tempo": pulso}}
    m = ap.medir(Analisis(partes, eventos, plan, Hallazgo))
    if m is None or m["duo"] < 8:
        return {}
    return {"oompah": m["oompah_pct"], "socio": m["socio_pct"], "formula": m["formula_pct"],
            "doblaje": m["doblaje"]["pct"], "masc": m["enmascaramiento"]["pct"], "_piano": m}


def medir(ly: Path, plan: dict | None, mel=None, bajo=None, tempo_negra: float | None = None,
          ventanas: bool = False, tonalidad: str | None = None, pulso: str | None = None) -> dict:
    eventos = pe._eventos(ly)
    partes = construir_partes(eventos)
    a = Analisis(partes, eventos, plan, Hallazgo)
    largo = sum(a.largo[c] for c in a.compases)
    minutos = 4 * largo / tempo_negra if tempo_negra else None
    if ventanas:              # las frases como en el corpus (ventanas de 8), para comparar
        a_v = Analisis(partes, eventos, {k: v for k, v in (plan or {}).items() if k != "secciones"}
                       | {"obra": (plan or {}).get("obra", {})}, Hallazgo)
    m = gl.medir(a, mel, bajo, minutos, tonalidad=tonalidad)
    r: dict = {"car": m["caracter"], "negras": m["negras_min"], "min": m["minutos"], "comp": len(a.compases)}
    ci = m["cima"]
    if ci:
        r["cima_antes"] = len(ci["fuera"])     # sin el tema (con plan); en el corpus, todos
        r["cima_igual"] = len(ci["iguales"])
        r["escalon"] = ci["escalon"] if ci["escalon"] is not None else float("nan")
    ep = m["formulas"]["episodios"]
    for k, col in (("cad64", "cad64"), ("alberti", "alberti"), ("dim7_pedal", "dim7"),
                   ("sexta_al_v", "sexta"), ("secuencia", "secuencia")):
        r[col] = len(ep[k])
    r["total"] = sum(len(v) for v in ep.values())
    r["f_min"] = r["total"] / m["minutos"]
    r["f_100c"] = 100 * r["total"] / max(1, len(a.compases))
    r["f_100n"] = 100 * r["total"] / max(1e-6, m["negras_min"] * m["minutos"])
    fr = m["frases"]
    if ventanas:
        fr = gl.linea_larga(a_v, gl.linea_melodia(a, mel), mel)
    r["frases"] = len(fr)
    if fr:
        r["sin_cambio"] = sum(not x["cambio"] for x in fr)
        r["sec_fr"] = sum(x["secuencia"] for x in fr)
        r["sin_culm"] = sum(not x["clara"] for x in fr)
        r["cac_pct"] = 100 * sum(x["compas_a_compas"] for x in fr) / len(fr)
    cr = m["cadencias"]
    r["cad_n"] = cr["n"]
    r["cad_todas"] = cr["n_todas"]
    if cr["n_todas"] >= 4:
        r["cad_lit"] = cr["repetidas_literal_pct"]
    if cr["n"] >= 4:
        r["cad_rep"] = cr["repetidas_pct"]
        r["cad_comun"] = cr["comun_pct"]
        r["cad_arm"] = cr["armonia_pct"]
    r["_detalle"] = m
    try:
        r |= medir_piano(partes, eventos, plan, pulso)
    except Exception as e:                       # la calibración del resto no depende de esto
        print(f"  [piano socio] no se pudo medir {ly.name}: {e!r}", file=sys.stderr)
    return r


def fila(nombre: str, r: dict) -> str:
    def f(k):
        if k not in r:
            return "—"
        v = r[k]
        if isinstance(v, str):
            return "rápido" if v == "rapido" else v
        if v != v:
            return "—"
        return f"{v:.2f}" if k == "escalon" else (f"{v:.1f}" if k in ("min", "f_min", "f_100c", "f_100n") + PIANO
                                                 else f"{v:.0f}")
    return f"| {nombre} | " + " | ".join(f(k) for k in COLUMNAS) + " |"


def percentil(xs: list[float], p: float) -> float:
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * p
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def resumen(filas: list[tuple[str, dict]]) -> list[str]:
    out = ["", "| Carácter | Medida | n | mediana | P90 | máx |", "|---|---|---:|---:|---:|---:|"]
    for car in ("lento", "rapido", "moderado"):
        grupo = [r for _, r in filas if r["car"] == car]
        if not grupo:
            out.append(f"| {car} | (sin obras en el corpus) | 0 | — | — | — |")
            continue
        for k in ("cima_antes", "escalon", "f_min", "f_100c", "f_100n", "cac_pct", "cad_lit", "cad_rep", "cad_comun",
                  "cad_arm") + PIANO:
            xs = [r[k] for r in grupo if k in r and r[k] == r[k]]
            if xs:
                out.append(f"| {car} | {k} | {len(xs)} | {statistics.median(xs):.2f} | "
                           f"{percentil(xs, 0.9):.2f} | {max(xs):.2f} |")
    out += ["", "[piano socio], solo las obras de cuerda y piano (en %; umbrales en analisis_piano.UMBRALES):", "",
            "| Carácter | Medida | n | mín | mediana | máx |", "|---|---|---:|---:|---:|---:|"]
    for car in ("lento", "rapido"):
        grupo = [r for _, r in filas if r["car"] == car and "oompah" in r]
        for k in PIANO:
            xs = [r[k] for r in grupo]
            if xs:
                out.append(f"| {car} | {k} | {len(xs)} | {min(xs):.1f} | {statistics.median(xs):.1f} | {max(xs):.1f} |")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("obras", nargs="*", type=Path)
    ap.add_argument("--md", type=Path, help="escribir también la tabla en este fichero")
    ap.add_argument("--sin-corpus", action="store_true")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    lineas = ["| Pieza | " + " | ".join(COLUMNAS) + " |", "|---|" + "---:|" * len(COLUMNAS)]
    print("\n".join(lineas), flush=True)
    filas: list[tuple[str, dict]] = []
    if not args.sin_corpus:
        corpus = tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]
        for p in corpus:
            try:
                r = medir(RAIZ / p["ly"], None, p.get("melodia"), p.get("bajo"), p.get("tempo_negra"),
                          tonalidad=p.get("tonalidad"), pulso=p.get("pulso"))
            except SystemExit as e:
                print(f"| {p['id']} | no compila: {e} |")
                continue
            if p.get("caracter"):
                r["car"] = p["caracter"]
            filas.append((p["id"], r))
            lineas.append(fila(p["id"], r))
            print(lineas[-1], flush=True)
    nuestras = []
    for ly in args.obras:
        plan_p = ly.parent / "plan.toml"
        plan = tomllib.loads(plan_p.read_text(encoding="utf-8")) if plan_p.exists() else None
        r = medir(ly, plan)
        nuestras.append((ly.stem, r))
        lineas.append(fila(ly.stem, r))
        print(lineas[-1], flush=True)
        if plan and plan.get("secciones"):
            rv = medir(ly, plan, ventanas=True)
            lineas.append(fila(f"{ly.stem} (ventanas de 8)", rv))
            print(lineas[-1], flush=True)
    res = resumen(filas)
    print("\n".join(res))
    lineas += res
    for nombre, r in nuestras:
        d = r["_detalle"]
        ep = d["formulas"]["episodios"]
        print(f"\n{nombre}: cima {d['cima'] and gl._nombre(d['cima']['cima'])} en c. "
              f"{d['cima'] and d['cima']['climax']}; antes: {d['cima'] and gl._rango(d['cima']['antes'])}")
        if d["cima"] and d["cima"]["secciones"]:
            print("  secciones: " + " → ".join(f"{i}:{gl._nombre(x)}" for i, _, x in d["cima"]["secciones"]))
        for k, v in ep.items():
            print(f"  {k}: {v}")
        cr = d["cadencias"]
        print(f"  cadencias ({cr['n']}): " + ", ".join(str(x["compas"]) for x in cr["cadencias"])
              + f"; repetidas {cr['repetidas_pct']:.0f} %, la más común {cr['comun_pct']:.0f} % "
              f"(c. {cr['comun_compases']})")
        if "_piano" in r:
            pm = r["_piano"]
            from herramientas import analisis_piano as ap
            print(f"  piano socio: oom-pah c. {ap._rango(pm['oompah']) if pm['oompah'] else '—'}; "
                  f"doblaje c. {'; '.join(f'{x}–{y}' for x, y in pm['doblaje']['tramos']) or '—'}; "
                  f"tapa c. {', '.join(ap._rango(g) for g in ap._tramos(pm['enmascaramiento']['compases'], 2)) or '—'}")
        print("  frases c. a c.: " + "; ".join(f"{x['inicio']}–{x['fin']}"
                                               + ("" if x["cambio"] else " sin cambio")
                                               + (" secuencia" if x["secuencia"] else "")
                                               + ("" if x["clara"] else " sin culm.")
                                               for x in d["frases"]))
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
