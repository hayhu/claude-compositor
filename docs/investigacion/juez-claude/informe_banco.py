"""Aciertos de un juez en el banco FLIP/STAY: FLIP, el original gana; STAY, cuánto se aparta del azar.

Uso: python -I -X utf8 docs/investigacion/juez-claude/informe_banco.py respuestas/ejemplos-opus-banco.json [...]
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for f in sys.argv[1:]:
    res = json.loads((AQUI / f).read_text(encoding="utf-8"))
    por = defaultdict(list)
    for r in res:
        por[r["ronda"]].append(r)
    print(f"\n== {f}")
    flip = [r for r in res if r["ronda"].startswith("F")]
    stay = [r for r in res if r["ronda"].startswith("S")]
    print(f"  FLIP: original gana {sum(r['gana'] == 'real:original' for r in flip)}/{len(flip)}"
          f"   STAY: original gana {sum(r['gana'] == 'real:original' for r in stay)}/{len(stay)}"
          f"   elige A {sum(r['mejor'] == 'A' for r in res)}/{len(res)}")
    for v in sorted(por):
        rs = sorted(por[v], key=lambda r: (r["encargo"], r["orden"]))
        s = " ".join(r["encargo"][:4] + ":" + ("o" if r["gana"] == "real:original" else "x") + str(r["confianza"]) for r in rs)
        print(f"  {v:34s} {sum(r['gana'] == 'real:original' for r in rs)}/{len(rs)}  {s}")
