"""Particellas (F6, proc.particellas): melodía y bajo de toda la obra, con el mismo material y dos mapas de
repetición. python candidatos/particellas.py → particella-a.ly, particella-b.ly (en la carpeta de la obra).

a: el mapa más simple que cumple el encargo: A1 y A2 en el violín (la repetición cambia solo la cadencia),
   B, RT, y A′ = A2 literal con la CAP y dos compases de cola sobre la tónica.
b: el mapa del plan: A2 en el piano (cambia el portador), A′ con la melodía literal sobre un bajo nuevo (P5),
   la cadencia evitada (CR) y rehecha con la 6.ª aumentada.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import obra  # noqa: E402

AQUI = Path(__file__).parent
OBRA = AQUI.parent

R = "r2."
TEMA = [  # c. 1–8 del tema B
    "es'8( d') cis'-. d'4-> bes8",
    "c'8( bes) a-. g4.",
    "es'8( d') cis'-. d'4-> a8",
    "bes8( a) g-. g'4.",
    "g'8( fis') g'-. bes'4-> a'8",
    "a'8( g') a'-. c''4-> bes'8",
    "bes'8( a') g'-. fis'8( g') a'-.",
    "d'4. r8 cis'8( d')",
]
BAJO_A = ["g,4. g,4.", "fis,4. g,4.", "d,4. d,4.", "g,4. es4.", "bes,4. bes,4.", "c4. c4.", "d4. d,4.",
          "d,4. d,4."]
CAD_CAI = ("bes'8( a') g'-. fis'8( g') a'-.", "bes'4. r4.")

B_VL = ["es'4.( d'4.)", "c'4.( d'4.~)", "d'4. c'4.", "bes4.( a4.)", "bes4. f'4.~", "f'2.",
        "es'4.( d'4.)", "c'4.( d'4.~)", "d'4. des'4.~", "des'4. f'4.", "g'4. bes'4.", "des''2."]
B_MI = ["bes,4. bes,4.", "a,4. d4.", "g,4. es,4.", "f,4. f,4.", "bes,4. d4.", "f,2.",
        "bes,4. bes,4.", "a,4. d4.", "bes,2.", "aes,2.", "g,2.", "es,2."]
RT_VL = ["cis''2.", "d''8 es'' d'' c'' bes' a'", "fis'8( g') a'-. r8 cis''8( d'')", "a'4. r8 cis'8( d')"]
RT_MI = ["es,2.", "<d,, d,>2.", "d,4. d,4.", "d,4. r4."]


def secciones(mapa: str) -> list[tuple]:
    a1_vl = ["cis'8( d')"] + TEMA
    a1_mi = ["r4"] + BAJO_A
    a1_md = ["r4"] + [R] * 8
    if mapa == "a":
        a2_vl = TEMA[:6] + list(CAD_CAI)
        a2_md = [R] * 8
    else:   # el piano canta el tema; el violín calla en la particella (el motor se escribe en F7)
        a2_vl = [R] * 7 + ["r4. r4."]
        a2_md = TEMA[:6] + list(CAD_CAI)
    a2_mi = BAJO_A[:6] + ["d4. d,4.", "g,4. r4."]
    if mapa == "a":
        a3_vl = TEMA[:6] + ["bes'8( a') g'-. fis'8( g') a'-.", "g'4. r8 cis'8( d')", "g'4. r8 cis'8( d')",
                            "g'4. r4."]
        a3_mi = BAJO_A[:6] + ["d4. d,4.", "g,4. g,4.", "g,4. g,4.", "g,4. r4."]
    else:
        a3_vl = TEMA[:7] + ["bes'4.( c''4.)", "cis''4. d''4.", "d''8( c'') a'-. g'4."]
        a3_mi = ["g4. f4.", "es4. c4.", "cis4. d4.", "g,4. es,4.", "bes,4. bes,4.", "c4. c4.", "d4. d,4.",
                 "es,4. es,4.", "es,4. d,4.", "d,4. g,4."]
    a3_md = [R] * 10
    rt_vl = RT_VL
    return [("A", "sol menor", a1_vl, a1_md, a1_mi, []),
            ("Ab", "sol menor", a2_vl, a2_md, a2_mi, []),
            ("B", "si bemol mayor", B_VL, [R] * 12, B_MI, []),
            ("R", "sol menor", rt_vl, [R] * 4, RT_MI, []),
            ("Aa", "sol menor", a3_vl, a3_md, a3_mi, [])]


for mapa in ("a", "b"):
    sec = secciones(mapa)
    assert sum(len(s[2]) for s in sec) == 43, mapa
    for s in sec:
        assert len(s[2]) == len(s[3]) == len(s[4]), (mapa, s[0])
    obra(OBRA / f"particella-{mapa}.ly", f"Particella {mapa}", sec)
print("ok")
