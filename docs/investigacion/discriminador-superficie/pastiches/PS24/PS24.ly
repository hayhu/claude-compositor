\version "2.24.4"
% Pieza PS24: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Moderato semplice" 4 = 72
  e8.\p( fis16 e8 b,8 cis8 e8) |  % c. 1
  gis8.( a16 b4 cis'8 a8) |  % c. 2
  cis'8.( e'16 fis'8 e'8 d'8 cis'8) |  % c. 3
  b8.( cis'16 dis'8 a8 gis4) |  % c. 4
  e'8.( fis'16 e'8 b8 cis'8 e'8) |  % c. 5
  e'8.( dis'16 e'8 b8 cis'8 a8) |  % c. 6
  cis'8\<( a8 b8 e'8 dis'8 fis'8) |  % c. 7
  e'8.( dis'16 e'8 fis'8 dis'16 e'16 fis'8) |  % c. 8
  gis'4.\mf( fis'16 e'16 dis'8 e'8) |  % c. 9
  c'8.\>( a16 dis'8 fis'8 e'8 b8) |  % c. 10
  e'8.\p( dis'16 e'8 c'8 b8 g8) |  % c. 11
  gis8.( a16 cis'8 e'8 b4) |  % c. 12
  e'8.( fis'16 e'8 c'8 b16 a16 g8) |  % c. 13
  gis8.( a16 cis'8 b16 a16 gis8 b8) |  % c. 14
  e'8.\<( dis'16 cis'8 e'8 dis'8 bis8) |  % c. 15
  cis'8.\mp( bis16 gis8 bis8 dis'8 fis'8) |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,8\p e8 d4 cis4 |  % c. 1
  b,8 e8 gis8 e8 a,4 |  % c. 2
  a,8 e8 ais,4 b,8 fis8 |  % c. 3
  b,8 d8 b,8 fis8 e4 |  % c. 4
  a,8 e8 d8 e8 cis4 |  % c. 5
  b,8 gis8 e8 gis8 a,4 |  % c. 6
  a,8 cis8 b,8 gis8 a,8 dis8 |  % c. 7
  gis,8 b,8 e8 b,8 a,8 dis8 |  % c. 8
  gis,8 e8 b8 e8 gis4 |  % c. 9
  fis,4 b,8 dis8 e8 gis8 |  % c. 10
  e,8 b,8 e8 a8 c4 |  % c. 11
  a,8 e8 gis8 cis8 e4 |  % c. 12
  e,8 gis,8 e8 a8 c8 e8 |  % c. 13
  a,8 e8 gis8 e8 e,4 |  % c. 14
  cis8 gis8 e8 gis8 gis,4 |  % c. 15
  eis,8 gis,8 bis,8 gis8 gis,4 |  % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "bajo" \with { midiInstrument = "acoustic grand" } \bajo
  >>
  \layout { }
  \midi { }
}
