\version "2.24.4"
% Pieza PI08: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key bes \major
  \time 3/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 72
  f8\p bes16. c'32 d'16 bes16 |  % c. 1
  g8 c'16. d'32 e'16 c'16 |  % c. 2
  c'8~ c'32 bes a g fis16 a16 |  % c. 3
  bes16 a16 g8 r8 |  % c. 4
  g8 es'16. d'32 c'16 bes16 |  % c. 5
  a8 f'16. es'32 d'16 c'16 |  % c. 6
  a8 f'16. es'32 d'16 c'16 |  % c. 7
  c'8~\< c'32 es' g' bes' c''16 d''16 |  % c. 8
  es''8\f d''16. c''32 a'16 f'16 |  % c. 9
  es'8 d'16. c'32 c'16 a16 |  % c. 10
  bes4\p r8 |  % c. 11
  f8 bes16. c'32 d'16 bes16 |  % c. 12
  f8 bes16. c'32 d'16 f'16 |  % c. 13
  es'8 d'16. c'32 g'16 es'16 |  % c. 14
  f'8 e'16. d'32 a'16 f'16 |  % c. 15
  d'8~ d'32 c' bes a bes16 f16 |  % c. 16
  d'16 c'16 bes8 r8 |  % c. 17
  c'8~ c'32 bes a g fis8 |  % c. 18
  g8 g'16. f'32 es'16 d'16 |  % c. 19
  e'8 bes'16. a'32 g'16 e'16 |  % c. 20
  f'8 a'16. g'32 f'16 d'16 |  % c. 21
  d'8 b'16. a'32 g'16 f'16 |  % c. 22
  e'8~ e'32 f' e' d' c'16 r16 |  % c. 23
  g8 c'16. d'32 e'16 c'16 |  % c. 24
  g8 c'16. d'32 e'16 g'16 |  % c. 25
  bes'4 r8 |  % c. 26
  a'8 f'16. e'32 d'16 a16 |  % c. 27
  c'8 f'16. g'32 a'16 f'16 |  % c. 28
  a'8 f'16. e'32 d'16 a16 |  % c. 29
  c'8 f'16. g'32 a'16 a'16 |  % c. 30
  g'8~ g'32 f' e' d' cis'8 |  % c. 31
  d'4 r8 |  % c. 32
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  bes,4 r8 |  % c. 1
  g,4 r8 |  % c. 2
  e,4 r8 |  % c. 3
  g,4 f,8 |  % c. 4
  es,4 r8 |  % c. 5
  a,4 r8 |  % c. 6
  a,8 r8 a,8 |  % c. 7
  c4 bes,8 |  % c. 8
  a,4 r8 |  % c. 9
  a,4 f,8 |  % c. 10
  bes,4 r8 |  % c. 11
  bes,8 r8 d8 |  % c. 12
  bes,8 r8 bes,8 |  % c. 13
  c4 r8 |  % c. 14
  d4 r8 |  % c. 15
  f,4 r8 |  % c. 16
  f,8 r8 f,8 |  % c. 17
  d4 r8 |  % c. 18
  g,4 r8 |  % c. 19
  c4 r8 |  % c. 20
  d4 r8 |  % c. 21
  g,4 r8 |  % c. 22
  c4 r8 |  % c. 23
  c8 r8 e8 |  % c. 24
  c4 r8 |  % c. 25
  e4 r8 |  % c. 26
  d4 r8 |  % c. 27
  f4 r8 |  % c. 28
  d4 r8 |  % c. 29
  f4 e8 |  % c. 30
  cis4 a,8 |  % c. 31
  bes,4 r8 |  % c. 32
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
