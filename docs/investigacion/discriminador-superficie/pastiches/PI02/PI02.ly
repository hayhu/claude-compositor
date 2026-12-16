\version "2.24.4"
% Pieza PI02: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key d \major
  \time 6/8
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante o più tosto allegretto" 4 = 88
  fis8 |  % c. 0 (anacrusa)
  b4 cis'8 d'8.( e'32 d'32) cis'8 |  % c. 1
  d'8( cis'8) a8 e'4 g'8 |  % c. 2
  fis'8.( g'32 fis'32) e'8 d'8( cis'8) b8 |  % c. 3
  cis'8.( e'32 cis'32) a8 d'4 fis8 |  % c. 4
  b4 cis'8 d'8.( e'32 d'32) cis'8 |  % c. 5
  d'8( cis'8) a8 e'4 g'8 |  % c. 6
  fis'8.( g'32 fis'32) e'8 d'8( cis'8) b8 |  % c. 7
  cis'8.( e'32 cis'32) a8 d'4 a8 |  % c. 8
  d'8( fis'8) fis'8 fis'8.( g'32 fis'32) e'8 |  % c. 9
  d'8.( e'32 d'32) b8 a8( cis'8 e'8) |  % c. 10
  a'4. g'8.( fis'32 e'32) fis'8 |  % c. 11
  e'8( d'8) cis'8 d'4 r8 |  % c. 12
  fis'4 fis'8 fis'8.( gis'32 fis'32) eis'8 |  % c. 13
  fis'4 fis'8 fis'8.( gis'32 fis'32) eis'8 |  % c. 14
  fis'8( e'8) cis'8 a8.( gis32 fis32) cis8 |  % c. 15
  d8( fis8) b8 b4 r8 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 |  % c. 0 (anacrusa)
  b,4 fis8 a4 fis8 |  % c. 1
  a,4 e8 cis4 e8 |  % c. 2
  b,4 fis8 a4 fis8 |  % c. 3
  a,4 cis8 d4. |  % c. 4
  b,4 fis8 a4 fis8 |  % c. 5
  a,4 e8 cis4 e8 |  % c. 6
  b,4 fis8 a4 fis8 |  % c. 7
  a,4 cis8 d4 fis8 |  % c. 8
  d4 a,8 b,4 d8 |  % c. 9
  e,4 gis,8 a,4 cis8 |  % c. 10
  a,4 e8 d4 a,8 |  % c. 11
  d4 a,8 fis,4 r8 |  % c. 12
  cis4 fis8 cis4 a8 |  % c. 13
  cis4 fis8 cis4 a8 |  % c. 14
  cis4 fis8 cis4 cis8 |  % c. 15
  b,4. ~ b,4 r8 |  % c. 16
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
