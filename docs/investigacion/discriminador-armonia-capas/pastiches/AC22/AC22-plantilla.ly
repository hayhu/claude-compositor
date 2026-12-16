\version "2.24.4"
% Pieza AC22. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \major
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "negra ≈ 112 (referencia habitual)" 4 = 112
  fis4 |  % c. 0
  g8 r16 fis16 g4 b4 |  % c. 1
  a2 d'4 |  % c. 2
  cis'8 r16 b16 a4 g'4 |  % c. 3
  fis'8 r16 e'16 d'4 fis4 |  % c. 4
  g8 r16 fis16 g4 b4 |  % c. 5
  a2 d'8. cis'16 |  % c. 6
  cis'8 d'8 e'8 fis'8 fis'8. gis'16 |  % c. 7
  gis'4 a'4 fis4 |  % c. 8
  g8 r16 fis16 g4 b4 |  % c. 9
  a2 d'4 |  % c. 10
  cis'8 r16 b16 a4 g'4 |  % c. 11
  fis'8 r16 e'16 d'4 fis4 |  % c. 12
  g8 r16 fis16 g4 b4 |  % c. 13
  a2 d'8. cis'16 |  % c. 14
  cis'8 d'8 e'8 fis'8 fis'8. gis'16 |  % c. 15
  gis'4 a'4 e'8 fis'8 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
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

pianoIzq = \fixed c {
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
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
