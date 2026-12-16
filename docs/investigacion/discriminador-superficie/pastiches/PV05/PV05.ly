\version "2.24.4"
% Pieza PV05: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio" 4 = 56
  c'8.(\p a16) bes16( g16 d'16 bes16) a8( f'8) |  % c. 1
  f'8.( g'16) a'16( f'16 c'16 a16) c'16( d'16 e'16 c'16) |  % c. 2
  f'8.( d'16) bes16( d'16 g'16 d'16) f'8( d'8) |  % c. 3
  e'8.( f'16) g'16( e'16 c'16 g16) a8( c'8) |  % c. 4
  g'4~ g'16 e'16( c'16 bes16) a16( g16) c'16( e'16) |  % c. 5
  a'8.( g'16) f'16( a'16 d'16 f'16) b8( d'8) |  % c. 6
  e'8.( g'16) f'16( c'16 a16 c'16) b8( d'8) |  % c. 7
  c'8.( e'16) g'16( bes16 a16 g16) g8.(\trill f16) |  % c. 8
  a8\cresc c'16( f'16) a'8.( g'16) f'16( c'16 a16 c'16) |  % c. 9
  f'8.( d'16) bes16( d'16 f'16 bes16) a16( c'16 f'16 a'16) |  % c. 10
  bes'8.( a'16) g'16( e'16 c'16 e'16) f'16( d'16 bes16 d'16) |  % c. 11
  c'8.(\p e'16) g'16( e'16 c'16 g16) a16( c'16 f'16 d'16) |  % c. 12
  e'8.( f'16) g'16( e'16 c'16 g'16) f'8( a8) |  % c. 13
  bes8.( g16) e16( g16 c'16 e'16) g'8( e'8) |  % c. 14
  c'8.( e'16) f'16( a'16 d'16 f'16) d'16( bes16 g'16 f'16) |  % c. 15
  g'8.(\trill f'32 g'32) e'16( c'16 d'16 e'16) f'4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f4\p f4 f4 |  % c. 1
  f4 c4 a,4 |  % c. 2
  bes,4 bes,8 d8 bes,4 |  % c. 3
  bes,4 c8 bes,8 a,4 |  % c. 4
  e4 c8 bes,8 g,8 c8 |  % c. 5
  f4 f8 a8 g4 |  % c. 6
  a4 f4 g8 g,8 |  % c. 7
  c4 e8 g8 bes4 |  % c. 8
  a,4 c4 a,4 |  % c. 9
  bes,4 d4 a,4 |  % c. 10
  g,4 g8 g,8 bes,4 |  % c. 11
  c4 e8 g8 d4 |  % c. 12
  c4 e4 f4 |  % c. 13
  c4 bes,4 g,4 |  % c. 14
  c4 d4 bes,4 |  % c. 15
  bes,8 c8 bes,8 g,8 a,4 |  % c. 16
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
