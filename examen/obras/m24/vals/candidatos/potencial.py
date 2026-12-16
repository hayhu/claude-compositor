"""F5, prueba de potencial (tema.potencial): con cada candidato, 4 c. de fragmentación, una secuencia de 2 eslabones
(4 c.) y un cambio de modo o registro (4 c.), como dúo con el vals mínimo."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gen import escribir, vals

AQUI = Path(__file__).parent
MARCAS = r'''  \tempo "Tempo di valse" 4 = 144
  s2.*12 |
  \bar "|."'''
DIN = r'''  s2.\p s2.*11'''
PEDAL = r'''  \repeat unfold 12 { s4\sustainOn s4 s4\sustainOff }'''

P = {
    "a": [  # fragmentación: la célula se acorta (retardo cada compás); secuencia en re menor y do; do mayor
        ("r4 e'4( f'4~", "a,", "<c e a>"), ("f'4 e'4 f'4~", "c", "<c e a>"),
        ("f'4 e'4 f'4~", "d", "<d f a>"), ("f'4 e'2)", "e,", "<e gis b>"),
        ("r4 a'4( bes'4~", "d", "<d f a>"), ("bes'4 a'2)", "f,", "<d f a>"),
        ("r4 g'4( a'4~", "c", "<c e g>"), ("a'4 g'2)", "e", "<c e g>"),
        ("r4 g'4( a'4~", "c", "<c e g>"), ("a'4 g'2)", "e", "<c e g>"),
        ("r4 f'4( g'4~", "d", "<d f a>"), ("g'4 e'2)", "c", "<c e g>"),
    ],
    "b": [
        ("a4.( b8 c'4)", "a,", "<c e>"), ("a4.( b8 c'4)", "c", "<e a>"),
        ("a4.( b8 c'4)", "d", "<d f>"), ("b2.)", "e,", "<e gis>"),
        ("d'4.( e'8 f'4)", "d", "<d f a>"), ("a'2( g'4)", "cis", "<e g a>"),
        ("c'4.( d'8 e'4)", "c", "<e a>"), ("g'2( f'4)", "b,", "<d e gis>"),
        ("c'4.( d'8 e'4)", "c", "<e g>"), ("g'2( f'4)", "b,", "<d g>"),
        ("e'4.( f'8 g'4)", "c", "<e g>"), ("c''2.)", "f,", "<c f a>"),
    ],
    "c": [
        ("c'4( c'8 c'8 c''4)", "a,", "<e a>"), ("c'4( c'8 c'8 c''4)", "c", "<e a>"),
        ("c'4( c'8 c'8 b'4)", "d", "<d f a>"), ("gis'2.)", "e,", "<d e>"),
        ("d'4( d'8 d'8 d''4)", "d", "<f a>"), ("c''4( bes'4 f'4)", "d", "<d f a>"),
        ("c'4( c'8 c'8 c''4)", "c", "<e g>"), ("bes'4( a'4 e'4)", "c", "<e g>"),
        ("e'4( e'8 e'8 e''4)", "c", "<g c'>"), ("d''4( c''4 g'4)", "b,", "<d f g>"),
        ("e'4( e'8 e'8 c''4)", "a,", "<c e>"), ("b'4( a'4 e'4)", "f,", "<c f a>"),
    ],
}

for letra, datos in P.items():
    cs = []
    for vl, bajo, ac in datos:
        md, mi = vals(bajo, ac)
        cs.append((vl, md, mi))
    escribir(AQUI / f"potencial-{letra}.ly", f"Potencial {letra.upper()}", [dict(id="P", inicio=1, compases=cs)],
             MARCAS, DIN, PEDAL)
print("ok")
