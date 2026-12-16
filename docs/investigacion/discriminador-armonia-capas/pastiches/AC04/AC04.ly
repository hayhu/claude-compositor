\version "2.24.4"
% Pieza AC04. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "negra ≈ 80 (referencia habitual)" 4 = 80
  e'4 d'4 c'4 d'4 |  % c. 1
  e'4 f'4 g'2 |  % c. 2
  f'4 g'4 e'4 f'4 |  % c. 3
  d'4 f'4 c'4 d'4 |  % c. 4
  e'4 d'4 c'4 d'4 |  % c. 5
  e'4 f'4 g'2 |  % c. 6
  f'4 g'4 e'4 f'4 |  % c. 7
  d'2 c'4 r4 |  % c. 8
  b4 a4 g4 a4 |  % c. 9
  b4 c'4 d'2 |  % c. 10
  c'4 d'4 b4 c'4 |  % c. 11
  a4 c'4 g4 a4 |  % c. 12
  b4 a4 g4 a4 |  % c. 13
  b4 c'4 d'4 e'4 |  % c. 14
  c'4 d'4 b4 c'4 |  % c. 15
  a2 g8 b8 c'8 d'8 |  % c. 16
  e'4 d'4 c'4 d'4 |  % c. 17
  e'4 f'4 g'2 |  % c. 18
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <e g>4 <d g>4 <e a>4 <g b>4 |  % c. 1
  <g c'>4 <a c'>4 <g c'>2 |  % c. 2
  <a d'>4 <g c'>4 <a c'>4 <a d'>4 |  % c. 3
  <g b>2 <e g>4 <g b>4 |  % c. 4
  <e g>4 <d g>4 <c e>4 <d f>4 |  % c. 5
  <a c'>4 <a c'>4 <g e'>4 <a e'>4 |  % c. 6
  <a d'>4 <g c'>4 <a c'>2 |  % c. 7
  <f b>2 <e g>4 r4 |  % c. 8
  <d g>4 <a, d>4 <b, e>4 <a, d>4 |  % c. 9
  <d g>4 <e a>4 <d g>2 |  % c. 10
  <e a>4 <d g>4 <e g>4 <e a>4 |  % c. 11
  <d fis>2 <b, d>4 <a, d>4 |  % c. 12
  <b, e>4 <d f>4 <c e>4 <c f>4 |  % c. 13
  <d f>4 <c e>4 <d f>4 <e g>4 |  % c. 14
  <f a>4 <f a>4 <d f>4 <c e>4 |  % c. 15
  <c f>2 <b, f>2 |  % c. 16
  <c e g>4 <d g>4 <e a>4 <f a>4 |  % c. 17
  <g c'>4 <g b>4 <e g c'>2 |  % c. 18
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c8 g8 b,8 g8 a,8 e8 f,8 d8 |  % c. 1
  e,8 c8 a,8 f8 c8 g8 e'8 g8 |  % c. 2
  d8 a8 e8 c'8 a,8 e8 f,8 a8 |  % c. 3
  g,8 d8 f8 d8 e,8 c8 d,8 b,8 |  % c. 4
  c8 g8 b,8 g8 a,8 e8 f,8 d8 |  % c. 5
  a,8 e8 f,8 c8 e,8 c8 cis8 e8 |  % c. 6
  d8 a8 e8 c'8 f,8 c8 a8 c8 |  % c. 7
  g,8 d8 f8 d8 c8 g8 e'8 g8 |  % c. 8
  g,8 d8 fis,8 d8 e,8 b,8 d,8 a,8 |  % c. 9
  g,8 d8 a,8 e8 b,8 g8 d'8 g8 |  % c. 10
  a,8 e8 b,8 d8 e,8 b,8 a,8 e8 |  % c. 11
  d,8 a,8 c8 fis8 g,8 d8 fis,8 c8 |  % c. 12
  e,8 b,8 f,8 d8 g,8 e8 f,8 c8 |  % c. 13
  g,8 d8 a,8 e8 b,8 g8 c8 g8 |  % c. 14
  f,8 c8 d,8 a,8 g,8 d8 e,8 c8 |  % c. 15
  f,8 c8 a8 c8 g,8 d8 f8 d8 |  % c. 16
  c8 g8 b,8 g8 a,8 e8 f,8 d8 |  % c. 17
  g,8 c8 g,8 b,8 <c, c>2 |  % c. 18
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
