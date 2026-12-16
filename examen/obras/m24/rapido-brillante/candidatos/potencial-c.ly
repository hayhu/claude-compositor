\version "2.24.4"
\include "compositor.ly"

\header { title = "potencial c" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*12 \bar "|."
}

violin = \fixed c' { \global
  e'4.\p( cis'8) |   % c. 1
  e'4.( d'8) |   % c. 2
  e'16( d' cis' b) e'16( d' cis' b) |   % c. 3
  e'8-. d'-. cis'-. r8 |   % c. 4
  fis'4.( d'8) |   % c. 5
  e'16( d' cis' b) a8-. cis'-. |   % c. 6
  gis'4.( e'8) |   % c. 7
  fis'16( e' d' cis') b8-. dis'-. |   % c. 8
  e'4.( c'8) |   % c. 9
  d'16( c' b a) gis8-. b-. |   % c. 10
  d'4.( b8) |   % c. 11
  c'16( b a gis) a4 |   % c. 12
}

pianoDer = \fixed c' { \clef treble \global
  e4 a4 |   % c. 1
  gis2 |   % c. 2
  a4 gis4 |   % c. 3
  e4 r4 |   % c. 4
  a2 |   % c. 5
  fis4 e4 |   % c. 6
  b,2 |   % c. 7
  a,4 fis4 |   % c. 8
  e2 |   % c. 9
  f4 e4 |   % c. 10
  gis4 e4 |   % c. 11
  e4 r4 |   % c. 12
}

pianoIzq = \fixed c { \clef bass \global
  a,4 cis4 |   % c. 1
  b,4 gis,4 |   % c. 2
  a,4 e4 |   % c. 3
  a,4 r4 |   % c. 4
  d4 fis4 |   % c. 5
  b,4 e4 |   % c. 6
  e4 gis4 |   % c. 7
  cis4 b,4 |   % c. 8
  a,4 c4 |   % c. 9
  b,4 e4 |   % c. 10
  e4 gis,4 |   % c. 11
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
