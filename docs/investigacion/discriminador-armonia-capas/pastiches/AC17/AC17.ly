\version "2.24.4"
% Pieza AC17. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro vivace" 4 = 152
  b4 d'8 d'8 |  % c. 1
  g'8 g'8 b'4 |  % c. 2
  d''16 c''16 d''16 c''16 a'8 r8 |  % c. 3
  d''16 c''16 d''16 c''16 a'8 r8 |  % c. 4
  b4 d'8 d'8 |  % c. 5
  g'8 g'8 b'4 |  % c. 6
  d''16 c''16 d''16 c''16 a'8 a'16 b'16 |  % c. 7
  g'4 r4 |  % c. 8
  b'16 a'16 g'16 fis'16 e'16 fis'16 g'16 a'16 |  % c. 9
  b'8 b'8 e''4 |  % c. 10
  e''16 dis''16 e''16 dis''16 b'8 r8 |  % c. 11
  e''16 dis''16 e''16 dis''16 b'8 r8 |  % c. 12
  b'16 a'16 g'16 fis'16 e'16 fis'16 g'16 a'16 |  % c. 13
  b'8 b'8 e''4 |  % c. 14
  cis''2 |  % c. 15
  d''4 d'4 |  % c. 16
  b4 d'8 d'8 |  % c. 17
  g'8 g'8 b'4 |  % c. 18
  d''16 c''16 d''16 c''16 a'4 |  % c. 19
  d''16 c''16 d''16 c''16 a'4 |  % c. 20
  b4 d'8 d'8 |  % c. 21
  g'8 g'8 b'4 |  % c. 22
  d''16 c''16 d''16 c''16 a'8 a'16 b'16 |  % c. 23
  g'4 r4 |  % c. 24
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  s2 |  % c. 1
  b8 b8 d'4 |  % c. 2
  <fis' a'>4 fis'8 r8 |  % c. 3
  <fis' a'>4 fis'8 r8 |  % c. 4
  s2 |  % c. 5
  b8 b8 d'4 |  % c. 6
  <fis' a'>4 <c' fis'>4 |  % c. 7
  <b d'>4 r4 |  % c. 8
  s2 |  % c. 9
  <e' g'>8 <e' g'>8 <g' b'>4 |  % c. 10
  <fis' a'>4 fis'8 r8 |  % c. 11
  <fis' a'>4 fis'8 r8 |  % c. 12
  s2 |  % c. 13
  <e' g'>8 <e' g'>8 <g' b'>4 |  % c. 14
  <e' g'>2 |  % c. 15
  <fis' a'>4 r4 |  % c. 16
  s2 |  % c. 17
  b8 b8 d'4 |  % c. 18
  <fis' a'>4 <d' fis'>4 |  % c. 19
  <fis' a'>4 <c' fis'>4 |  % c. 20
  s2 |  % c. 21
  b8 b8 d'4 |  % c. 22
  <fis' a'>4 <c' fis'>4 |  % c. 23
  <b d'>4 r4 |  % c. 24
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  g,8 d b, d |  % c. 1
  g,8 d b, d |  % c. 2
  fis,8 d c d |  % c. 3
  d,8 c fis c |  % c. 4
  g,8 d b, d |  % c. 5
  g,8 d b, d |  % c. 6
  d,8 c fis c |  % c. 7
  <g, b, d>4 r4 |  % c. 8
  e8 b g b |  % c. 9
  e8 b g b |  % c. 10
  b,8 a dis a |  % c. 11
  dis8 a fis a |  % c. 12
  e8 b a, e |  % c. 13
  e8 b g b |  % c. 14
  a,8 e cis e |  % c. 15
  d8 a fis c |  % c. 16
  g,16 d b, d g, d b, d |  % c. 17
  g,16 d b, d g, d b, d |  % c. 18
  fis,16 d c d fis, d c d |  % c. 19
  d,16 c fis c d, c fis c |  % c. 20
  g,16 d b, d g, d b, d |  % c. 21
  g,16 d b, d g, d b, d |  % c. 22
  d,16 c fis c d, c fis c |  % c. 23
  <g, b, d>4 r4 |  % c. 24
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
