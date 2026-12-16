"""Calibración de los detectores de escritura (`analisis_escritura.py`) con los maestros del corpus y nuestras obras.

    python -I herramientas/calibrar_escritura.py [--rehacer] [--procesos 6] [--md salida/_calibracion-escritura.md]

Pasa cada detector (y sus variantes) por los maestros de `repertorio/corpus.toml` con melodía acompañada (sin la cuerda
sola), igual que `calibrar_caracter.py`: sin plan, con la melodía y el pulso de la ficha; el carácter, por
`tempo_negra` (rápido con ♩ ≥ 100). Después, por las seis obras del examen m24 y las obras recientes, con el pulso de
su plan y sin el resto del plan (para medirlas igual que a los maestros).

Tasa: % de compases con algún caso. Para cada variante: en los maestros lentos y rápidos, % de piezas con algún caso,
mediana, P90, P95 y máximo de la tasa, y la tasa agregada (compases con caso / compases); en las nuestras, la tasa de
cada obra. Informe: `docs/investigacion/errores-escritura-g1.md`.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

CACHE = RAIZ / "salida" / "_calibracion-escritura.json"

NUESTRAS = [
    ("m24 lento-chelo", "examen/obras/m24/lento-chelo/lento-chelo.ly", "examen/obras/m24/lento-chelo/plan.toml"),
    ("m24 lento-violin", "examen/obras/m24/lento-violin/lento-violin.ly", "examen/obras/m24/lento-violin/plan.toml"),
    ("m24 danza-compuesta", "examen/obras/m24/danza-compuesta/danza-compuesta.ly",
     "examen/obras/m24/danza-compuesta/plan.toml"),
    ("m24 vals", "examen/obras/m24/vals/vals.ly", "examen/obras/m24/vals/plan.toml"),
    ("m24 rapido-brillante", "examen/obras/m24/rapido-brillante/rapido-brillante.ly",
     "examen/obras/m24/rapido-brillante/plan.toml"),
    ("m24 neoclasico", "examen/obras/m24/neoclasico/neoclasico.ly", "examen/obras/m24/neoclasico/plan.toml"),
    ("Vals del último baile v4", "obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.ly",
     "obras/2026-12-15-vals-del-ultimo-baile/plan-v4.toml"),
    ("Nocturno de las dos orillas v2", "obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas-v2.ly",
     "obras/2026-12-15-nocturno-dos-orillas/plan-v2.toml"),
    ("Rondó brillante", "obras/2026-12-14-rondo-brillante/rondo-brillante.ly",
     "obras/2026-12-14-rondo-brillante/plan.toml"),
    ("Tarantela en mi", "obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly",
     "obras/2026-12-14-tarantela-en-mi/plan.toml"),
]

# variante → [(detector, subtipos que cuentan o None = todos)]
PRINCIPALES = [("choque de manos", {"unísono"}), ("grave cerrado", {"m.d."}),
               ("séptima abandonada", {"silencio", "salto"}),
               ("disonancia suelta", None), ("aumentada suelta", None)]
VARIANTES = {
    "choque de manos (unísono entre manos)": [("choque de manos", {"unísono"})],
    "  · con los cruces de manos": [("choque de manos", None)],
    "grave cerrado (m.d.)": [("grave cerrado", {"m.d."})],
    "  · grave cerrado (también la m.i. sola)": [("grave cerrado", None)],
    "séptima abandonada (silencio o salto)": [("séptima abandonada", {"silencio", "salto"})],
    "  · solo en un silencio": [("séptima abandonada", {"silencio"})],
    "  · con «por grado al otro lado»": [("séptima abandonada", None)],
    "disonancia suelta": [("disonancia suelta", None)],
    "aumentada suelta": [("aumentada suelta", None)],
    "roce largo (diagnóstico)": [("roce largo", None)],
    "hueco grave (diagnóstico)": [("hueco grave", None)],
    "unión de los cinco principales": PRINCIPALES,
    "unión con el roce largo": PRINCIPALES + [("roce largo", None)],
}


def textura(a) -> str:
    from herramientas.analisis_escritura import _es_piano
    partes = [p for p in a.partes if p.notas]
    pianos = [p for p in partes if _es_piano(p)]
    if not pianos:
        return "cuerdas"
    return "cuerda-piano" if len(pianos) < len(partes) else "piano"


def resumen(a, mel) -> dict:
    """Compases con caso por detector y subtipo."""
    from herramientas import analisis_escritura as ae
    med = ae.medir(a, mel)
    casos = {d: [[c.compas, c.tipo] for c in cs] for d, cs in med.casos.items()}
    todos = ae.graves_cerrados(a, solo_md=False)
    casos["grave cerrado"] = [[c.compas, c.tipo] for c in (todos or [])]
    casos["choque de manos"] = [[c.compas, c.tipo] for c in (ae.choques_de_manos(a, cruces=True) or [])]
    casos["séptima abandonada"] = [[c.compas, c.tipo] for c in (ae.septimas_abandonadas(a, mel, por_grado=True) or [])]
    return {"n_compases": med.n_compases, "aplica": med.aplica, "casos": casos, "textura": textura(a)}


def medir_pieza(p: dict) -> dict | None:
    from herramientas import analisis_escritura as ae
    from herramientas.analisis_global import RAPIDO
    from herramientas.calibrar_caracter import familia
    try:
        a = ae.cargar(RAIZ / p["ly"], {"obra": {"unidad_tempo": p.get("pulso", "4")}})
    except SystemExit:
        return None
    if p.get("tempo_negra"):
        car = "rapido" if float(p["tempo_negra"]) >= RAPIDO else "lento"
    else:
        car = ae._caracter(a)
    return {"id": p["id"], "car": car, "tipo": p.get("tipo"), "familia": familia(p.get("tipo")),
            "compositor": p.get("compositor")} | resumen(a, p.get("melodia"))


def medir_nuestra(item) -> dict:
    from herramientas import analisis_escritura as ae
    nombre, ly, plan = item
    pl = tomllib.loads((RAIZ / plan).read_text(encoding="utf-8"))
    a = ae.cargar(RAIZ / ly, pl)
    return {"id": nombre, "ly": ly, "car": ae._caracter(a), "familia": "nuestra"} | resumen(a, None)


def medir_todo(procesos: int) -> dict:
    piezas = [p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]
              if not (p.get("melodia") and p.get("bajo") and set(p["melodia"]) & set(p["bajo"]))]
    maestros = []
    with ProcessPoolExecutor(max_workers=procesos) as ex:
        for p, r in zip(piezas, ex.map(medir_pieza, piezas)):
            if r is None:
                print("no compila", p["id"], file=sys.stderr)
                continue
            maestros.append(r)
            print(r["id"], r["car"], r["textura"], flush=True)
        nuestras = list(ex.map(medir_nuestra, NUESTRAS))
    return {"maestros": maestros, "nuestras": nuestras}


# detector del módulo → la variante que mide (la que cuenta `medir`)
AVISOS = {"choque de manos": "choque de manos (unísono entre manos)", "grave cerrado": "grave cerrado (m.d.)",
          "disonancia suelta": "disonancia suelta", "roce largo": "roce largo (diagnóstico)"}


def compases_de(r: dict, variante: str) -> list[int]:
    return sorted({c for det, tipos in VARIANTES[variante] for c, t in r["casos"].get(det, [])
                   if tipos is None or t in tipos})


def tasa(r: dict, variante: str) -> float | None:
    """% de compases con algún caso; None si ningún detector de la variante aplica a la pieza."""
    if not any(r["aplica"].get(det) for det, _ in VARIANTES[variante]) or not r["n_compases"]:
        return None
    return 100 * len(compases_de(r, variante)) / r["n_compases"]


def percentil(xs: list[float], q: float) -> float:
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def tablas(d: dict) -> list[str]:
    ms, ns = d["maestros"], d["nuestras"]
    out = ["## Maestros: tasa por compás (% de compases con algún caso)", "",
           "Por carácter. «piezas» = % de piezas con algún caso; «agregada» = compases con caso / compases.", "",
           "| Variante | Carácter | n | piezas | mediana | P90 | P95 | máx. | agregada |",
           "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for v in VARIANTES:
        for car in ("lento", "rapido"):
            rs = [r for r in ms if r["car"] == car and tasa(r, v) is not None]
            xs = [tasa(r, v) for r in rs]
            if not xs:
                continue
            agregada = 100 * sum(len(compases_de(r, v)) for r in rs) / sum(r["n_compases"] for r in rs)
            out.append(f"| {v} | {car} | {len(xs)} | {100 * sum(x > 0 for x in xs) / len(xs):.0f} % | "
                       f"{statistics.median(xs):.1f} | {percentil(xs, .9):.1f} | {percentil(xs, .95):.1f} | "
                       f"{max(xs):.1f} | {agregada:.2f} |")
    out += ["", "## Maestros con textura cuerda y piano (la de nuestras obras)", "",
            "| Variante | Carácter | n | piezas | mediana | P90 | P95 | máx. | agregada |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for v in VARIANTES:
        for car in ("lento", "rapido"):
            rs = [r for r in ms if r["car"] == car and r["textura"] == "cuerda-piano" and tasa(r, v) is not None]
            xs = [tasa(r, v) for r in rs]
            if not xs:
                continue
            agregada = 100 * sum(len(compases_de(r, v)) for r in rs) / sum(r["n_compases"] for r in rs)
            out.append(f"| {v} | {car} | {len(xs)} | {100 * sum(x > 0 for x in xs) / len(xs):.0f} % | "
                       f"{statistics.median(xs):.1f} | {percentil(xs, .9):.1f} | {percentil(xs, .95):.1f} | "
                       f"{max(xs):.1f} | {agregada:.2f} |")
    out += ["", "## Nuestras obras: tasa por compás (y compases)", "",
            "| Obra | Carácter | compases | " + " | ".join(v.strip(" ·") for v in VARIANTES) + " |",
            "|---|---|---:|" + "---:|" * len(VARIANTES)]
    for r in ns:
        celdas = []
        for v in VARIANTES:
            x = tasa(r, v)
            celdas.append("—" if x is None else f"{x:.1f}")
        out.append(f"| {r['id']} | {r['car']} | {r['n_compases']} | " + " | ".join(celdas) + " |")
    out += ["", "## Nuestras obras: compases de cada variante principal", ""]
    for r in ns:
        partes = []
        for v in VARIANTES:
            if v.startswith("  "):
                continue
            cs = compases_de(r, v)
            if cs:
                partes.append(f"{v}: c. {', '.join(map(str, cs))}")
        out.append(f"- **{r['id']}**: " + ("; ".join(partes) or "—"))
    out += ["", "## Avisos con los umbrales de `analisis_escritura.UMBRALES` (tasa > umbral y ≥ MIN_AVISO compases)", "",
            "| Detector | Umbral lento · rápido | Maestros lentos que avisan | Maestros rápidos que avisan | "
            "Nuestras obras que avisan |", "|---|---|---:|---:|---|"]
    from herramientas import analisis_escritura as ae
    for det, v in AVISOS.items():
        ul, ur = ae.UMBRALES["lento"][det], ae.UMBRALES["rapido"][det]

        def avisa(r):
            u = ae.UMBRALES[r["car"]][det]
            x = tasa(r, v)
            return u is not None and x is not None and x > u and len(compases_de(r, v)) >= ae.MIN_AVISO
        celdas = []
        for car in ("lento", "rapido"):
            rs = [r for r in ms if r["car"] == car and tasa(r, v) is not None]
            n = sum(avisa(r) for r in rs)
            celdas.append(f"{n} de {len(rs)} ({100 * n / max(1, len(rs)):.0f} %)")
        nuestras = [f"{r['id']} ({tasa(r, v):.1f} %)" for r in ns if avisa(r)]
        out.append(f"| `[{det}]` | {ul} · {ur} | {celdas[0]} | {celdas[1]} | {', '.join(nuestras) or '—'} |")
    out += ["", "## Maestros con más casos (variantes principales)", ""]
    for v in VARIANTES:
        if v.startswith("  "):
            continue
        top = sorted((r for r in ms if tasa(r, v)), key=lambda r: -tasa(r, v))[:6]
        out.append(f"- {v}: " + (", ".join(f"{r['id']} ({r['car']}, {tasa(r, v):.1f} %)" for r in top) or "—"))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rehacer", action="store_true", help="volver a medir (si no, usa la caché)")
    ap.add_argument("--procesos", type=int, default=6)
    ap.add_argument("--cache", type=Path, default=CACHE)
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if args.rehacer or not args.cache.exists():
        d = medir_todo(args.procesos)
        args.cache.parent.mkdir(parents=True, exist_ok=True)
        args.cache.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    else:
        d = json.loads(args.cache.read_text(encoding="utf-8"))
    lineas = tablas(d)
    print("\n".join(lineas))
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
