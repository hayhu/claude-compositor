\version "2.24.4"
% Pieza AC03. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 80
  b2 d'16 c'16 b16 c'16 |  % c. 1
  d'8. b16 g4 r4 |  % c. 2
  g'4. a'16 g'16 fis'16 e'16 d'16 cis'16 |  % c. 3
  d'8. b16 g4 r4 |  % c. 4
  c'8. a16 fis8 a8 b8 c'8 |  % c. 5
  d'8. b16 g'4 r4 |  % c. 6
  a'16 g'16 fis'16 g'16 fis'16 e'16 dis'16 e'16 d'16 c'16 b16 c'16 |  % c. 7
  b8. c'32 b32 a8 d'8 cis'8 c'8 |  % c. 8
  b4~ b16 g16 b16 d'16 c'16 a16 c'16 e'16 |  % c. 9
  d'8. b16 g16 g16 a16 b16 c'16 d'16 e'16 fis'16 |  % c. 10
  g'16 fis'16 g'16 fis'16 a'16 g'16 fis'16 g'16 fis'16 e'16 d'16 cis'16 |  % c. 11
  d'16 b16 d'16 b16 g4 r4 |  % c. 12
  c'16 a16 c'16 a16 fis16 a16 gis16 a16 ais16 b16 c'16 cis'16 |  % c. 13
  d'16 b16 d'16 b16 g'4 r16 b'16 fis'16 g'16 |  % c. 14
  dis'16 e'16 c'16 a16 g8. g16 b16 a16 g16 a16 |  % c. 15
  a4 g4 r4 |  % c. 16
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
