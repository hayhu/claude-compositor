"""F7: la obra entera, sección a sección, sobre la particella b (la elegida). python candidatos/obra.py [a|b|c]
Sin argumento escribe danza-compuesta.ly con el clímax elegido (CLIMAX); con letras, candidatos/climax-<x>.ly.
(Los climax-a/b/c.ly que juzgó J2 son de la primera redacción; después solo cambió el acompañamiento y, en el c,
el c. 31 del violín: la cola del giro Re–Do♯–Re–La en vez de la escala, por el aviso [reexposición nueva].)
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import obra  # noqa: E402

AQUI = Path(__file__).parent
OBRA = AQUI.parent
CLIMAX = "c"

# ------------------------------------------------------------------ A1 (c. 0–8): el violín canta; O1
A1_VL = ["cis'8(\\mf d')",
         "es'8( d') cis'-. d'4-> bes8",
         "c'8( bes) a-. g4.",
         "es'8( d') cis'-. d'4-> a8",
         "bes8( a) g-. g'4.",
         "g'8(\\< fis') g'-. bes'4-> a'8",
         "a'8( g') a'-. c''4->\\f bes'8",
         "bes'8( a') g'-. fis'8(\\> g') a'-.",
         "d'4.\\mf r4."]
A1_MD = ["r4",
         "bes,8( a, bes,) d4( c8)",
         "c4.( bes,8 a, g,)",
         "a,4.( fis,8 g, a,)",
         "g,4. g,4.",
         "bes,4.( d4 c8)",
         "es4. es8( d c)",
         "g,4.( a,4.)",
         "<fis, a,>4. r8 cis'8( d')"]
A1_MI = ["r4",
         "g,8 d g g, d bes,",
         "g,8 c es g, d bes,",
         "d,8 a, d d, a, c",
         "g,8 d bes, es,8 bes, es",
         "bes,8 d g bes, d g",
         "c8 es a c es g",
         "es8 bes, es d, a, d",
         "d,4. d,4 r8"]

# ------------------------------------------------------------------ A2 (c. 9–16): el piano canta; violín motor; O2
A2_VL = ["bes,8-.\\p d-. g-. bes,-. d-. g-.",
         "c8-. es-. c-. bes,-. d-. g-.",
         "a,8-. d-. fis-. a-. fis-. d-.",
         "bes,8-. d-. g-. g-. es-. bes,-.",
         "d8-.\\< g-. d-. bes,-. d-. g-.",
         "es8-. d-. es-. a-. es-. c-.",
         "g8-. es-. bes-. d-. a-. c'-.",
         "bes8-.\\mf d-. bes,-. g,4."]
A2_MD = ["es'8( d') cis'-. d'4-> bes8",
         "c'8( bes) a-. g4.",
         "es'8( d') cis'-. d'4-> a8",
         "bes8( a) g-. g'4.",
         "g'8( fis') g'-. bes'4-> a'8",
         "a'8( g') a'-. c''4-> bes'8",
         "bes'8( a') g'-. fis'8( g') a'-.",
         "<d g bes>4. r4."]
A2_MI = ["g,4 <d g>8 g,4 <d g>8",
         "g,4 <c es>8 g,4 <bes, d>8",
         "d,4 <a, c>8 d,4 <a, c>8",
         "g,4 <bes, d>8 c4 <es g>8",
         "bes,4 <d g>8 bes,4 <d g>8",
         "c4 <es g a>8 c4 <es g a>8",
         "es4 <g bes>8 d,4 a,8",
         "g,4. r4."]

# ------------------------------------------------------------------ B (c. 17–28): el violín canta el giro aumentado; O3
B_VL = ["es'4.(\\p d'4.)", "c'4.( d'4.~)", "d'4. c'4.", "bes4( c'8) a4.", "bes8( c') d'-. f'4.~", "f'2.",
        "es'4.(\\mp d'4.)", "c'4.( d'4.~)", "d'4\\< c'8 des'4.~", "des'4. f'4.", "g'4. bes'4.", "des''2.\\f"]
B_MD = ["f4.( d4 c8)",
        "f4( es8 d4 c8)",
        "d4( bes,8 g,4 c8)",
        "f4. f4( es8)",
        "d4( c8 bes,4 d8)",
        "a4( g8 f4 e8)",
        "f4.( d4 c8)",
        "f4( es8 d4 c8)",
        "f4. f4( bes,8)",
        "des4( c8 bes,4 f8)",
        "g,16 bes, es bes, g, bes, g, bes, es bes, g, bes,",
        "es16 g bes des' bes g es g bes des' bes g"]
B_MI = ["bes,2.", "a,4. bes,4.", "g,4. es,4.", "f,4. f,8 g, a,", "bes,4. d4.", "f,2.",
        "bes,2.", "a,4. bes,4.", "bes,2.", "aes,2.", "g,4. g,,4.", "<es,, es,>2."]

# ------------------------------------------------------------------ RT (c. 29–32): clímax y retransición
RT = {
    # a: la 6.ª alemana tenida y el 6/4 del clímax con el giro del tema en la cima (Re6–Mi♭6), el motor sigue
    "a": (["cis''2.\\sf\\<", "d''8\\ff es'' d'' c'' bes' a'", "fis'8(\\> g') a'-. r8 cis''8( d'')",
           "a'4.\\p r8 cis'8(\\mf d')"],
          ["es16 g bes cis' bes g es g bes cis' bes g", "<d g bes d'>8 q q q q q",
           "r8 cis'8( d') a4.", "r8 cis8( d) a,4."],
          ["<es,, es,>2.", "<d,, d,>2.", "d,8 d, d, d, d, d,", "d,8 d, d, d,4."]),
    # b: el giro insiste sobre la 6.ª alemana y llega a V (sin 6/4) con la apoyatura Mi♭6 tenida
    "b": (["cis''8(\\< d'') cis''-. cis''8( d'') cis''-.", "es''2.\\ff", "d''8(\\> c'') bes'-. a'8( g') fis'-.",
           "a'4.\\p r8 cis'8(\\mf d')"],
          ["es16 g bes cis' bes g es g bes cis' bes g", "<d fis a c'>8 q q q q q",
           "r8 cis'8( d') a4.", "r8 cis8( d) a,4."],
          ["<es,, es,>2.", "<d,, d,>2.", "d,8 d, d, d, d, d,", "d,8 d, d, d,4."]),
    # c (tras el empate 1–1 de a y b; ganó 4–0): la armonía de a (6.ª alemana → 6/4 → V, sin 5.as) y la línea
    # de b (la célula Do♯–Re agitada sobre la alemana, el Mi♭6 tenido en ff como apoyatura del 6/4); en c. 31,
    # la idea del tema (c. 3, Mi♭–Re–Do♯–Re–La) una 8.ª arriba sobre V, que resuelve el Mi♭ y anuncia la vuelta
    "c": (["cis''8(\\< d'') cis''-. d''8( cis'') d''-.", "es''2.\\ff", "es''8(\\> d'') cis''-. d''4 a'8",
           "d'8-.\\p r4 r8 cis'8( d')"],
          ["g16 bes cis' bes g es g bes cis' bes g es", "<d g bes d'>8 q q q q q",
           "<d fis a>4. r8 cis8( d)", "<a, fis>4. r4."],
          ["<es,, es,>2.", "<d,, d,>2.", "d,8 d, d, d, d, d,", "d,8 d, d, d,4."]),
}

# ------------------------------------------------------------------ A3 (c. 33–42): la melodía literal, bajo nuevo (P5)
A3_VL = ["es'8(\\mf d') cis'-. d'4-> bes8"] + A1_VL[2:8] + ["g'4( a'8 bes' c''4)", "cis''4(\\f d''8) d''4.", "d''8( c'') a'-. g'4."]
A3_MD = ["bes,8 g bes, bes, d f",
         "c8 es g, c es g,",
         "g8 e g a, d fis",
         "g8 d bes, es bes, g,",
         "d8 g bes, d g bes,",
         "es8 c a, es c a,",
         "es8 g bes, c d a,",
         "es8 g bes, es g c",
         "g16 bes cis' bes g es bes d' bes g d g",
         "<a, c fis>4. <g, bes, d g>4."]
A3_MI = ["g4 g8 f4 f8",
         "es4 es8 c4 c8",
         "bes,4 bes,8 a,4 a,8",
         "g,4 g,8 es,4 es,8",
         "bes,4 d8 bes,4 d8",
         "c4 g8 c4 g8",
         "es4 bes,8 d,4 a,8",
         "es,4 bes,8 es,4 c8",
         "<es,, es,>4. <d,, d,>4.",
         "d,8 a, c <g,, g,>4."]

DIN = {1: "s2.\\mf", 9: "s2.\\p", 13: "s2.\\<", 16: "s2.\\mf", 17: "s2.\\p", 23: "s2.\\mp", 25: "s2.\\<",
       28: "s2.\\f", 29: "s2.\\<", 30: "s2.\\ff", 31: "s2.\\>", 32: "s2.\\p", 33: "s2.\\mf", 40: "s2.\\f",
       42: "s2.\\f"}
MARCAS = {17: "s2.^\\markup \\italic \"dolce\"",
          42: "s4.^\\markup \\italic \"rit.\" \\tempoOculto 140 s4. \\tempoOculto 120"}


def secciones(climax: str) -> list[tuple]:
    rt_vl, rt_md, rt_mi = RT[climax]
    sec = [("A", "sol menor", A1_VL, A1_MD, A1_MI), ("Ab", "sol menor", A2_VL, A2_MD, A2_MI),
           ("B", "si bemol mayor", B_VL, B_MD, B_MI), ("R", "sol menor", rt_vl, rt_md, rt_mi),
           ("Aa", "sol menor", A3_VL, A3_MD, A3_MI)]
    res, n = [], 0
    for sid, ton, vl, md, mi in sec:
        assert len(vl) == len(md) == len(mi), sid
        din = [DIN.get(n + i, "") for i in range(len(vl))]
        res.append((sid, ton, vl, md, mi, din))
        n += len(vl)
    assert n == 43
    return res


def escribir(climax: str, ruta: Path, titulo: str) -> None:
    marcas = [MARCAS.get(c, "") for c in range(1, 43)]
    obra(ruta, titulo, secciones(climax), tempo_marcas=marcas)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for x in sys.argv[1:]:
            escribir(x, AQUI / f"climax-{x}.ly", f"Clímax {x}")
    else:
        escribir(CLIMAX, OBRA / "danza-compuesta.ly", "La carta sin enviar")
    print("ok")
