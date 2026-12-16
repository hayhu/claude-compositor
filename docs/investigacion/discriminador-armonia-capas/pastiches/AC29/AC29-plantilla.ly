\version "2.24.4"
% Pieza AC29. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key ges \major
  \time 4/2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 80
  bes1 bes2 bes2 |  % c. 1
  bes1 ges1 |  % c. 2
  aes1 ges4 f4 ees4 des4 |  % c. 3
  ges2 bes2 aes2. a4 |  % c. 4
  bes1 bes2 bes2 |  % c. 5
  bes1 ges2 f2 |  % c. 6
  ees2 aes2 ges4 f4 ees4 f4 |  % c. 7
  aes1 ges1 |  % c. 8
  aes1 bes1 |  % c. 9
  des'2. ces'4 ces'1 |  % c. 10
  ces'1 ces'2 des'2 |  % c. 11
  fes'2. ees'4 ees'1 |  % c. 12
  ees'1 ees'4 ces'4 bes4 aes4 |  % c. 13
  des'1 des'4 ces'4 aes4 ees4 |  % c. 14
  ges1 ges4 f4 bes4 aes4 |  % c. 15
  ges1 ges2 g2 |  % c. 16
  aes1 bes1 |  % c. 17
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
