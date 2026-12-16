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
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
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
