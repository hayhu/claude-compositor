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
