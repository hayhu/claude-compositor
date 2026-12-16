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
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  % c. 18
  % c. 19
  % c. 20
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
