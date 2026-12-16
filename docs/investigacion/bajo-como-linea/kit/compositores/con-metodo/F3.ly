\version "2.24.4"
% Pieza F3. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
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
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <d g>2 d4 |  % c. 1
  <e g>4 <d g>2 |  % c. 2
  <d fis>4 <b, d>4 <c fis>4 |  % c. 3
  <b, d g>2. |  % c. 4
  <d g>4 <a, c>2 |  % c. 5
  <c d fis>4 <g, b,>2 |  % c. 6
  <b, d>4 <g, d>4 <e g>4 |  % c. 7
  <d fis>2. |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  g2 fis4 |  % c. 1
  e4 d2~ |  % c. 2
  d4 b,4 d4 |  % c. 3
  g,2. |  % c. 4
  g,4 a,2~ |  % c. 5
  a,4 b,2 |  % c. 6
  g,4 b,4 cis4 |  % c. 7
  d2. |  % c. 8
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
