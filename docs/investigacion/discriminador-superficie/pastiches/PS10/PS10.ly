\version "2.24.4"
% Pieza PS10: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 190
  f4-.\p f4-. \tuplet 3/2 { g16 f e } f8 aes4-. |  % c. 1
  c'4-. c'4-. \tuplet 3/2 { des'16 c' b } c'8 aes4-. |  % c. 2
  g4-. g4-. \tuplet 3/2 { aes16 g f } g8 bes4-. |  % c. 3
  c'4-. e4-. g4-. bes4-. |  % c. 4
  aes4-.\cresc aes4-. \tuplet 3/2 { bes16 aes g } aes8 c'4-. |  % c. 5
  des'4-. des'4-. \tuplet 3/2 { ees'16 des' c' } des'8 e'4-. |  % c. 6
  f'4-.\f aes'4-. c''4\sf( bes'8) g'8 |  % c. 7
  e'4-. \tuplet 3/2 { f'16 e' d' } e'8 c'4 r4 |  % c. 8
  g'4-.\p g'4-. ees'4-. c'4-. |  % c. 9
  f'2( d'4 b4) |  % c. 10
  c'4( f'4 aes'4 f'4) |  % c. 11
  d'4(\cresc f'4 bes'4 aes'4) |  % c. 12
  g'4( \tuplet 3/2 { aes'16 g' f' } g'8 bes'4 g'4) |  % c. 13
  aes'4( ees'4 c'4 \tuplet 3/2 { des'16 c' bes } c'8) |  % c. 14
  f'4-.\f aes'4-. \tuplet 3/2 { aes'16 bes' aes' } f'8 aes'4-. |  % c. 15
  g'4\sf \tuplet 3/2 { aes'16 g' f' } g'8 ees'4-. c'4-. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f,4 r4 c4 r4 |  % c. 1
  aes,4 r4 f,4 r4 |  % c. 2
  e,4 r4 c4 r4 |  % c. 3
  e,4 r4 g,4 r4 |  % c. 4
  f,4 r4 c4 r4 |  % c. 5
  g,4 r4 bes,4 r4 |  % c. 6
  f,2 g,2 |  % c. 7
  c,1 |  % c. 8
  c4 r4 g,4 r4 |  % c. 9
  b,2 d2 |  % c. 10
  c4 r4 c4 r4 |  % c. 11
  bes,1 |  % c. 12
  bes,4 r4 bes,4 r4 |  % c. 13
  aes,1 |  % c. 14
  des2 d2 |  % c. 15
  ees1 |  % c. 16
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
