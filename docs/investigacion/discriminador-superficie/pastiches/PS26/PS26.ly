\version "2.24.4"
% Pieza PS26: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio" 4 = 50
  d'8.\p( c'32 b32) e'8.( g16) |  % c. 1
  a8( c'16. e'32) e'8( d'16 c'16) |  % c. 2
  b8.( d'16) c'16.( a32) fis16( a16) |  % c. 3
  g8( b16. d'32) g'8( fis'16 d'16) |  % c. 4
  e'8.( g'16) g'16.( e'32) c'16( e'16) |  % c. 5
  d'8.( b16) g16( b16 d'16 g'16) |  % c. 6
  a'8.\<( fis'16) g'8( b16 d'16) |  % c. 7
  g'16.( e'32) cis'16( e'16) b'8.( a'16) |  % c. 8
  g'8\p( e'16 cis'16) d'8( fis'16 a'16) |  % c. 9
  g'8.( e'16) b8( d'16 f'16) |  % c. 10
  e'8( a'16 g'16) e'8.\trill( d'32 e'32) |  % c. 11
  d'8 r8 r4 |  % c. 12
  r4 r8 a8\p( |  % c. 13
  d'8.) fis'16( a'8 fis'16 d'16) |  % c. 14
  g'8.( e'16) cis'8( e'16 g'16) |  % c. 15
  fis'8.( d'16) d'16( cis'16 d'16 dis'16) |  % c. 16
  e'8 r8 r8 b16( e'16) |  % c. 17
  g'8.( e'16) cis'8 r8 |  % c. 18
  r8 a'16( fis'16) d'8( c'8) |  % c. 19
  b8.( e'16) e'16( gis'16 b16 d'16) |  % c. 20
  fis'8.( a'16) a'16( fis'16 d'16 fis'16) |  % c. 21
  g'8.( e'16) e'8.\trill( d'32 e'32) |  % c. 22
  d'8.\pp( fis'16) dis'8.( cis'16) |  % c. 23
  d'8( fis'16 a'16) fis'8.( e'16) |  % c. 24
  d'4 r4 |  % c. 25
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  g,8\p d8 e,8 b,8 |  % c. 1
  c8 e8 a,8 e8 |  % c. 2
  d8 b,8 d8 c8 |  % c. 3
  b,8 d8 g,8 b,8 |  % c. 4
  g,8 e8 c8 e8 |  % c. 5
  g,8 b,8 d32( c32 b,32 a,32) g,8 |  % c. 6
  a,8 d8 b,8 d8 |  % c. 7
  cis8 e8 dis8 fis8 |  % c. 8
  e8 g8 fis8 d8 |  % c. 9
  g8 e8 gis8 d8 |  % c. 10
  a,8 cis8 e8 g8 |  % c. 11
  d8 a32( fis32 d32 fis32) a8 fis8 |  % c. 12
  e8 a32( g32 e32 cis32) a,8 e8 |  % c. 13
  d8 a8 fis8 a8 |  % c. 14
  e8 a8 g8 a8 |  % c. 15
  d8 a8 fis8 a8 |  % c. 16
  g8 e8 b32( a32 g32 fis32) e8 |  % c. 17
  a,8 cis8 e8 g8 |  % c. 18
  fis8 a8 d8 a8 |  % c. 19
  g8 b8 e8 gis8 |  % c. 20
  a,8 d8 a,8 fis8 |  % c. 21
  a,8 e8 g8 cis8 |  % c. 22
  d8 a8 ais,8 dis8 |  % c. 23
  d8 a,8 d8 a,8 |  % c. 24
  d8 a,8 d,4 |  % c. 25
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
