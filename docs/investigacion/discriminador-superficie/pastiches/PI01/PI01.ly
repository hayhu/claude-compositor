\version "2.24.4"
% Pieza PI01: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \minor
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 138
  g4\p |  % c. 0
  c'2 d'4 |  % c. 1
  es'2 es'4 |  % c. 2
  g'2 d'4 |  % c. 3
  es'4( d'2) |  % c. 4
  f'2\< e'4 |  % c. 5
  f'4\! as'2\sf |  % c. 6
  g'2\p f'4 |  % c. 7
  es'4 r4 g4 |  % c. 8
  c'2\f d'4 |  % c. 9
  es'2 es'4 |  % c. 10
  g'2 d'4 |  % c. 11
  es'4( d'2) |  % c. 12
  f'2\p e'4 |  % c. 13
  f'2 d'4 |  % c. 14
  c'2( b4) |  % c. 15
  c'2. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c4 g,4 bes,4 |  % c. 1
  es4 bes,4 c4 |  % c. 2
  g,2 c4 |  % c. 3
  a,4 bes,2 |  % c. 4
  f,4 as,4 g,4 |  % c. 5
  as,4 f,4 d,4 |  % c. 6
  g,2 g,4 |  % c. 7
  c2 es4 |  % c. 8
  c4 g,4 bes,4 |  % c. 9
  es4 bes,4 c4 |  % c. 10
  g,2 c4 |  % c. 11
  a,4 bes,2 |  % c. 12
  f,4 as,4 g,4 |  % c. 13
  as,4 f,2 |  % c. 14
  g,2 g,4 |  % c. 15
  c,2. |  % c. 16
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
