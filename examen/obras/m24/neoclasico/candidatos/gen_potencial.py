# -*- coding: utf-8 -*-
"""F5, prueba de potencial (tema.potencial): con cada candidato, como dúo, 2 c. de fragmentación de la cabeza,
2 eslabones de secuencia y 2 c. en re menor (la musette).
    python examen/obras/m24/neoclasico/candidatos/gen_potencial.py
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402

B = lambda v, i: dict(v=v, i=i)  # noqa: E731
POT = {
    "a": [B("d'4 a fis' d'", "d2 fis2"), B("e'4 b g' e'", "e2 g2"), B("fis'4 cis' a' fis'", "fis2 a2"),
          B("g'4 d' b' g'", "g2 b,2"), B("a'2 g'4 fis'", "a2 a,2"), B("e'2 r2", "a,2 r2"),
          B("d'4 a f' d'", "d2 f2"), B("e'4 cis' a2", "a,2 a,2")],
    "b": [B("fis'4 fis' a' g'", "d4 e fis d"), B("g'4 g' b' a'", "e4 fis g e"), B("a'4 a' c'' b'", "fis4 g a fis"),
          B("b'4 b' d'' c''", "g4 a b g"), B("a'2 g'4 fis'", "a2 a,2"), B("e'2 r2", "a,2 r2"),
          B("f'4 f' a' g'", "d4 e f d"), B("f'2 e'2", "a,2 a,2")],
    "c": [B("fis'4 d' a'2", "d4 fis a fis"), B("gis'4 a' e'2", "e2 a,2"), B("g'4 e' b'2", "e4 g b g"),
          B("ais'4 b' fis'2", "fis2 b,2"), B("a'4 g' fis' e'", "a2 a,2"), B("d'2 r2", "d2 r2"),
          B("f'4 d' a'2", "d4 f a f"), B("cis'4 d' a2", "a,2 d2")],
}
KW = dict(compas="4/4", sil="s1", rest="R1", anacrusa=None, tempo_txt="Allegretto", tempo_unidad="4", tempo=104,
          key0="d \major", compositor="")
for l, bars in POT.items():
    s = [dict(id="F", bars=bars[:6]), dict(id="M", bars=bars[6:], key="d \minor")]
    print(l, escribir(AQUI / f"neo-potencial-{l}.ly", s, f"Potencial {l.upper()}", **KW))
