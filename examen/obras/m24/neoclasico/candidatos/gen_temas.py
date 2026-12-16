# -*- coding: utf-8 -*-
"""F5: candidatos de tema de la gavota (8 c. + anacrusa), cada uno como dúo con el acompañamiento mínimo.
    python examen/obras/m24/neoclasico/candidatos/gen_temas.py
Violín y m.d. en \fixed c' (d' = Re5), m.i. en \fixed c (d = Re3). Alturas reales (sin transporte).
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402


def B(v, d, i, **kw):
    return dict(v=v, d=d, i=i, **kw)


ANA = lambda v: B(v, "r2", "r2")  # noqa: E731

# A: arpegio con salto y la nota equivocada (Si♭ por Si sobre IV: el iv de color), cadencia limpia
TEMA_A = [
    ANA("a4-.\p b-."),
    B("d'4-. a-. fis'-. d'-.", "<fis a>2 <a d'>2", "d2 fis2"),
    B("g'2 fis'4( e')", "<b d'>2 <cis' e>2", "g2 a2"),
    B("d'4-. bes( a) d'-.", "<d f>2 <e g>2", "bes,2 e2"),
    B("e'2 a4( b)", "<cis g>2 <e g>2", "a,2 cis2"),
    B("d'4-. a-. fis'-. d'-.", "<fis a>2 <a d'>2", "d2 fis2"),
    B("g'2 b'4( a')", "<b d'>2 <b d'>2", "g2 g,2"),
    B("g'4-. e'-. cis'-. e'-.", "<g b>2 <g a>2", "e2 a,2"),
    B("d'2 r2", "<fis a>2 r2", "d2 r2"),
]

# B: por grados, mixolidio (Do♮, ♭VII) y la cadencia con la 7.ª de color
TEMA_B = [
    ANA("d'4(\p e')"),
    B("fis'4-. fis'-. a'( g')", "<a d'>2 <a cis'>2", "d4 e fis d"),
    B("fis'2 e'4( d')", "<a d'>2 <g b>2", "a,4 b, cis a,"),
    B("c'4-. d'-. e'( c')", "<e g>2 <e g>2", "c2 c4 a,"),
    B("d'2 d'4( e')", "<fis a>2 <e g>2", "d2 a,2"),
    B("fis'4-. fis'-. a'( g')", "<a d'>2 <a cis'>2", "d4 e fis d"),
    B("fis'2 b'4( a')", "<a d'>2 <b d'>2", "b,4 cis d b,"),
    B("g'4( fis') e'( cis')", "<b d'>2 <g a>2", "g,4 g a, a,"),
    B("d'2 r2", "<fis a>2 r2", "d2 r2"),
]

# C: saltos amplios y la bordadura cromática (Sol♯–La), giro dórico (Si♭–Fa) en el consecuente
TEMA_C = [
    ANA("a4(\p d')"),
    B("fis'4-. d'-. a'2", "<a d'>2 <a d'>2", "d4 fis a fis"),
    B("gis'4( a') e'4-. a-.", "<b d'>2 <g cis'>2", "e2 a,2"),
    B("b4-. g'-. fis'( e')", "<d g>2 <e g>2", "g2 e2"),
    B("e'2 a4( d')", "<e g>2 <cis e>2", "a,2 a2"),
    B("fis'4-. d'-. a'2", "<a d'>2 <a d'>2", "d4 fis a fis"),
    B("bes'4( a') f'2", "<d' f'>2 <a d'>2", "d2 d2"),
    B("e'4( g') cis'( e')", "<g bes>2 <g a>2", "a,2 a,2"),
    B("d'2 r2", "<fis a>2 r2", "d2 r2"),
]

KW = dict(compas="4/4", sil="s1", rest="R1", anacrusa="2", tempo_txt="Allegretto", tempo_unidad="4", tempo=104,
          key0="d \major", compositor="")
for letra, t in (("a", TEMA_A), ("b", TEMA_B), ("c", TEMA_C)):
    print(letra, escribir(AQUI / f"neo-tema-{letra}.ly", [dict(id="A", bars=t, rotulo=False)], f"Tema {letra.upper()}", **KW))
