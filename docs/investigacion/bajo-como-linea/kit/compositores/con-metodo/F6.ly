\version "2.24.4"
% Pieza F6. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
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
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  a,1 |  % c. 1
  bes,1 |  % c. 2
  d1 |  % c. 3
  d2 cis2 |  % c. 4
  d1 |  % c. 5
  d1 |  % c. 6
  cis2 d2 |  % c. 7
  d4 cis4 d4 r4 |  % c. 8
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  f1 |  % c. 1
  f1 |  % c. 2
  bes1 |  % c. 3
  f4 e4 e2 |  % c. 4
  a1 |  % c. 5
  bes2 g2 |  % c. 6
  g2 f2 |  % c. 7
  g4 g4 f4 r4 |  % c. 8
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  d1 |  % c. 1
  bes,2 d2 |  % c. 2
  g,1 |  % c. 3
  bes,2 a,2 |  % c. 4
  f,1 |  % c. 5
  g,2 bes,2 |  % c. 6
  a,2 bes,2 |  % c. 7
  g,4 a,4 d,4 r4 |  % c. 8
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
