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
  r8 |  % c. 0
  b8 b b b b b b b |  % c. 1
  b8 b g g fis fis fis fis |  % c. 2
  fis8 fis fis fis d d d d |  % c. 3
  r8 fis8 fis8 fis8 e4 g8 r8 |  % c. 4
  r2 g,4. r8 |  % c. 5
  d8 g8 b8 g8 gis8 b8 d'8 b8 |  % c. 6
  c'8 c' c' c' a a g g |  % c. 7
  b8 b b b c' c' b b |  % c. 8
  e8 e e e fis fis fis fis |  % c. 9
  e8 e e e e e e e |  % c. 10
  a8 c'8 a8 fis8 a8 fis8 e8 d8 |  % c. 11
  g8 g g g b b b b |  % c. 12
  b8 b g g g g g g |  % c. 13
  fis8 fis fis fis g g fis fis |  % c. 14
  g8 g g g fis fis g g |  % c. 15
  fis8 fis e e fis fis a a |  % c. 16
  g1 |  % c. 17
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  r8 |  % c. 0
  d'8 d' d' d' d' d' d' d' |  % c. 1
  g'8 g' e' e' d' d' d' d' |  % c. 2
  a8 a a a b b g g |  % c. 3
  c'8 c' c' c' cis'4 d'8 r8 |  % c. 4
  d'8 cis'8 c'8 ais8 b4. r8 |  % c. 5
  d'1 |  % c. 6
  c'8 c' c' c' b b b b |  % c. 7
  e'8 e' g' g' e' e' d' d' |  % c. 8
  c'8 c' c' c' a a a a |  % c. 9
  g8 g g g g g a a |  % c. 10
  a4 a4 a4 a4 |  % c. 11
  d'8 d' d' d' d' d' d' d' |  % c. 12
  g'8 g' e' e' e' e' e' e' |  % c. 13
  d'8 d' d' d' e' e' d' d' |  % c. 14
  e'8 e' e' e' d' d' e' e' |  % c. 15
  d'8 d' cis' cis' d' d' d' d' |  % c. 16
  d'1 |  % c. 17
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  g,4 g,4 b,4 g,4 |  % c. 1
  b,4 c4 d4 d4 |  % c. 2
  d4 d,4 g,4 b,4 |  % c. 3
  d4 d,4 g,4 g,8 r8 |  % c. 4
  d4 r4 g,4. r8 |  % c. 5
  g,2 gis,2 |  % c. 6
  a,4 a,8 c8 b,4 e,4 |  % c. 7
  e4 d4 c4 gis,4 |  % c. 8
  a,4 c4 b,4 b,4 |  % c. 9
  e4 b,4 e4 c4 |  % c. 10
  d4 fis,4 a,4 c4 |  % c. 11
  b,4 g,4 d4 g,4 |  % c. 12
  b,4 e,4 g,4 a,4 |  % c. 13
  d4 a,4 cis4 d4 |  % c. 14
  g,4 a,4 d4 a,4 |  % c. 15
  a,4 a,4 d4 d,4 |  % c. 16
  g,1 |  % c. 17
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
