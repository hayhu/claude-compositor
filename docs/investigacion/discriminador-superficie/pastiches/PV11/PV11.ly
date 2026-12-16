\version "2.24.4"
% Pieza PV11: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \major
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 104
  c'4\p( d'8 c'4 g8) |  % c. 1
  e'4( d'8 c' b c') |  % c. 2
  g4( a8 g4 f8) |  % c. 3
  e8( f e g4.) |  % c. 4
  c'4( d'8 c'4 g8) |  % c. 5
  a8\<( b c' d'4 c'8) |  % c. 6
  b8( c' d' c' b a)\! |  % c. 7
  g4( f8 e4 g8) |  % c. 8
  c'8( b a g4 e8) |  % c. 9
  fis8\mf( a c' d'4 c'8) |  % c. 10
  d'8( c' b c'4 g8) |  % c. 11
  fis8( a d' c'4 a8) |  % c. 12
  b8( g b c'4 g8) |  % c. 13
  a8\>( fis a c'4 d'8) |  % c. 14
  b8( a g e4 g8)\! |  % c. 15
  d'8\p( c' a fis4.)\fermata |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  c4. g,4. |  % c. 1
  c4. g8 e g |  % c. 2
  c4. g,4. |  % c. 3
  c4. e8 g c' |  % c. 4
  c4. g,4. |  % c. 5
  c4. g8 e g |  % c. 6
  c4. g,4. |  % c. 7
  c4. e8 g c' |  % c. 8
  c4. g,4. |  % c. 9
  d4. a8 fis a |  % c. 10
  g,4. c4. |  % c. 11
  d4. fis,4. |  % c. 12
  g,4. c4. |  % c. 13
  d4. a8 fis c |  % c. 14
  g,8 d g c4. |  % c. 15
  d4. a,8 c fis |  % c. 16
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
