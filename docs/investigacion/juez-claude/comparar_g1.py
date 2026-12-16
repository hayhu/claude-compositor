"""Compara un juez de juez_claude.py con G1 (evaluacion/juicios.jsonl, solo lectura), juicio a juicio y par a par.

Uso: python -I -X utf8 docs/investigacion/juez-claude/comparar_g1.py respuestas/ejemplos-opus-m24.json [...]
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]

g1 = {}
for l in (RAIZ / "evaluacion" / "juicios.jsonl").read_text(encoding="utf-8").splitlines():
    j = json.loads(l)
    if j.get("juez") == "G1" and j.get("valido", True):
        g1[(j["kit"], j["a"], j["b"])] = j["ganador"]


def nuestra(r):
    return r["A"] if r["A"].startswith("examen-") else r["B"]


for f in sys.argv[1:]:
    res = json.loads((AQUI / f).read_text(encoding="utf-8"))
    print(f"\n== {f} ({len(res)} juicios)")
    por_enc = defaultdict(lambda: [0, 0, 0, 0])  # real gana, n, coincide con G1, n con G1
    pares = defaultdict(list)
    for r in res:
        kit = f"examen/{r['encargo']}/{r['ronda']}"
        e = por_enc[r["encargo"]]
        e[0] += r["gana"].startswith("real:"); e[1] += 1
        g = g1.get((kit, r["A"], r["B"]))
        if g:
            e[2] += g == r["gana"]; e[3] += 1
        pares[(r["encargo"], r["ronda"], r["par"].split("/")[0])].append(r)
    tot = [sum(v[i] for v in por_enc.values()) for i in range(4)]
    for k, v in sorted(por_enc.items()):
        print(f"  {k:18s} real gana {v[0]}/{v[1]}   igual que G1 {v[2]}/{v[3]}")
    print(f"  {'TOTAL':18s} real gana {tot[0]}/{tot[1]}   igual que G1 {tot[2]}/{tot[3]}")
    coh = sum(len(x) == 2 and x[0]["gana"] == x[1]["gana"] for x in pares.values())
    cohreal = sum(len(x) == 2 and x[0]["gana"] == x[1]["gana"] and x[0]["gana"].startswith("real:") for x in pares.values())
    print(f"  pares coherentes {coh}/{sum(len(x) == 2 for x in pares.values())}, de ellos con la real {cohreal}")
    for (enc, ronda, p), x in sorted(pares.items()):
        rival = x[0]["A"] if x[0]["A"].startswith("real:") else x[0]["B"]
        marca = "".join("R" if r["gana"].startswith("real:") else "n" for r in sorted(x, key=lambda r: r["orden"]))
        gm = "".join(("R" if g1.get((f"examen/{enc}/{ronda}", r["A"], r["B"]), "?").startswith("real:")
                      else ("?" if (f"examen/{enc}/{ronda}", r["A"], r["B"]) not in g1 else "n"))
                     for r in sorted(x, key=lambda r: r["orden"]))
        conf = ",".join(str(r["confianza"]) for r in sorted(x, key=lambda r: r["orden"]))
        print(f"   {enc:16s} {ronda:7s} {p} {rival:32s} juez {marca:3s} ({conf})  G1 {gm}")
