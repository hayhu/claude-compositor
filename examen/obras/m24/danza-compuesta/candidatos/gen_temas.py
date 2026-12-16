# -*- coding: utf-8 -*-
"""F5: tres candidatos de tema (16 c. + anacrusa) para la Tarantela en sol menor, cada uno como dúo con el
acompañamiento mínimo (bajo y una voz interior, o el motor en la m.d. en el C). Uso:
    python examen/obras/m24/danza-compuesta/candidatos/gen_temas.py
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir, octava  # noqa: E402


def sec(id_, bars, **kw):
    return dict(id=id_, bars=bars, **kw)


def B(v, d, i, **kw):
    return dict(v=octava(v, -1), d=d, i=i, **kw)


# ---------------------------------------------------------------- candidato A: gira en torno al Re (frase-oración)
A_ant = [
    B("d''8\\p", "r8", "r8"),
    B("d''8-. c''-. d''-. es''4( d''8)", "<bes, d>4. <g, bes,>4.", "g,4.~ g,4 g,8", p="\\p"),
    B("bes'8-. a'-. g'-. a'4.", "<bes, d>4. <a, d>4.", "g,4. fis,4."),
    B("c''8-. bes'-. c''-. d''4( c''8)", "<d fis>4. <d g>4.", "a,4 a,8 bes,4."),
    B("a'16( bes' a'8) fis'-. g'4.", "<c es>4. <bes, d>4.", "c4. bes,4."),
    B("es''8-.\\mf d''-. es''-. f''4( es''8)", "<es g>4. <c es>4.", "c4 c8 a,4.", p="\\mf"),
    B("d''8-. c''-. d''-. es''4( d''8)", "<d f>4. <g, bes,>4.", "bes,4. g,4."),
    B("g'8-. a'-. bes'-. c''4( a'8)", "<g, c>2.", "e,4. es,4."),
    B("bes'8( a') g'-. fis'4 d''8", "<a, d>2.", "d,4 d8 d4 r8"),
]
A_cons_ini = [dict(x) for x in A_ant[1:7]]
A_cons_ini[0] = B("d''8-.\\p c''-. d''-. es''4( d''8)", "<bes, d>4. <g, bes,>4.", "g,4.~ g,4 g,8", p="\\p")
A_cons_ini[4] = B("es''8-.\\< d''-. es''-. f''4( es''8)", "<es g>4. <c es>4.", "c4 c8 a,4.")
A_cad = [
    B("g'8-. a'-. bes'-. c''8( bes' a')", "<g, c>4. <fis, d>4.", "es,4. d,4."),
    B("bes'4.\\mf r4.", "<g, d>4. r4.", "g,4. r4.", p="\\mf"),
]
tema_a = [sec("A", A_ant + A_cons_ini + A_cad, rotulo=False)]

# ---------------------------------------------------------------- candidato B: nota repetida y salto de 8.ª a contratiempo
B_ant = [
    B("d'8\\p", "r8", "r8"),
    B("d'8-. d'-. d'-. d'8-. d''( c'')", "<g, bes,>2.", "g,4. g,4.", p="\\p"),
    B("bes'4( a'8) g'4( fis'8)", "<g, bes,>4. <c fis>4.", "g,4. d,4."),
    B("c'8-. c'-. c'-. c'8-. c''( bes')", "<es, g,>2.", "c4. c4."),
    B("a'4( g'8) fis'4( d'8)", "<c fis>4. <a, c>4.", "d4. d,4."),
    B("es'8-.\\mf es'-. es'-. es'8-. es''( d'')", "<g, bes,>2.", "g,4. g,4.", p="\\mf"),
    B("c''4( bes'8) a'4( g'8)", "<es g>4. <c fis>4.", "c4. d4."),
    B("fis'8-. g'-. a'-. bes'-. c''-. a'-.", "<a, c>4. <c fis>4.", "d,4. d4."),
    B("d''4. r4 d'8", "<a, d>4. r4.", "d,4. r4."),
]
B_cons = [dict(x) for x in B_ant[1:7]]
B_cons[0] = B("d'8-.\\p d'-. d'-. d'8-. d''( c'')", "<g, bes,>2.", "g,4. g,4.", p="\\p")
B_cad = [
    B("c''8-. bes'-. a'-. g'8( fis' a')", "<es g>4. <a, c>4.", "c4. d4."),
    B("bes'4.\\mf r4.", "<d g>4. r4.", "g,4. r4.", p="\\mf"),
]
tema_b = [sec("A", B_ant + B_cons + B_cad, rotulo=False)]

# ---------------------------------------------------------------- candidato C: suspiro que baja sobre el bajo del lamento
def motor(a, b):
    """Motor de corcheas en la m.d.: dos acordes quebrados de tres corcheas (a, b: tríos de notas)."""
    a, b = a.split(), b.split()
    return f"{a[0]}8 {a[1]} {a[2]} {b[0]} {b[1]} {b[2]}"


C_ant = [
    B("d''8\\p", "r8", "r8"),
    B("es''4( d''8) c''4( bes'8)", motor("g, bes, d", "g, bes, d"), "g,4. g,4.", p="\\p"),
    B("a'4( bes'8) c''4( a'8)", motor("fis, a, d", "fis, a, c"), "fis,4. fis,4."),
    B("d''4( c''8) bes'4( a'8)", motor("f, bes, d", "f, a, d"), "f,4. f,4."),
    B("g'4( fis'8) g'4.", motor("e, g, c", "es, g, c"), "e,4. es,4."),
    B("c''4(\\mf bes'8) a'4( g'8)", motor("es, g, c", "es, g, c"), "c4. c4.", p="\\mf"),
    B("fis'4( g'8) a'4( bes'8)", motor("fis, a, c", "fis, a, d"), "d4. d,4."),
    B("c''4( es''8) d''4( c''8)", motor("es, g, c", "d, fis, c"), "c4. d4."),
    B("bes'4( a'8) a'4 d''8", motor("d, fis, a,", "d, fis, a,"), "d,4. d,4 r8"),
]
C_cons = [dict(x) for x in C_ant[1:7]]
C_cons[0] = B("es''4(\\p d''8) c''4( bes'8)", motor("g, bes, d", "g, bes, d"), "g,4. g,4.", p="\\p")
C_cad = [
    B("es''4( c''8) a'4( c''8)", motor("es, g, c", "d, fis, c"), "es,4. d,4."),
    B("bes'4.\\mf r4.", "<g, bes, d>4. r4.", "g,4. r4.", p="\\mf"),
]
tema_c = [sec("A", C_ant + C_cons + C_cad, rotulo=False)]

KW = dict(compas="6/8", sil="s2.", rest="R2.", anacrusa="8", tempo_txt="Allegro", tempo_unidad="4.", tempo=112,
          key0="g \\minor", compositor="")
for letra, s in (("a", tema_a), ("b", tema_b), ("c", tema_c)):
    n = escribir(AQUI / f"danza-tema-{letra}.ly", s, f"Tema {letra.upper()}", **KW)
    print(letra, n)
