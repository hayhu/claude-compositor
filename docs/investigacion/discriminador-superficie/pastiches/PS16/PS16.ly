\version "2.24.4"
% Pieza PS16: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 72
  e8.\p( a16) cis'8.( e'16) a'4~ a'16( gis' fis' e') |  % c. 1
  fis'8.( cis'16) d'8 b8 e'8 b8 gis8 d'8 |  % c. 2
  cis'8 e'8 gis'8.( e'16) fis'8 a'8 a'16( fis' dis' b) |  % c. 3
  cis'8 gis'8 fis'8.( e'16) g'16( bes' g' cis') eis'8 b8 |  % c. 4
  ais8 cis'16( e') fis'8 e'8 d'8.( b16) cis'8 gis'8 |  % c. 5
  a'16( gis' fis' a') gis'8.( d'16) cis'8 e'8 a'8 fis'8 |  % c. 6
  eis'8.( gis'16) fis'8 d'8 cis'8 eis'8 fis'8 cis'8 |  % c. 7
  d'8.( fis'16) b8 d'8 eis'16( gis' cis' eis') gis8 b8 |  % c. 8
  a8 eis'8 fis'8.( a'16) gis'16( fis' dis' bis) cis'16( e' fis' a') |  % c. 9
  gis'8.( e'16) dis'16( bis fis' dis') e'8\trill cis'8 b8 a8 |  % c. 10
  e'8.\mf( cis'16) a8.( cis'16) e'16( a'8) gis'16 fis'16( e' d' e') |  % c. 11
  fis'8 a'8 b'4 a'16( gis' fis' e') d'8 b8 |  % c. 12
  cis'16( e' gis' e') fis'8 a'8 gis'8 dis'8 a'8 fis'8 |  % c. 13
  e'8 fis'16( a') a'8 dis'8 gis'16( fis' e' d') cis'8 e'8 |  % c. 14
  d'8.( b16) fis'8 a'8 gis'8.( d'16) cis'16( e' a' gis') |  % c. 15
  fis'8.( a'16) gis'8 e'8 a'8.( e'16) cis'16( a e a) |  % c. 16
  e'16( gis' b gis') d'16( fis' a fis') gis'8 e'8 b16( cis' d' e') |  % c. 17
  fis'16( a' gis' fis') e'8 gis'8 fis'8.( d'16) b16( cis' d' fis') |  % c. 18
  e'8.( gis'16) a'8 fis'8 cis'8 a'8 d'8 b8 |  % c. 19
  cis'8.( e'16) a'8 e'8 a'16( fis' e' cis') b4\fermata |  % c. 20
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,8\p cis e a cis' a e cis |  % c. 1
  d8 a, d fis e gis e e, |  % c. 2
  a,8 cis e gis fis cis dis fis |  % c. 3
  e8 cis a fis e g cis eis |  % c. 4
  fis,8 fis ais fis b, d a, gis, |  % c. 5
  fis,8 a, e, gis, a, cis e a |  % c. 6
  gis8 eis fis b, cis gis, a, e |  % c. 7
  d8 a, b, fis cis gis, eis cis |  % c. 8
  a,8 cis fis cis gis bis, e cis |  % c. 9
  gis8 e gis, bis, cis e cis b, |  % c. 10
  a,8\mf gis, a, e, cis e a, cis |  % c. 11
  d8 fis d b, e gis e d |  % c. 12
  cis8 e a, cis b, dis cis dis |  % c. 13
  e8 cis b, dis e gis cis b, |  % c. 14
  gis,8 e d b, e gis, cis a, |  % c. 15
  fis,8 cis gis, b, a, cis e cis |  % c. 16
  gis8 e fis d e b, gis, b, |  % c. 17
  fis,8 a, e, cis d b, d fis |  % c. 18
  cis8 gis, fis d e cis e, gis, |  % c. 19
  a,8 cis e a, fis, a, e,4\fermata |  % c. 20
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
