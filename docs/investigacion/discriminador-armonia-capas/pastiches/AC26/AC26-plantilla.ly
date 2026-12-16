\version "2.24.4"
% Pieza AC26. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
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
  g'4 g'4 g'4. f'16 ees'16 |  % c. 9
  d'1 |  % c. 10
  g'4 g'4 g'4. f'16 ees'16 |  % c. 11
  d'1 |  % c. 12
  c'4 c'8 d'8 f'8 ees'8 d'8 c'8 |  % c. 13
  ees'2. ees'4 |  % c. 14
  d'4 c'4 g4 c'8. d'32 c'32 |  % c. 15
  g2. aes4 |  % c. 16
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
