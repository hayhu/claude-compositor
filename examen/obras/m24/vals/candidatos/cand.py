"""F5: tres candidatos de tema (16 c., período 8 + 8), cada uno como dúo con el acompañamiento mínimo del vals."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gen import escribir, vals

AQUI = Path(__file__).parent

MARCAS = r'''  \tempo "Tempo di valse" 4 = 144
  s2.*16 |
  \bar "|."'''
DIN = r'''  s2.\p s2.*11 s2.\mf s2.*3'''
PEDAL = r'''  \repeat unfold 16 { s4\sustainOn s4 s4\sustainOff }'''


def compases(datos):
    out = []
    for vl, bajo, ac in datos:
        md, mi = vals(bajo, ac)
        out.append((vl, md, mi))
    return out


A = [  # retardo que cruza la barra; gira en torno a Mi5
    ("r4\\p e'4( f'4~", "a,", "<c e a>"),
    ("f'4 e'2)", "c", "<c e a>"),
    ("r4 d'4( e'4~", "d", "<d f a>"),
    ("e'4 d'2)", "d", "<f a b>"),
    ("r4 e'4(\\< a'4~", "c", "<c e a>"),
    ("a'4 g'4 f'4)\\!", "b,", "<d f a>"),
    ("e'4(\\> f'4 dis'4", "e,", "<e gis b>"),
    ("e'2.)\\!", "e,", "<e gis b>"),
]
A += A[:4] + [
    ("r4\\mf e'4( a'4~", "c", "<c e a>"),
    ("a'4 c''4 b'4)", "d", "<d f a>"),
    ("e'4( d'4 b4", "e", "<e gis b>"),
    ("c'2.)", "a,", "<c e a>"),
]

B = [  # sube por grados hasta la meta; ritmo con puntillo
    ("a4.(\\p b8 c'4)", "a,", "<c e>"),
    ("e'2( d'4)", "b,", "<d e gis>"),
    ("c'4.( d'8 e'4)", "c", "<e a>"),
    ("f'2( e'4)", "d", "<d f a>"),
    ("d'8(\\< e' f' g' a'4)", "b,", "<d f a>"),
    ("c''2(\\! b'4)", "e,", "<c e a>"),
    ("a'4(\\> gis'4 dis'4", "e,", "<e gis b>"),
    ("e'2.)\\!", "e,", "<e gis b>"),
]
B += B[:4] + [
    ("d'8(\\mf e' f' g' a'4)", "b,", "<d f a>"),
    ("d''2( c''4)", "d", "<d f a>"),
    ("b'4( e'4 d'4", "e", "<e gis b>"),
    ("c'2.)", "a,", "<c e a>"),
]

C = [  # nota repetida y salto de 8.ª a contratiempo que vuelve
    ("c'4(\\p c'8 c'8 c''4)", "a,", "<e a>"),
    ("b'4( a'4 e'4)", "a,", "<c e a>"),
    ("b4( b8 b8 b'4)", "gis,", "<d e>"),
    ("a'4( gis'4 d'4)", "b,", "<e gis>"),
    ("c'8(\\< d' e'4) e'4", "c", "<e a>"),
    ("d'8( e' f'4)\\! f'4", "d", "<d f a>"),
    ("f'4(\\> e'4 dis'4", "e,", "<e gis b>"),
    ("e'2.)\\!", "e,", "<e gis b>"),
]
C += C[:4] + [
    ("c'8(\\mf d' e'4) a'4", "c", "<e a>"),
    ("d''4( c''4 b'4)", "d", "<d f a>"),
    ("b'4( gis'4 d'4", "e", "<e gis b>"),
    ("c'2.)", "a,", "<e a>"),
]

for letra, datos in (("a", A), ("b", B), ("c", C)):
    escribir(AQUI / f"tema-{letra}.ly", f"Tema {letra.upper()}",
             [dict(id="A", inicio=1, compases=compases(datos))], MARCAS, DIN, PEDAL)
print("ok")
