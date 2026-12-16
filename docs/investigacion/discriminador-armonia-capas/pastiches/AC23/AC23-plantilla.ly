\version "2.24.4"
% Pieza AC23. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key b \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante doloroso" 4 = 50
  fis,4 b,4 cis2 |  % c. 1
  fis,4 b,4 cis2 |  % c. 2
  d4 cis4 b,4 cis8 d8 |  % c. 3
  e4 d4 cis4. r8 |  % c. 4
  fis,4 b,4 cis2 |  % c. 5
  fis,4 b,4 cis2 |  % c. 6
  e4 d4 cis4 d8 e8 |  % c. 7
  ais,4 b,2 r4 |  % c. 8
  cis4 fis4 gis2 |  % c. 9
  cis4 fis4 gis2 |  % c. 10
  a4 gis4 fis4 gis8 a8 |  % c. 11
  b4 a4 gis4. r8 |  % c. 12
  cis4 fis4 gis2 |  % c. 13
  cis4 fis4 gis2 |  % c. 14
  b4 a4 gis4 a8 b8 |  % c. 15
  eis4 fis2~ fis8 r8 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
