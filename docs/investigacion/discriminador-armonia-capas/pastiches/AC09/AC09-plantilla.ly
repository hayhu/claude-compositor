\version "2.24.4"
% Pieza AC09. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 4/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro vivace assai" 4 = 144
  g8 |  % c. 0
  d'4 g'4 g'4 fis'8 e'8 |  % c. 1
  d'8 dis'8 e'8 b8 d'4 c'8 r8 |  % c. 2
  c'8. d'32 e'32 d'16 c'16 b16 a16 g4 fis8 e8 |  % c. 3
  d8 d'8 cis'8 c'8 ais4 b8 r8 |  % c. 4
  r2 d4. r8 |  % c. 5
  r1 |  % c. 6
  a'4 c''8 b'16 a'16 dis''4 e''4 |  % c. 7
  g'4. b'16 a'16 g'4 r4 |  % c. 8
  gis16 a16 c'16 b16 d'16 c'16 b16 a16 dis'8 e'8 fis'8 g'8 |  % c. 9
  g4. b16 a16 g4 r4 |  % c. 10
  r2.. g8 |  % c. 11
  d'4 g'4 g'4 fis'8 e'8 |  % c. 12
  d'8 dis'8 e'8 b8 d'4 cis'8 r8 |  % c. 13
  r8 c'8 d'8 a8 ais4 b8 r8 |  % c. 14
  r8 g'8 fis'8 e'8 d'4 cis'8 b8 |  % c. 15
  a8 a'8 gis'8 g'8 fis'8 d''8 cis''8 c''8 |  % c. 16
  b'1 |  % c. 17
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
