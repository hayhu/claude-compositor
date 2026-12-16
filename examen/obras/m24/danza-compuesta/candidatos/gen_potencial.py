# -*- coding: utf-8 -*-
"""F5, prueba de potencial (tema.potencial; melodia-y-motivo.md §11): con cada candidato, como dúo,
4 c. de fragmentación, una secuencia de 2 eslabones (2 + 2 c.) y un cambio de modo o registro (2 c.).
    python examen/obras/m24/danza-compuesta/candidatos/gen_potencial.py
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir, octava  # noqa: E402


def B(v, i, d="R2."):
    return dict(v=octava(v, -1), i=i, d=d)


POT = {
    # A: la célula del tamboril (Re–Do–Re–Mi♭–Re)
    "a": [
        B("d''8 c'' d'' es''4 d''8", "g,4. g,4."), B("d''8 c'' d'' es''4 d''8", "c4. c4."),
        B("d''8 c'' d'' es'' d'' c''", "bes,4. a,4."), B("d''8 es'' d'' es'' d'' es''", "d4. d,4."),
        B("f''8 es'' f'' g''4 f''8", "bes,4. bes,4."), B("d''8 c'' bes' a'4.", "f,4. f,4."),
        B("es''8 d'' es'' f''4 es''8", "es,4. es,4."), B("c''8 bes' a' g'4.", "d4. d,4."),
        B("d'8 c' d' es'4 d'8", "bes,4. bes,4."), B("d'8 c' bes a4.", "f,4. f4."),
    ],
    # B: la nota repetida con el salto de 8.ª
    "b": [
        B("d'8 d' d' d' d''( c'')", "g,4. g,4."), B("d'8 d' d' d' d''( c'')", "es,4. es,4."),
        B("d'8 d' d''( c'') d' d''", "c4. a,4."), B("d'8 d'' d' d'' d' d''", "d4. d,4."),
        B("f'8 f' f' f' f''( es'')", "bes,4. bes,4."), B("d''4( c''8) bes'4( a'8)", "f4. f,4."),
        B("es'8 es' es' es' es''( d'')", "es,4. es,4."), B("c''4( bes'8) a'4( g'8)", "d4. d,4."),
        B("d''8 d'' d'' d'' d'''( c''')", "bes,4. bes,4."), B("bes''4( a''8) g''4( f''8)", "f4. f,4."),
    ],
    # C: el suspiro que baja (Mi♭–Re–Do–Si♭)
    "c": [
        B("es''4( d''8) c''4( bes'8)", "g,4. g,4."), B("es''4( d''8) es''4( d''8)", "c4. c4."),
        B("es''8( d'') es''( d'') es''( d'')", "a,4. a,4."), B("es''4.( d''4.)", "d4. d,4."),
        B("g''4( f''8) es''4( d''8)", "bes,4. bes,4."), B("c''4( bes'8) a'4.", "f,4. f,4."),
        B("f''4( es''8) d''4( c''8)", "es,4. es,4."), B("bes'4( a'8) g'4.", "d4. d,4."),
        B("es'4( d'8) c'4( bes8)", "bes,4. bes,4."), B("a4( bes8) c'4( a8)", "f,4. f4."),
    ],
    # D (segunda tanda): el tamboril en nota repetida con bordadura inferior, en cuña con el bajo
    "d": [
        B("d''8 d'' d'' d''( c'') d''", "g,4. g,4."), B("c''8 c'' c'' c''( bes') c''", "a,4. a,4."),
        B("bes'8 bes' bes' bes'( a') bes'", "bes,4. bes,4."), B("a'8 bes' c'' d'' es'' fis''", "c4. d4."),
        B("f''8 f'' f'' f''( es'') f''", "bes,4. bes,4."), B("es''8 d'' c'' bes'4.", "es4. es,4."),
        B("es''8 es'' es'' es''( d'') es''", "c4. c4."), B("d''8 c'' bes' a'4.", "d4. d,4."),
        B("d''8 d'' d'' d''( c'') d''", "bes,4. g,4."), B("es''8 d'' c'' bes'4.", "es,4. f,4."),
    ],
}

KW = dict(compas="6/8", sil="s2.", rest="R2.", anacrusa=None, tempo_txt="Allegro", tempo_unidad="4.", tempo=112,
          key0="g \\minor", compositor="")
for letra, bars in POT.items():
    secciones = [dict(id="Frag", bars=bars[:4]), dict(id="Sec", bars=bars[4:8]),
                 dict(id="Mayor", bars=bars[8:], key="bes \\major")]
    print(letra, escribir(AQUI / f"danza-potencial-{letra}.ly", secciones, f"Potencial {letra.upper()}", **KW))
