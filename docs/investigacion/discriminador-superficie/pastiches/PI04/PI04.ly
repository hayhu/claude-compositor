\version "2.24.4"
% Pieza PI04: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \minor
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante con moto quasi Allegretto" 4 = 68
  b4\p b8 b4( c'8) |  % c. 1
  d'4( c'8) b4( gis8) |  % c. 2
  c'4( a8) b4 r8 |  % c. 3
  e4 e'8 e'4( d'8) |  % c. 4
  c'4( b8) a4( g8) |  % c. 5
  f4.( d'4) r8 |  % c. 6
  b4 b8 b4( c'8) |  % c. 7
  d'4( c'8) b4( gis8) |  % c. 8
  c'4( a8) b4 r8 |  % c. 9
  e4 e'8 e'4( d'8) |  % c. 10
  c'4( b8) a4( g8) |  % c. 11
  d'4.( a4) r8 |  % c. 12
  g4\< g8 g4( bes8) |  % c. 13
  a4( c'8) cis'4( e'8) |  % c. 14
  f'4( e'8) d'4( cis'8) |  % c. 15
  e'4\>( d'8) cis'4\! r8 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  e,4.\p b,4 gis,8 |  % c. 1
  e,4. d4 b,8 |  % c. 2
  e,4 a,8 e,4 gis,8 |  % c. 3
  e,4 gis,8 b,4 d8 |  % c. 4
  a,4 e8 g4 e8 |  % c. 5
  d4 aes,8 f,4 d,8 |  % c. 6
  e,4. b,4 gis,8 |  % c. 7
  e,4. d4 b,8 |  % c. 8
  e,4 a,8 e,4 gis,8 |  % c. 9
  e,4 gis,8 b,4 d8 |  % c. 10
  a,4 e8 g4 e8 |  % c. 11
  f,4 a,8 d4 a,8 |  % c. 12
  c4\< e8 bes4 g8 |  % c. 13
  f4 c8 a,4 cis8 |  % c. 14
  d4 a,8 f4 a,8 |  % c. 15
  a,4\> e8 a,4\! r8 |  % c. 16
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
