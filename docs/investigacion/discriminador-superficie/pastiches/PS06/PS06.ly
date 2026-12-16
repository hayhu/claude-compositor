\version "2.24.4"
% Pieza PS06: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key bes \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio" 4 = 40
  f'2\p( ees'16 d'16 c'16 d'16) |  % c. 1
  bes'4.( a'16 g'16) f'8( d'8) |  % c. 2
  c''4.( a'16 f'16) ees'4 |  % c. 3
  f'4( ees'8. c'16) a8.( c'16) |  % c. 4
  d'8.( c'16) bes4 r4 |  % c. 5
  d'4( f'4) bes'4 |  % c. 6
  bes'4.( g'16 ees'16) g'4 |  % c. 7
  f'4( a'4) g'8( ees'8) |  % c. 8
  f'4.( d'16 f'16) bes'4 |  % c. 9
  bes'8.\cresc( a'16) bes'8.( c''16) d''4 |  % c. 10
  c''4.( a'8) f'8( a'8) |  % c. 11
  ees''4.\f( d''16 c''16) c''8( bes'8) |  % c. 12
  c''8.\p( a'16) ees'8.( c'16) a4 |  % c. 13
  a'4.( c''16 a'16) f'8( ees'8) |  % c. 14
  d'8.( g'16) bes'4 des''4\sf |  % c. 15
  bes'8\p( g'8) d''8.( bes'16) a'4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  bes,2. |  % c. 1
  bes,4 r4 d4 |  % c. 2
  c2 r4 |  % c. 3
  c4 a,4 f,4 |  % c. 4
  bes,4 r4 r4 |  % c. 5
  bes,4 r8 d8 f4 |  % c. 6
  ees4 g,4 bes,4 |  % c. 7
  f4 f,4 c4 |  % c. 8
  bes,2 d4 |  % c. 9
  bes,4 d4 f4 |  % c. 10
  f,2 a,4 |  % c. 11
  f4 r4 bes,4 |  % c. 12
  a,2 c4 |  % c. 13
  f,4 r4 a,4 |  % c. 14
  g,4 r4 e4 |  % c. 15
  e4 f4 f,4 |  % c. 16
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
