\version "2.24.4"
% Pieza AC24. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 252
  ees'8 f'8 |  % c. 0
  g'8 ees'8 f'8 d'8 ees'8 c'8 d'8 b8 |  % c. 1
  c'8 b8 c'8 d'8 ees'8 e'8 f'8 fis'8 |  % c. 2
  g'4 g'4 g'4 g'4 |  % c. 3
  g'2. ees'8 f'8 |  % c. 4
  g'8 ees'8 f'8 d'8 ees'8 c'8 d'8 b8 |  % c. 5
  c'8 b8 c'8 d'8 e'8 fis'8 g'8 a'8 |  % c. 6
  bes'4 cis4 d4 d4 |  % c. 7
  g,2. ees'8 f'8 |  % c. 8
  g'8 ees'8 f'8 d'8 ees'8 c'8 d'8 b8 |  % c. 9
  c'8 b8 c'8 d'8 ees'8 e'8 f'8 fis'8 |  % c. 10
  g'4 g'4 g'4 g'4 |  % c. 11
  g'2. ees'8 f'8 |  % c. 12
  g'8 ees'8 f'8 d'8 ees'8 c'8 d'8 b8 |  % c. 13
  c'8 b8 c'8 d'8 e'8 fis'8 g'8 a'8 |  % c. 14
  bes'4 cis4 d4 d4 |  % c. 15
  g,2. g'8 aes'8 |  % c. 16
  bes'4 e'4 f'4 aes'4 |  % c. 17
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  r4 |  % c. 0
  g1 |  % c. 1
  ees2 c'2 |  % c. 2
  c'2 b2 |  % c. 3
  f2. r4 |  % c. 4
  ees4 g2. |  % c. 5
  ees2 g2 |  % c. 6
  <g cis'>4 r4 r2 |  % c. 7
  r2. r4 |  % c. 8
  g8 g g g g g g g |  % c. 9
  ees8 ees ees ees c' c' c' c' |  % c. 10
  c'8 c' c' c' b b b b |  % c. 11
  f8 f f f f f r4 |  % c. 12
  ees8 ees g g g g g g |  % c. 13
  ees8 ees ees ees g g g g |  % c. 14
  <g cis'>4 r4 r2 |  % c. 15
  r2. r4 |  % c. 16
  e2 c'2 |  % c. 17
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  r4 |  % c. 0
  g8 g g g g g g g |  % c. 1
  g8 g g g g g c' c' |  % c. 2
  ees'8 ees' ees' ees' d' d' d' d' |  % c. 3
  b8 b b b b b r4 |  % c. 4
  g8 g g g g g g g |  % c. 5
  g8 g c' c' c' c' c' c' |  % c. 6
  bes4 cis4 d4 d4 |  % c. 7
  d2. r4 |  % c. 8
  g8 g g g g g g g |  % c. 9
  c'8 c' c' c' c' c' c' c' |  % c. 10
  ees'8 ees' ees' ees' d' d' d' d' |  % c. 11
  b8 b b b b b r4 |  % c. 12
  g8 g g g g g g g |  % c. 13
  g8 g c' c' c' c' c' c' |  % c. 14
  bes4 cis4 d4 d4 |  % c. 15
  d2. r4 |  % c. 16
  g8 g g g aes aes aes aes |  % c. 17
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c4 b,4 c4 g,4 |  % c. 1
  c2 bes,4 aes,4 |  % c. 2
  g,4 g4 g,4 g4 |  % c. 3
  g,4 g4 g,4 r4 |  % c. 4
  c4 b,4 c4 g,4 |  % c. 5
  c4 g,4 c4 a,4 |  % c. 6
  e,4 cis,4 d,4 d,4 |  % c. 7
  g,2. r4 |  % c. 8
  c8 c b, b, c c g, g, |  % c. 9
  aes,8 aes, aes, aes, bes, bes, aes, aes, |  % c. 10
  g,8 g g, g g, g g, g |  % c. 11
  g,8 g g, g g, g r4 |  % c. 12
  c8 c b, b, c c g, g, |  % c. 13
  c8 c g, g, c c a, a, |  % c. 14
  e,4 cis,4 d,4 d,4 |  % c. 15
  g,2. r4 |  % c. 16
  c8 c bes, bes, aes, aes, f, f, |  % c. 17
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
