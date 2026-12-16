\version "2.24.4"
% Pieza AC01. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 60
  b4 b4. a8 |  % c. 1
  c'4 b2 |  % c. 2
  a4 g4 a4 |  % c. 3
  b2. |  % c. 4
  b4 e4. a8 |  % c. 5
  a4 d4. fis8 |  % c. 6
  g4 g4 e'8. a16 |  % c. 7
  a2. |  % c. 8
  b4 b4. a8 |  % c. 9
  c'4 b4. b8 |  % c. 10
  c'4 d'4 e'4 |  % c. 11
  fis'2 fis'4 |  % c. 12
  dis'4 e'4. cis'8 |  % c. 13
  d'4 b4 c'4 |  % c. 14
  b8. a16 a4 fis4 |  % c. 15
  g4 r4 g'4 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <d g>4 <e g>4 <b, g>8 <b, fis>8 |  % c. 1
  <c g>4 <b, g>2 |  % c. 2
  <c e>4 <b, d>4 <d fis>4 |  % c. 3
  <d g>2. |  % c. 4
  <g, b,>4 <g, c>4 <g, cis>4 |  % c. 5
  <fis, d>4 <fis, a,>2 |  % c. 6
  <g, d>4 <c e>4 <e g>4 |  % c. 7
  <d fis>2 <c fis>4 |  % c. 8
  <b, g>4 <d g>2 |  % c. 9
  <c g>4 <d e>2 |  % c. 10
  <c e>4 <b, g>4 <e g>4 |  % c. 11
  <b d'>2 <a b>4 |  % c. 12
  <fis a>4 <g b>4 <g a>4 |  % c. 13
  <fis a>4 <d g>4 <e g>4 |  % c. 14
  <d g>4 <a, c>2 |  % c. 15
  <g, b,>4 r4 <b d'>4 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  g,4 e4 d4 |  % c. 1
  c4 e,2 |  % c. 2
  a,4 b,4 c4 |  % c. 3
  b,4 g,2 |  % c. 4
  e,4 c4 a,4 |  % c. 5
  d4 c2 |  % c. 6
  b,4 c4 cis4 |  % c. 7
  d2 d,4 |  % c. 8
  <g, d>4 f,2 |  % c. 9
  e,4 gis,2 |  % c. 10
  a,4 b,4 c4 |  % c. 11
  d2 dis4 |  % c. 12
  b,4 e4 a,4 |  % c. 13
  d4 g,4 c4 |  % c. 14
  d4 <d, d>2 |  % c. 15
  <g, d>4 r4 <g,, g,>4 |  % c. 16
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
