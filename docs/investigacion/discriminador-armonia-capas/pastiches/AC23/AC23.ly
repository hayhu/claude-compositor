\version "2.24.4"
% Pieza AC23. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key b \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante doloroso" 4 = 50
  fis,4 b,4 cis2 |  % c. 1
  fis,4 b,4 cis2 |  % c. 2
  d4 cis4 b,4 cis8 d8 |  % c. 3
  e4 d4 cis4. r8 |  % c. 4
  fis,4 b,4 cis2 |  % c. 5
  fis,4 b,4 cis2 |  % c. 6
  e4 d4 cis4 d8 e8 |  % c. 7
  ais,4 b,2 r4 |  % c. 8
  cis4 fis4 gis2 |  % c. 9
  cis4 fis4 gis2 |  % c. 10
  a4 gis4 fis4 gis8 a8 |  % c. 11
  b4 a4 gis4. r8 |  % c. 12
  cis4 fis4 gis2 |  % c. 13
  cis4 fis4 gis2 |  % c. 14
  b4 a4 gis4 a8 b8 |  % c. 15
  eis4 fis2~ fis8 r8 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  s1 |  % c. 1
  s2 g,2 |  % c. 2
  ais,2 fis,2 |  % c. 3
  g,4 fis,4 ais,4. r8 |  % c. 4
  s2 <e, a,>2 |  % c. 5
  d,2 <e, b,>2 |  % c. 6
  g,4 fis,4 ais,2 |  % c. 7
  e,4 <d, fis,>2 r4 |  % c. 8
  r4 <a, cis>4 <b, eis>2 |  % c. 9
  r4 <a, cis>4 <d fis>2 |  % c. 10
  <b, eis>2 <a, cis>2 |  % c. 11
  <d fis>4 <cis fis>4 <b, eis>4. r8 |  % c. 12
  r4 <a, cis>4 <b, e>2 |  % c. 13
  a,4 <a, cis>4 <d fis>2 |  % c. 14
  <d fis>4 <cis fis>4 <b, eis>2 |  % c. 15
  <gis, b, cis>4 <a, cis>2~ <a, cis>8 r8 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  b,,8 fis, b, d ais,,8 fis, cis e |  % c. 1
  d,8 fis, b, d e,8 g, b, cis |  % c. 2
  fis,8 ais, cis e b,,8 fis, b, d |  % c. 3
  g,8 e fis,8 d fis,,8 cis, ais, e |  % c. 4
  b,,8 fis, b, d a,,8 e, a, cis |  % c. 5
  gis,,8 d, fis, b, g,,8 e, b, cis |  % c. 6
  g,8 e fis,8 d fis,,8 cis, ais, e |  % c. 7
  fis,,8 e, b,,8 fis, b, d eis,8 b, |  % c. 8
  fis,8 cis fis a eis,8 cis gis b |  % c. 9
  a,8 cis fis a b,8 d fis gis |  % c. 10
  cis8 eis gis b fis,8 cis fis a |  % c. 11
  d8 b cis8 a cis,8 gis, eis b |  % c. 12
  fis,8 cis fis a e,8 b, e gis |  % c. 13
  dis,8 a, cis fis d,8 b, fis gis |  % c. 14
  d8 fis cis8 fis cis,8 gis, eis b |  % c. 15
  cis,8 gis, <fis,, fis,>2~ <fis,, fis,>8 r8 |  % c. 16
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
