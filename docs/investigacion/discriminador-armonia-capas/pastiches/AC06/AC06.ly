\version "2.24.4"
% Pieza AC06. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key fis \minor
  \time 6/4
  \partial 4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Piano agitato" 4 = 150
  cis4 |  % c. 0
  cis2 fis4 fis2 a4 |  % c. 1
  d'2 cis'4 bis2 bis4 |  % c. 2
  cis'2 b4 a4 gis4 a4 |  % c. 3
  cis'4 b4 a4 a4 gis4 cis4 |  % c. 4
  cis2 fis4 fis2 a4 |  % c. 5
  d'2 cis'4 bis2 bis4 |  % c. 6
  cis'2 ais4 b4 e8 d8 ais4 |  % c. 7
  b4 a4 gis4 fis4 eis4 ais4 |  % c. 8
  b4 e8 d8 ais4 b4 e8 d8 ais4 |  % c. 9
  b4 a4 gis4 fis4 eis4 ais4 |  % c. 10
  b4 e8 d8 cis'4 d'4 dis'4 e'4 |  % c. 11
  fis'4 fisis'4 gis'4 a'4 cis''4 b'4 |  % c. 12
  b'4 ais'4 fisis'4 fisis'4 fis'4 e'4 |  % c. 13
  e'4 dis'4 d'4 d'4 cis'4 bis4 |  % c. 14
  b4 d'4 bis4 b4 e'4 bis4 |  % c. 15
  b4 d'4 bis4 b4 e'4 bis4 |  % c. 16
  b8 e8 dis8 e8 gis8 e8 b8 gis8 fisis8 gis8 b8 gis8 |  % c. 17
  d'8 b8 eis'8 d'8 gis'8 eis'8 b'8 gis'8 d''8 b'8 a'8 gis'8 |  % c. 18
  e''8 d''8 cis''8 b'8 a'8 gis'8 a'8 fis'8 dis'8 b8 a8 fis8 |  % c. 19
  d'8 b8 gis8 e8 d8 b,8 fisis8 e8 r2 |  % c. 20
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  r4 |  % c. 0
  r1. |  % c. 1
  <fis b>2. <dis fis a>2. |  % c. 2
  <eis gis>2. <cis fis>2. |  % c. 3
  <cis fis>2. <cis fis>4 <cis eis>4 r4 |  % c. 4
  r2. <a, cis>2. |  % c. 5
  <fis b>2. <dis fis a>2. |  % c. 6
  <cis e>2. <d fis>4 b,4 <cis e>4 |  % c. 7
  <d e>2. cis2. |  % c. 8
  <d fis>4 b,4 <cis e>4 <d fis>4 b,4 <cis e>4 |  % c. 9
  <d e>2. cis2. |  % c. 10
  <d fis>4 b,4 <d fis>4 <fis a>2. |  % c. 11
  <a cis'>2. <dis' fis'>2. |  % c. 12
  <ais cis' dis'>2. <a b dis'>2. |  % c. 13
  <fis a b>2. <e gis>2. |  % c. 14
  <d gis>2. <d gis>2. |  % c. 15
  <e gis>2. <d gis>2. |  % c. 16
  r1. |  % c. 17
  <eis gis>2. <b d' e'>2. |  % c. 18
  <a cis' e'>2. <a b dis'>4 <fis a>4 dis4 |  % c. 19
  <e gis>4 r2 r2. |  % c. 20
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  cis,8 gis,8 |  % c. 0
  fis,8 cis8 fis8 a8 fis8 cis8 fis,8 cis8 fis8 a8 cis'8 a8 |  % c. 1
  b,8 fis8 b8 d'8 b8 fis8 bis,8 fis8 a8 dis'8 a8 fis8 |  % c. 2
  cis8 gis8 cis'8 gis8 eis8 gis8 fis,8 cis8 fis8 a8 fis8 cis8 |  % c. 3
  a,8 cis8 fis8 a8 fis8 cis8 cis,8 gis,8 cis8 eis8 gis8 eis8 |  % c. 4
  fis,8 cis8 a8 cis8 fis8 cis8 fis,8 cis8 fis8 cis8 fis8 cis8 |  % c. 5
  b,8 fis8 b8 d'8 b8 fis8 bis,8 fis8 a8 dis'8 a8 fis8 |  % c. 6
  cis8 fis8 ais8 fis8 cis8 fis8 b,8 fis8 d8 fis8 fis,8 cis8 |  % c. 7
  gis,8 d8 e8 b8 e8 d8 ais,8 cis8 fis8 cis8 e8 cis8 |  % c. 8
  b,8 fis8 d8 fis8 cis8 fis8 d,8 b,8 fis8 b,8 fis,8 cis8 |  % c. 9
  gis,8 d8 e8 b8 e8 d8 ais,8 cis8 fis8 cis8 e8 cis8 |  % c. 10
  b,8 fis8 d8 fis8 b8 fis8 d,8 a,8 d8 fis8 a8 fis8 |  % c. 11
  fis,8 cis8 fis8 a8 cis'8 a8 dis,8 a,8 cis8 fis8 a8 fis8 |  % c. 12
  dis,8 ais,8 cis8 fisis8 ais8 fisis8 dis,8 b,8 fis8 a8 fis8 b,8 |  % c. 13
  b,,8 fis,8 b,8 dis8 a8 fis8 e,8 gis,8 d8 e8 gis8 e8 |  % c. 14
  e,8 b,8 gis8 b8 e8 gis8 e,8 b,8 gis8 b8 e8 gis8 |  % c. 15
  e,8 gis,8 d8 gis8 e8 gis8 e,8 b,8 e8 gis8 d8 gis8 |  % c. 16
  e,8 b,8 e8 gis8 b8 gis8 gis,8 e8 b8 e8 gis8 e8 |  % c. 17
  gis,8 d8 eis8 b8 eis8 d8 gis,8 e8 b8 d'8 b8 e8 |  % c. 18
  a,8 e8 a8 cis'8 a8 e8 b,,8 fis,8 b,8 dis8 fis8 a8 |  % c. 19
  e,8 b,8 e8 gis8 d8 gis,8 <e, e>4 r2 |  % c. 20
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
