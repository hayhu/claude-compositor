\version "2.24.4"
% Pieza PS04: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 4/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 132
  c'8\f |  % c. 0 (anacrusa)
  f'8. g'16 \tuplet 3/2 { a'8 g' f' } e'8. f'16 \tuplet 3/2 { g'8 e' c' } |  % c. 1
  \tuplet 3/2 { bes8 c' e' } \tuplet 3/2 { g'8 e' c' } a8. c'16 \tuplet 3/2 { f'8 e' f' } |  % c. 2
  \tuplet 3/2 { c'8 f' a' } f'8. a'16 \tuplet 3/2 { bes'8 a' g' } \tuplet 3/2 { e'8 f' g' } |  % c. 3
  a'8. f'16 \tuplet 3/2 { g'8 d' bes } \tuplet 3/2 { c'8 e' g' } g'8. e'16 |  % c. 4
  c'8. f'16 \tuplet 3/2 { a'8 f' c' } \tuplet 3/2 { a8 c' f' } g'8. a'16 |  % c. 5
  \tuplet 3/2 { a'8 f' c' } \tuplet 3/2 { f'8 e' f' } \tuplet 3/2 { a'8 g' f' } d'8. f'16 |  % c. 6
  e'8. c'16 \tuplet 3/2 { bes8 d' g' } g'8. e'16 \tuplet 3/2 { a8 d' f' } |  % c. 7
  \tuplet 3/2 { a'8 g' f' } \tuplet 3/2 { d'8 g' bes } a8. c'16 \tuplet 3/2 { f'8 g' a' } |  % c. 8
  \tuplet 3/2 { a'8\p f' d' } \tuplet 3/2 { a8 d' f' } e'8. d'16 \tuplet 3/2 { b8 d' f' } |  % c. 9
  g'8. e'16 \tuplet 3/2 { c'8 e' g' } \tuplet 3/2 { a'8 g' f' } e'8. g'16 |  % c. 10
  \tuplet 3/2 { f'8\< d' a } \tuplet 3/2 { d'8 f' a' } \tuplet 3/2 { g'8 f' d' } \tuplet 3/2 { b8 d' f' } |  % c. 11
  e'8.\f g'16 \tuplet 3/2 { f'8 d' b } c'8. g16 \tuplet 3/2 { c'8 e' g' } |  % c. 12
  g'8. a'16 \tuplet 3/2 { g'8 f' e' } \tuplet 3/2 { c'8 e' g' } e'8. f'16 |  % c. 13
  g'8. d'16 \tuplet 3/2 { e'8 c' e' } \tuplet 3/2 { f'8 d' b } \tuplet 3/2 { g8 b d' } |  % c. 14
  c'8. e'16 \tuplet 3/2 { d'8 f' aes' } g'8. e'16 \tuplet 3/2 { c'8 d' e' } |  % c. 15
  f'8. a'16 \tuplet 3/2 { g'8 e' c' } \tuplet 3/2 { b8 d' f' } g'4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 |  % c. 0 (anacrusa)
  f,8. a,16 \tuplet 3/2 { c8 f a } e,8. g,16 \tuplet 3/2 { c8 g, e, } |  % c. 1
  \tuplet 3/2 { c8 e g } \tuplet 3/2 { bes8 g e } f8. c16 \tuplet 3/2 { a,8 g, f, } |  % c. 2
  \tuplet 3/2 { f,8 a, c } f8. c16 e,8. g,16 \tuplet 3/2 { c8 bes, g, } |  % c. 3
  f,8. a,16 bes,8. d16 \tuplet 3/2 { c8 g, e, } \tuplet 3/2 { c,8 e, g, } |  % c. 4
  a,8. c16 \tuplet 3/2 { f8 c a, } \tuplet 3/2 { f,8 a, c } \tuplet 3/2 { f8 e c } |  % c. 5
  a,8. f,16 \tuplet 3/2 { f8 c a, } \tuplet 3/2 { c8 f, a, } \tuplet 3/2 { a,8 bes, d } |  % c. 6
  \tuplet 3/2 { g,8 c e } g,8. bes,16 \tuplet 3/2 { g,8 bes, e } \tuplet 3/2 { d8 a, f, } |  % c. 7
  f8. c16 bes,8. g,16 \tuplet 3/2 { a,8 c f } \tuplet 3/2 { c8 a, f, } |  % c. 8
  f,8. a,16 \tuplet 3/2 { d8 a, f, } \tuplet 3/2 { f,8 a, d } \tuplet 3/2 { f,8 b, g, } |  % c. 9
  e,8. g,16 \tuplet 3/2 { c8 g, e, } \tuplet 3/2 { g,8 c e } \tuplet 3/2 { e,8 a, c } |  % c. 10
  \tuplet 3/2 { d8 a, f, } \tuplet 3/2 { d,8 a, f } g,8. b,16 \tuplet 3/2 { g8 f d } |  % c. 11
  \tuplet 3/2 { b,8 g e } f8. d16 \tuplet 3/2 { c8 g, e, } c,8. g,16 |  % c. 12
  \tuplet 3/2 { e8 c g, } \tuplet 3/2 { c8 e g } \tuplet 3/2 { e8 c g, } c8. g,16 |  % c. 13
  b,8. g,16 \tuplet 3/2 { c8 e g } \tuplet 3/2 { d8 b, g, } d8. f16 |  % c. 14
  e8. c16 d8. f16 \tuplet 3/2 { e8 c g, } \tuplet 3/2 { e,8 g, c } |  % c. 15
  f,8. a,16 \tuplet 3/2 { c8 e g } \tuplet 3/2 { g8 f d } g,4 |  % c. 16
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
