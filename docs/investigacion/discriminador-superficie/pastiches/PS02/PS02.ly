\version "2.24.4"
% Pieza PS02: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key d \minor
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 132
  a4\p d'4 e'8( f'8) |  % c. 1
  g'4 e'8( g'8) f'4 |  % c. 2
  d'8( f'8) a'4 f'8( d'8) |  % c. 3
  e'4 cis'8( b8) a4 |  % c. 4
  c'8( e'8) g'4 e'8( c'8) |  % c. 5
  d'8( b8) d'8( g'8) d'4 |  % c. 6
  f'8( g'8 f'8 d'8) bes4 |  % c. 7
  e'4 cis'8( e'8) d'4 |  % c. 8
  bes8( d'8) f'4 e'8( cis'8) |  % c. 9
  d'4 r8 a8\mf d'8( e'8) |  % c. 10
  f'4 g'8( f'8 e'8 d'8) |  % c. 11
  g'4 e'8( g'8) f'8( d'8) |  % c. 12
  f'8( e'8) d'4 a4 |  % c. 13
  e'4. cis'8 e'4 |  % c. 14
  g'4 e'8( c'8 e'8 g'8) |  % c. 15
  g'4 d'2 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  d2\p a,4 |  % c. 1
  d2. |  % c. 2
  d4 f4 d4 |  % c. 3
  cis2 e4 |  % c. 4
  c2 e4 |  % c. 5
  b,2 g,4 |  % c. 6
  bes,4 d4 aes,4 |  % c. 7
  a,4 g,4 f,4 |  % c. 8
  g,4 a,2 |  % c. 9
  d2 r4 |  % c. 10
  d2\mf a,4 |  % c. 11
  d2. |  % c. 12
  d4 f4 a,4 |  % c. 13
  cis2 a,4 |  % c. 14
  c2 e4 |  % c. 15
  b,2. |  % c. 16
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
