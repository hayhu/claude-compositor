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
  <e g>4 <g b>4 |  % c. 1
  <e gis>4 <e a>4 |  % c. 2
  <e g>4 <g b>4 |  % c. 3
  <d gis>4 <cis e a>4 |  % c. 4
  <c e>4 dis4 |  % c. 5
  b,4 <b, dis>4 |  % c. 6
  <e g>4 d4 |  % c. 7
  cis4 <a, d>4 |  % c. 8
  <a, cis>4 <d fis>4 |  % c. 9
  <d gis>4 <cis e>4 |  % c. 10
  <a, d>4 <dis fis>4 |  % c. 11
  <e gis>4 <cis e>4 |  % c. 12
  <e g>4 <g b>4 |  % c. 13
  <e gis>4 <e a>4 |  % c. 14
  <e g>4 <e g b>4 |  % c. 15
  <d gis>4 <cis e a>4 |  % c. 16
  <a cis' e'>4 r4 |  % c. 17
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  e,8 b,8 e8 b,8 |  % c. 1
  gis,8 e8 a,8 e8 |  % c. 2
  g,8 b,8 e8 b,8 |  % c. 3
  e,8 d8 a,8 e8 |  % c. 4
  a,8 e8 b,8 a8 |  % c. 5
  e,8 b,8 b,,8 fis,8 |  % c. 6
  c8 g8 b,8 fis8 |  % c. 7
  a,8 e8 d8 a,8 |  % c. 8
  fis,8 cis8 b,8 fis8 |  % c. 9
  e,8 b,8 a,8 e8 |  % c. 10
  d,8 a,8 dis,8 a,8 |  % c. 11
  e,8 d8 a,,8 e,8 |  % c. 12
  e,8 b,8 g8 b,8 |  % c. 13
  gis,8 e8 a,8 e8 |  % c. 14
  g,8 e8 g,8 b,8 |  % c. 15
  e,8 d8 a,8 e8 |  % c. 16
  <a,, a,>4 r4 |  % c. 17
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
