\version "2.24.4"
% Pieza F4. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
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
  g4 c'4 b4 |  % c. 8
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  b2 b4 |  % c. 1
  g2 g4 |  % c. 2
  g4 a4 g4 |  % c. 3
  fis2 fis4 |  % c. 4
  e2 e4 |  % c. 5
  e2 fis4 |  % c. 6
  d2 d4 |  % c. 7
  e4 fis4 g4 |  % c. 8
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  d'2 d'4 |  % c. 1
  d'2 d'4 |  % c. 2
  d'4 c'4 a4 |  % c. 3
  a2 a4 |  % c. 4
  a2 a4 |  % c. 5
  a2 c'4 |  % c. 6
  b2 b4 |  % c. 7
  c'4 a4 g4 |  % c. 8
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  g2 g4 |  % c. 1
  g2 g4 |  % c. 2
  g4 e2 |  % c. 3
  d2 d4 |  % c. 4
  c2 c4 |  % c. 5
  a,2 d4 |  % c. 6
  b,2 g,4 |  % c. 7
  c4 d4 g,4 |  % c. 8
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
