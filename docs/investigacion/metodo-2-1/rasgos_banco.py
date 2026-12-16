"""Rasgos del evaluador (mediana por tramos) para el banco de capas.py → datos/rasgos-banco.json.

    python -I docs/investigacion/metodo-2-1/rasgos_banco.py
"""
from __future__ import annotations

import json
import statistics
import sys
import traceback
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI))
sys.stdout.reconfigure(encoding="utf-8")
from herramientas import evaluador as E  # noqa: E402
import capas_m21 as capas  # noqa: E402
from rasgos_reglas import REGLAS  # noqa: E402

CLAVES = [k for ks in REGLAS.values() for k in ks]
OBRAS_TON = {"scherzo-reloj": ("sol mayor", "2.", ["cello"]), "rondo-brillante": ("la mayor", "4", ["violin"]),
             "tarantela-en-mi": ("mi menor", "4.", ["violin"]), "humoresque-en-fa": ("fa mayor", "4", ["cello"]),
             "scherzo-reloj-v3": ("sol mayor", "2.", ["cello"])}


def main():
    B, M, mod, ltm = E._modulos()
    salida = AQUI / "datos" / "rasgos-banco.json"
    res = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else {}
    ids = [(g, x) for g, xs in capas.BANCO.items() for x in xs] + [("nuestras", x) for x in sys.argv[1:]]
    for g, x in ids:
        if x in res and x not in sys.argv[1:]:
            continue
        ly, mel, bajo, pulso = capas.config(x)
        if x in OBRAS_TON:
            ton, pulso, mel = OBRAS_TON[x]
        else:
            p = capas.CORPUS.get(x) or capas.PEDA.get(x)
            ton = p["tonalidad"]
        try:
            vs, _ = E.tramos(ly, ton, pulso, mel, bajo)
            por = [M.rasgos(fs, fk, ltm) for fs, fk, _ in vs]
            por = [r for r in por if r]
            res[x] = {"grupo": g, **{k: statistics.median([r[k] for r in por if r.get(k) is not None])
                                    for k in CLAVES if any(r.get(k) is not None for r in por)}}
            print(x, "ok", file=sys.stderr)
        except Exception:  # noqa: BLE001
            print(x, "fallo", traceback.format_exc()[-300:], file=sys.stderr)
        salida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
