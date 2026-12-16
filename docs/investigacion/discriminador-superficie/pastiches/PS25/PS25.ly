\version "2.24.4"
% Pieza PS25: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante teneramente" 4 = 60
  e'4\p  |  % c. 0
  fis'4.( e'8\< d'8 fis'8  |  % c. 1
  a'2)\! g'8(\> fis'8  |  % c. 2
  e'4. d'8 cis'8 d'8)\!  |  % c. 3
  cis'4( b8 gis8 g4)  |  % c. 4
  fis4( a8 cis'8 e'8 d'8  |  % c. 5
  cis'8\< dis'8 fis'4.\> e'8  |  % c. 6
  d'4)\! r8 cis'8( b8 a8  |  % c. 7
  gis4. a8 b8 e'8)  |  % c. 8
  fis'4.( e'8 d'8 e'8  |  % c. 9
  fis'2\< g'8 fis'8  |  % c. 10
  f'4)\! r8 e'8(\p d'8 fis'8  |  % c. 11
  e'4 b8 d'8 g'4)  |  % c. 12
  fis'4( e'8 cis'8 a8 cis'8  |  % c. 13
  b4\< fis'4.\> e'8  |  % c. 14
  d'4)\! c'8( e'8 dis'8 b8  |  % c. 15
  cis'4\pp b4) bis4\fermata  |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,8( e8)  |  % c. 0
  a,8( d8 fis8 a8 d'4)  |  % c. 1
  a,8( d8 fis8 d'8 a4)  |  % c. 2
  d8( gis8 cis8 e8 b,8 fis8)  |  % c. 3
  e8( gis8 e,8 b,8 e8 b8)  |  % c. 4
  fis,8( cis8 fis8 a8 e4)  |  % c. 5
  dis8( fis8 a8 b8 a4)  |  % c. 6
  gis8( d8 a4 b,8 fis8)  |  % c. 7
  e,8( b,8 e8 b,8 gis4)  |  % c. 8
  a,8( d8 fis8 a8 d'4)  |  % c. 9
  a,8( fis8 a8 d'8 a4)  |  % c. 10
  d8( gis8 cis8 gis8 b,8 d8)  |  % c. 11
  e8( gis8 e,8 b,8 e8 b8)  |  % c. 12
  fis,8( cis8 fis8 a8 e4)  |  % c. 13
  dis8( fis8 a8 b8 a4)  |  % c. 14
  gis8( d8 a8 c8 b,8 fis8)  |  % c. 15
  e,8( cis8 e,8 b,8 e,4)\fermata  |  % c. 16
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
