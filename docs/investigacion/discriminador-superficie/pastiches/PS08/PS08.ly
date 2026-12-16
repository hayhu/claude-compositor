\version "2.24.4"
% Pieza PS08: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key bes \major
  \time 12/8
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 66
  d'4.~\p( d'8 es' f' g'4. e'4. |  % c. 1
  f'2. d'4 c'8 bes4.) |  % c. 2
  f'4.( bes'4. a'4. c''4. |  % c. 3
  bes'4. d''4 c''8 bes'2.) |  % c. 4
  d''4.( bes'4. a'4. g'4. |  % c. 5
  f'4. a'4 d''8 b'4. as'4.) |  % c. 6
  g'4.(\< bes'4 c''8 e''2. |  % c. 7
  f''4.\mf es''8 c'' a' bes'4.\> c''4 a'8) |  % c. 8
  bes'2.\p( g'4. e'4. |  % c. 9
  f'4.~ f'8 d' c' bes2.) |  % c. 10
  f'2.( c''4. a'4. |  % c. 11
  bes'4. f'8 d' a bes2.\pp) |  % c. 12
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  bes,,8 f, d f d f, g,,8 des, bes, e bes, des, |  % c. 1
  bes,,8 f, d f d f, bes,,8 f, d bes d f, |  % c. 2
  bes,,8 f, d f d f, fis,,8 c, a, es a, c, |  % c. 3
  bes,,8 f, d f d f, bes,,8 f, d bes d f, |  % c. 4
  bes,,8 f, d f d f, a,,8 e, cis g cis e, |  % c. 5
  d,8 a, f a f a, b,,8 f, d as d f, |  % c. 6
  c,8 g, e bes e g, c,8 g, e bes e g, |  % c. 7
  f,,8 c, a, es a, c, d,8 bes, f c,8 a, es |  % c. 8
  bes,,8 f, d f d f, g,,8 des, bes, e bes, des, |  % c. 9
  bes,,8 f, d f d f, bes,,8 f, d bes d f, |  % c. 10
  bes,,8 f, d f d f, fis,,8 c, a, es a, c, |  % c. 11
  bes,,8 f, d f d f, bes,,2. |  % c. 12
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
