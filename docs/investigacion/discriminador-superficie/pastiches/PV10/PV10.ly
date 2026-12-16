\version "2.24.4"
% Pieza PV10: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \minor
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 168
  g4\p bes8( a) bes4 |  % c. 1
  d'2 c'8( bes) |  % c. 2
  a4-. es'4-. c'4-. |  % c. 3
  bes4 d'8( c') bes4 |  % c. 4
  c'4\cresc es'4 fis'4 |  % c. 5
  g'2\f d'4 |  % c. 6
  e'8(\p c') a4 d'4 |  % c. 7
  c'4 e'8( c') bes4 |  % c. 8
  a4 cis'8( a) bes4 |  % c. 9
  a4\cresc cis'8( a) c'4 |  % c. 10
  fis'4\f a8( d') c'4 |  % c. 11
  d'4 c'8( bes) a4 |  % c. 12
  g4\p a8( c') es'4 |  % c. 13
  es'4 d'8( c') bes4 |  % c. 14
  d'8(\cresc f') es'( c') bes4 |  % c. 15
  a2\f r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  g,2 d4 |  % c. 1
  g,2 bes,4 |  % c. 2
  fis,2 a,4 |  % c. 3
  g,2 d4 |  % c. 4
  fis,2 a,4 |  % c. 5
  g,2 d4 |  % c. 6
  a,2 bes,4 |  % c. 7
  a,2 g,4 |  % c. 8
  fis,2 g,4 |  % c. 9
  fis,2 es,4 |  % c. 10
  d,2 es,4 |  % c. 11
  d,2 c4 |  % c. 12
  bes,4 a,2 |  % c. 13
  bes,2 d4 |  % c. 14
  bes,4 es4 e4 |  % c. 15
  f2 r4 |  % c. 16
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
