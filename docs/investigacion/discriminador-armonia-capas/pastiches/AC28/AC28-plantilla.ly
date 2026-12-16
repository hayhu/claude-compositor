\version "2.24.4"
% Pieza AC28. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key bes \major
  \time 2/2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 80
  d'4 d'8 d'8 bes4 bes4 |  % c. 1
  a4 a8 a8 ees'2 |  % c. 2
  d'4 d'8 d'8 d'8 g16 r16 g4 |  % c. 3
  c'8 b16 c'16 b16 c'16 d'16 c'16 f2 |  % c. 4
  d''4 d''8 d''8 bes'4 bes'4 |  % c. 5
  a'4 a'8 a'8 ees''2 |  % c. 6
  d''4 d''8 d''8 g''4 g''4 |  % c. 7
  c''4. f''8 bes'2 |  % c. 8
  d'4 d'8 d'8 bes4 bes4 |  % c. 9
  a4 a8 a8 ees'2 |  % c. 10
  d'4 d'8 d'8 d'8 g16 r16 g4 |  % c. 11
  c'8 b16 c'16 b16 c'16 d'16 c'16 f2 |  % c. 12
  d''4 d''8 d''8 bes'4 bes'4 |  % c. 13
  a'4 a'8 a'8 ees''2 |  % c. 14
  d''4 d''8 d''8 g''4 g''4 |  % c. 15
  c''4. f''8 bes'2 |  % c. 16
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
