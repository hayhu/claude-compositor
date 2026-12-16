\version "2.24.4"
% Pieza PV06: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key c \minor
  \time 3/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 138
  g4\p |  % c. 0
  c'2( d'4) |  % c. 1
  es'2( c'4) |  % c. 2
  g'2( fis'4) |  % c. 3
  ges'4\sf( f'2) |  % c. 4
  f'4\cresc( c') e' |  % c. 5
  as'2\f( f'4) |  % c. 6
  es'2( d'4) |  % c. 7
  c'2 g4\p |  % c. 8
  g'4( es') d' |  % c. 9
  es'4( bes) c' |  % c. 10
  c'4( g') fis' |  % c. 11
  es'4\sf( d'2) |  % c. 12
  as4( c') des' |  % c. 13
  f'2( d'4) |  % c. 14
  es'2 d'4\trill |  % c. 15
  c'2 r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r4 |  % c. 0
  c4 g, bes, |  % c. 1
  es4 bes, c |  % c. 2
  g,4 es c |  % c. 3
  a,4 bes,2 |  % c. 4
  f,4 as, g, |  % c. 5
  as,2 f,4 |  % c. 6
  g,4 c g, |  % c. 7
  c2 r4 |  % c. 8
  c4 es bes, |  % c. 9
  es4 bes, c |  % c. 10
  g,4 es c |  % c. 11
  a,4 bes, d |  % c. 12
  f,4 c g, |  % c. 13
  as,4 f, as, |  % c. 14
  g,2 g,4 |  % c. 15
  c,2 r4 |  % c. 16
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
