\version "2.24.4"
\include "compositor.ly"

\header { title = "potencial a" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*12 \bar "|."
}

violin = \fixed c' { \global
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 1
  b16-. b-. b8-. b'8-> a'16( gis') |   % c. 2
  cis'16-. cis'-. cis'8-. d'16-. d'-. d'8-. |   % c. 3
  e'16-. e'-. e'8-. e''8-> r8 |   % c. 4
  d16-. d-. d8-. d'8-> cis'16( b) |   % c. 5
  a8-. fis-. g16( fis e d) |   % c. 6
  e16-. e-. e8-. e'8-> d'16( cis') |   % c. 7
  b8-. gis-. a4 |   % c. 8
  a16-. a-. a8-. a'8-> g'16( f') |   % c. 9
  e'8-. c'-. d'16( c' b a) |   % c. 10
  gis16-. gis-. gis8-. gis'8-> f'16( e') |   % c. 11
  e'4 r4 |   % c. 12
}

pianoDer = \fixed c' { \clef treble \global
  cis2 |   % c. 1
  d2 |   % c. 2
  e4 fis4 |   % c. 3
  gis2 |   % c. 4
  fis2 |   % c. 5
  d4 b,4 |   % c. 6
  gis,2 |   % c. 7
  e4 cis4 |   % c. 8
  c2 |   % c. 9
  c4 a,4 |   % c. 10
  b,2 |   % c. 11
  b,4 r4 |   % c. 12
}

pianoIzq = \fixed c { \clef bass \global
  a,4 cis4 |   % c. 1
  gis,4 e4 |   % c. 2
  a,4 b,4 |   % c. 3
  cis4 e4 |   % c. 4
  d4 fis4 |   % c. 5
  d4 g,4 |   % c. 6
  e4 gis,4 |   % c. 7
  a,4 a4 |   % c. 8
  a,4 c4 |   % c. 9
  c4 d4 |   % c. 10
  e4 e4 |   % c. 11
  a,4 r4 |   % c. 12
}

pianoDin = { s2\p s2*11 }

partitura = <<
  \new Staff = "violin" \with { instrumentName = "Vl." midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
