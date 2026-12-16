# -*- coding: utf-8 -*-
"""Candidatos de tema (F5) del Vals del último baile, cada uno como dúo con su bajo y el acorde mínimo
de la m.i.; c. 1–16 el tema (antecedente 8 + consecuente 8) y c. 17–26 la prueba de potencial:
fragmentación (17–20), secuencia de 2 eslabones con la cabeza (21–24) y cambio de modo (25–26).

    python gen_temas.py   → vals-tema-a.ly, vals-tema-b.ly, vals-tema-c.ly
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir, W  # noqa: E402

I = "<g c' es'>"   # i, sobre do3
I6 = "<g c'>"
V43 = "<f g b>"
V65 = "<d f g>"
VI = "<c es as>"
II65 = "<as c' d'>"
CAD = "<c es g>"
V7 = "<b, d f>"
IV = "<c f as>"
III = "<g bes es'>"
III6 = "<es g bes>"
IIO7 = "<f as c'>"
Imay = "<e g c'>"

# Potencial común en la armonía (17–26); las melodías, de cada candidato
POT_I = [W("c", I), W("b,", V65), W("es", I6), W("g,", V7), W("f,", IV), W("as,", IV), W("es", III),
         W("g,", III6), W("c", Imay), W("e", "<g c'>")]
POT_C = POT_I[:5] + [W("c", "<f as>")] + POT_I[6:9] + [W("g,", Imay)]


def tema_a():
    v = [
        "g4.\\f( as8 g fis)", "g4 es'2", "f4.( g8 f e)", "f4 d'2",
        "es'4.( f'8 es' d')", "c'4.( d'8 c' b)", "c'4( as'2)", "g'2 r4",
        "g4.( as8 g fis)", "g4 es'2", "f4.( g8 f e)", "f4 d'2",
        "es'4.( f'8 es' d')", "c'4.( d'8 es' f')", "as'4( g' f')", "es'2 r4",
        # potencial
        "g4.\\mf( as8 g fis)", "g4.( as8 g fis)", "g8( as g fis g as)", "g8( fis g as g4)",
        "c'4.( des'8 c' b)", "c'4 as'2", "bes4.( c'8 bes a)", "bes4 g'2",
        "g4.\\p( a8 g fis)", "g4 e'2",
    ]
    i = [W("c", I), W("es", I6), W("d", V43), W("b,", V65), W("as,", VI), W("f,", II65),
         f"g,4 {CAD}-. <b, f g>-.", W("g,", V7, "vals3"),
         W("c", I), W("es", I6), W("d", V43), W("b,", V65), W("as,", VI), W("f,", II65),
         f"g,4 {CAD}-. {V7}-.", W("c", I, "vals3")] + POT_I
    return v, i


def tema_b():
    v = [
        "g4.\\f( as8 g fis)", "g4( as b)", "c'4.( d'8 c' b)", "c'4( d' es')",
        "f'4.( g'8 f' e')", "f'4( as' g')", "as'2( g'4)", "f'4( d' b)",
        "g4.( as8 g fis)", "g4( as b)", "c'4.( d'8 c' b)", "c'4( d' es')",
        "f'4.( g'8 f' e')", "f'4( as' g')", "es'4.( d'8 c' b)", "c'2 r4",
        "g4.\\mf( as8 g fis)", "g4.( as8 g fis)", "g8( as g fis g as)", "g8( fis g as g4)",
        "c'4.( des'8 c' b)", "c'4( des' es')", "bes4.( c'8 bes a)", "bes4( c' d')",
        "g4.\\p( a8 g fis)", "g4( a b)",
    ]
    i = [W("c", I), W("es", I6), W("f,", IV), W("as,", VI), W("d", IIO7), W("g,", V7),
         W("g,", "<b, f g>"), W("g,", V7, "vals3"),
         W("c", I), W("es", I6), W("f,", IV), W("as,", VI), W("d", IIO7), W("g,", V7),
         f"g,4 {CAD}-. {V7}-.", W("c", I, "vals3")] + POT_I
    return v, i


def tema_c():
    v = [
        "g8\\f( as g fis g c')", "es'8( d' c' b c' d')", "g'2.(", "g'4 f' d')",
        "f8( g f e f b)", "d'8( c' b a b d')", "f'2.(", "f'4 es' d')",
        "g8( as g fis g c')", "es'8( d' c' b c' d')", "g'2.(", "g'4 f' d')",
        "as8( bes as g as c')", "f'8( es' d' c' d' f')", "as'2( g'4)", "es'2 r4",
        "g8\\mf( as g fis g c')", "g8( as g fis g c')", "g8( as g fis g as)", "g8( as g fis g4)",
        "c'8( des' c' b c' f')", "as'2.", "bes8( c' bes a bes es')", "g'2.",
        "g8\\p( a g fis g c')", "e'2.",
    ]
    i = [W("c", I), W("g,", I), W("b,", V65), W("g,", V7), W("d", V43), W("b,", V65),
         W("f,", II65), W("g,", V7, "vals3"),
         W("c", I), W("g,", I), W("b,", V65), W("g,", V7), W("f,", IV), W("d", IIO7),
         f"g,4 {CAD}-. {V7}-.", W("c", I, "vals3")] + POT_C
    return v, i


def sec(v, i):
    bars = []
    for k, (vv, ii) in enumerate(zip(v, i)):
        b = {"v": vv, "i": ii, "d": "R2."}
        if k == 0:
            b["p"] = "\\mf"
        if k == 16:
            b["p"] = "\\mp"
        bars.append(b)
    return [{"id": "x", "bars": bars, "rotulo": False}]


if __name__ == "__main__":
    for letra, f in (("a", tema_a), ("b", tema_b), ("c", tema_c)):
        v, i = f()
        assert len(v) == len(i) == 26, (letra, len(v), len(i))
        n = escribir(AQUI / f"vals-tema-{letra}.ly", sec(v, i), f"Tema {letra.upper()}", subtitulo="candidato",
                     comentario="Candidato de tema (F5): tema 1–16, potencial 17–26")
        print(letra, n)


