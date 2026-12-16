\version "2.24.4"
% Pieza PI07: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio" 4 = 56
  c'4\p ~ c'16 bes16 d'16 bes16 a8. c'16 |  % c. 1
  c'4 ~ c'16 bes16 d'16 bes16 a16 c'16 d'16 e'16 |  % c. 2
  f'4 ~ f'16 d'16 g'16 f'16 d'8. f'16 |  % c. 3
  g'8. f'16 e'16( d'16 c'16 bes16) c'8 f'8 |  % c. 4
  g'4 ~ g'16 f'16 e'16 d'16 c'8 r16 c'16 |  % c. 5
  f'8.(\mf e'16) d'16 f'16 a'8 e'16( d'16) b16 d'16 |  % c. 6
  c'8.( e'16) a'8.( f'16) g'16 f'16 e'16 d'16 |  % c. 7
  e'8.( d'16) c'4 r8 c'8 |  % c. 8
  f'8.\mp\< g'16 a'16 g'16 f'16 e'16 f'8 c'8 |  % c. 9
  d'8. ees'16 f'16 ees'16 d'16 c'16 d'8. d'16 |  % c. 10
  bes'4\f ~ bes'16 a'16 g'16 e'16 f'8. d'16 |  % c. 11
  e'8.(\> f'16) g'8 e'8 f'16( e'16) d'16 c'16 |  % c. 12
  e'8.( f'16) g'8 e'8 a'16( g'16) f'16 c'16\! |  % c. 13
  g'8.\p e'16 c'16 bes16 g16 e16 c8 g,8 |  % c. 14
  g8.( c'16) f'8 d'16 f'16 g'16 f'16 e'16 d'16 |  % c. 15
  g'16 f'16 e'16 g'16 e'8.\trill( f'16) f'4\fermata |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f,4\p f,4 f,8 a,8 |  % c. 1
  f,4 f,4 f,8 c8 |  % c. 2
  bes,4 bes,4 bes,8 d8 |  % c. 3
  bes,4 g,8 e,8 a,4 |  % c. 4
  e,8 g,8 c4 g,4 |  % c. 5
  f,4\mf f,8 d,8 g,4 |  % c. 6
  a,4 f,4 g,4 |  % c. 7
  c4 e,8 g,8 c8 bes,8 |  % c. 8
  a,4\mp c8 a,8 f,8 a,8 |  % c. 9
  bes,4 d8 bes,8 a,4 |  % c. 10
  g,4\f g,4 bes,4 |  % c. 11
  c4 e8 c8 d4 |  % c. 12
  c4 e8 c8 f4 |  % c. 13
  c4\p g,4 c4 |  % c. 14
  c8 e8 d8 f8 bes,4 |  % c. 15
  bes,4 c4 a,4\fermata |  % c. 16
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
