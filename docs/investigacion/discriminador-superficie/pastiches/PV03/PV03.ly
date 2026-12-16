\version "2.24.4"
% Pieza PV03: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 4/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 72
  a8\p( bes8  |  % c. 0
  c'4. d'8 c'4 a8 f8)  |  % c. 1
  g4( bes8 a8 g8 e8 f8 g8)  |  % c. 2
  c'4( a8 ees8 d4.) g8(  |  % c. 3
  c'4. g8 e8 f8 g4  |  % c. 4
  gis4) a8( f8 e8 g8 cis8 e8)  |  % c. 5
  a4 c'8 a8 g4 bes8 g8  |  % c. 6
  a8( c'8 bes4 a8 g8 bes8 g8  |  % c. 7
  f2) c8( f8 a8 bes8  |  % c. 8
  c'4. bes8 a8 c'8 a8 f8)  |  % c. 9
  g4( c'8 bes8 g8 e8 f8 g8)  |  % c. 10
  a8\<( c'8 a8 ees8 d4.) g8(\!  |  % c. 11
  e8 g8 c'4 g8 e8 g4  |  % c. 12
  gis4) a8(\> f8 bes8 g8 cis8 e8)\!  |  % c. 13
  f8 a8 c'8 a8 g4 bes8 g8  |  % c. 14
  a8( f8 bes4 a8 g8 bes8 g8  |  % c. 15
  a4.\pp g8 f2)  |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 c8  |  % c. 0
  f,4 a8 c'8 f4 c4  |  % c. 1
  c4 e8 g8 bes4 g8 bes,8  |  % c. 2
  a,4 c8 f8 d4 g8 d8  |  % c. 3
  b,4 e8 g8 b,4 e4  |  % c. 4
  c4 d8 f8 c8 bes,8 a,8 g,8  |  % c. 5
  f,4 a,8 c8 e4 g8 c8  |  % c. 6
  f4 g4 d8 bes,8 e8 c8  |  % c. 7
  f,4 c8 f8 a4 c4  |  % c. 8
  f,8 c8 a8 c8 f4 c4  |  % c. 9
  c4 g8 e8 c4 g8 bes,8  |  % c. 10
  a,4 c8 f8 d4 g8 d8  |  % c. 11
  b,4 e8 g8 b,4 e4  |  % c. 12
  c4 d8 f8 c8 bes,8 a,8 g,8  |  % c. 13
  f,4 a,8 c8 e4 g8 c8  |  % c. 14
  f4 g4 d8 bes,8 e8 c8  |  % c. 15
  f,8 c8 f8 a8 f,2  |  % c. 16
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
