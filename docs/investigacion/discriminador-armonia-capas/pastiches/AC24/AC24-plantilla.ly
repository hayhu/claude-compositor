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
