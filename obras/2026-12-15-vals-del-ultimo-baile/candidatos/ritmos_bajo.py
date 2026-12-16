# -*- coding: utf-8 -*-
"""Suelo de vocabulario (método 2.1): ritmos distintos del bajo por cada 16 compases, desde gen_final.py.
El ritmo de un compás es la secuencia de ataques de la nota grave (nota sola u octava; los acordes de
acompañamiento cuentan como silencio del bajo), con su duración."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_final as G  # noqa: E402


def ritmo(i):
    toks = re.findall(r"<[^>]*>\S*|\S+", i)
    out, dur, pos = [], "4", 0
    for t in toks:
        m = re.match(r"(<[^>]*>|[a-gr][a-z]*[,']*|q)(\d+\.?)?", t)
        if not m:
            continue
        cuerpo, d = m.group(1), m.group(2)
        if d:
            dur = d
        es_bajo = not cuerpo.startswith(("<", "r", "q")) or (
            cuerpo.startswith("<") and len({re.sub(r"[,']", "", x) for x in cuerpo[1:-1].split()}) == 1)
        out.append(dur if es_bajo else "-" + dur)
    return " ".join(out)


compases = [b for s in G.SECCIONES for b in s["bars"]]
rs = [ritmo(b["i"]) for b in compases]
print("compases", len(rs))
for k in range(0, len(rs), 16):
    tramo = rs[k:k + 16]
    print(f"c. {k + 1}–{k + len(tramo)}: {len(set(tramo))} ritmos  {sorted(set(tramo))}")
