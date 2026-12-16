\version "2.24.4"
% Pieza PS12: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key e \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Nicht zu geschwind" 4 = 72
  gis8.(\p a16 b8 e') |  % c. 1
  dis'8.( e'16 fis'8 b) |  % c. 2
  e'8( cis') b( a) |  % c. 3
  gis8( b) e'( gis') |  % c. 4
  gis'8.( fis'16) e'8 dis'16( e') |  % c. 5
  b'8(\< gis') dis'( fis') |  % c. 6
  a'8( fis') dis'16( e' fis' a') |  % c. 7
  gis'16(\f b' e'' b') a'8( fis') |  % c. 8
  ais'8.(\p b'16) cis''8 ais' |  % c. 9
  b'8( a') fis'( dis') |  % c. 10
  e'8( gis') b'( gis') |  % c. 11
  a'8.( b'16) cis''8 a' |  % c. 12
  gis'8( e') cis'( b) |  % c. 13
  cis''8(\sf bes') a'( c'') |  % c. 14
  b'8.(\p a'16) fis'8 dis' |  % c. 15
  e'8( gis') fis'( a') |  % c. 16
  cis''8.(\< ais'16) fis'8 e' |  % c. 17
  dis'8( fis') b'( a') |  % c. 18
  gis'8( b') d''( b') |  % c. 19
  cis''8.(\f b'16) a'8 e' |  % c. 20
  fis'8(\> gis') a'( cis'') |  % c. 21
  ais'8(\p cis'') c''( a') |  % c. 22
  dis''8( b') a'16( gis' fis' a') |  % c. 23
  gis'8( e') cis'4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  e,16 b gis b e, b gis b |  % c. 1
  b,16 fis dis fis b, fis dis fis |  % c. 2
  cis16 gis e gis dis fis b fis |  % c. 3
  e,16 b gis b e, b gis b |  % c. 4
  e,16 b gis b e, b gis b |  % c. 5
  b,16 gis dis gis b, fis dis fis |  % c. 6
  fis,16 a dis a fis, b dis a |  % c. 7
  e,16 b gis b dis b fis b |  % c. 8
  cis16 ais fis ais cis ais fis ais |  % c. 9
  b,16 a dis a b, a fis a |  % c. 10
  b,16 gis e gis b, gis e gis |  % c. 11
  a,16 e cis e a, e cis e |  % c. 12
  gis,16 e cis e gis, b, e b, |  % c. 13
  cis16 bes g bes bis, a e a |  % c. 14
  b,16 fis a fis dis fis a fis |  % c. 15
  e,16 b gis b dis b fis b |  % c. 16
  cis16 ais e ais cis ais fis ais |  % c. 17
  b,16 a dis a b, a fis a |  % c. 18
  b,16 gis d gis b, gis e gis |  % c. 19
  a,16 e cis e a, e cis e |  % c. 20
  gis,16 e cis e gis, e a e |  % c. 21
  cis16 ais e ais bis, a fis a |  % c. 22
  b,16 a dis a fis, a dis a |  % c. 23
  cis16 gis e gis cis4 |  % c. 24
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
