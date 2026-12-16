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
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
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
