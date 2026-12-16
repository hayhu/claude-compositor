"""Prueba de potencial (tema.potencial) de los tres candidatos: 4 c. de fragmentación, una secuencia de 2
eslabones con la cabeza (2 c.) y la cabeza en si♭ mayor (2 c.), como dúo. → candidatos/potencial-<letra>.ly"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import obra  # noqa: E402

AQUI = Path(__file__).parent

P = {
    # A: la célula (3 corcheas + ♩♪) fragmentada a 1 c., ½ c. y el acento solo; secuencia por 4.as; mayor
    "a": (["cis'8( d')",
           "g'8-. g'-. a'-. bes'4-> a'8", "a'8-. a'-. bes'-. c''4-> bes'8", "g'8-. a'-. bes'-. a'8-. bes'-. c''-.",
           "bes'4-> c''8-> d''4.->",
           "d'8-. d'-. e'-. f'4-> e'8", "g'8-. g'-. a'-. bes'4-> a'8",
           "bes8-. bes-. c'-. d'4-> c'8", "bes8( a) bes-. f'4."],
          ["r4", "g,4. g,4.", "fis,4. a,4.", "g,4. es4.", "d4. d,4.", "d4. d4.", "g,4. g,4.", "bes,4. bes,4.",
           "f,4. bes,4."]),
    # B: el giro Re–Mi♭–Re–Do♯–Re fragmentado; secuencia por 2.as; mayor
    "b": (["cis'8( d')",
           "es'8( d') cis'-. d'4-> bes8", "es'8( d') cis'-. d'8( es') cis'-.", "d'8( es') d'-. es'8( f') es'-.",
           "f'8( g') f'-. d'4.",
           "f'8( e') dis'-. e'4-> c'8", "g'8( fis') eis'-. fis'4-> d'8",
           "c'8( bes) a-. bes4-> g8", "a8( g) f-. f'4."],
          ["r4", "g,4. g,4.", "d,4. d,4.", "bes,4. c4.", "d4. d,4.", "c4. c4.", "d4. d4.", "es4. es4.",
           "f,4. bes,4."]),
    # C: la nota repetida y el salto de 8.ª, fragmentados; secuencia por 2.as hacia abajo; mayor
    "c": (["cis'8( d')",
           "d'8-. d'-. d''-. c''8( bes') a'-.", "d'8-. d'-. d''-. d'8-. d'-. d''-.", "c'8-. c'-. c''-. bes8-. bes-. bes'-.",
           "a8-. a-. a'-. d'4.",
           "f'8-. f'-. f''-. es''8( d'') c''-.", "es'8-. es'-. es''-. d''8( c'') bes'-.",
           "f8-. f-. f'-. es'8( d') c'-.", "d'8( c') bes-. f4."],
          ["r4", "g,4. g,4.", "g,4. g,4.", "a,4. g,4.", "fis,4. d,4.", "bes,4. bes,4.", "c4. c4.", "bes,4. a,4.",
           "f,4. bes,4."]),
}

for letra, (vl, mi) in P.items():
    md = ["r4"] + ["r2."] * 8
    # el cambio de modo (c. 7–8) en si♭ mayor
    obra(AQUI / f"potencial-{letra}.ly", f"Potencial {letra.upper()}",
         [("F", "sol menor", vl[:7], md[:7], mi[:7], []), ("M", "si bemol mayor", vl[7:], md[7:], mi[7:], [])])
print("ok")
