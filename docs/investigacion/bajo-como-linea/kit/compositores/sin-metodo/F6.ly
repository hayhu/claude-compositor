\version "2.24.4"
% Pieza F6. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

% cifrado: c. 1 i
% cifrado: c. 2 iv6
% cifrado: c. 3 i6 - iv
% cifrado: c. 4 VI6 - i64 - V (semicadencia)
% cifrado: c. 5 i
% cifrado: c. 6 VI
% cifrado: c. 7 i - iv
% cifrado: c. 8 ii°6 - V7 - i (cadencia autentica perfecta)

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
  a,1  |  % c. 1
  g,1  |  % c. 2
  a,2 bes,2  |  % c. 3
  bes,4 d4 cis2  |  % c. 4
  d1  |  % c. 5
  d1  |  % c. 6
  d1  |  % c. 7
  e4 cis4 d2  |  % c. 8
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  f1  |  % c. 1
  d1  |  % c. 2
  d1  |  % c. 3
  f4 f4 e2  |  % c. 4
  f1  |  % c. 5
  f1  |  % c. 6
  f2 bes2  |  % c. 7
  bes4 g4 f2  |  % c. 8
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  d1  |  % c. 1
  bes,1  |  % c. 2
  f,2 g,2  |  % c. 3
  d4 a,4 a,2  |  % c. 4
  d1  |  % c. 5
  bes,1  |  % c. 6
  d2 g,2  |  % c. 7
  g,4 a,4 d2  |  % c. 8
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
