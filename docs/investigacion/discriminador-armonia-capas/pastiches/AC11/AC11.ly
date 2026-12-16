\version "2.24.4"
% Pieza AC11. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 132
  g'4 d'4 r4 |  % c. 1
  d'4 b4 r4 |  % c. 2
  b4 c'4 cis'4 |  % c. 3
  d'4 dis'4 e'4 |  % c. 4
  a4 ais4 b4 |  % c. 5
  c'4 cis'4 d'4 |  % c. 6
  g2.~ |  % c. 7
  g4 c'4 b4~ |  % c. 8
  b8 a8 e'8 c'8 b8 a8 |  % c. 9
  g8 fis8 d'8 b8 c'8 a8 |  % c. 10
  fis'8 g'8 d'4 r4 |  % c. 11
  cis'8 d'8 b4 r4 |  % c. 12
  r2. |  % c. 13
  g'2~ g'8 a'16 g'16 |  % c. 14
  fis'4 r2 |  % c. 15
  f'2~ f'8 g'16 f'16 |  % c. 16
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  b4 b4 r4 |  % c. 1
  g4 g4 r4 |  % c. 2
  g4 g4 a4 |  % c. 3
  a4 a4 g4 |  % c. 4
  e4 e4 g4 |  % c. 5
  g4 g4 fis4 |  % c. 6
  d2. |  % c. 7
  d4 e4 d4 |  % c. 8
  e4 e4 fis4 |  % c. 9
  e4 g4 fis4 |  % c. 10
  g4 g4 r4 |  % c. 11
  d4 d4 r4 |  % c. 12
  b4 fis8( a8) cis'8( dis'8) |  % c. 13
  e'4 b4 b4 |  % c. 14
  b4 b4 b4 |  % c. 15
  b4 b4 b4 |  % c. 16
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  d'4 d'4 r4 |  % c. 1
  d'4 d'4 r4 |  % c. 2
  d'4 e'4 e'4 |  % c. 3
  d'4 b4 b4 |  % c. 4
  c'4 g4 g4 |  % c. 5
  c'4 a4 c'4 |  % c. 6
  b2. |  % c. 7
  g4 g4 g4 |  % c. 8
  c'4 a4 c'4 |  % c. 9
  b4 b4 a4 |  % c. 10
  b4 b4 r4 |  % c. 11
  g4 g4 r4 |  % c. 12
  r4 fis4 a4 |  % c. 13
  g4 g4 g4 |  % c. 14
  a4 b8( a8) fis8( a8) |  % c. 15
  g4 g4 g4 |  % c. 16
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  g,4 g,4 r4 |  % c. 1
  b,4 b,4 r4 |  % c. 2
  g,2. |  % c. 3
  fis,4 fis,4 e,4 |  % c. 4
  c4 cis4 d4 |  % c. 5
  e4 e4 d4 |  % c. 6
  g,4 a,4 ais,4 |  % c. 7
  b,4 c4 d4 |  % c. 8
  c4 c4 d4 |  % c. 9
  e4 d4 d4 |  % c. 10
  g,4 g,4 r4 |  % c. 11
  b,4 b,4 r4 |  % c. 12
  b,4 r4 r4 |  % c. 13
  e,4 r4 r4 |  % c. 14
  dis,4 r4 r4 |  % c. 15
  d,4 r4 r4 |  % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "violin2" \with { midiInstrument = "violin" } \violinDos
    \new Staff = "viola" \with { midiInstrument = "viola" } \viola
    \new Staff = "cello" \with { midiInstrument = "cello" } \cello
  >>
  \layout { }
  \midi { }
}
