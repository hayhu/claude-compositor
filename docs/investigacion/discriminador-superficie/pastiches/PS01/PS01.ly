\version "2.24.4"
% Pieza PS01: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key fis \minor
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto tranquillo" 4 = 78
  cis'4\p( a8 gis4.) |  % c. 1
  fis4. r4. |  % c. 2
  r4. r4 cis'8 |  % c. 3
  gis'4( eis'8 cis'4 b8) |  % c. 4
  a4.~ a8( cis' fis') |  % c. 5
  fis'4( gis'8 eis'4 gis'8) |  % c. 6
  a'4.~ a'8( gis' fis') |  % c. 7
  d'4( cis'8 a4.) |  % c. 8
  b4( a8 fis4 a8) |  % c. 9
  cis'4( e'8 d'4 cis'8) |  % c. 10
  b4( eis8 gis4) r8 |  % c. 11
  r4 gis8( cis'4 b8) |  % c. 12
  a4( cis'8 fis'4 e'8) |  % c. 13
  d'4( cis'8 b4 gis8) |  % c. 14
  fis'4.~ fis'8( e' cis') |  % c. 15
  d'4( cis'8 b4 a8) |  % c. 16
  fis4( a8 cis'4 d'8) |  % c. 17
  cis'4( b8 gis4 eis8) |  % c. 18
  fis4.~ fis4 r8 |  % c. 19
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  fis,8 cis a cis, gis, eis |  % c. 1
  fis,8 cis a cis, gis, eis |  % c. 2
  fis,8 cis a cis' a cis |  % c. 3
  cis,8 gis, eis gis b eis |  % c. 4
  fis,8 cis a cis' a cis |  % c. 5
  fis,8 cis a cis, gis, eis |  % c. 6
  fis,8 cis a cis' a cis |  % c. 7
  fis,8 cis fis a fis cis |  % c. 8
  fis,8 cis a cis' a cis |  % c. 9
  fis,8 cis a fis cis a, |  % c. 10
  cis,8 gis, eis gis b eis |  % c. 11
  cis,8 eis gis b gis eis |  % c. 12
  fis,8 cis a cis' a cis |  % c. 13
  fis,8 cis a cis, gis, eis |  % c. 14
  fis,8 cis a cis' a cis |  % c. 15
  fis,8 cis fis a fis cis |  % c. 16
  fis,8 cis a fis cis a, |  % c. 17
  cis,8 gis, eis gis b eis |  % c. 18
  fis,8 cis a fis4. |  % c. 19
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
