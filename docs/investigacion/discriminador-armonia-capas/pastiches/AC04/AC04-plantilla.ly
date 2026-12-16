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
  % c. 18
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
  % c. 18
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
