\version "2.24.4"
% Pieza AC05. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro moderato" 4 = 104
  d'2 d4. d8 |  % c. 1
  d8. cis16 d8 d8 d4. f'8 |  % c. 2
  f'4~ f'16 e'16 d'16 cis'16 bes4 a8 g8 |  % c. 3
  f8 bes8 a8 gis8 a4 r4 |  % c. 4
  d''2 d'4. d'8 |  % c. 5
  d'8. cis'16 d'8 d'8 d'4. f''8 |  % c. 6
  f''4~ f''16 e''16 d''16 cis''16 bes'4 a'8 g'8~ |  % c. 7
  g'16 f'16 e'16 bes'16 bes'16 a'16 cis'16 e'16 d'4 r4 |  % c. 8
  a,4. a'8 g'8. a'16 bes'8 cis'8 |  % c. 9
  d'8 e'8 g'8 f'8 e'4 r4 |  % c. 10
  a,4. d''8 d''4 cis''8 bes'8 |  % c. 11
  a'8 g'8 g'8 f'8 e'16 gis'16 a'16 gis'16 a'16 gis'16 a'16 f'16 |  % c. 12
  e'8 r2.. |  % c. 13
  r2 bes'4. c8 |  % c. 14
  c8 c8 r8 d8 d8 dis8 r8 f8~ |  % c. 15
  f8 fis8 g8 a8 c'8 bes8 r8 bes8 |  % c. 16
  a8 bes4 b4 c'4 cis'8~ |  % c. 17
  cis'4 e'16 d'16 c'16 bes16 a4 g8 r8 |  % c. 18
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  f2 a,2 |  % c. 1
  a,2 bes,2 |  % c. 2
  a4 g2 f4 |  % c. 3
  d4 f4 e2 |  % c. 4
  f'2 a2 |  % c. 5
  a2 bes2 |  % c. 6
  a'4 g'4 f'4 d'4 |  % c. 7
  d'4 a4 f2 |  % c. 8
  r2 g,2 |  % c. 9
  a,4 bes,4 a,2 |  % c. 10
  r2 bes2 |  % c. 11
  a2 b2 |  % c. 12
  c'8 r8 a8. gis16 a8 a8 a4 |  % c. 13
  g8. fis16 g8 g8 g4 r4 |  % c. 14
  a,2 bes,4 a,4 |  % c. 15
  d2 e2 |  % c. 16
  f2. g4 |  % c. 17
  bes4 g4 f4 e4 |  % c. 18
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  d8 a8 f8 a8 d8 a8 f8 a8 |  % c. 1
  d8 a8 f8 a8 d8 f8 bes8 f8 |  % c. 2
  f8 a8 e8 a8 e8 g8 f8 c'8 |  % c. 3
  d8 bes8 d8 b8 e8 a8 cis'8 a8 |  % c. 4
  d'8 a8 f8 a8 d'8 a8 f8 a8 |  % c. 5
  f8 a8 d'8 a8 g8 bes8 d'8 bes8 |  % c. 6
  a8 d'8 a8 cis'8 bes8 d'8 bes8 d'8 |  % c. 7
  g8 d'8 e8 cis'8 d8 a8 f8 a8 |  % c. 8
  cis8 e8 g8 e8 cis8 e8 g8 e8 |  % c. 9
  f8 a8 d8 g8 e8 a8 cis8 a8 |  % c. 10
  d8 f8 f8 a8 g8 d'8 g8 cis'8 |  % c. 11
  a8 d'8 a8 d'8 e8 b8 d'8 b8 |  % c. 12
  e8 a8 c'8 a8 f8 a8 d'8 a8 |  % c. 13
  d8 g8 bes8 g8 e8 g8 bes8 g8 |  % c. 14
  c8 f8 f8 a8 d8 f8 c8 f8 |  % c. 15
  f8 a8 g8 bes8 g8 bes8 g8 bes8 |  % c. 16
  c'8 a8 bes8 d'8 g8 d'8 g8 c'8 |  % c. 17
  e8 g8 bes8 g8 f8 a8 g8 bes8 |  % c. 18
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  d4 r4 d,4 r4 |  % c. 1
  d4 r4 bes,4 r4 |  % c. 2
  d4 cis4 c4 a,4 |  % c. 3
  g,4 gis,4 a,2 |  % c. 4
  d4 r4 d,4 r4 |  % c. 5
  d4 r4 g,4 r4 |  % c. 6
  f,4 e,4 d,4 bes,4 |  % c. 7
  bes,4 a,4 d,2 |  % c. 8
  a,4 r4 a,4 r4 |  % c. 9
  d4 bes,4 a,2 |  % c. 10
  d,4 r4 g,4 e,4 |  % c. 11
  d,4 f,4 e,2 |  % c. 12
  a,4 r4 d4 r4 |  % c. 13
  g,4 r4 c4 r4 |  % c. 14
  f,4 d,4 bes,4 a,4 |  % c. 15
  d4 bes,4 c4 c,4 |  % c. 16
  f,4 d,4 g,4 c4 |  % c. 17
  c4 c4 c4 c4 |  % c. 18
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
