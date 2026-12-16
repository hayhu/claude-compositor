\version "2.24.4"
% Pieza PS05: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \major
  \time 2/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro con brio" 4 = 160
  d'8\f |  % c. 0
  g'8 fis'16 g'16 d'8 b8 |  % c. 1
  c'16 b16 c'16 d'16 c'8 a8 |  % c. 2
  b16 d'16 g'16 a'16 g'8 d'8 |  % c. 3
  e'16 d'16 c'16 b16 a16 c'16 fis'16 a'16 |  % c. 4
  g'8 d'16 g'16 e'8 g'8 |  % c. 5
  b'8.\f g'16 d'8 g'8 |  % c. 6
  fis'16 g'16 fis'16 e'16 d'8 b8 |  % c. 7
  g'16 fis'16 g'16 d'16 b8 g'8 |  % c. 8
  e'8 ais8 a8 c'8 |  % c. 9
  b8 e'8 g'8 e'8 |  % c. 10
  fis'16 d'16 c'16 a16 b16 dis'16 fis'16 a'16 |  % c. 11
  g'8 d'8 b8 d'8 |  % c. 12
  g'8\p fis'16 g'16 d'8 b8 |  % c. 13
  c'16 b16 a16 b16 c'16 a16 fis16 a16 |  % c. 14
  g8 b16 d'16 g'8 d'8 |  % c. 15
  e'16 d'16 c'16 b16 a16 c'16 fis'16 a'16 |  % c. 16
  g'8\f d'8 b8 g'8 |  % c. 17
  e'16 g'16 e'16 c'16 g8 c'8 |  % c. 18
  a'16 g'16 e'16 c'16 e'8 g'8 |  % c. 19
  g'16 fis'16 g'16 d'16 b8 d'8 |  % c. 20
  g16 a16 b16 c'16 d'16 e'16 fis'16 g'16 |  % c. 21
  a'8 fis'16 d'16 a8 d'8 |  % c. 22
  g'8 e'16 c'16 g8 c'8 |  % c. 23
  fis'16 a'16 fis'16 d'16 a4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  g,8 r8 b,8 r8 |  % c. 1
  g,8 r8 fis,8 r8 |  % c. 2
  g,8 r8 b,8 r8 |  % c. 3
  g,8 r8 fis,4 |  % c. 4
  g,8 b,8 c8 e8 |  % c. 5
  g,8 d8 b,8 d8 |  % c. 6
  b,8 d8 fis8 d8 |  % c. 7
  d8 r8 d8 r8 |  % c. 8
  fis,8 r8 d8 r8 |  % c. 9
  b,8 g8 e8 g8 |  % c. 10
  d8 r8 b,8 r8 |  % c. 11
  g,8 r8 g8 r8 |  % c. 12
  g,8 r8 b,8 r8 |  % c. 13
  g,8 r8 fis,8 r8 |  % c. 14
  g,8 r8 b,8 r8 |  % c. 15
  g,8 r8 fis,8 c8 |  % c. 16
  g,8 b,8 d8 b,8 |  % c. 17
  g,8 r8 g,8 r8 |  % c. 18
  g,8 e8 c8 e8 |  % c. 19
  g,8 b,8 d8 b,8 |  % c. 20
  g,8 r8 b,8 r8 |  % c. 21
  a,8 r8 a,8 r8 |  % c. 22
  c8 r8 e8 r8 |  % c. 23
  a,8 r8 a,4 |  % c. 24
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
