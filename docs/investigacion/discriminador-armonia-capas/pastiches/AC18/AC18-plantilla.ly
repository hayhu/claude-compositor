\version "2.24.4"
% Pieza AC18. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key des \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Sostenuto" 4 = 66
  f'8. des'16 aes2 bes4 |  % c. 1
  c'2. des'4 |  % c. 2
  ees'8. f'16 ges'2 f'4 |  % c. 3
  f'4. ees'8 des'4 ees'16*4/7 f'16*4/7 ees'16*4/7 d'16*4/7 ees'16*4/7 f'16*4/7 ges'16*4/7 |  % c. 4
  f'8. des'16 aes2 bes4 |  % c. 5
  c'2. des'4 |  % c. 6
  ees'8. f'16 ges'2 f'4 |  % c. 7
  f'4. ees'8 des'4 c'8 des'8 |  % c. 8
  ees'4 ees'2 f'4 |  % c. 9
  ges'8 f'8 ees'8 des'8 f'2 |  % c. 10
  ees'8 ces'8 bes8 aes8 bes4 bes8. ces'16 |  % c. 11
  aes4 ees'4 des'4 e'4 |  % c. 12
  ees'4 ees'2 f'4 |  % c. 13
  ges'8 f'8 ees'8 des'8 f'2~ |  % c. 14
  f'8 des'8 c'8 bes8 c'4 c'8 des'8 |  % c. 15
  bes4 f'4 ees'4 ges'4 |  % c. 16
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
