\version "2.24.4"
% Pieza PV01: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key d \major
  \time 6/8
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante o più tosto allegretto" 4 = 88
  a8\p |  % c. 0
  fis'4( e'16 d'16) d'8.( cis'32 b32) a8 |  % c. 1
  e'4( cis'16 a16) a8.( b32 cis'32) e'8 |  % c. 2
  fis'4( e'16 d'16) b8.( cis'32 d'32) fis8 |  % c. 3
  e'8.( d'32 cis'32) e'8 d'4 a8 |  % c. 4
  fis'8.( g'32 fis'32) e'16( d'16) b8 cis'16( d'16) a16( fis16) |  % c. 5
  e'8.( fis'32 e'32) cis'16( a16) a8 cis'16( e'16) g'8 |  % c. 6
  fis'4( d'16 b16) b8.( cis'32 d'32) b8 |  % c. 7
  e'8.( fis'32 e'32) cis'16( a16) d'8( fis'8) e'8 |  % c. 8
  fis'8.(\< e'32 fis'32) g'16( fis'16) fis'8( d'8) b8 |  % c. 9
  e'8.( d'32 cis'32) d'16( gis16) a8 cis'16( e'16) g'16( e'16) |  % c. 10
  a'4\f g'16( e'16) fis'8.( e'32 d'32) d'8 |  % c. 11
  fis'8.(\> g'32 fis'32) e'16( d'16) d'8( a8) fis8\! |  % c. 12
  cis'8.(\p d'32 cis'32) a16( fis16) fis8.( gis32 a32) cis'8 |  % c. 13
  fis'4( e'16 cis'16) a8.( b32 cis'32) a8 |  % c. 14
  fis'8.( eis'32 fis'32) gis'16( fis'16) cis'8( a8) a,8 |  % c. 15
  b,8.( cis32 d32) fis16( a16) b4. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  b,4 d8 fis4 d8 |  % c. 1
  a,4 cis8 e4 cis8 |  % c. 2
  b,4. fis4 d8 |  % c. 3
  a,4 cis8 d4 a,8 |  % c. 4
  b,4 fis8 d4 a8 |  % c. 5
  a,4 e8 cis4 a,8 |  % c. 6
  b,4 d8 fis4 b8 |  % c. 7
  a,4 cis8 d4 fis8 |  % c. 8
  d4 fis8 b,4 d8 |  % c. 9
  e,4 gis,8 a,4 cis8 |  % c. 10
  a,4 e8 d4 fis8 |  % c. 11
  d4 a,8 fis,4 a,8 |  % c. 12
  cis4 fis8 a4 fis8 |  % c. 13
  cis4. fis4 cis8 |  % c. 14
  cis4 a,8 fis,4 cis8 |  % c. 15
  b,4 d8 b,4. |  % c. 16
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
