\version "2.24.4"
% Pieza PV02: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \minor
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 60
  f'8.(\p ees'16 d' c' bes a) |  % c. 1
  bes16( a fis a) d'8 r8 |  % c. 2
  g'8.( d'16) ees'16( c' a c') |  % c. 3
  ees'16( d' ees' g') c'8 r8 |  % c. 4
  d'8.(\mp f'16) bes'8( a'16 bes') |  % c. 5
  c''8.( a'16) fis'8( d'8) |  % c. 6
  bes'8.( g'16) e'8( g'8) |  % c. 7
  d''8.( bes'16) a'16( c'' fis' a') |  % c. 8
  bes'8.( g'16) ees''16( c'' a' c'') |  % c. 9
  bes'16( a' g' fis') d'8 r8 |  % c. 10
  d''8.(\p ees''16) c''16( a' g' a') |  % c. 11
  bes'8.( g'16) ees'16( g' c'' a') |  % c. 12
  bes'8.( c''16) d''8( bes'8) |  % c. 13
  c''8.( ees''16) bes'16( g' c'' bes') |  % c. 14
  a'8.( bes'16) c''8( a'8) |  % c. 15
  c''16( bes' a' bes') c''8( ees''8) |  % c. 16
  d''8.(\< bes'16) f'16( bes' d'' bes') |  % c. 17
  ees''8.( c''16) f'16( a' c'' ees'') |  % c. 18
  f''8.(\f d''16) bes'16( f' d' f') |  % c. 19
  ees''8.(\p c''16) a'16( f' a' c'') |  % c. 20
  bes'8.( aes'16) f'16( d' f' aes') |  % c. 21
  g'8.( bes'16) ees''8( bes'8) |  % c. 22
  d''8.( bes'16) c''16( ees'' a' c'') |  % c. 23
  bes'4 r4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  bes,8 f a f |  % c. 1
  d8 a fis a |  % c. 2
  g,8 d a, ees |  % c. 3
  c16 g ees g c g ees g |  % c. 4
  bes,8 f d f |  % c. 5
  fis,8 d a d |  % c. 6
  g,8 d c e |  % c. 7
  d16 g bes g d, fis a fis |  % c. 8
  g,16 d g d a, c ees c |  % c. 9
  d8 a, d, r8 |  % c. 10
  g,8 d a, ees |  % c. 11
  g,16 bes, d bes, a, c ees c |  % c. 12
  d8 f bes f |  % c. 13
  ees8 c e c |  % c. 14
  f8 c a c |  % c. 15
  a,16 c ees c a, c ees c |  % c. 16
  bes,16 d f d bes, d f d |  % c. 17
  a,16 c ees c a, c ees c |  % c. 18
  bes,16 f bes f bes, f bes f |  % c. 19
  a,8 c ees c |  % c. 20
  bes,8 d aes d |  % c. 21
  g,8 bes, ees bes, |  % c. 22
  f8 d f, ees |  % c. 23
  bes,4 r4 |  % c. 24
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
