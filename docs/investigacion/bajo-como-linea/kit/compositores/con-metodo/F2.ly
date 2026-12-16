\version "2.24.4"
% Pieza F2. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 69
  b8 g'8 fis'8 e'8 |  % c. 1
  d'8 b8 cis'4 |  % c. 2
  b8 g'8 fis'8 e'8 |  % c. 3
  d'8 b8 cis'4 |  % c. 4
  c'8 a8 b8 fis8 |  % c. 5
  g8 e8 fis4 |  % c. 6
  c'8 a8 b8 fis8 |  % c. 7
  g8 e8 fis4 |  % c. 8
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <d g>4 <d a>4 |  % c. 1
  <d fis>4 <e a>4 |  % c. 2
  <d g>4 <a cis'>4 |  % c. 3
  <b, e>4 <e a>4 |  % c. 4
  <a, d>4 <b, d>4 |  % c. 5
  <e, a,>4 <a, d>4 |  % c. 6
  <a, d>4 <g, b,>4 |  % c. 7
  <g, b,>8 <g, cis>8 <a, d>4 |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  d2~ |  % c. 1
  d2 |  % c. 2
  b,4 a,4 |  % c. 3
  gis,4 a,4 |  % c. 4
  fis,4 g,4 |  % c. 5
  cis4 d4 |  % c. 6
  fis4 e4~ |  % c. 7
  e8 a,8 d,4 |  % c. 8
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
