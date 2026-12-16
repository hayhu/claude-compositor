\version "2.24.4"
% Pieza AC27. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 2/2
  \partial 2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Poco adagio" 4 = 54
  g4. a8 |  % c. 0
  b4 a4 c'4 b4 |  % c. 1
  a8 fis8 g4 e'4 d'4 |  % c. 2
  c'4 b4 a4 b8 g8 |  % c. 3
  d'2 g4. a8 |  % c. 4
  b4 a4 c'4 b4 |  % c. 5
  a8 fis8 g4 e'4 d'4 |  % c. 6
  c'4 b4 a4 b8 g8 |  % c. 7
  d'2 a4 b4 |  % c. 8
  a8 fis8 d4 c'4 b4 |  % c. 9
  a8 fis8 d4 d'4 c'4 |  % c. 10
  b4. b8 cis'4 cis'8 d'8 |  % c. 11
  d'2 g'4. fis'8 |  % c. 12
  e'4 d'4 e'4. d'8 |  % c. 13
  c'4 b4 a4. b16 c'16 |  % c. 14
  d'8 e'8 c'8 a8 g4 a8 g8 |  % c. 15
  g2 g'4. fis'8 |  % c. 16
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  d2\p |  % c. 0
  g4 fis4 g2 |  % c. 1
  fis8 d8 d4 e4 g4 |  % c. 2
  a4 g2 e4 |  % c. 3
  fis2 d2 |  % c. 4
  g4 fis4 g2 |  % c. 5
  fis8 d8 d4 e4 g4 |  % c. 6
  a4 g2 e4 |  % c. 7
  fis2 d2 |  % c. 8
  d4 a,4 d2 |  % c. 9
  d4 a,4 d4 e4 |  % c. 10
  g1 |  % c. 11
  fis4 a4 g2 |  % c. 12
  g2 e2 |  % c. 13
  e4 g2. |  % c. 14
  g4 fis4 d4 e4 |  % c. 15
  d2 g2 |  % c. 16
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  b2\p |  % c. 0
  d'2 c'4 d'4 |  % c. 1
  a4 b4 c'4 d'4 |  % c. 2
  e'4 d'4 cis'2 |  % c. 3
  d'4 a4 g2 |  % c. 4
  d'2 c'4 d'4 |  % c. 5
  a4 b4 c'4 d'4 |  % c. 6
  e'4 d'4 cis'2 |  % c. 7
  d'4 c'2 b4 |  % c. 8
  fis2. g4 |  % c. 9
  fis2. a4 |  % c. 10
  d'4 b4 a2 |  % c. 11
  a4 fis4 b2 |  % c. 12
  c'4 d'4 c'4 b4 |  % c. 13
  c'4 d'4 e'4 c'4 |  % c. 14
  b4 a4 b4 c'4 |  % c. 15
  b1 |  % c. 16
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  g,2\p |  % c. 0
  g4 d4 e4 d4 |  % c. 1
  c4 b,4 a,4 b,4 |  % c. 2
  c4 g,4 a,2 |  % c. 3
  d4 c4 b,2 |  % c. 4
  g,4 d4 e4 d4 |  % c. 5
  c4 b,4 a,4 b,4 |  % c. 6
  c4 g,4 a,2 |  % c. 7
  d2 fis,4 g,4 |  % c. 8
  d2. g,4 |  % c. 9
  d2 b,4 a,4 |  % c. 10
  g,4 e,4 a,2 |  % c. 11
  d2 e4 d4 |  % c. 12
  c4 b,4 a,4 gis,4 |  % c. 13
  a,4 b,4 c4 a,4 |  % c. 14
  d2 g,2 |  % c. 15
  g,2 e4 d4 |  % c. 16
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
