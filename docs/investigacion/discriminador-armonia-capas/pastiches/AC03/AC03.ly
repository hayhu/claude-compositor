\version "2.24.4"
% Pieza AC03. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 80
  b2 d'16 c'16 b16 c'16 |  % c. 1
  d'8. b16 g4 r4 |  % c. 2
  g'4. a'16 g'16 fis'16 e'16 d'16 cis'16 |  % c. 3
  d'8. b16 g4 r4 |  % c. 4
  c'8. a16 fis8 a8 b8 c'8 |  % c. 5
  d'8. b16 g'4 r4 |  % c. 6
  a'16 g'16 fis'16 g'16 fis'16 e'16 dis'16 e'16 d'16 c'16 b16 c'16 |  % c. 7
  b8. c'32 b32 a8 d'8 cis'8 c'8 |  % c. 8
  b4~ b16 g16 b16 d'16 c'16 a16 c'16 e'16 |  % c. 9
  d'8. b16 g16 g16 a16 b16 c'16 d'16 e'16 fis'16 |  % c. 10
  g'16 fis'16 g'16 fis'16 a'16 g'16 fis'16 g'16 fis'16 e'16 d'16 cis'16 |  % c. 11
  d'16 b16 d'16 b16 g4 r4 |  % c. 12
  c'16 a16 c'16 a16 fis16 a16 gis16 a16 ais16 b16 c'16 cis'16 |  % c. 13
  d'16 b16 d'16 b16 g'4 r16 b'16 fis'16 g'16 |  % c. 14
  dis'16 e'16 c'16 a16 g8. g16 b16 a16 g16 a16 |  % c. 15
  a4 g4 r4 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2 <dis fis>4 |  % c. 6
  <e g>4 <e g>4 <e a>4 |  % c. 7
  <d g>4 <c fis>4 r4 |  % c. 8
  d2 e4 |  % c. 9
  d2. |  % c. 10
  <d g>4 <e g>4 <d fis>4 |  % c. 11
  d2 c4 |  % c. 12
  s2. |  % c. 13
  d2 <e g>4 |  % c. 14
  <c e>4 d2 |  % c. 15
  <c fis>4 <b, d>4 r4 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  g8 d' b d' b d' |  % c. 1
  g8 d' b d' f d' |  % c. 2
  e8 c' g c' fis d' |  % c. 3
  g8 d' b d' a c' |  % c. 4
  c8 a d a fis a |  % c. 5
  b,8 g d g b, a |  % c. 6
  e8 b c g a, e |  % c. 7
  d8 b d a fis a |  % c. 8
  g,8 d b g c g |  % c. 9
  b,8 g d g c a |  % c. 10
  b,8 g c a d a |  % c. 11
  g,8 d b d a, e |  % c. 12
  c8 a d a fis a |  % c. 13
  b,8 g d g e b |  % c. 14
  c8 a d b d b |  % c. 15
  <d, d>4 <g, g>4 r4 |  % c. 16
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
