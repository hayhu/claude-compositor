\version "2.24.4"
\include "compositor.ly"

\header { title = "tema c" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*16 \bar "|."
}

violin = \fixed c' { \global
  e'4.\p( cis'8) |   % c. 1
  d'16( cis' b a) gis8-. b-. |   % c. 2
  d'4.( b8) |   % c. 3
  cis'16( b a gis) a8-. cis'-. |   % c. 4
  fis'4.( d'8) |   % c. 5
  e'16( fis' gis' a') g'8-. e'-. |   % c. 6
  fis'16( e' d' cis') b8-. d'-. |   % c. 7
  cis'8( b16 a) gis8-. r8 |   % c. 8
  e'4.\p( cis'8) |   % c. 9
  d'16( cis' b a) gis8-. b-. |   % c. 10
  d'4.( b8) |   % c. 11
  cis'16( b a gis) a8-. cis'-. |   % c. 12
  fis'4.( a'8) |   % c. 13
  gis'16( a' b' a') e'8-. cis'-. |   % c. 14
  d'16( cis' b a) gis8-. b-. |   % c. 15
  a4 r4 |   % c. 16
}

pianoDer = \fixed c' { \clef treble \global
  e2 |   % c. 1
  fis4 e4 |   % c. 2
  gis4 e4 |   % c. 3
  e4 cis4 |   % c. 4
  d2 |   % c. 5
  cis4 e4 |   % c. 6
  a,4 gis,4 |   % c. 7
  e2 |   % c. 8
  e2 |   % c. 9
  fis4 e4 |   % c. 10
  gis4 e4 |   % c. 11
  e4 cis4 |   % c. 12
  a,2 |   % c. 13
  cis2 |   % c. 14
  b,4 gis,4 |   % c. 15
  cis4 r4 |   % c. 16
}

pianoIzq = \fixed c { \clef bass \global
  a,4 cis4 |   % c. 1
  b,4 e4 |   % c. 2
  e4 gis,4 |   % c. 3
  a,4 r4 |   % c. 4
  d4 b,4 |   % c. 5
  a,4 cis4 |   % c. 6
  d4 e4 |   % c. 7
  e,8 r8 gis,8 r8 |   % c. 8
  a,4 cis4 |   % c. 9
  b,4 e4 |   % c. 10
  e4 gis,4 |   % c. 11
  a,4 r4 |   % c. 12
  d4 dis4 |   % c. 13
  e4 e4 |   % c. 14
  e4 e,4 |   % c. 15
  a,4 r4 |   % c. 16
}

pianoDin = { s2\p s2*15 }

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
