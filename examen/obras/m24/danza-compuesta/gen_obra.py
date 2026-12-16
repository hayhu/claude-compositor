# -*- coding: utf-8 -*-
"""Tarantela en sol menor (examen m24, `danza-compuesta`): particellas (F6) y partitura (F7) desde un solo origen.
    python examen/obras/m24/danza-compuesta/gen_obra.py particellas     # candidatos/danza-particella-a.ly y -b.ly
    python examen/obras/m24/danza-compuesta/gen_obra.py obra [a|b]       # danza-compuesta.ly con el mapa elegido
El violín se escribe una octava alta y se baja con `octava(v, -1)` (como en los candidatos); el piano, real.
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "candidatos"))
from lyb import escribir, octava  # noqa: E402


def B(v=None, d=None, i=None, **kw):
    dic = dict(kw)
    if v is not None:
        dic["v"] = octava(v, -1)
    if d is not None:
        dic["d"] = d
    if i is not None:
        dic["i"] = i
    return dic


# ---------------------------------------------------------------- A (c. 0–16): el tema D, con su textura
ANA = B("d''8\\p", "r8", "r8")
ANT = [  # c. 1–8
    B("d''8-. d''-. d''-. d''8( c'') d''-.", "bes,4( a,8) bes,4( c8)", "g,4. bes,4 a,8", p="\\p"),
    B("c''4.~ c''8( bes') c''-.", "fis,4.( a,4) d8", "a,4. d4 a,8"),
    B("bes'8-. bes'-. bes'-. bes'8( a') bes'-.", "d4.( es4) d8", "bes,4. g,4 bes,8"),
    B("a'4.~ a'8 g'-. fis'-.", "fis,4.( a,4) c8", "c4. a,4 c8"),
    B("g'8-.\\< a'-. bes'-. c''-. d''-. es''-.", "bes,4. d4.", "bes,4. g,4 a,8"),
    B("es''4(\\mf d''8) c''4( bes'8)", "<a, c>4. <fis, a,>4.", "c4. d4.", p="\\mf"),
    B("a'8-. bes'-. c''-. d''-. es''-. fis''-.", "c4( bes,8) a,4( c8)", "d,4 d8 d,4 d8"),
    B("g''4.~ g''8( fis'') d''-.\\p", "<a, c>4. r4.", "d,4. r4."),
]
CONS = [dict(x) for x in ANT[:4]]
CONS[0] = dict(CONS[0], v=octava("d''8-.\\p d''-. d''-. d''8( c'') d''-.", -1), p="\\p")
CAD = [  # c. 13–16: el consecuente se desvía en el bajo (iv) y cierra
    B("g'8-.\\< a'-. bes'-. c''-. d''-. es''-.", "<es, bes,>4. <c es>4.", "c4. g,4 c8"),
    B("f''4.~\\f f''8( es'') d''-.", "a,4( es8) d4.", "f,4. bes,4.", p="\\f"),
    B("es''8( d'') c''-. a'4( fis'8)", "<es, c>4. <a, c>4.", "c4. d4."),
    B("g'4. r4.", "<g, bes,>4. r4.", "g,4. r4."),
]
SEC_A = dict(id="A", bars=[ANA] + ANT + CONS + CAD, rotulo=False)

# ---------------------------------------------------------------- B en si♭: el piano canta la célula aumentada
B1_CANTO = [  # (m.d. canto, bajo de la particella, m.i. motor)
    ("f'4.~\\mp f'4 es'8", "bes,4. bes,4.", "bes,8( f bes d' bes f)"),
    ("d'4. es'4( c'8)", "g,4. es,4.", "g,8( d bes, es, g, bes,)"),
    ("c'4. bes4 d'8", "f,4. bes,4.", "f,8( c a bes, f d)"),
    ("es'4( d'8) c'4.", "es,4. f,4.", "es,8( c g f, c a)"),
    ("f4.~ f4 es8", "bes,4. d4.", "bes,8( f bes d f bes)"),
    ("d4.( es4) g8", "as,4. g,4.", "as,8( f bes g, es bes)"),
    ("g4( f8) es4( c8)", "es,4. f,4.", "es,8( c g f, c es)"),
    ("d4( c8) bes,4.", "bes,4. bes,4.", "bes,8( f bes bes,4) r8"),
]
B1_VL = [None, None, None, None,  # el violín calla c. 17–20 y entra con la segunda voz
         "d''4.~\\p d''4 c''8", "bes'4. c''4 es''8", "es''4( d''8) c''4( a'8)", "bes'4. r4."]


def b1_bars():
    out = []
    for k, (canto, bajo, motor) in enumerate(B1_CANTO):
        vl = B1_VL[k]
        bar = dict(d=canto, i=motor, b=bajo, pd=canto)
        if vl:
            bar["v"] = octava(vl, -1)
        if k == 0:
            bar["p"] = "\\mp"
        out.append(bar)
    return out


# B2 (c. 25–28): el violín toma el canto y lo tuerce hacia la dominante de sol
B2 = [
    B("f''4.~\\mf f''4 es''8", "d8( f bes f d f)", "bes,4. d4.", p="\\mf"),
    B("d''4. es''4( c''8)", "bes,8( d g c es g)", "g,4. c4."),
    B("es''4.(\\< d''4) c''8", "a,8( c a, fis, a, d)", "c4. d4."),
    B("bes'4.( a'4.)\\!", "fis,8( d fis, a, d fis)", "d4. d,4."),
]

# RT (c. 29–30): la célula disminuida sobre el pedal de Re
RT = [
    B("d''16\\p d'' c'' d'' d'' c'' d''\\< es'' d'' c'' d'' es''", "r8 <c es>( <a, d>) r8 <c fis>( <a, d>)",
      "d,4 d8 d,4 d8", p="\\p"),
    B("es''16 d'' c'' bes' a' g' fis'8 a' d''\\f", "<a, c fis>4. r8 <c fis>( <a, d>)", "d,4 d8 d,4 d8"),
]

# ---------------------------------------------------------------- A′ (c. 31–38)
# mapa a: la melodía literal en el violín sobre un bajo nuevo (baja en 10.as donde en A subía); el motor, en la m.d.
AP_A = [
    B("d''8-. d''-. d''-. d''8( c'') d''-.", "g,8( bes, d g, bes, d)", "bes,4. bes,4 a,8", p="\\f"),
    B("c''4.~ c''8( bes') c''-.", "f,8( a, c f, a, c)", "a,4. a,4 g,8"),
    B("bes'8-. bes'-. bes'-. bes'8( a') bes'-.", "g,8( bes, d g, bes, d)", "g,4. g,4 fis,8"),
    B("a'4.~ a'8 g'-. fis'-.", "a,8( c d a, c d)", "fis,4. d,4."),
    B("g'8-. a'-. bes'-. c''-. d''-. es''-.", "g,8( c es g, c es)", "es,4. c4."),
    B("f''4.~ f''8( es'') d''-.", "f,8( a, es f, bes, d)", "a,4. bes,4."),
    B("es''8( d'') c''-. a'4( fis'8)", "g,8( c es a, c d)", "es,4. d,4."),
    B("g'8\\p bes' d''\\< g'' a'' bes''", "<g, bes,>4. <c es>4.", "es,4. c4.", p="\\p"),
]
# mapa b: el piano canta el tema (cambio de portador); el violín, el tamboril agudo encima; el bajo de A
AP_B = [
    B("d'''8-.\\f d'''-. r r4.", "d'8 d' d' d'( c') d'", "g,4. bes,4 a,8", pd="d'8 d' d' d'( c') d'", p="\\f"),
    B("c'''8-. c'''-. r r4.", "c'4.~ c'8( bes) c'", "a,4. fis,4 a,8", pd="c'4.~ c'8( bes) c'"),
    B("bes''8-. bes''-. r r4.", "bes8 bes bes bes( a) bes", "bes,4. g,4 bes,8", pd="bes8 bes bes bes( a) bes"),
    B("a''8-. a''-. r r4.", "a4.~ a8 g fis", "c4. a,4 c8", pd="a4.~ a8 g fis"),
    B("g''8-. a''-. bes''-. c'''-. d'''-. es'''-.", "<g, bes,>4. <c es>4.", "c4. g,4 c8"),
    B("f'''4.~ f'''8( es''') d'''-.", "<a, es>4. <bes, d>4.", "f,4. bes,4."),
    B("es'''8( d''') c'''-. a''4( fis''8)", "<g, c>4. <fis, c>4.", "es,4. d,4."),
    B("g''4.~\\p g''8\\< a'' bes''", "<g, bes,>4. <es g>4.", "g,4. es,4.", p="\\p"),
]

# ---------------------------------------------------------------- Coda (c. 39–42): hemiolia y la cima Do6
CODA = [
    B("c'''2\\ff bes''4", "<e g c'>8 q q <e g c'>8 q q", "e,8 e e, e e, e", p="\\ff"),
    B("as''4 g'' c''", "<es as>8 q q <es g c'>8 q q", "es,8 es es, es es, es"),
    B("d''8-.\\f d''-. d''-. d''( c'') fis'", "<fis a c'>8 q q <fis a c'>8 q q", "d,8 d d, d d, d", p="\\f"),
    B("g'4.->\\ff r4.", "<d g bes>4.->\\ff r4.", "<g,, g,>4.-> r4.", p="\\ff"),
]

# Clímax, candidato Y: sin hemiolia en el violín (el tamboril en la cima Do6, en corcheas); la hemiolia, en el piano
CODA_Y = [
    B("c'''8-.\\ff c'''-. c'''-. c'''( bes'') c'''-.", "<e g c'>4 q q", "e,4 e e,", p="\\ff"),
    B("as''8( g'') f''-. es''( d'') c''-.", "<es g c'>4 q q", "es,4 es es,"),
    B("d''8-.\\f d''-. d''-. d''( c'') fis'", "<fis a c'>8 q q <fis a c'>8 q q", "d,8 d d, d d, d", p="\\f"),
    B("g'4.->\\ff r4.", "<d g bes>4.->\\ff r4.", "<g,, g,>4.-> r4.", p="\\ff"),
]

# ---------------------------------------------------------------- Revisión R1 (crítica 1, mejoras 1 y 2): c. 31–42
# A′: la m.d. vuelve a la voz de tenor y contesta con la célula a la 6.ª baja cuando el violín se queda (c. 32, 34);
# la célula sube por grados Fa5–Sol5–Si♭5 (c. 36–38: la cuña de A, invertida) hasta el Do6 del c. 39; la rota en mf <.
AP_R1 = [
    B("d''8-. d''-. d''-. d''8( c'') d''-.", "g,4( a,8) bes,4( c8)", "bes,4. bes,4 a,8", p="\\f"),
    B("c''4.~ c''8( bes') c''-.", "es8 es es es( d) es", "a,4. a,4 g,8"),
    B("bes'8-. bes'-. bes'-. bes'8( a') bes'-.", "d4( c8) bes,4( c8)", "g,4. g,4 fis,8"),
    B("a'4.~ a'8 g'-. fis'-.", "c8 c c c( bes,) c", "fis,4. d,4."),
    B("g'8-. a'-. bes'-. c''-. d''-. es''-.", "bes,4( c8) es4.", "es,4. c4."),
    B("f''8-.\\< f''-. f''-. f''( es'') f''-.", "c4( a,8) bes,4( d8)", "a,4. bes,4."),
    B("g''8-. g''-. g''-. g''( fis'') g''-.", "<g, c>4. <a, c>4.", "es,4. d,4."),
    B("bes''8-.\\mf\\< bes''-. bes''-. bes''( a'') bes''-.", "<g, bes,>4. <g, c es>4.", "es,4. c4.", p="\\mf"),
]
CODA_R1 = [
    B("c'''2\\ff bes''4", "e8 e e e( d) e", "e,8 e e, e e, e", p="\\ff"),
    B("as''4 g'' c''", "c'8 c' c' c'( bes) c'", "es,8 es es, es es, es"),
    B("d''8-.\\f d''-. d''-. es''( d'') fis''", "<a c'>8 q q <a c'>8 q q", "d,8 d d, d d, d", p="\\f"),
    B("<g d' bes' g''>4.->\\ff r4.", "<d g bes>4.->\\ff r4.", "<g,, g,>4.-> r4.", p="\\ff"),
]


def secciones(mapa, coda=None):
    ap = AP_A if mapa == "a" else (AP_R1 if mapa == "r1" else AP_B)
    if mapa == "r1" and coda is None:
        coda = CODA_R1
    b2 = B2 if mapa in ("a", "r1") else [dict(B2[2], v=octava("es''4.(\\mf\\< d''4) c''8", -1), p="\\mf"), B2[3]]
    return [
        SEC_A,
        dict(id="Bi", bars=b1_bars(), key="bes \\major", rotulo=False),
        dict(id="Bii", bars=b2, rotulo=False),
        dict(id="RT", bars=RT, key="g \\minor", rotulo=False),
        dict(id="Ap", bars=ap, rotulo=False),
        dict(id="Coda", bars=coda or CODA, rotulo=False),
    ]


KW = dict(compas="6/8", sil="s2.", rest="R2.", anacrusa="8", tempo_txt="Presto", tempo_unidad="4.", tempo=112,
          key0="g \\minor")

if __name__ == "__main__":
    que = sys.argv[1] if len(sys.argv) > 1 else "particellas"
    if que == "climax":
        for k, cd in (("x", CODA), ("y", CODA_Y)):
            cd2 = [dict(b, pd=b["d"]) for b in cd]
            escribir(AQUI / "candidatos" / f"danza-climax-{k}.ly", secciones("a", cd2), f"Climax {k.upper()}",
                     particella=True, compositor="", **KW)
        sys.exit()
    if que == "particellas":
        for m in "ab":
            n = escribir(AQUI / "candidatos" / f"danza-particella-{m}.ly", secciones(m), f"Particella {m.upper()}",
                         particella=True, compositor="", **KW)
            print(m, n)
    else:
        m = sys.argv[2] if len(sys.argv) > 2 else "a"
        n = escribir(AQUI / "danza-compuesta.ly", secciones(m), "Tarantela en sol menor",
                     subtitulo="para violín y piano", compositor="Claude (examen m24)", **KW)
        print("obra", m, n)
