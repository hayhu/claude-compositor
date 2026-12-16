\version "2.24.4"
% Pieza F5. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andantino cantabile" 4 = 80
  c'2 ees'4 c'4 |  % c. 1
  f'1 |  % c. 2
  g'4. f'16*2/3 ees'16*2/3 d'16*2/3 c'4 c'4 |  % c. 3
  bes4 g2. |  % c. 4
  c'4 c'4 ees'4. d'16 c'16 |  % c. 5
  bes1 |  % c. 6
  g8 c'8 b8 c'8 g4 f8. ees32 f32 |  % c. 7
  g1 |  % c. 8
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <ees g>1 |  % c. 1
  <aes c'>2 <aes c'>2 |  % c. 2
  <g c'>2 <ees aes>2 |  % c. 3
  <bes, d>1 |  % c. 4
  <ees g>2 <ees aes>2 |  % c. 5
  <d f aes>2 <f aes>2 |  % c. 6
  <bes, ees>4 <b, f>4 <b, d>2 |  % c. 7
  <c ees>1 |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c1 |  % c. 1
  aes,2 f,2 |  % c. 2
  ees,2 aes,2 |  % c. 3
  g,1 |  % c. 4
  ees2 aes,2 |  % c. 5
  bes,2 d2 |  % c. 6
  ees4 d4 g2 |  % c. 7
  c1 |  % c. 8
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
