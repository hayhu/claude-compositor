\version "2.24.4"
\include "compositor.ly"

\header { title = "potencial b" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*12 \bar "|."
}

violin = \fixed c' { \global
  a16-.\p e'-. b-. e'-. cis'-. e'-. d'-. e'-. |   % c. 1
  b16-. e'-. cis'-. e'-. d'-. e'-. e'-. e'-. |   % c. 2
  cis'16-. e'-. d'-. e'-. cis'-. e'-. d'-. e'-. |   % c. 3
  e'4-> r4 |   % c. 4
  d16-. a-. e-. a-. fis-. a-. g-. a-. |   % c. 5
  a4-> fis8-. d-. |   % c. 6
  e16-. b-. fis-. b-. gis-. b-. a-. b-. |   % c. 7
  b4-> gis8-. e-. |   % c. 8
  a16-. e'-. b-. e'-. c'-. e'-. d'-. e'-. |   % c. 9
  e'4-> c'8-. a-. |   % c. 10
  b16-. f'-. c'-. f'-. d'-. f'-. e'-. f'-. |   % c. 11
  e'4 r4 |   % c. 12
}

pianoDer = \fixed c' { \clef treble \global
  cis4 d4 |   % c. 1
  d2 |   % c. 2
  e4 fis4 |   % c. 3
  e2 |   % c. 4
  fis2 |   % c. 5
  d2 |   % c. 6
  gis,2 |   % c. 7
  gis,2 |   % c. 8
  c4 d4 |   % c. 9
  c2 |   % c. 10
  d2 |   % c. 11
  b,4 r4 |   % c. 12
}

pianoIzq = \fixed c { \clef bass \global
  a,4 gis,4 |   % c. 1
  gis,4 b,4 |   % c. 2
  a,4 b,4 |   % c. 3
  cis4 r4 |   % c. 4
  d4 cis4 |   % c. 5
  d2 |   % c. 6
  e4 d4 |   % c. 7
  e2 |   % c. 8
  a,4 gis,4 |   % c. 9
  a,4 c4 |   % c. 10
  d4 gis,4 |   % c. 11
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
