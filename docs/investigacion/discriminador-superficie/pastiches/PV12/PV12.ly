\version "2.24.4"
% Pieza PV12: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante espressivo" 4 = 72
  c'8.\p a16 \tuplet 3/2 { c'16 d' c' } \tuplet 3/2 { bes16 a g } |  % c. 1
  a8 \tuplet 3/2 { c'16 f' e' } d'4 |  % c. 2
  c'8. a16 \tuplet 3/2 { f16 a c' } \tuplet 3/2 { f'16 e' d' } |  % c. 3
  c'8 \tuplet 3/2 { e'16 d' c' } bes4 |  % c. 4
  a8 \tuplet 3/2 { g16 a c' } f'8. e'16 |  % c. 5
  f'8 \tuplet 3/2 { e'16 d' f' } g'8 \tuplet 3/2 { f'16 e' d' } |  % c. 6
  a'4 g'8 \tuplet 3/2 { e'16 f' g' } |  % c. 7
  f'8 \tuplet 3/2 { e'16 d' cis' } d'8 \tuplet 3/2 { f'16 g' f' } |  % c. 8
  e'8. c'16 \tuplet 3/2 { bes16 a g } \tuplet 3/2 { e16 g bes } |  % c. 9
  a4 \tuplet 3/2 { bes16 d' f' } \tuplet 3/2 { d'16 c' bes } |  % c. 10
  a8. c'16 \tuplet 3/2 { f'16 g' a' } \tuplet 3/2 { g'16 f' c' } |  % c. 11
  e'8 \tuplet 3/2 { g'16 e' c' } bes8 \tuplet 3/2 { g16 a bes } |  % c. 12
  \tuplet 3/2 { c'16 d' c' } \tuplet 3/2 { bes16 g e } f4 |  % c. 13
  a8 \tuplet 3/2 { cis'16 e' a' } \tuplet 3/2 { f'16 e' d' } \tuplet 3/2 { b16 d' f' } |  % c. 14
  e'8 \tuplet 3/2 { cis'16 d' e' } f'8 \tuplet 3/2 { a'16 g' f' } |  % c. 15
  e'8 \tuplet 3/2 { a'16 e' c' } d'8 \tuplet 3/2 { b16 gis b } |  % c. 16
  c'4 \tuplet 3/2 { e'16 d' c' } \tuplet 3/2 { b16 a gis } |  % c. 17
  a4 \tuplet 3/2 { c'16 ees' fis' } \tuplet 3/2 { a'16 fis' ees' } |  % c. 18
  d'8\< \tuplet 3/2 { fis'16 a' g' } fis'8 \tuplet 3/2 { c'16 d' fis' } |  % c. 19
  g'8. d'16 \tuplet 3/2 { ees'16 g' f' } \tuplet 3/2 { ees'16 d' c' } |  % c. 20
  c'8 \tuplet 3/2 { f'16 a' f' } ees'8 \tuplet 3/2 { f'16 g' a' } |  % c. 21
  bes'4\f \tuplet 3/2 { a'16 g' f' } \tuplet 3/2 { d'16 f' d' } |  % c. 22
  e'8\> \tuplet 3/2 { g'16 e' c' } f'8 \tuplet 3/2 { a'16 f' c' } |  % c. 23
  bes8\p \tuplet 3/2 { d'16 c' bes } g4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a } |  % c. 1
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { d16 f bes } |  % c. 2
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a } |  % c. 3
  g,8 \tuplet 3/2 { c16 e bes } g,8 \tuplet 3/2 { c16 e bes } |  % c. 4
  f,8 \tuplet 3/2 { c16 f a } a,8 \tuplet 3/2 { c16 f a } |  % c. 5
  d,8 \tuplet 3/2 { a,16 d f } d,8 \tuplet 3/2 { bes,16 e g } |  % c. 6
  d,8 \tuplet 3/2 { a,16 d f } d,8 \tuplet 3/2 { bes,16 e g } |  % c. 7
  d,8 \tuplet 3/2 { a,16 d f } bes,8 \tuplet 3/2 { d16 f g } |  % c. 8
  c,8 \tuplet 3/2 { g,16 c e } c,8 \tuplet 3/2 { bes,16 e g } |  % c. 9
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { d16 f bes } |  % c. 10
  f,8 \tuplet 3/2 { c16 f a } f,8 \tuplet 3/2 { c16 f a } |  % c. 11
  g,8 \tuplet 3/2 { c16 e bes } g,8 \tuplet 3/2 { c16 e g } |  % c. 12
  g,8 \tuplet 3/2 { bes,16 c e } f,8 \tuplet 3/2 { c16 f a } |  % c. 13
  a,8 \tuplet 3/2 { e16 a cis' } a,8 \tuplet 3/2 { d16 f b } |  % c. 14
  a,8 \tuplet 3/2 { e16 a cis' } d,8 \tuplet 3/2 { a,16 d f } |  % c. 15
  e,8 \tuplet 3/2 { a,16 c e } e,8 \tuplet 3/2 { gis,16 b, d } |  % c. 16
  a,8 \tuplet 3/2 { e16 a c' } a,8 \tuplet 3/2 { e16 a c' } |  % c. 17
  c,8 \tuplet 3/2 { a,16 c ees } c,8 \tuplet 3/2 { fis,16 a, ees } |  % c. 18
  d,8 \tuplet 3/2 { a,16 c fis } d,8 \tuplet 3/2 { a,16 c fis } |  % c. 19
  g,8 \tuplet 3/2 { d16 g bes } ees,8 \tuplet 3/2 { c16 ees g } |  % c. 20
  f,8 \tuplet 3/2 { c16 ees a } f,8 \tuplet 3/2 { c16 ees a } |  % c. 21
  bes,8 \tuplet 3/2 { f16 bes d' } bes,8 \tuplet 3/2 { f16 bes d' } |  % c. 22
  bes,8 \tuplet 3/2 { c16 e g } a,8 \tuplet 3/2 { c16 f a } |  % c. 23
  bes,8 \tuplet 3/2 { d16 f g } bes,4 |  % c. 24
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
