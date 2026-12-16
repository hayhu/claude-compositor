\version "2.24.4"
% Pieza AC30. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key f \major
  \time 3/2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Largo" 4 = 46
  d'4 e'4 f'4 g'4 a'4 bes'4 |  % c. 1
  cis'2 d'2~ d'8 d'8 e'8 f'8 |  % c. 2
  g'8 g'8 a'8 bes'8 bes'8 bes'8 a'8 g'8 g'8 g'8 f'8 e'8 |  % c. 3
  e'8 f'8 a'8 f'8 d'2 a'8 fis'8 g'8 a'8 |  % c. 4
  c'4 d'8 ees'8 ees'4 d'8 cis'8 d'8 d8 d'8 c'8 |  % c. 5
  bes1 a2 |  % c. 6
  d'8 cis'8 d'8 f'8 e'8 f'8 g'8 f'8 e'8 d'8 cis'8 d'8 |  % c. 7
  cis'1. |  % c. 8
  a4 b4 cis'4 d'4 e'4 f'4 |  % c. 9
  g'2. f'8 e'8 f'4 g'8 a'8 |  % c. 10
  bes'4 g'4 a'4 f'4 e'4 f'4 |  % c. 11
  g'2 c'2 a'4. g'16*2/3 fis'16*2/3 g'16*2/3 |  % c. 12
  fis'4. d'8 g'4. d'8 a'4. d'8 |  % c. 13
  bes'4. fis'8 g'8 a'8 bes'8 a'8 g'8 f'8 e'8 f'8 |  % c. 14
  e'4. c'8 f'4. c'8 g'4. c'8 |  % c. 15
  a'4. e'8 f'8 g'8 a'8 g'8 f'8 ees'8 d'8 ees'8 |  % c. 16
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
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
