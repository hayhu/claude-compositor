\version "2.24.4"
% Pieza PI03: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \major
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante cantabile" 4 = 56
  g8. g16 |  % c. 0
  e'4.( f'16 e'16) d'8( c'8) |  % c. 1
  g'4.( a'16 g'16) f'8( e'8) |  % c. 2
  e'8.( d'16) b4 r8 g'8 |  % c. 3
  f'8( d'8) c'8( e'8) a'4 |  % c. 4
  g'4.( a'16 g'16) f'8( e'8) |  % c. 5
  e'8.( f'32 e'32) c'4 r4 |  % c. 6
  r4 r8 c'8( e'8 g'8) |  % c. 7
  a'4.( g'16 fis'16) d'8( c'8) |  % c. 8
  b8.( c'32 d'32) f'4 e'8( g'8) |  % c. 9
  a'4.( bes'16 a'16) f'8( e'8) |  % c. 10
  d'4.( f'16 e'16) g'8( b'8) |  % c. 11
  c''4 ~ c''16( b'16 a'16 g'16) e'8.( g'16) |  % c. 12
  a'4 g'8.( e'16) d'4\trill |  % c. 13
  c'8.( e'32 d'32) c'4 r8 g8 |  % c. 14
  e'4.( f'16 e'16) d'8( c'8) |  % c. 15
  d'4.( e'16 d'16) c'8( b8) |  % c. 16
  e'4( d'8.) b16( a4) |  % c. 17
  b8.( c'32 d'32) f'4 d'8 r8 |  % c. 18
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c8 \tuplet 3/2 { g16 c' e' } c'8 g8 e8 g8 |  % c. 1
  c8 \tuplet 3/2 { g16 c' e' } c'8 g8 e8 g8 |  % c. 2
  c8 \tuplet 3/2 { g,16 b, d } f8 d8 b,8 g,8 |  % c. 3
  g,8 \tuplet 3/2 { b,16 d f } c8 e8 f8 a8 |  % c. 4
  c8 \tuplet 3/2 { g16 c' e' } c'8 g8 e8 g8 |  % c. 5
  c8 \tuplet 3/2 { e16 g c' } g4 c4 |  % c. 6
  c4 \tuplet 3/2 { g,16 c e } \tuplet 3/2 { g16 e c } g,4 |  % c. 7
  fis8 \tuplet 3/2 { a16 c' d' } c'8 a8 fis8 d8 |  % c. 8
  g,8 \tuplet 3/2 { b,16 d f } d8 b,8 c8 e8 |  % c. 9
  f,8 \tuplet 3/2 { c16 f a } c'8 a8 f8 c8 |  % c. 10
  b,8 \tuplet 3/2 { d16 f g } b8 g8 f8 d8 |  % c. 11
  e8 \tuplet 3/2 { g16 c' e' } a,8 e8 g,8 e8 |  % c. 12
  f8 \tuplet 3/2 { a16 c' d' } g8 e8 g,8 f8 |  % c. 13
  c8 \tuplet 3/2 { g16 c' e' } c'8 g8 c4 |  % c. 14
  c8 \tuplet 3/2 { g16 c' e' } c'8 g8 e8 g8 |  % c. 15
  b,8 \tuplet 3/2 { d16 g b } g8 d8 b,8 d8 |  % c. 16
  a,8 \tuplet 3/2 { c16 e a } g8 d8 d8 fis8 |  % c. 17
  g,8 \tuplet 3/2 { b,16 d f } d8 b,8 g,4 |  % c. 18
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
