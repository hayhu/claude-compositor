\version "2.24.4"
% Pieza AC19. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "negra ≈ 69 (referencia habitual)" 4 = 69
  b8 g'8 fis'8 e'8 |  % c. 1
  d'8 b8 cis'4 |  % c. 2
  b8 g'8 fis'8 e'8 |  % c. 3
  d'8 b8 cis'4 |  % c. 4
  c'8 a8 b8 fis8 |  % c. 5
  g8 e8 fis4 |  % c. 6
  c'8 a8 b8 fis8 |  % c. 7
  g8 e8 fis4 |  % c. 8
  fis8 gis8 a8 b8 |  % c. 9
  cis'8 b8 a4 |  % c. 10
  fis8 gis8 a8 b8 |  % c. 11
  cis'8 b8 a4 |  % c. 12
  b8 g'8 fis'8 e'8 |  % c. 13
  d'8 b8 cis'4 |  % c. 14
  b8 g'8 fis'8 e'8 |  % c. 15
  d'8 b8 cis'4 |  % c. 16
  g'4 r4 |  % c. 17
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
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

pianoIzq = \fixed c {
  \clef bass \global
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
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
