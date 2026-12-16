\version "2.24.4"
% Pieza AC14. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro ma non tanto" 4 = 132
  g,4 |  % c. 0
  c2~ c8 c8 ees8 d8 |  % c. 1
  d2 c4 c4 |  % c. 2
  f2~ f8 f8 aes8 g8 |  % c. 3
  g2 f4 f4 |  % c. 4
  f8 d'8 d'2 c'4 |  % c. 5
  b8 f'8 f'2 ees'4 |  % c. 6
  ees'8 d'8 c'2 b4 |  % c. 7
  c'4. d'8 ees'4 r8 c'8 |  % c. 8
  b8 aes'8 aes'2 g'4 |  % c. 9
  f'8 f''8 f''2 ees''4 |  % c. 10
  ees''4 d''4. d''8 f''8 d''8 |  % c. 11
  d''4 c''2 b'4 |  % c. 12
  c''4 r2. |  % c. 13
  r2. c''4 |  % c. 14
  r1 |  % c. 15
  r2. b'4 |  % c. 16
  g'8 g''8 g''2 f''4 |  % c. 17
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  r4 |  % c. 0
  r1 |  % c. 1
  r2 g,2 |  % c. 2
  c1 |  % c. 3
  b,2 d2 |  % c. 4
  d4 f2 ees4 |  % c. 5
  f4 aes4 g2 |  % c. 6
  d4 ees2 d4 |  % c. 7
  ees2 g4 r4 |  % c. 8
  d4 b2 c'4 |  % c. 9
  c'4 c''2 c''4 |  % c. 10
  c''4 aes'2. |  % c. 11
  a'4 g'2 f'4 |  % c. 12
  ees'4 r2. |  % c. 13
  r4 aes4 r4 aes4 |  % c. 14
  r4 <d g>4 r4 <d g>4 |  % c. 15
  r4 g4 aes4 g4 |  % c. 16
  d'4 b'2 b'4 |  % c. 17
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  r4 |  % c. 0
  c8 g8 ees8 g8 c8 g8 ees8 g8 |  % c. 1
  d8 g8 f8 g8 ees8 g8 c8 g8 |  % c. 2
  c8 aes8 f8 aes8 c8 aes8 f8 aes8 |  % c. 3
  d8 b8 g8 b8 d8 b8 f8 b8 |  % c. 4
  d8 g8 f8 g8 d8 g8 ees8 g8 |  % c. 5
  g8 b8 g8 b8 g8 b8 g8 c'8 |  % c. 6
  aes8 c'8 g8 c'8 g8 c'8 b8 f8 |  % c. 7
  ees8 g8 c'8 g8 c'4 r4 |  % c. 8
  f8 aes8 f8 aes8 f8 aes8 ees8 g8 |  % c. 9
  aes8 f8 c'8 f8 aes8 f8 c'8 f8 |  % c. 10
  c'8 aes8 c'8 aes8 d'8 aes8 d'8 aes8 |  % c. 11
  c'8 a8 c'8 ees'8 c'8 ees'8 b8 d'8 |  % c. 12
  <g c'>4 r2. |  % c. 13
  r4 c'4 r4 c'4 |  % c. 14
  r4 b4 r4 b4 |  % c. 15
  r4 c'4 d'4 b4 |  % c. 16
  b8 d'8 b8 d'8 b8 f'8 b8 f'8 |  % c. 17
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c4 r4 g,4 r4 |  % c. 1
  b,4 r4 c4 r4 |  % c. 2
  aes,4 r4 f,4 r4 |  % c. 3
  g,4 r4 g,4 r4 |  % c. 4
  b,4 b,4 b,4 c4 |  % c. 5
  d4 d4 d4 ees4 |  % c. 6
  f4 g2 g,4 |  % c. 7
  c4 r4 c4 r4 |  % c. 8
  d4 d4 d4 ees4 |  % c. 9
  aes,4 aes,4 aes,4 aes,4 |  % c. 10
  f,4 f,4 f,4 f,4 |  % c. 11
  fis,4 g,4 g,4 g,4 |  % c. 12
  c4 r2 c4 |  % c. 13
  f2~ f8 f8 aes8 g8 |  % c. 14
  g2 f4 f4 |  % c. 15
  ees4 r4 f4 g4 |  % c. 16
  g,4 g,4 g,4 g,4 |  % c. 17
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
