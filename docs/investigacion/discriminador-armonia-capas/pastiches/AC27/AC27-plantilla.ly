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
