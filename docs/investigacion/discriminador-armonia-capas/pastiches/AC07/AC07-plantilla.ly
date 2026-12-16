\version "2.24.4"
% Pieza AC07. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro molto moderato" 4 = 120
  g'2. b8. c'16 |  % c. 1
  d'4 d'4 d'4 c'8. d'16 |  % c. 2
  ees'4. d'8 c'4 d'8. c'16 |  % c. 3
  b4 a8. b16 c'4 d'8. ees'16 |  % c. 4
  d'2. b8. c'16 |  % c. 5
  d'4 d'4 d'4 c'8. d'16 |  % c. 6
  ees'4.. d'16 c'4 d'8. c'16 |  % c. 7
  b4 a8. b16 c'4 ees'8. d'16 |  % c. 8
  c'2. d'8. ees'16 |  % c. 9
  f'4 f'4 f'4 ees'8. d'16 |  % c. 10
  g'4. f'8 ees'4 d'8. c'16 |  % c. 11
  b4 a8. b16 c'4 f'8. ees'16 |  % c. 12
  d'2. d'8. ees'16 |  % c. 13
  f'4 f'4 f'4 ees'8. d'16 |  % c. 14
  g'4.. f'16 ees'4 d'8. c'16 |  % c. 15
  b4 a8. b16 c'4 ees'8. d'16 |  % c. 16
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
