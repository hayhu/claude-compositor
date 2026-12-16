\version "2.24.4"
% Pieza PS13: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key aes \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 96
  c'2\p ees'8( c'8) |  % c. 1
  des'4.( c'8 bes4) |  % c. 2
  ees'4( g'4) c'8( bes8) |  % c. 3
  aes2 c'4 |  % c. 4
  ees'2 f'8( ees'8) |  % c. 5
  ees'4( g'4 bes'4) |  % c. 6
  c''4( aes'4 bes'4) |  % c. 7
  aes'2 ees'8( des'8) |  % c. 8
  c'4.( des'8 c'8 aes8) |  % c. 9
  g4( bes4 des'4) |  % c. 10
  c'4.( ees'8 c'8 bes8) |  % c. 11
  aes2 c'8\< ees'8 |  % c. 12
  aes'4( des''4 c''4) |  % c. 13
  bes'4.\>( g'8 e'4) |  % c. 14
  f'4( aes'8 f'8 des'8 bes8) |  % c. 15
  aes4\p ees'8( c'8 aes4) |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  aes,2 ees4 |  % c. 1
  bes,2 g,4 |  % c. 2
  c2 g,4 |  % c. 3
  aes,4 c4 ees4 |  % c. 4
  aes,2 c4 |  % c. 5
  des2 g,4 |  % c. 6
  c4 ees4 g,4 |  % c. 7
  aes,2 ees4 |  % c. 8
  aes,4 c4 ees4 |  % c. 9
  bes,2 g,4 |  % c. 10
  c2 g,4 |  % c. 11
  aes,2 c4 |  % c. 12
  aes,2 ees4 |  % c. 13
  g,2 c4 |  % c. 14
  f,2 ees,4 |  % c. 15
  aes,2. |  % c. 16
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
