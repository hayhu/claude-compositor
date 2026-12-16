\version "2.24.4"
% Pieza PS07: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key fis \minor
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Mazurka" 4 = 132
  cis'8.\p( b16) gis4-> \tuplet 3/2 { eis8( fis gis) } |  % c. 1
  a4 fis8.( gis16) a8( cis') |  % c. 2
  ais8.( b16) gis4-> \tuplet 3/2 { b8( cis' d') } |  % c. 3
  cis'4~ cis'8 b16( a) e8( a) |  % c. 4
  dis'8.( cis'16) bis8( dis') cis'4-> |  % c. 5
  cis'8.( b16) ais8( cis') a4-> |  % c. 6
  b8.( a16) gis8( b) g4-> |  % c. 7
  a8.( g16) fis8( a) f4-> |  % c. 8
  eis8.( gis16) cis'4-> \tuplet 3/2 { b8( gis eis) } |  % c. 9
  fis4 \tuplet 3/2 { a8( gis a) } cis'8( a) |  % c. 10
  cis'8.( ais16) b8( gis) \tuplet 3/2 { gis8( b d') } |  % c. 11
  a8.\< e16 a8( b) \tuplet 3/2 { cis'8( d' cis') } |  % c. 12
  d'4\f f8.( a16) \tuplet 3/2 { cis'8( e'-> cis') } |  % c. 13
  a4\p f8.( d16) \tuplet 3/2 { cis8( e a) } |  % c. 14
  a8.( d'16) b8( gis) eis4 |  % c. 15
  fis2 r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  cis,4 gis,8 b,8 eis4 |  % c. 1
  fis,4 cis8 fis8 a4 |  % c. 2
  e,4 gis,4 d4 |  % c. 3
  a,4 cis8 e8 a4 |  % c. 4
  a,4 gis,4 cis4 |  % c. 5
  fisis,4 fis,4 bis,4 |  % c. 6
  eis,4 e,4 bes,4 |  % c. 7
  dis,4 d,4 gis,4 |  % c. 8
  cis,4 gis,8 b,8 eis4 |  % c. 9
  fis,4 cis8 fis8 a4 |  % c. 10
  e,4 gis,4 d4 |  % c. 11
  a,4 cis8 e8 a4 |  % c. 12
  d,4 a,8 f8 cis4 |  % c. 13
  d4 a,8 f,8 a,4 |  % c. 14
  d,4 gis,4 cis,4 |  % c. 15
  fis,4 a,8 cis8 fis,4 |  % c. 16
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
