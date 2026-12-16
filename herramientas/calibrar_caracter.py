"""Tasa de cada aviso del analizador en los maestros del corpus, por carácter y por familia de textura.

    python -I herramientas/calibrar_caracter.py [--rehacer] [--procesos 6] [--cache salida/_calibracion-caracter.json]
                                                [--md docs/investigacion/calibracion-caracter-tablas.md]

Pasa **el analizador entero** (`Analisis.ejecutar`, con todos los avisos de H5, H9, la banda del bajo, la gramática y
la forma) por cada maestro de `repertorio/corpus.toml` con melodía acompañada (sin la cuerda sola), como si fuera una
obra nuestra sin plan:
- la melodía y el bajo, los de la ficha (`melodia`, `bajo`);
- el pulso, el de la ficha (`pulso`), y el estilo, el del compositor (`analisis_gramatica.estilo_de`);
- la duración, la de `tempo_negra` (la interpretación de referencia), para que el carácter sea el de la ficha.

Carácter: rápido con ♩ ≥ 100 (`analisis_global.caracter`). Familia de textura, por el `tipo` de la ficha:
**canto** (nocturno, barcarola, canción sin palabras, romanza, siciliana, coral, pieza lírica, intermezzo, zarabanda,
loure, dumka) frente a **danza** (minueto, rondó, giga, scherzo, marcha, mazurca, vals, tarantela, gavota…) y **otra**
(sonata, preludio, impromptu, variaciones, sin tipo).

Guarda también las medidas que hacen falta para recalibrar por carácter: la racha más larga de figura idéntica en el
acompañamiento (`[acompañamiento]`), la racha y el % del ritmo de bajo más común (`[bajo]`), la repetición rearmonizada
(con y sin los regresos lejanos) y la voz interior del piano (`analisis_voz_interior`).
Informe: `docs/investigacion/calibracion-caracter.md`.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

CACHE = RAIZ / "salida" / "_calibracion-caracter.json"
CANTO = {"nocturno", "barcarola", "cancion-sin-palabras", "romanza", "siciliana", "coral", "pieza-lirica",
         "intermezzo", "zarabanda", "loure", "dumka"}
DANZA = {"minueto", "rondo", "giga", "scherzo", "marcha", "mazurca", "vals", "tarantela", "danza", "danza-alemana",
         "danza-hungara", "gavota", "corrente", "alemanda", "moto-perpetuo", "brillante"}
CONTROLES = ("mendelssohn-op30-6", "mendelssohn-op19-6", "schumann-op28-2")
LIMITE = 0.15            # tasa en los maestros lentos por encima de la cual se recalibra por carácter


def familia(tipo: str | None) -> str:
    return "canto" if tipo in CANTO else ("danza" if tipo in DANZA else "otra")


def clave(h) -> str:
    """El aviso, con el subtipo cuando una etiqueta agrupa varios («[bajo]» rejilla, inversiones…)."""
    m = h.mensaje
    if h.comprobacion == "bajo":
        if "mismo ritmo de bajo" in m:
            return "bajo: rejilla (% del ritmo común)"
        if "repite el mismo ritmo" in m:
            return "bajo: rejilla (compases seguidos)"
        return "bajo: inversiones"
    if h.comprobacion == "melodía":
        if "3.as" in m:
            return "melodía: arpegio"
        if "células" in m:
            return "melodía: células"
        return "melodía"
    if h.comprobacion == "piano socio":
        if m.startswith("Doblaje"):
            return "piano socio: doblaje"
        if m.startswith("Enmascaramiento"):
            return "piano socio: enmascaramiento"
        return "piano socio: fórmula"
    if h.comprobacion in ("armonía", "tensión", "ritmo"):
        return f"{h.comprobacion}: {' '.join(m.split()[:3])}"
    return h.comprobacion


def medir_pieza(p: dict) -> dict | None:
    """El analizador entero sobre una pieza del corpus (se ejecuta en un proceso aparte)."""
    from herramientas import analisis_bajo as ab
    from herramientas import analisis_gramatica as ag
    from herramientas import analisis_oficio as of
    from herramientas import analisis_voz_interior as vi
    from herramientas import analizar as az
    from herramientas import perfil_estilo as pe
    from herramientas.analisis_global import caracter
    from herramientas.analisis_musical import Analisis
    mel, baj = p.get("melodia"), p.get("bajo")
    original = of.pentagramas
    if not getattr(of, "_parcheado", False):
        def pentagramas(a, m=None, b=None):
            return original(a, m if m is not None else getattr(a, "_mel", None),
                            b if b is not None else getattr(a, "_bajo", None))
        of.pentagramas = pentagramas
        dur_original = az.calcular_duracion

        def calcular_duracion(eventos, fin):
            negra = getattr(az, "_tempo_negra", None)
            return fin * 4 / negra * 60 if negra else dur_original(eventos, fin)
        az.calcular_duracion = calcular_duracion
        of._parcheado = True
    try:
        ev = pe._eventos(RAIZ / p["ly"])
    except SystemExit:
        return None
    az._tempo_negra = float(p["tempo_negra"]) if p.get("tempo_negra") else None
    # el `tipo` de la ficha hace de carácter de la obra: con él, el analizador sabe la familia de textura
    plan = {"obra": {"unidad_tempo": p.get("pulso", "4"), "estilo": ag.estilo_de(None, p.get("compositor")),
                     "caracter": p.get("tipo") or ""}}
    a = Analisis(az.construir_partes(ev), ev, plan, az.Hallazgo)
    a._mel, a._bajo = mel, baj
    a.ly = RAIZ / p["ly"]
    avisos, _ = a.ejecutar()
    fin = max((n.t + n.dur for q in a.partes for n in q.notas), default=0.0)
    negras = 4 * sum(a.largo[c] for c in a.compases) / max(1e-6, az.calcular_duracion(ev, fin) / 60)
    m_, acomp, b_ = of.pentagramas(a)
    figs = of.figuras(a, acomp)
    rs, comun = of.ritmo_bajo(a, b_)
    rb = ab.medir(a)
    vz = vi.medir(a)
    reg = of.regresos(a, m_, b_)
    calco = sorted({c for t, _, misma in reg if not misma for c in t})
    r = {"id": p["id"], "car": caracter(negras), "negras": round(negras, 1), "tipo": p.get("tipo"),
         "familia": familia(p.get("tipo")), "n_compases": len(a.compases),
         "avisos": sorted({clave(h) for h in avisos if h.nivel == "aviso"}),
         "figura_racha": max((len(x) for r in figs.values() for x in r), default=0),
         "bajo_racha": max((len(x) for x in rs), default=0), "bajo_comun": round(comun, 1),
         "calco_pct": round(100 * len(calco) / max(1, len(a.compases)), 1),
         "iv_otro": rb.get("saltarin", {}).get("iv_otro"), "n_pares": rb.get("n_pares"),
         "rearm_pasajes": rb.get("rearm_pasajes"), "n_pasajes": rb.get("n_pasajes"),
         "rearm_todos": rb.get("rearm_pasajes_todos"), "n_pasajes_todos": rb.get("n_pasajes_todos"),
         "voz": None if vz is None else {"textura": vz["textura"], "n": vz["n"], "pct": vz["pct"]}}
    try:
        from herramientas import analisis_global as gl
        fr = gl.medir(a)["frases"]
        r["linea_larga"] = round(100 * sum(1 for x in fr if x["compas_a_compas"]) / len(fr), 1) if len(fr) >= 4 else None
    except Exception:
        r["linea_larga"] = None
    try:
        from herramientas import analisis_economia as ae
        if ae.aplica(a):
            r["nuevo_60_80"] = round(ae.Economia(a, ly=a.ly).medir()["nuevo_60_80"], 1)
    except Exception:
        pass
    return r


def medir_todo(procesos: int) -> list[dict]:
    piezas = [p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]
              if not (p.get("melodia") and p.get("bajo") and set(p["melodia"]) & set(p["bajo"]))]
    res = []
    with ProcessPoolExecutor(max_workers=procesos) as ex:
        for p, r in zip(piezas, ex.map(medir_pieza, piezas)):
            if r is None:
                print("no compila", p["id"], file=sys.stderr)
                continue
            res.append(r)
            print(r["id"], r["car"], ", ".join(r["avisos"]) or "—", flush=True)
    return res


def percentil(xs: list[float], q: float) -> float:
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def tablas(d: list[dict]) -> list[str]:
    grupos = [("lento", None), ("lento", "canto"), ("lento", "danza"), ("lento", "otra"),
              ("rapido", None), ("rapido", "canto"), ("rapido", "danza"), ("rapido", "otra")]
    filas = {g: [f for f in d if f["car"] == g[0] and (g[1] is None or f["familia"] == g[1])] for g in grupos}
    todos = Counter(k for f in d for k in f["avisos"])
    out = ["## Tasa de cada aviso en los maestros (analizador entero, sin plan)", "",
           "| Aviso | " + " | ".join(f"{c}{' · ' + fa if fa else ''} (n={len(filas[(c, fa)])})" for c, fa in grupos)
           + " |", "|---|" + "---:|" * len(grupos)]
    for k, _ in todos.most_common():
        celdas = []
        for g in grupos:
            fs = filas[g]
            n = sum(k in f["avisos"] for f in fs)
            pct = 100 * n / len(fs) if fs else 0
            celdas.append(f"**{pct:.0f} %**" if g == ("lento", None) and pct > 100 * LIMITE else f"{pct:.0f} %")
        out.append(f"| `[{k}]` | " + " | ".join(celdas) + " |")
    out += ["", "## Controles", ""]
    for f in d:
        if f["id"] in CONTROLES:
            out.append(f"- {f['id']} ({f['car']}, {f['tipo']}): " + (", ".join(f["avisos"]) or "—"))
    out += ["", "## Medidas para recalibrar: mediana [P90 · P95 · máx.] por carácter", "",
            "| Medida | Lento | Lento · canto | Rápido |", "|---|---|---|---|"]
    for m in ("figura_racha", "bajo_racha", "bajo_comun"):
        celdas = []
        for g in (("lento", None), ("lento", "canto"), ("rapido", None)):
            xs = [f[m] for f in filas[g]]
            celdas.append(f"{statistics.median(xs):.0f} [{percentil(xs, .9):.0f} · {percentil(xs, .95):.0f} · "
                          f"{max(xs):.0f}]" if xs else "—")
        out.append(f"| `{m}` | " + " | ".join(celdas) + " |")
    out += ["", "## Voz interior del piano: fracción de compases con línea propia (P10 · mediana · P90, n)", "",
            "| Carácter | Textura | P10 | Mediana | P90 | n |", "|---|---|---:|---:|---:|---:|"]
    for car in ("lento", "rapido"):
        for tex in ("cuerda-piano", "piano"):
            xs = [f["voz"]["pct"] for f in d if f["car"] == car and f.get("voz") and f["voz"]["textura"] == tex
                  and f["voz"]["n"] >= 16]
            if xs:
                out.append(f"| {car} | {tex} | {percentil(xs, .1):.2f} | {statistics.median(xs):.2f} | "
                           f"{percentil(xs, .9):.2f} | {len(xs)} |")
    out += ["", "## Repetición rearmonizada: pasajes rearmonizados, con y sin los regresos lejanos (P90, n)", "",
            "| Carácter | Todos los pasajes | Solo la repetición inmediata (≤ un período) |", "|---|---:|---:|"]
    for car in ("lento", "rapido"):
        xs = [f["rearm_todos"] for f in d if f["car"] == car and (f.get("n_pasajes_todos") or 0) >= 3
              and f.get("rearm_todos") == f.get("rearm_todos") and f.get("rearm_todos") is not None]
        ys = [f["rearm_pasajes"] for f in d if f["car"] == car and (f.get("n_pasajes") or 0) >= 3
              and f.get("rearm_pasajes") == f.get("rearm_pasajes") and f.get("rearm_pasajes") is not None]
        out.append(f"| {car} | {percentil(xs, .9):.2f} (n={len(xs)}) | {percentil(ys, .9):.2f} (n={len(ys)}) |")
    out += ["", "## Avisos por maestro lento", ""]
    for f in sorted(d, key=lambda f: f["id"]):
        if f["car"] == "lento":
            out.append(f"- {f['id']} ({f['tipo'] or '—'}, ♩ ≈ {f['negras']:.0f}): " + (", ".join(f["avisos"]) or "—"))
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
        args.cache.write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")
    else:
        d = json.loads(args.cache.read_text(encoding="utf-8"))
    lineas = tablas(d)
    print("\n".join(lineas))
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
