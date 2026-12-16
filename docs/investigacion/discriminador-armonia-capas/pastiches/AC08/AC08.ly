\version "2.24.4"
% Pieza AC08. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key a \major
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante grazioso" 4 = 69
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 1
  b8. cis'16 b8 d'4 d'8 |  % c. 2
  a4 a8 b4 b8 |  % c. 3
  cis'4 e'16 d'16 cis'4 b8 |  % c. 4
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 5
  b8. cis'16 b8 d'4 d'8 |  % c. 6
  a4 b8 cis'4 d'8 |  % c. 7
  cis'4 b8 a4 r8 |  % c. 8
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 9
  b8. cis'16 b8 d'4 d'8 |  % c. 10
  a4 a8 b4 b8 |  % c. 11
  cis'4 e'16 d'16 cis'4 b8 |  % c. 12
  cis'8. d'16 cis'8 e'4 e'8 |  % c. 13
  b8. cis'16 b8 d'4 d'8 |  % c. 14
  a4 b8 cis'4 d'8 |  % c. 15
  cis'4 b8 a4 r8 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  a4. cis'4. |  % c. 1
  gis4. b4. |  % c. 2
  cis4. d4. |  % c. 3
  a4. e4. |  % c. 4
  a4. cis'4. |  % c. 5
  gis4. b4. |  % c. 6
  fis4. a4 fis8 |  % c. 7
  e4 d8 cis4 r8 |  % c. 8
  <e a>4. <a cis'>4. |  % c. 9
  e4. <e b>4. |  % c. 10
  <cis e>4. fis4. |  % c. 11
  <e a>4. <d gis>4. |  % c. 12
  <cis e>4. <cis fis>4. |  % c. 13
  <d fis>4. <gis b>4. |  % c. 14
  <cis fis>4. <e a>4 <f a>8 |  % c. 15
  <e a>4 <d gis>8 <cis e>4 r8 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  a,8 e a cis e a |  % c. 1
  e,8 b, e gis,8 e b |  % c. 2
  a,8 e a d fis a |  % c. 3
  e,8 a cis' e, gis b |  % c. 4
  a,8 e a cis e a |  % c. 5
  e,8 b, e gis,8 e b |  % c. 6
  d8 fis a cis e b, |  % c. 7
  e,8 a gis <a, e>4 r8 |  % c. 8
  a,4 <e a>8 cis4 <e a>8 |  % c. 9
  d4 <gis b>8 b,4 <e gis>8 |  % c. 10
  cis4 <e a>8 dis4 <fis a>8 |  % c. 11
  <e, e>4 <a cis'>8 <e, e>4 <b, e>8 |  % c. 12
  a,4 <e a>8 ais,4 e8 |  % c. 13
  b,4 <d fis>8 e,4 <b, e>8 |  % c. 14
  fis,4 <fis a>8 cis4 d8 |  % c. 15
  <e, e>4. <a,, a,>4 r8 |  % c. 16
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
