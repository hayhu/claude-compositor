\version "2.24.4"
% Pieza PV07: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \major
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante cantabile" 4 = 56
  g8( c'8) |  % c. 0
  e'4.( f'32 e'32 d'32 e'32) g'8( e'8) |  % c. 1
  c'8.( d'32 e'32) d'8( c'8) b8( c'8) |  % c. 2
  e'8.( f'32 g'32) c''8( g'8) e'8( c'8) |  % c. 3
  d'8.( f'16) e'8( g'8) a'8( c''8) |  % c. 4
  e''4( d''16 c''16 b'16 c''16) g'8 r8 |  % c. 5
  e'8.( g'32 f'32) e'8( d'8) c'4 |  % c. 6
  g'4 r8 e''16( d''16 c''16 b'16 a'16 g'16) |  % c. 7
  a'8.( c''16) fis'8( a'8) d''8( c''8) |  % c. 8
  b'4( a'16 g'16 f'16 d'16) e'8( g'8) |  % c. 9
  a'8.( bes'32 a'32) g'8( f'8) e'8( f'8) |  % c. 10
  g'4( f'8) b'8( d''8 f''8) |  % c. 11
  e''8.( g''32 c'''32) c'''8( a''8) g''8( e''8) |  % c. 12
  f''8.( d''16) c''16( e''16 g''16 e''16) d''8.( c''32 d''32) |  % c. 13
  c''4 r8 e'16( f'16) g'8( c''8) |  % c. 14
  e''4.( g''16 e''16) c''8( e''8) |  % c. 15
  d''4( b'16 c''16 d''16 b'16) g'8( d''8) |  % c. 16
  c''8.( e''16) d''8( b'8) a'8( fis'8) |  % c. 17
  g'8.( a'32 b'32) d''8( b'8) g'8 r8 |  % c. 18
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c8 g e g c g |  % c. 1
  c4 \tuplet 3/2 { e16 g c' } \tuplet 3/2 { g16 e g } c4 |  % c. 2
  c8 e g c' g e |  % c. 3
  g,8 f c e f, a |  % c. 4
  c4 \tuplet 3/2 { e16 g c' } \tuplet 3/2 { e'16 c' g } e8 c8 |  % c. 5
  c8 g e g c4 |  % c. 6
  c8 e g e c g, |  % c. 7
  fis,4 \tuplet 3/2 { a,16 c d } \tuplet 3/2 { fis16 d c } a,4 |  % c. 8
  g,8 d f d c e |  % c. 9
  f,4 \tuplet 3/2 { a,16 c f } \tuplet 3/2 { a16 f c } a,4 |  % c. 10
  b,8 d g f d b, |  % c. 11
  e8 g a e g c' |  % c. 12
  f8 a g e g, f |  % c. 13
  c4 \tuplet 3/2 { e16 g c' } \tuplet 3/2 { g16 e g } c4 |  % c. 14
  c8 g e g c g |  % c. 15
  b,4 \tuplet 3/2 { d16 g b } \tuplet 3/2 { g16 d b, } d8 b,8 |  % c. 16
  a,8 e g, d d a, |  % c. 17
  g,4 \tuplet 3/2 { b,16 d f } \tuplet 3/2 { g16 f d } g,4 |  % c. 18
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
