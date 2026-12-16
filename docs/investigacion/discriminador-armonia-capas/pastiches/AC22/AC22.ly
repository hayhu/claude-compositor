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
  r4 |  % c. 0
  r4 b,2 |  % c. 1
  fis4 e8 fis8 <fis a>4 |  % c. 2
  <e g>2 <a cis'>4 |  % c. 3
  <fis a>2 d4 |  % c. 4
  r4 <b, e>2 |  % c. 5
  fis4 e8 d8 <fis a>4 |  % c. 6
  <e a>4 <fis a>4 <a dis'>4 |  % c. 7
  <b d'>4 <cis' e'>4 d4 |  % c. 8
  r4 <b, d>2 |  % c. 9
  fis4 g8 fis8 <d a>4 |  % c. 10
  <e g>2 <a cis'>4 |  % c. 11
  <a d'>4 <fis a>4 d4 |  % c. 12
  r4 d4 <d g>4 |  % c. 13
  d4 e8 fis8 <d fis b>4 |  % c. 14
  <e a>4 <fis a d'>4 <fis a dis'>4 |  % c. 15
  <b d'>4 <e a cis'>2 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  a,4 |  % c. 0
  g,8 d8 b8 d'8 b8 d8 |  % c. 1
  fis,8 d8 a8 d'8 a8 d8 |  % c. 2
  e,8 cis8 g8 cis8 a,4 |  % c. 3
  d,8 a,8 fis8 a8 fis8 a,8 |  % c. 4
  e,8 b,8 g8 b8 d'8 b8 |  % c. 5
  fis,8 a,8 d8 fis8 a8 d8 |  % c. 6
  cis8 a8 d8 a8 dis8 a8 |  % c. 7
  e8 b8 a,8 e8 c8 a8 |  % c. 8
  b,8 g8 d'8 g8 b8 g8 |  % c. 9
  a,8 d8 fis8 a8 fis8 d8 |  % c. 10
  g,8 e8 a8 cis'8 a8 e8 |  % c. 11
  fis,8 d8 a8 d8 a8 d8 |  % c. 12
  g,8 b,8 d8 g8 b8 g8 |  % c. 13
  fis,8 d8 a8 d8 b,,4 |  % c. 14
  cis,8 a,8 d,8 a,8 dis,8 a,8 |  % c. 15
  e,8 d8 <a,, a,>2 |  % c. 16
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
