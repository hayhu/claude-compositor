\version "2.24.4"
% Pieza PI06: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante espressivo" 4 = 72
  c'8\p( \tuplet 3/2 { a16 bes c' } f'4)  |  % c. 1
  \tuplet 3/2 { f'16( e' f' } a'8 g'8 f'8)  |  % c. 2
  a'8( \tuplet 3/2 { g'16 f' e' } f'8 c'8)  |  % c. 3
  d'8( c'8 \tuplet 3/2 { bes16 c' bes } g8)  |  % c. 4
  a4 r8 a8  |  % c. 5
  \tuplet 3/2 { d'16( e' f' } a'8 g'8 e'8)  |  % c. 6
  \tuplet 3/2 { d'16( e' f' } a'8 g'8 e'8)  |  % c. 7
  f'4( \tuplet 3/2 { g'16 f' e' } d'8)  |  % c. 8
  c'8( \tuplet 3/2 { d'16 e' f' } g'8 e'8)  |  % c. 9
  \tuplet 3/2 { f'16( e' f' } a'8 g'8 f'8)  |  % c. 10
  a'8( \tuplet 3/2 { g'16 f' e' } f'8 c'8)  |  % c. 11
  d'8( c'8 \tuplet 3/2 { bes16 c' bes } g8)  |  % c. 12
  \tuplet 3/2 { bes16( a g } e8 f8) r8  |  % c. 13
  \tuplet 3/2 { a16( b cis' } e'8 d'8 b8)  |  % c. 14
  \tuplet 3/2 { a16( b cis' } e'8 f'8 d'8)  |  % c. 15
  c'8( \tuplet 3/2 { e'16 d' c' } b8 gis8)  |  % c. 16
  a4 r8 c'8  |  % c. 17
  ees'8( \tuplet 3/2 { d'16 ees' ges' } a'8 ges'8)  |  % c. 18
  fis'8( \tuplet 3/2 { g'16 fis' e' } d'8 c'8)  |  % c. 19
  bes8(\< \tuplet 3/2 { a16 bes d' } g'8 ees'8)  |  % c. 20
  f'8( \tuplet 3/2 { a'16 g' f' } ees'8 \tuplet 3/2 { f'16 g' a' }  |  % c. 21
  bes'4)\f ~ \tuplet 3/2 { bes'16(\> a' g' } \tuplet 3/2 { f'16 g' f' }  |  % c. 22
  e'8 \tuplet 3/2 { g'16 f' e' } f'8 c'8)\p  |  % c. 23
  bes8( \tuplet 3/2 { a16 bes c' } d'4)  |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a }  |  % c. 1
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { d16 f bes }  |  % c. 2
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a }  |  % c. 3
  g,8 \tuplet 3/2 { c16 e bes } g,8 \tuplet 3/2 { c16 e bes }  |  % c. 4
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a }  |  % c. 5
  d,8 \tuplet 3/2 { a,16 d f } d,8 \tuplet 3/2 { bes,16 e g }  |  % c. 6
  d,8 \tuplet 3/2 { a,16 d f } d,8 \tuplet 3/2 { bes,16 e g }  |  % c. 7
  d,8 \tuplet 3/2 { a,16 d f } bes,8 \tuplet 3/2 { d16 f g }  |  % c. 8
  c,8 \tuplet 3/2 { g,16 c e } c,8 \tuplet 3/2 { g,16 bes, e }  |  % c. 9
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { d16 f bes }  |  % c. 10
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a }  |  % c. 11
  g,8 \tuplet 3/2 { c16 e bes } g,8 \tuplet 3/2 { c16 e bes }  |  % c. 12
  g,8 \tuplet 3/2 { c16 e bes } f,8 \tuplet 3/2 { c16 f a }  |  % c. 13
  a,8 \tuplet 3/2 { e16 a cis' } a,8 \tuplet 3/2 { d16 f b }  |  % c. 14
  a,8 \tuplet 3/2 { e16 a cis' } d,8 \tuplet 3/2 { a,16 d f }  |  % c. 15
  e,8 \tuplet 3/2 { a,16 c e } e,8 \tuplet 3/2 { gis,16 b, d }  |  % c. 16
  a,8 \tuplet 3/2 { e16 a c' } a,8 \tuplet 3/2 { e16 a c' }  |  % c. 17
  c8 \tuplet 3/2 { ees16 ges a } c8 \tuplet 3/2 { ees16 ges a }  |  % c. 18
  d,8 \tuplet 3/2 { a,16 c fis } d,8 \tuplet 3/2 { a,16 c fis }  |  % c. 19
  g,8 \tuplet 3/2 { d16 g bes } ees,8 \tuplet 3/2 { g,16 c ees }  |  % c. 20
  f,8 \tuplet 3/2 { c16 ees a } f,8 \tuplet 3/2 { c16 ees a }  |  % c. 21
  bes,8 \tuplet 3/2 { f16 bes d' } bes,8 \tuplet 3/2 { f16 bes d' }  |  % c. 22
  bes,8 \tuplet 3/2 { c16 e g } a,8 \tuplet 3/2 { c16 f a }  |  % c. 23
  bes,8 \tuplet 3/2 { d16 f g } bes,8 \tuplet 3/2 { d16 f g }  |  % c. 24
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
