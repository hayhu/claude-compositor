"""Candidatos de tema (F5): tres dúos de 16 c. + anacrusa, con acompañamiento mínimo (bajo en ♩. y un acorde
por medio compás). python candidatos/temas.py  →  candidatos/tema-a.ly, tema-b.ly, tema-c.ly"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import obra  # noqa: E402

AQUI = Path(__file__).parent

# ---------------------------------------------------------------- tema A: la célula sube por escalones
A_vl = [
    "cis'8(\\mf d')",
    "g'8-. g'-. a'-. bes'4-> a'8",
    "g'8( fis') g'-. d'4.",
    "a'8-. a'-. bes'-. c''4-> bes'8",
    "a'8( g') fis'-. g'4.",
    "bes'8-.\\< bes'-. c''-. d''4-> c''8",
    "c''8-. c''-. d''-. es''4->\\f d''8",
    "d''8( c'') bes'-. a'8(\\> g') fis'-.",
    "a'4.\\mf r8 cis'8( d')",
]
A_vl += A_vl[1:7] + ["d''8( c'') bes'-. a'8( g') a'-.", "bes'4. r4."]
A_mi = ["r4", "g,4. g,4.", "g,4. g,4.", "fis,4. a,4.", "bes,4. g,4.", "d4. d4.", "es4. c4.", "d4. d,4.",
        "d,4. d,4."]
A_mi += A_mi[1:7] + ["d4. d,4.", "g,4. r4."]
A_md = ["r4", "<bes, d g>4. q4.", "<bes, d g>4. q4.", "<a, c d>4. <c d fis>4.", "<bes, d g>4. q4.",
        "<bes, d f>4. q4.", "<c es g>4. q4.", "<bes, d g>4. <a, c fis>4.", "<a, d fis>4. q4."]
A_md += A_md[1:7] + ["<bes, d g>4. <a, c fis>4.", "<bes, d g>4. r4."]

# ---------------------------------------------------------------- tema B: gira en torno a Re5 y abre el ámbito
B_vl = [
    "cis'8(\\mf d')",
    "es'8( d') cis'-. d'4-> bes8",
    "c'8( bes) a-. g4.",
    "es'8( d') cis'-. d'4-> a8",
    "bes8( a) g-. g'4.",
    "g'8(\\< fis') g'-. bes'4-> a'8",
    "a'8( g') a'-. c''4->\\f bes'8",
    "bes'8( a') g'-. fis'8(\\> g') a'-.",
    "d'4.\\mf r8 cis'8( d')",
]
B_vl += B_vl[1:7] + ["bes'8( a') g'-. fis'8( g') a'-.", "bes'4. r4."]
B_mi = ["r4", "g,4. g,4.", "fis,4. g,4.", "d,4. d,4.", "g,4. es4.", "bes,4. bes,4.", "c4. c4.", "d4. d,4.",
        "d,4. d,4."]
B_mi += B_mi[1:7] + ["d4. d,4.", "g,4. r4."]
B_md = ["r4", "<bes, d g>4. q4.", "<a, c d>4. <bes, d g>4.", "<a, d fis>4. q4.", "<bes, d g>4. <bes, es g>4.",
        "<d g>4. q4.", "<c es a>4. q4.", "<bes, d g>4. <a, c fis>4.", "<a, d fis>4. q4."]
B_md += B_md[1:7] + ["<bes, d g>4. <a, c fis>4.", "<bes, d g>4. r4."]

# ---------------------------------------------------------------- tema C: nota repetida y salto de 8.ª a contratiempo
C_vl = [
    "cis'8(\\mf d')",
    "d'8-. d'-. d''-. c''8( bes') a'-.",
    "bes'8( a') g'-. fis'4-> d'8",
    "c'8-. c'-. c''-. bes'8( a') g'-.",
    "a'8( g') fis'-. g'4.",
    "es''8-.\\f es''-. d''-. c''8( bes') a'-.",
    "d''8-. d''-. c''-. bes'8( a') g'-.",
    "bes'8( a') g'-. fis'8(\\> g') a'-.",
    "d'4.\\mf r8 cis'8( d')",
]
C_vl += C_vl[1:7] + ["bes'8( a') g'-. fis'8( g') a'-.", "bes'4. r4."]
C_mi = ["r4", "g,4. g,4.", "g,4. d,4.", "fis,4. a,4.", "bes,4. g,4.", "es4. es4.", "bes,4. bes,4.", "d4. d,4.",
        "d,4. d,4."]
C_mi += C_mi[1:7] + ["d4. d,4.", "g,4. r4."]
C_md = ["r4", "<bes, d g>4. q4.", "<bes, d g>4. <a, d fis>4.", "<a, c d>4. <c d fis>4.", "<bes, d g>4. q4.",
        "<bes, es g>4. q4.", "<bes, d g>4. q4.", "<bes, d g>4. <a, c fis>4.", "<a, d fis>4. q4."]
C_md += C_md[1:7] + ["<bes, d g>4. <a, c fis>4.", "<bes, d g>4. r4."]

DIN = ["", "s2.\\mf"] + [""] * 15

for letra, vl, md, mi in (("a", A_vl, A_md, A_mi), ("b", B_vl, B_md, B_mi), ("c", C_vl, C_md, C_mi)):
    assert len(vl) == len(md) == len(mi) == 17, (letra, len(vl), len(md), len(mi))
    obra(AQUI / f"tema-{letra}.ly", f"Tema {letra.upper()}", [("A", "sol menor", vl, md, mi, DIN)])
print("ok")
