\version "2.24.4"
% Pieza AC25. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key f \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Prestissimo" 4 = 180
  r2 f'4 e'4 |  % c. 1
  f'4 r4 c''4 c''4 |  % c. 2
  c''4 r4 f'4 e'4 |  % c. 3
  f'4 r4 c''4 c''4 |  % c. 4
  c''4 r4 ees'4 ees'4 |  % c. 5
  ees'4 aes'4 ees'4 ees'4 |  % c. 6
  ees'4 aes'4 ees'4 e'4 |  % c. 7
  f'4 g'4 aes'4 b'4 |  % c. 8
  c''4 r4 c'4 c'4 |  % c. 9
  c'4 f'4 c'4 c'4 |  % c. 10
  c'4 f'4 c'4 c'4 |  % c. 11
  aes'4. g'8 f'8 ees'8 d'8 c'8 |  % c. 12
  b4 r4 g'4 fis'4 |  % c. 13
  g'4 r4 b'4 b'4 |  % c. 14
  b'4 r4 g'4 fis'4 |  % c. 15
  g'4 r4 d''4 d''4 |  % c. 16
  d''4 r4 f''4 f''4 |  % c. 17
  f''4 r4 f''4 f''4 |  % c. 18
  f''4 r4 f''4 r4 |  % c. 19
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
  % c. 17
  % c. 18
  % c. 19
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
  % c. 17
  % c. 18
  % c. 19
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
