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
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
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
