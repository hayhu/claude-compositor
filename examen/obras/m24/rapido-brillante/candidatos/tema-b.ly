\version "2.24.4"
\include "compositor.ly"

\header { title = "tema b" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \major \time 2/4 }

marcas = {
  \tempo "Allegro" 4 = 132
  s2*16 \bar "|."
}

violin = \fixed c' { \global
  a16-.\p e'-. b-. e'-. cis'-. e'-. d'-. e'-. |   % c. 1
  e'4-> cis'8-. a-. |   % c. 2
  b16-. fis'-. cis'-. fis'-. d'-. fis'-. e'-. fis'-. |   % c. 3
  fis'4-> d'8-. b-. |   % c. 4
  cis'16-. a'-. d'-. a'-. e'-. a'-. fis'-. a'-. |   % c. 5
  g'4-> e'8-. cis'-. |   % c. 6
  fis'16( e' d' cis') b8-. e'-. |   % c. 7
  cis'16( b a gis) b8-. r8 |   % c. 8
  a16-.\p e'-. b-. e'-. cis'-. e'-. d'-. e'-. |   % c. 9
  e'4-> cis'8-. a-. |   % c. 10
  b16-. fis'-. cis'-. fis'-. d'-. fis'-. e'-. fis'-. |   % c. 11
  fis'4-> d'8-. b-. |   % c. 12
  cis'16-. a'-. d'-. a'-. e'-. a'-. fis'-. a'-. |   % c. 13
  b'4-> gis'8-. e'-. |   % c. 14
  a'16( fis' e' d') cis'8-. b-. |   % c. 15
  a4 r4 |   % c. 16
}

pianoDer = \fixed c' { \clef treble \global
  cis4 d4 |   % c. 1
  e2 |   % c. 2
  d2 |   % c. 3
  gis,2 |   % c. 4
  e4 fis4 |   % c. 5
  cis2 |   % c. 6
  a,4 gis,4 |   % c. 7
  gis,2 |   % c. 8
  cis4 d4 |   % c. 9
  e2 |   % c. 10
  d2 |   % c. 11
  gis,2 |   % c. 12
  e4 cis4 |   % c. 13
  gis,2 |   % c. 14
  cis4 b,4 |   % c. 15
  cis4 r4 |   % c. 16
}

pianoIzq = \fixed c { \clef bass \global
  a,4 gis,4 |   % c. 1
  a,4 cis4 |   % c. 2
  d4 b,4 |   % c. 3
  e4 e,4 |   % c. 4
  cis4 d4 |   % c. 5
  a,2 |   % c. 6
  d4 e4 |   % c. 7
  e,4 r4 |   % c. 8
  a,4 gis,4 |   % c. 9
  a,4 cis4 |   % c. 10
  d4 b,4 |   % c. 11
  e4 e,4 |   % c. 12
  cis4 fis4 |   % c. 13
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
