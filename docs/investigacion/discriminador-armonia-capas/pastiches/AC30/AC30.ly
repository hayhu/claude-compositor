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
  <f a>2 <f bes d'>2 <a d'>4 <bes d'>4 |  % c. 1
  <e a>2 <f a>2. <g c'>4 |  % c. 2
  <g bes d'>2 <e g c'>1 |  % c. 3
  <f a c'>2 <d g bes>2 <d fis a>2 |  % c. 4
  <d a>2 <g bes>4 <e g>4 r4 <d fis>4 |  % c. 5
  <d g>1 <cis e>2 |  % c. 6
  <d a>2 <bes d'>2 <e a>2 |  % c. 7
  <e a>1. |  % c. 8
  <cis e>2 <e a>2 <d a>2 |  % c. 9
  <g c'>2 <e g c'>2 <f a c'>2 |  % c. 10
  <g bes d'>2 <f a c'>2 <g c'>4 <a c'>4 |  % c. 11
  <e g c'>2 <ees g>2 <d fis c'>2 |  % c. 12
  <a c'>2 <g bes>2 <fis a c'>2 |  % c. 13
  <bes d'>2 <g d'>2 <g bes c'>2 |  % c. 14
  <g bes>2 <f a>2 <e g bes>2 |  % c. 15
  <f a c'>1 <a c'>2 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  d2 bes,2 f,4 g,4 |  % c. 1
  a,2 d2. c4 |  % c. 2
  bes,4 g,4 c2 c4 bes,4 |  % c. 3
  a,4 f,4 bes,2 d2 |  % c. 4
  fis,2 g,4 a,4 <d a>4 d,4 |  % c. 5
  g,2 e,2 a,2 |  % c. 6
  f,2 g,2 a,2 |  % c. 7
  a,4 b,4 cis4 d4 e4 e,4 |  % c. 8
  a,2 g,2 f,2 |  % c. 9
  e,2 c4 bes,4 a,2 |  % c. 10
  g,2 a,2 bes,4 a,4 |  % c. 11
  c2 a,2 d2 |  % c. 12
  d4 d4 d4 d4 d4 d4 |  % c. 13
  g,2 bes,2 c2 |  % c. 14
  c4 c4 c4 c4 c4 c4 |  % c. 15
  f,2 a,2 f,2 |  % c. 16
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
