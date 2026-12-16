\version "2.24.4"
% Pieza PS23: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 126
  cis'8\f e'16 dis' e'8 gis' cis'4 r8 gis8 |  % c. 1
  bis8 dis'16 bis cis'8 e' fis'8 a' gis'8 e' |  % c. 2
  a'8 e'16 fis' e'8 cis' a4 r8 cis'8 |  % c. 3
  gis'8 fis'16 e' b4 fis'16 e' dis' e' a'8 fis' |  % c. 4
  a'8 e'16 cis' b8 r8 fis'4 dis'8 a' |  % c. 5
  gis'8 e'16 fis' gis'8 e' ais4 d'8 fis' |  % c. 6
  e'8 gis' cis'8 e' dis'8 a' gis'16 e' d' b |  % c. 7
  a8 cis'16 e' fis'8 a' g'8 e' cis'16 e' g' a' |  % c. 8
  b'4 fis'8 d' e'16 fis' gis' e' b8 gis |  % c. 9
  a8 cis'16 e' a'4 e'8 cis' b8 gis' |  % c. 10
  fis'16 e' d' b cis'8 a r8 b\p gis16 b d' gis' |  % c. 11
  a'8\f e' fis'8 d' gis'16 fis' d' b cis'8 eis' |  % c. 12
  fis'8 dis'16 e' fis'8 a' dis'4 r8 b8 |  % c. 13
  g'8 e'16 d' b8 d' cis'8 e' g'8 e' |  % c. 14
  fis'16 a' fis' d' g'8 cis' ais8 cis' e'4 |  % c. 15
  dis'8 b16 cis' dis'4\trill e'4 r4 |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  cis4 gis,8 cis e4 cis4 |  % c. 1
  fis4 a8 cis a8 fis gis4 |  % c. 2
  a,8 cis e a cis'4 a4 |  % c. 3
  e4 gis8 e b,4 dis8 b, |  % c. 4
  a4 gis4 fis4 b,4 |  % c. 5
  e8 gis b gis e4 d4 |  % c. 6
  d4 cis4 b,8 dis e8 e, |  % c. 7
  a,8 e fis,4 g,8 bes, a,8 cis |  % c. 8
  d4 fis8 b e4 gis8 e |  % c. 9
  a,8 e a e cis4 e4 |  % c. 10
  d4 cis4 b,8 e d b, |  % c. 11
  cis4 d4 b,8 gis, cis4 |  % c. 12
  fis4 a8 fis b,4 dis4 |  % c. 13
  e4 g8 e a,4 cis8 a, |  % c. 14
  d4 e8 g fis8 ais cis' ais |  % c. 15
  b4 b,4 e4 r4 |  % c. 16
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
