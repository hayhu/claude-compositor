\version "2.24.4"
% Pieza AC21. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key e \minor
  \time 2/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 120
  g'8 |  % c. 0
  fis'8 e'8 dis'8 e'8 |  % c. 1
  b4. e'8 |  % c. 2
  c'4. e'8 |  % c. 3
  b4. b8 |  % c. 4
  c'8 c'8 b8 a8 |  % c. 5
  g8 g8 fis8 e8 |  % c. 6
  dis4. e8 |  % c. 7
  fis4. g'8 |  % c. 8
  fis'8 e'8 dis'8 e'8 |  % c. 9
  b4. e'8 |  % c. 10
  c'4. e'8 |  % c. 11
  b4. b8 |  % c. 12
  c'8 c'8 b8 a8 |  % c. 13
  g8 g8 fis8 e8 |  % c. 14
  dis4. fis8 |  % c. 15
  e4 r8 e'8 |  % c. 16
  d'8 c'8 b8 c'8 |  % c. 17
  a8 b8 c'8 e'8 |  % c. 18
  d'8 c'8 b8 c'8 |  % c. 19
  e8 fis8 g8 r8 |  % c. 20
  r4. g'8 |  % c. 21
  fis'8 e'8 dis'8 e'8 |  % c. 22
  d'8 c'8 b8 c'8 |  % c. 23
  b8 a8 g8 g'8 |  % c. 24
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
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  % c. 21
  % c. 22
  % c. 23
  % c. 24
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
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  % c. 21
  % c. 22
  % c. 23
  % c. 24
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
