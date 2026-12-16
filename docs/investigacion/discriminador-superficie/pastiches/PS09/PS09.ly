\version "2.24.4"
% Pieza PS09: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Menuetto" 4 = 120
  g4\p \tuplet 3/2 { b8( a b) } d'4 |  % c. 1
  e'4 \tuplet 3/2 { c'8( b a) } \tuplet 3/2 { b8( c' d') } |  % c. 2
  e'4 g'4 \tuplet 3/2 { e'8( d' c') } |  % c. 3
  \tuplet 3/2 { a8( c' a) } fis4 d'4 |  % c. 4
  d'4 \tuplet 3/2 { g'8( fis' g') } d'4 |  % c. 5
  \tuplet 3/2 { e'8( a' g') } a'4 g'4 |  % c. 6
  \tuplet 3/2 { g'8( d' b) } \tuplet 3/2 { cis'8( e' g') } \tuplet 3/2 { fis'8(\< g' a') } |  % c. 7
  b'4\f \tuplet 3/2 { a'8( g' fis') } g'4 |  % c. 8
  g'4\p \tuplet 3/2 { bes'8( g' ees') } d'4 |  % c. 9
  \tuplet 3/2 { d'8( b g) } \tuplet 3/2 { g8( bes ees') } d'4 |  % c. 10
  \tuplet 3/2 { g'8(\< d' b) } \tuplet 3/2 { bes8( cis' ees') } d'4 |  % c. 11
  \tuplet 3/2 { g'8( fis' g') } bes'4\f a'4 |  % c. 12
  \tuplet 3/2 { g'8( d' b) } d'4 \tuplet 3/2 { cis'8( e' g') } |  % c. 13
  \tuplet 3/2 { g'8( fis' e') } \tuplet 3/2 { d'8( c' b) } a4 |  % c. 14
  \tuplet 3/2 { d'8(\p fis' a') } fis'4 \tuplet 3/2 { e'8( d' cis') } |  % c. 15
  \tuplet 3/2 { g'8( e' cis') } a4 r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  g,4 d4 b,4 |  % c. 1
  a,4 fis,4 g,4 |  % c. 2
  c4 \tuplet 3/2 { e8 g e } c4 |  % c. 3
  d4 a,4 fis,4 |  % c. 4
  g,4 \tuplet 3/2 { b,8 d b, } d4 |  % c. 5
  a,4 fis,4 g,4 |  % c. 6
  g4 e4 d4 |  % c. 7
  g,4 b,4 g,4 |  % c. 8
  g4 cis4 d4 |  % c. 9
  g,4 cis4 d4 |  % c. 10
  g,4 g4 fis4 |  % c. 11
  \tuplet 3/2 { g,8 b, d } g4 fis4 |  % c. 12
  g,4 b,4 a,4 |  % c. 13
  d4 d4 fis,4 |  % c. 14
  fis,4 a,4 d4 |  % c. 15
  e4 \tuplet 3/2 { cis8 a, cis } e4 |  % c. 16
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
