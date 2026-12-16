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
  ges,8 bes, des bes, bes, des ges des bes, ees ges ees bes, des ges des |  % c. 1
  bes,8 des ges des bes, des f des ges, bes, ees bes, ges, bes, ees bes, |  % c. 2
  aes,8 ces ees ces aes, ces ees ces aes, ces aes, ces aes, ces f, aes, |  % c. 3
  ges,8 bes, des bes, bes, des ges des aes, ces f ces aes, ces ees ges |  % c. 4
  ges,8 des ges des ges, des ges des bes, ees ges ees bes, ees ges ees |  % c. 5
  c8 ees ges ees c ees ges ees aes, des aes, des aes, ces aes, ces |  % c. 6
  ges,8 bes, ges, bes, aes, ces ees ces aes, ces ees ces aes, ces ges, ces |  % c. 7
  f,8 aes, ces aes, f, aes, ces f ges, bes, des bes, ges, bes, des bes, |  % c. 8
  ces8 ees ces ees aes, ces ees ces bes, des fes des bes, des fes des |  % c. 9
  ces8 ees ges ees ces ees ges ees ees ges ees ges ces eses ges eses |  % c. 10
  ces8 eses ges eses aes, ces eses ges ces eses aes eses des fes bes fes |  % c. 11
  ces8 ges ces' ges ces ges ces' ges ces ees ges ces' ges ees ces ees |  % c. 12
  ees8 ges bes ges ees ges bes ges ces' aes ges aes ges ees ces ees |  % c. 13
  des8 ges bes ges des ges bes ges f aes f aes f ces aes, ces |  % c. 14
  ges,8 bes, des bes, ges, bes, des bes, ges, ces ees ces f, aes, ces f |  % c. 15
  bes,8 des bes, des ges, bes, des bes, bes, ees bes, ees bes, des bes, des |  % c. 16
  ces8 ees ces ees ces f ces f <bes, des ges>1 |  % c. 17
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  ges,1 des1 |  % c. 1
  ges,2 f,2 ees,1 |  % c. 2
  ces,1 des,1 |  % c. 3
  ges,1 des2. c4 |  % c. 4
  bes,1 ees,1 |  % c. 5
  aes,1 des1 |  % c. 6
  ees2 ces2 ces2 aes,2 |  % c. 7
  des1 ges,1 |  % c. 8
  ces1 ges,1 |  % c. 9
  <ces, ces>1 ges,2 ces,2 |  % c. 10
  aes,1. ges,2 |  % c. 11
  ces,1 ges,1 |  % c. 12
  ees,1 ces1 |  % c. 13
  des1 des,1 |  % c. 14
  ges,1 ees2 des2 |  % c. 15
  ges,1 ees,1 |  % c. 16
  aes,2 des,2 <ges,, ges,>1 |  % c. 17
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
