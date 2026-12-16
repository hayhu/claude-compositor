\version "2.24.4"
% Pieza PS21: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \minor
  \time 9/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 72
  d'4\p ees'8 d'4 bes8 g8( bes d') |  % c. 1
  g'4( f'8) ees'4( d'8) c'4 a8 |  % c. 2
  bes4 d'8 g'4 bes'8 g'8( f' d') |  % c. 3
  f'4 d'8 ees'4 c'8 d'4 bes8 |  % c. 4
  d'8( f' bes') a'4 f'8 g'4 e'8 |  % c. 5
  f'8( a' c'') a'4 fis'8 g'4 f'8 |  % c. 6
  d'4 bes'8 a'4 c''8 bes'4 g'8 |  % c. 7
  a'4 c''8 a'8( g' fis') g'4. |  % c. 8
  d'4\p ees'8 d'4 g'8 aes'4 f'8 |  % c. 9
  g'4. bes'4 g'8 ees'8( f' g') |  % c. 10
  c''4( bes'8) bes'8( aes' g') aes'4 f'8 |  % c. 11
  d'4 f'8 bes'4 aes'8 g'4 bes'8\< |  % c. 12
  c''4( bes'8) aes'4 f'8 g'4 bes'8 |  % c. 13
  ees''4\f( d''8) bes'4 aes'8 g'4 bes'8\> |  % c. 14
  c''4( bes'8) aes'4 f'8 d'4 f'8\! |  % c. 15
  aes'4\p c''8 g'4 ees'8 d'4. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  g,8 d16 g bes g g,8 d16 g bes g g,8 d g |  % c. 1
  g,8 d16 g bes g g,8 d16 g bes g d,8 a, c |  % c. 2
  g,8 d16 g bes g g,8 d16 g bes g bes,8 d g |  % c. 3
  f,8 bes,16 d f d f,8 a,16 c ees c bes,8 d f |  % c. 4
  bes,8 d16 f bes f f,8 c16 f a f c8 e g |  % c. 5
  c8 f16 a c' a d8 fis16 a c' a g,8 b, f |  % c. 6
  bes,8 d16 f bes f f,8 c16 f a f c8 e16 g bes g |  % c. 7
  c8 f16 a c' a d8 fis16 a c' a g,8 d g |  % c. 8
  g,8 d16 g bes g g,8 d16 g bes g bes,8 f aes |  % c. 9
  bes,8 ees16 g bes g bes,8 ees16 g bes g bes,8 ees g |  % c. 10
  bes,8 ees16 g bes g bes,8 ees16 g bes g f,8 bes, aes |  % c. 11
  d8 f16 bes d' bes d8 f16 bes d' bes ees8 g bes |  % c. 12
  aes,8 d16 f bes f aes,8 d16 f bes f g,8 bes, ees |  % c. 13
  aes,8 d16 f aes f aes,8 d16 f aes f g,8 bes, ees |  % c. 14
  aes,8 d16 f c' f aes,8 d16 f aes f aes,8 c f |  % c. 15
  aes,8 c16 f aes f bes,8 ees16 g bes g bes,8 d aes |  % c. 16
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
