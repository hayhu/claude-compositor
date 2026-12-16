"""¿Cambia la corrección del corpus las conclusiones de los estudios de superficie? (correccion-corpus.md)

    python -I docs/investigacion/correccion-corpus/medir_cambios.py <carpeta-antes> [--json salida.json]

`<carpeta-antes>` tiene, por pieza, `<stem>/<stem>.eventos.tsv` (los eventos de antes de la corrección)
y los envoltorios de antes (`<stem>.ly`). Para cada pieza cuyo envoltorio cambió, mide antes y después,
con el modelo congelado de `herramientas/superficie.py` (sin tocarlo): la posición entre pastiche y
maestro y los rasgos de repetición. No reentrena nada: dice cuánto se mueve la medida en las piezas
corregidas y si eso movería las medianas de los grupos.
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas import superficie as SUP  # noqa: E402

RASGOS = ["motivo_literal", "compas_transportado", "motivo_variado", "lz_complejidad", "zlib_razon",
          "ritmo_compas_repetido", "repeticion_nota"]


def piezas():
    for man, grupo in (("repertorio/corpus.toml", "maestro (corpus)"),
                       ("repertorio/corpus-pedagogico.toml", None)):
        for p in tomllib.loads((RAIZ / man).read_text(encoding="utf-8"))["pieza"]:
            g = grupo or f"pedagógico-{p.get('nivel', '?')}"
            yield p, g


def evaluar(p, carpeta=None):
    ly = RAIZ / p["ly"]
    r = SUP.evaluar(ly, p.get("tonalidad", "do mayor"), p.get("pulso", "4"), p.get("melodia", []),
                    p.get("bajo", []), carpeta=carpeta)
    medias = {k: statistics.mean(t["rasgos"][k] for t in r["tramos"]) for k in RASGOS if k in r["tramos"][0]["rasgos"]}
    return {"posicion": r["posicion"], "tramos": len(r["tramos"]), **medias}


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("antes", type=Path)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    res = []
    for p, g in piezas():
        ly = RAIZ / p["ly"]
        viejo = a.antes / ly.name
        if not viejo.exists() or viejo.read_text(encoding="utf-8") == ly.read_text(encoding="utf-8"):
            continue
        tsv = a.antes / ly.stem / f"{ly.stem}.eventos.tsv"
        if not tsv.exists():
            continue
        os.utime(tsv)                       # más nuevo que el envoltorio: superficie lo toma tal cual
        try:
            antes = evaluar(p, carpeta=tsv.parent)
            despues = evaluar(p)
        except SystemExit as e:
            print(f"{p['id']}: {e}")
            continue
        res.append({"id": p["id"], "grupo": g, "antes": antes, "despues": despues})
        print(f"{p['id']:28s} {g:22s} posición {antes['posicion']:+.2f} → {despues['posicion']:+.2f}   "
              + "  ".join(f"{k} {antes[k]:.3f}→{despues[k]:.3f}" for k in ("motivo_literal", "lz_complejidad")
                          if k in antes), flush=True)
    print()
    for g in sorted({r["grupo"] for r in res}):
        rs = [r for r in res if r["grupo"] == g]
        print(f"{g}: {len(rs)} piezas; posición media {statistics.mean(r['antes']['posicion'] for r in rs):+.3f} → "
              f"{statistics.mean(r['despues']['posicion'] for r in rs):+.3f}; "
              + "; ".join(f"{k} {statistics.mean(r['antes'][k] for r in rs):.3f} → "
                          f"{statistics.mean(r['despues'][k] for r in rs):.3f}" for k in RASGOS if k in rs[0]["antes"]))
    if a.json:
        a.json.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
