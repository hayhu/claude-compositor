\version "2.24.4"
% Pieza PS15: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \minor
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 168
  c'4\p( des'4 bes4) |  % c. 1
  aes2 c'4 |  % c. 2
  bes4( aes4 g4) |  % c. 3
  aes4( c'4 ees'4) |  % c. 4
  f'4( des'4 aes4) |  % c. 5
  c'2 ees'4 |  % c. 6
  des'4( c'4 bes4) |  % c. 7
  aes4( c'4 ees'4) |  % c. 8
  fes'4\<( ees'4 d'4) |  % c. 9
  des'2 bes4 |  % c. 10
  aes4\!( g4) bes4 |  % c. 11
  ees'4\f( g'4 f'8 des'8) |  % c. 12
  c'4( aes4) bes4\p |  % c. 13
  c'4( aes4 c'4) |  % c. 14
  bes4( des'4 f'4) |  % c. 15
  c'2\pp aes4 |  % c. 16
  bes4( aes4 g4) |  % c. 17
  f4( aes4 c'4) |  % c. 18
  des'2 r4 |  % c. 19
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  aes,4 bes,4 g,4 |  % c. 1
  f,2. |  % c. 2
  g,4 f,4 e,4 |  % c. 3
  f,2 c4 |  % c. 4
  des,2. |  % c. 5
  aes,2. |  % c. 6
  bes,4 aes,4 g,4 |  % c. 7
  aes,2 ees,4 |  % c. 8
  g,4 aes,4 bes,4 |  % c. 9
  aes,2. |  % c. 10
  ees,2 g,4 |  % c. 11
  aes,2. |  % c. 12
  aes,2 g,4 |  % c. 13
  aes,2. |  % c. 14
  bes,2 des4 |  % c. 15
  f,2. |  % c. 16
  g,4 f,4 e,4 |  % c. 17
  f,2 ees,4 |  % c. 18
  des,2 r4 |  % c. 19
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "bajo" \with { midiInstrument = "acoustic grand" } \bajo
  >>
  \layout { }
  \midi { }
}
