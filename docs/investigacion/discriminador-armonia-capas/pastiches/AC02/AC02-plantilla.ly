\version "2.24.4"
% Pieza AC02. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro assai" 4 = 200
  g'4~ |  % c. 0
  g'4 ees'4 c'4~ |  % c. 1
  c'4 b4 aes'4~ |  % c. 2
  aes'4 g'4 f'4~ |  % c. 3
  f'4 ees'4 g'4~ |  % c. 4
  g'4 c''4 bes'4~ |  % c. 5
  bes'4 aes'4 g'4~ |  % c. 6
  g'4 f'4 fis'4~ |  % c. 7
  fis'4 g'4 g4~ |  % c. 8
  g4 ees4 c4~ |  % c. 9
  c4 b,4 aes4~ |  % c. 10
  aes4 g4 f4~ |  % c. 11
  f4 e4 cis'4~ |  % c. 12
  cis'4 c'4 bes4 |  % c. 13
  aes4 g4 fis4 |  % c. 14
  g4 ees4 d4 |  % c. 15
  c4 r4 f'16 ees'16 d'16 c'16 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  % c. 0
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
  % c. 0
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
