"""Genera los candidatos de tema (F5): dúo + una voz interior, 16 c., la mayor, 2/4, ♩ = 132."""
from pathlib import Path

PLANTILLA = r'''\version "2.24.4"
\include "compositor.ly"

\header {{ title = "{titulo}" tagline = ##f }}
\paper {{ #(set-paper-size "a4") }}

global = {{ \key a \major \time 2/4 }}

marcas = {{
  \tempo "Allegro" 4 = 132
  s2*16 \bar "|."
}}

violin = \fixed c' {{ \global
{violin}
}}

pianoDer = \fixed c' {{ \clef treble \global
{der}
}}

pianoIzq = \fixed c {{ \clef bass \global
{izq}
}}

pianoDin = {{ s2\p s2*15 }}

partitura = <<
  \new Staff = "violin" \with {{ instrumentName = "Vl." midiInstrument = "violin" }} << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with {{ midiInstrument = "acoustic grand" }} \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with {{ midiInstrument = "acoustic grand" }} \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with {{ midiInstrument = "violin" }} << \marcas \violin >>
  \new Staff = "piano-der" \with {{ midiInstrument = "acoustic grand" }} << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with {{ midiInstrument = "acoustic grand" }} << \pianoIzq \pianoDin >>
>>
\score {{ \partitura \layout {{ \numerosDeCompas }} }}
\score {{ \articulate \audio \midi {{ }} }}
'''

def lineas(compases):
    return "\n".join(f"  {c} |   % c. {i}" for i, c in enumerate(compases, 1))

def tema(ant, cons_cola):
    """ant: 8 compases; el consecuente repite los c. 1-4 y sigue con cons_cola (4 c.)."""
    return ant + ant[:4] + cons_cola

C = dict(
    titulo="tema c",
    violin=tema([r"e'4.\p( cis'8)", r"d'16( cis' b a) gis8-. b-.", r"d'4.( b8)", r"cis'16( b a gis) a8-. cis'-.",
                 r"fis'4.( d'8)", r"e'16( fis' gis' a') g'8-. e'-.", r"fis'16( e' d' cis') b8-. d'-.", r"cis'8( b16 a) gis8-. r8"],
                [r"fis'4.( a'8)", r"gis'16( a' b' a') e'8-. cis'-.", r"d'16( cis' b a) gis8-. b-.", r"a4 r4"]),
    der=tema([r"e2", r"fis4 e4", r"gis4 e4", r"e4 cis4", r"d2", r"cis4 e4", r"a,4 gis,4", r"e2"],
             [r"a,2", r"cis2", r"b,4 gis,4", r"cis4 r4"]),
    izq=tema([r"a,4 cis4", r"b,4 e4", r"e4 gis,4", r"a,4 r4", r"d4 b,4", r"a,4 cis4", r"d4 e4", r"e,8 r8 gis,8 r8"],
             [r"d4 dis4", r"e4 e4", r"e4 e,4", r"a,4 r4"]),
)

A = dict(
    titulo="tema a",
    violin=tema([r"a16-.\p a-. a8-. a'8-> gis'16( fis')", r"e'8-. cis'-. d'16( cis' b a)",
                 r"gis16-. gis-. gis8-. gis'8-> fis'16( e')", r"d'8-. b-. cis'16( b a gis)",
                 r"fis16-. fis-. fis8-. fis'8-> e'16( d')", r"cis'8-. a-. b16( a g fis)",
                 r"e16( fis gis a) b( cis' d' e')", r"fis'16( e' d' cis') b4"],
                [r"fis16-. fis-. fis8-. fis'8-> a'16( fis')", r"e'8-. cis'-. b'16( a' gis' fis')",
                 r"e'16( d' cis' b) a8-. gis-.", r"a4 r4"]),
    der=tema([r"cis2", r"e4 d4", r"b,2", r"e2", r"a,2", r"cis2", r"fis,4 gis,4", r"gis,2"],
             [r"a,2", r"cis2", r"b,4 gis,4", r"cis4 r4"]),
    izq=tema([r"a,4 cis4", r"cis4 b,4", r"e4 e4", r"gis,4 a,4", r"d2", r"a,4 cis4", r"d4 gis,4", r"e,8 r8 gis,8 r8"],
             [r"d4 dis4", r"e4 e4", r"e4 e,4", r"a,4 r4"]),
)

B = dict(
    titulo="tema b",
    violin=tema([r"a16-.\p e'-. b-. e'-. cis'-. e'-. d'-. e'-.", r"e'4-> cis'8-. a-.",
                 r"b16-. fis'-. cis'-. fis'-. d'-. fis'-. e'-. fis'-.", r"fis'4-> d'8-. b-.",
                 r"cis'16-. a'-. d'-. a'-. e'-. a'-. fis'-. a'-.", r"g'4-> e'8-. cis'-.",
                 r"fis'16( e' d' cis') b8-. e'-.", r"cis'16( b a gis) b8-. r8"],
                [r"cis'16-. a'-. d'-. a'-. e'-. a'-. fis'-. a'-.", r"b'4-> gis'8-. e'-.",
                 r"a'16( fis' e' d') cis'8-. b-.", r"a4 r4"]),
    der=tema([r"cis4 d4", r"e2", r"d2", r"gis,2", r"e4 fis4", r"cis2", r"a,4 gis,4", r"gis,2"],
             [r"e4 cis4", r"gis,2", r"cis4 b,4", r"cis4 r4"]),
    izq=tema([r"a,4 gis,4", r"a,4 cis4", r"d4 b,4", r"e4 e,4", r"cis4 d4", r"a,2", r"d4 e4", r"e,4 r4"],
             [r"cis4 fis4", r"e4 e4", r"e4 e,4", r"a,4 r4"]),
)

for letra, d in (("a", A), ("b", B), ("c", C)):
    texto = PLANTILLA.format(titulo=d["titulo"], violin=lineas(d["violin"]), der=lineas(d["der"]), izq=lineas(d["izq"]))
    Path(f"tema-{letra}.ly").write_text(texto, encoding="utf-8")
    print("tema", letra)
