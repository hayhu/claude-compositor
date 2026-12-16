\version "2.24.4"
\include "compositor.ly"

\header { title = "tema a" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*16 \bar "|."
}

violin = \fixed c' { \global
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 1
  e'8-. cis'-. d'16( cis' b a) |   % c. 2
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 3
  d'8-. b-. cis'16( b a gis) |   % c. 4
  fis16-. fis-. fis8-. fis'8-> e'16( d') |   % c. 5
  cis'8-. a-. b16( a g fis) |   % c. 6
  e16( fis gis a) b( cis' d' e') |   % c. 7
  fis'16( e' d' cis') b4 |   % c. 8
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 9
  e'8-. cis'-. d'16( cis' b a) |   % c. 10
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 11
  d'8-. b-. cis'16( b a gis) |   % c. 12
  fis16-. fis-. fis8-. fis'8-> a'16( fis') |   % c. 13
  e'8-. cis'-. b'16( a' gis' fis') |   % c. 14
  e'16( d' cis' b) a8-. gis-. |   % c. 15
  a4 r4 |   % c. 16
}

pianoDer = \fixed c' { \clef treble \global
  cis2 |   % c. 1
  e4 d4 |   % c. 2
  b,2 |   % c. 3
  e2 |   % c. 4
  a,2 |   % c. 5
  cis2 |   % c. 6
  fis,4 gis,4 |   % c. 7
  gis,2 |   % c. 8
  cis2 |   % c. 9
  e4 d4 |   % c. 10
  b,2 |   % c. 11
  e2 |   % c. 12
  a,2 |   % c. 13
  cis2 |   % c. 14
  b,4 gis,4 |   % c. 15
  cis4 r4 |   % c. 16
}

pianoIzq = \fixed c { \clef bass \global
  a,4 cis4 |   % c. 1
  cis4 b,4 |   % c. 2
  e4 e4 |   % c. 3
  gis,4 a,4 |   % c. 4
  d2 |   % c. 5
  a,4 cis4 |   % c. 6
  d4 gis,4 |   % c. 7
  e,8 r8 gis,8 r8 |   % c. 8
  a,4 cis4 |   % c. 9
  cis4 b,4 |   % c. 10
  e4 e4 |   % c. 11
  gis,4 a,4 |   % c. 12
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
