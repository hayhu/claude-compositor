\version "2.24.4"
% Pieza PS17: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key g \major
  \time 2/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Presto" 4 = 168
  d'8\p |  % c. 0
  g'4-> d'8-. b-. |  % c. 1
  c'8( e') a'4 |  % c. 2
  a'8( fis') d'-. fis'-. |  % c. 3
  e'8( cis') d'-. g'-. |  % c. 4
  b'4\sf a'8( g') |  % c. 5
  a'8( fis') d'-. c'-. |  % c. 6
  b8( d') a( c') |  % c. 7
  fis'8-. a'-. fis'( d') |  % c. 8
  d'4 r8 e'8 |  % c. 9
  gis'8( e') a'( e') |  % c. 10
  a'8( e') c'-. e'-. |  % c. 11
  d'8( c') b4 |  % c. 12
  g'8\f( e') cis'( e') |  % c. 13
  fis'8( a') g'( es') |  % c. 14
  e'8( g') bes'4\sf |  % c. 15
  a'4 r8 d'8\p |  % c. 16
  g'4-> d'8-. b-. |  % c. 17
  c'8( e') a'4 |  % c. 18
  a'8( fis') d'-. c'-. |  % c. 19
  b8( d') g'4 |  % c. 20
  a'8\< e'-. c'-. a'-. |  % c. 21
  g'4\f e'8-. b-. |  % c. 22
  c'8( e') d'( fis') |  % c. 23
  g'4 r4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  g,8 r b,8 r |  % c. 1
  a,8 r c8 r |  % c. 2
  d4 fis,4 |  % c. 3
  g8 r g,8 r |  % c. 4
  b,8 r g,8 r |  % c. 5
  fis,8 r a,8 r |  % c. 6
  g,8 r a,8 r |  % c. 7
  d8 r fis,8 r |  % c. 8
  d4 r4 |  % c. 9
  e8 r a,8 r |  % c. 10
  a,4 c4 |  % c. 11
  d8 r g,8 r |  % c. 12
  c8 r a,8 r |  % c. 13
  d8 r c8 r |  % c. 14
  e4 cis4 |  % c. 15
  d8 r d,8 r |  % c. 16
  g,8 r b,8 r |  % c. 17
  a,8 r c8 r |  % c. 18
  d8 r fis,8 r |  % c. 19
  g,8 r b,8 r |  % c. 20
  a,8 r c8 r |  % c. 21
  b,8 r e8 r |  % c. 22
  c8 r b,8 r |  % c. 23
  g,4 r4 |  % c. 24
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
