\version "2.24.4"
% Pieza AC08. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key a \major
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante grazioso" 4 = 69
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 1
  b8. cis'16 b8 d'4 d'8 |  % c. 2
  a4 a8 b4 b8 |  % c. 3
  cis'4 e'16 d'16 cis'4 b8 |  % c. 4
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 5
  b8. cis'16 b8 d'4 d'8 |  % c. 6
  a4 b8 cis'4 d'8 |  % c. 7
  cis'4 b8 a4 r8 |  % c. 8
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 9
  b8. cis'16 b8 d'4 d'8 |  % c. 10
  a4 a8 b4 b8 |  % c. 11
  cis'4 e'16 d'16 cis'4 b8 |  % c. 12
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 13
  b8. cis'16 b8 d'4 d'8 |  % c. 14
  a4 b8 cis'4 d'8 |  % c. 15
  cis'4 b8 a4 r8 |  % c. 16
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
