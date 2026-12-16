\version "2.24.4"
% Pieza PS22: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \minor
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio" 4 = 50
  g4\p bes4.( as16 g16)  |  % c. 1
  f4 as4.( g16 f16)  |  % c. 2
  es4 bes4( c'4)  |  % c. 3
  d4( f4) bes8.( as16)  |  % c. 4
  g2( bes4)  |  % c. 5
  as2( d4)  |  % c. 6
  es4.( f16 g16) c'4  |  % c. 7
  bes4( as4 f4)  |  % c. 8
  g8.(\mf bes16) des'2~  |  % c. 9
  des'4( c'4) bes8.( g16)  |  % c. 10
  as2( d4)  |  % c. 11
  es4.( d16 c16) g4  |  % c. 12
  bes,4\p es4.( f16 g16)  |  % c. 13
  c'4( bes8. as16) g4  |  % c. 14
  c'4 f4.\trill( es16 f16)  |  % c. 15
  es2.  |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  es4\p g4 es4  |  % c. 1
  d4 bes,4 f,4  |  % c. 2
  g,4 es,4 as,4  |  % c. 3
  bes,4 as,4 f,4  |  % c. 4
  es4 bes,4 g,4  |  % c. 5
  bes,4 d4 as,4  |  % c. 6
  g,8 bes,8 es4 as,4  |  % c. 7
  bes,8 c8 d8 bes,8 as,4  |  % c. 8
  g,4\mf bes,4 es4  |  % c. 9
  as,4 as,8 f,8 c4  |  % c. 10
  f,4 d4 bes,4  |  % c. 11
  c4 es4 bes,4  |  % c. 12
  g,4\p bes,4 es4  |  % c. 13
  as,4 c4 es4  |  % c. 14
  as,4 bes,2  |  % c. 15
  es,2.  |  % c. 16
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
