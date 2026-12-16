\version "2.24.4"
% Pieza PS19: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Presto alla tedesca" 4 = 248
  d'4\p( g'8) fis' g' a' |  % c. 1
  b'4-. r8 d'8( e' fis') |  % c. 2
  g'4 b'8( a' g' fis') |  % c. 3
  e'4-.\sf c''8( b' a' g') |  % c. 4
  g'4-. e'8( c' e' g') |  % c. 5
  a'4-.\sf c'4-. r8 e'8 |  % c. 6
  c''4( b'8 a' g' e') |  % c. 7
  d'4\p( g'8) fis' g' a' |  % c. 8
  a'4-. fis'8( a' c'' a') |  % c. 9
  b'4-. g'8( b' d'' b') |  % c. 10
  e''4\f c''8( g') bes'4-.\sf |  % c. 11
  a'4 fis'8( a' d'' cis'') |  % c. 12
  d''4-. a'4-. fis'4-. |  % c. 13
  g'8(\< fis' e' fis' a' d'') |  % c. 14
  fis''4\ff e''8( d'' cis'' e'') |  % c. 15
  d''4-. b'4-. r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  g,4 d8 b8 g4 |  % c. 1
  g,4 d4 b4 |  % c. 2
  g,4 d8 g8 b4 |  % c. 3
  g,4 e8 c8 e4 |  % c. 4
  g,4 c4 e4 |  % c. 5
  g,4 c8 e8 a4 |  % c. 6
  g,4 e4 c4 |  % c. 7
  g,4 b,8 d8 g4 |  % c. 8
  fis,4 a,8 d8 c'4 |  % c. 9
  g,4 d8 g8 b4 |  % c. 10
  c4 e8 g8 cis4 |  % c. 11
  d4 fis8 a8 d'4 |  % c. 12
  d,4 a,4 fis4 |  % c. 13
  d,4 fis,8 a,8 d4 |  % c. 14
  d4 fis4 a4 |  % c. 15
  b,4 fis,4 r4 |  % c. 16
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
