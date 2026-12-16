"""Verdad de referencia: límites de frase a partir de las marcas editoriales de la fuente.

    python -I docs/investigacion/frases-y-sentido/verdad.py resumen <id>...
    python -I docs/investigacion/frases-y-sentido/verdad.py limites <id> [--pentagrama P] [--desde a --hasta b]

Lee salida/frases-y-sentido/<id>/<id>.fraseo.tsv (de extraer.py) y <id>.eventos.tsv.

Un límite es el **comienzo de una frase nueva**, como momento (en redondas). Fuentes, en orden de peso:
- inicio de una ligadura de fraseo \\( del pentagrama de la melodía (salvo la primera de la pieza);
- la primera nota tras un \\breathe, tras un calderón o tras una barra doble;
- (opcional, --largas) inicio de una ligadura de expresión de al menos `--min` compases que sigue a otra
  ligadura larga: en el piano romántico, las ligaduras largas son el fraseo del editor.
Las marcas a menos de un pulso entre sí se funden.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
SALIDA = RAIZ / "salida" / "frases-y-sentido"


def leer(ident: str):
    base = SALIDA / ident / ident
    marcas = []
    for linea in base.with_suffix(".fraseo.tsv").read_text(encoding="utf-8").splitlines():
        c = linea.split("\t")
        if len(c) < 8:
            continue
        marcas.append(dict(st=c[0], voz=c[1], compas=int(float(c[2])), pos=float(c[3]),
                           long=float(c[4]), t=float(c[5]), tipo=c[6], valor=c[7]))
    notas = []
    compases = {}
    for linea in base.with_suffix(".eventos.tsv").read_text(encoding="utf-8").splitlines():
        c = linea.split("\t")
        if len(c) < 10:
            continue
        compas, pos, long, t = int(float(c[3])), float(c[4]), float(c[5]), float(c[6])
        if c[7] == "1":
            continue
        compases.setdefault(compas, (t - pos, long))
        if c[8] == "nota":
            notas.append(dict(st=c[0], t=t, dur=float(c[13]), midi=int(c[9]), compas=compas, pos=pos))
    return marcas, notas, compases


def spans(marcas, tipo, st):
    """Empareja inicios y finales por (pentagrama, voz)."""
    pila = defaultdict(list)
    res = []
    for m in sorted((m for m in marcas if m["tipo"] == tipo and m["st"] == st), key=lambda m: m["t"]):
        clave = m["voz"]
        if m["valor"] == "-1":
            pila[clave].append(m["t"])
        elif pila[clave]:
            res.append((pila[clave].pop(), m["t"]))
    return sorted(res)


def compas_de(t, compases):
    mejor = None
    for c, (ini, long) in sorted(compases.items()):
        if ini <= t + 1e-9:
            mejor = (c, t - ini, long)
    return mejor


def limites(ident, st, largas=False, minimo=1.0):
    marcas, notas, compases = leer(ident)
    puntos = []
    fr = spans(marcas, "fraseo", st)
    puntos += [(a, "fraseo") for a, _ in fr]
    if largas:
        long_tipica = max((l for _, l in compases.values()), default=1.0)
        lg = [(a, b) for a, b in spans(marcas, "ligadura", st) if b - a >= minimo * long_tipica - 1e-9]
        puntos += [(a, "ligadura") for a, _ in lg]
    ataques = sorted({n["t"] for n in notas if n["st"] == st})
    for m in marcas:
        if m["st"] != st and m["tipo"] != "barra":
            continue
        if m["tipo"] in ("respira", "barra") or (m["tipo"] == "calderon" and m["st"] == st):
            base = m["t"]
            if m["tipo"] == "calderon":
                # la nota con calderón: el límite es el ataque siguiente
                base = m["t"] + 1e-6
            sig = [a for a in ataques if a > base - (0 if m["tipo"] != "barra" else 1e-6)]
            if sig:
                puntos.append((sig[0], m["tipo"]))
    inicio = min(ataques) if ataques else 0.0
    fin = max((n["t"] + n["dur"] for n in notas), default=0.0)
    pulso = 0.25
    puntos = sorted(p for p in puntos if p[0] > inicio + pulso / 2 and p[0] < fin - pulso / 2)
    fundidos = []
    for t, tipo in puntos:
        if fundidos and t - fundidos[-1][0] < pulso - 1e-9:
            fundidos[-1][1].add(tipo)
            continue
        fundidos.append((t, {tipo}))
    return [(t, sorted(ts)) for t, ts in fundidos], compases, inicio, fin


def resumen(ident):
    marcas, notas, compases = leer(ident)
    sts = sorted({n["st"] for n in notas})
    filas = []
    long_tipica = max((l for _, l in compases.values()), default=1.0)
    for st in sts:
        fr = spans(marcas, "fraseo", st)
        lg = spans(marcas, "ligadura", st)
        largas = [s for s in lg if s[1] - s[0] >= long_tipica - 1e-9]
        notas_st = [n for n in notas if n["st"] == st]
        dur = (max(n["t"] + n["dur"] for n in notas_st) - min(n["t"] for n in notas_st)) if notas_st else 1
        cob = sum(b - a for a, b in fr) / dur if dur else 0
        cob_l = sum(b - a for a, b in largas) / dur if dur else 0
        filas.append(dict(st=st, fraseo=len(fr), cob_fraseo=round(cob, 2),
                          med_fraseo=round(sum(b - a for a, b in fr) / len(fr) / long_tipica, 2) if fr else 0,
                          largas=len(largas), cob_largas=round(cob_l, 2),
                          respira=sum(1 for m in marcas if m["st"] == st and m["tipo"] == "respira"),
                          calderon=sum(1 for m in marcas if m["st"] == st and m["tipo"] == "calderon")))
    return dict(id=ident, compases=len(compases), long_compas=long_tipica,
                barras=sum(1 for m in marcas if m["tipo"] == "barra") // max(1, len(sts)), pentagramas=filas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modo", choices=["resumen", "limites"])
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--pentagrama")
    ap.add_argument("--largas", action="store_true")
    a = ap.parse_args()
    if a.modo == "resumen":
        for i in a.ids:
            r = resumen(i)
            print(f"{r['id']}: {r['compases']} c., compás {r['long_compas']}, barras {r['barras']}")
            for f in r["pentagramas"]:
                print("   ", json.dumps(f, ensure_ascii=False))
    else:
        for i in a.ids:
            lim, compases, _, _ = limites(i, a.pentagrama, a.largas)
            for t, tipos in lim:
                c, p, l = compas_de(t, compases)
                print(f"c. {c} t. {p / 0.25 + 1:g}  {'+'.join(tipos)}")


if __name__ == "__main__":
    main()
