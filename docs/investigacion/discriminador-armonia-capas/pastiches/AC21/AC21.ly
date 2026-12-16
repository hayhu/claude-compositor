\version "2.24.4"
% Pieza AC21. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key e \minor
  \time 2/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 120
  g'8 |  % c. 0
  fis'8 e'8 dis'8 e'8 |  % c. 1
  b4. e'8 |  % c. 2
  c'4. e'8 |  % c. 3
  b4. b8 |  % c. 4
  c'8 c'8 b8 a8 |  % c. 5
  g8 g8 fis8 e8 |  % c. 6
  dis4. e8 |  % c. 7
  fis4. g'8 |  % c. 8
  fis'8 e'8 dis'8 e'8 |  % c. 9
  b4. e'8 |  % c. 10
  c'4. e'8 |  % c. 11
  b4. b8 |  % c. 12
  c'8 c'8 b8 a8 |  % c. 13
  g8 g8 fis8 e8 |  % c. 14
  dis4. fis8 |  % c. 15
  e4 r8 e'8 |  % c. 16
  d'8 c'8 b8 c'8 |  % c. 17
  a8 b8 c'8 e'8 |  % c. 18
  d'8 c'8 b8 c'8 |  % c. 19
  e8 fis8 g8 r8 |  % c. 20
  r4. g'8 |  % c. 21
  fis'8 e'8 dis'8 e'8 |  % c. 22
  d'8 c'8 b8 c'8 |  % c. 23
  b8 a8 g8 g'8 |  % c. 24
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  r8 |  % c. 0
  r8 <e g>8 r8 <e g>8 |  % c. 1
  r8 <e g>8 r8 <d g>8 |  % c. 2
  r8 <e a>8 r8 <e a>8 |  % c. 3
  r8 <dis fis>8 r8 <dis a>8 |  % c. 4
  r8 <e a>8 r8 <c e>8 |  % c. 5
  r8 b,8 r8 c8 |  % c. 6
  s2 |  % c. 7
  r8 <a, dis>8 r4 |  % c. 8
  r8 <g b>8 r8 <g b>8 |  % c. 9
  r8 <e g>8 r8 <d g>8 |  % c. 10
  r8 <e a>8 r8 <a c'>8 |  % c. 11
  r8 <dis fis>8 r8 <dis a>8 |  % c. 12
  r8 <e a>8 r8 <c e>8 |  % c. 13
  r8 b,8 r8 c8 |  % c. 14
  s2 |  % c. 15
  r8 <g, b,>8 r4 |  % c. 16
  r8 <d g>8 r8 <e g>8 |  % c. 17
  r8 <c e>8 r8 <e a>8 |  % c. 18
  r8 <fis a>8 r8 <fis a>8 |  % c. 19
  r2 |  % c. 20
  r2 |  % c. 21
  r8 <g b>8 r8 <g b>8 |  % c. 22
  r8 <e a>8 r8 <fis a>8 |  % c. 23
  r8 <dis fis>8 r8 <b, e>8 |  % c. 24
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  e,16 b, e g b g e b, |  % c. 1
  d,16 b, e g b g e b, |  % c. 2
  c,16 a, c e a e c a, |  % c. 3
  b,,16 fis, a, dis fis dis a, fis, |  % c. 4
  a,16 e a c' e' c' a e |  % c. 5
  g,16 b, e b, a, c fis c |  % c. 6
  b,,16 fis, a, dis fis dis a, fis, |  % c. 7
  b,,16 fis, b, dis fis a b dis' |  % c. 8
  e,16 b, e g b g e b, |  % c. 9
  d,16 b, e g b g e b, |  % c. 10
  c,16 a, c e a e c a, |  % c. 11
  b,,16 fis, a, dis fis dis a, fis, |  % c. 12
  a,16 e a c' e' c' a e |  % c. 13
  g,16 b, e b, a, c fis c |  % c. 14
  b,,16 fis, a, dis fis dis a, fis, |  % c. 15
  e,16 b, e g e4 |  % c. 16
  g,16 d g b g, e g c' |  % c. 17
  a,16 e a c' a, e a e |  % c. 18
  d,16 a, c fis a fis c a, |  % c. 19
  e,16 b, e g b g e b, |  % c. 20
  b,,16 fis, a, dis fis a b dis' |  % c. 21
  e,16 b, e g b g e b, |  % c. 22
  c16 e a e a,16 c fis c |  % c. 23
  b,,16 fis, a, dis e,16 b, e g |  % c. 24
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
