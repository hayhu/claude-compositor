\version "2.24.4"
% Pieza PV08: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key bes \major
  \time 3/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 72
  f'8.(\p g'32 f') d'16( bes) |  % c. 1
  e'8( g'16) bes'16 a'32( g' f' e') |  % c. 2
  fis'16( a') c''8~ c''32( bes' a' g') |  % c. 3
  bes'16.( a'32) g'8 d'16( f') |  % c. 4
  bes'8( g'16) ees'16 f'32(\< g' a' bes') |  % c. 5
  c''8.(\mf a'16) f'16( ees') |  % c. 6
  ees'32( d' ees' f') a'8( c''16 a') |  % c. 7
  g'8( bes'16) ees'16( g'32\< bes' c'' d'') |  % c. 8
  ees''8.(\f d''32 c'') a'16( f') |  % c. 9
  ees'8~\> ees'32( f' g' ees') d'16( c') |  % c. 10
  bes8\p r16 d'16( f' bes') |  % c. 11
  f'16.( g'32) bes'16( a' g' f') |  % c. 12
  d'32( ees' f' ees') d'8 bes16( c') |  % c. 13
  ees'8( g'16) c''16( bes'32 a' g' f') |  % c. 14
  a'8.( g'32 f') e'16( d') |  % c. 15
  d'8( f'16) bes'16( a'32 bes' c'' bes') |  % c. 16
  bes'16.( a'32) g'16( f' ees' d') |  % c. 17
  fis'8(\mf a'16) c''16( bes'32 a' g' fis') |  % c. 18
  g'8.( fis'32 g') bes'16( g') |  % c. 19
  bes'8( g'16) e'16( c'32 d' e' f') |  % c. 20
  a'8.( f'16) d'16( f'32 a') |  % c. 21
  b'8( g'16) f'16( d'32 e' f' d') |  % c. 22
  c'8(\p e'16) g'16( e'32 f' g' e') |  % c. 23
  c''8.( b'32 a') g'16( e') |  % c. 24
  e'16( g') c''8. bes'16 |  % c. 25
  bes'8.(\> g'16) e'8\! |  % c. 26
  a'8(\p f'16) d'16( e'32 f' g' a') |  % c. 27
  c''8.( bes'32 a') f'16( c') |  % c. 28
  d'8( f'16) a'16( g'32 f' e' d') |  % c. 29
  c'8.( f'32 a') c''16( a') |  % c. 30
  e'8(\< g'16) a'16( g'32 f' e' cis') |  % c. 31
  d'8(\! c'32 d' ees' c') bes8 |  % c. 32
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  bes,4 d8 |  % c. 1
  g,4 e8 |  % c. 2
  e4 fis8 |  % c. 3
  g4 f8 |  % c. 4
  ees4. |  % c. 5
  a,4 c8 |  % c. 6
  a,4 bes,8 |  % c. 7
  c4 bes,8 |  % c. 8
  a,4 c8 |  % c. 9
  a,4 f,8 |  % c. 10
  bes,4 d8 |  % c. 11
  bes,4. |  % c. 12
  d4 bes,8 |  % c. 13
  c4 ees8 |  % c. 14
  d4 f8 |  % c. 15
  f4 d8 |  % c. 16
  f4. |  % c. 17
  fis4 d8 |  % c. 18
  g4 g,8 |  % c. 19
  c4 bes,8 |  % c. 20
  d4 f8 |  % c. 21
  g,4 b,8 |  % c. 22
  c4 e8 |  % c. 23
  c4 g,8 |  % c. 24
  c4 d8 |  % c. 25
  e4. |  % c. 26
  d4 f8 |  % c. 27
  f4 c8 |  % c. 28
  d4 a,8 |  % c. 29
  f4 e8 |  % c. 30
  cis4 a,8 |  % c. 31
  bes,4. |  % c. 32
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
