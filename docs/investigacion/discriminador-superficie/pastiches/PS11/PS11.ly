\version "2.24.4"
% Pieza PS11: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 96
  e'4.\p( d'8 c'4 g4) |  % c. 1
  f'8( e' d'4 c'8 a gis4) |  % c. 2
  a4( g8 b e'4 d'8 c') |  % c. 3
  d'4( c'8 a g2) |  % c. 4
  g4(\< c'8 e' g'4 f'8 e') |  % c. 5
  f'4(\mf d'8 f' e'4 d') |  % c. 6
  g'4( e'8 d' c' d' e'4) |  % c. 7
  d'8(\> b c' a g4)\! d'4 |  % c. 8
  b4(\p e'8 g' d'4 b) |  % c. 9
  d'4( e'8 c' d'2) |  % c. 10
  g'4(\f a'8 g' d' g' e'4) |  % c. 11
  g'4(\> e' f' d'8 b)\! |  % c. 12
  c'8(\p e' g'4 e'8 d' c'4) |  % c. 13
  f'8( e' d' b c'4 e') |  % c. 14
  f'4(\< e'8 g' d'4\> c'8 e') |  % c. 15
  c'8(\p a b4 c'2) |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  c,8\p g, c e g e c g, |  % c. 1
  f,8 d g, f e, c e, b, |  % c. 2
  e,8 b, d g c g e g |  % c. 3
  d8 b, c fis b, d g d |  % c. 4
  c,8 g, e g c' g e g |  % c. 5
  f,8 d g, f e, c e, b, |  % c. 6
  e,8 b, d g c g e g |  % c. 7
  d8 b, c fis b, d g4 |  % c. 8
  f8 b e g d g fis b |  % c. 9
  d8 b c g b, d g fis |  % c. 10
  f8 b e g d g c e |  % c. 11
  b,8 e c cis d f g,4 |  % c. 12
  c,8 g, c e g e c g, |  % c. 13
  f,8 d g, f e, c g c |  % c. 14
  f,8 c e, c d, b, c, g, |  % c. 15
  f,8 a, g, f e,2 |  % c. 16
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
