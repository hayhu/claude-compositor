\version "2.24.4"
% Pieza F1. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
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
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <f a>1 <e a>2 |  % c. 1
  <e g>2 <f bes>2 <g bes>2 |  % c. 2
  <bes d'>2 <f c'>2 <bes cis'>2 |  % c. 3
  <a cis'>2 <f a>2 <a c'>2 |  % c. 4
  <d a>2 <g bes>2 <f a>2 |  % c. 5
  <d g>2 <e g>2 <c e>2 |  % c. 6
  <f bes>2 <g cis'>2 <g bes>2 |  % c. 7
  <e a>1. |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  d1 cis2 |  % c. 1
  a,2 bes,2 g,2~ |  % c. 2
  g,2 f,2 e,2 |  % c. 3
  a,2 d2 d,2 |  % c. 4
  fis,2 g,2 f,2 |  % c. 5
  g,2 c1 |  % c. 6
  bes,2 a,2 g,2 |  % c. 7
  a,2 a,,1 |  % c. 8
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
