\version "2.24.4"
% Pieza AC07. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro molto moderato" 4 = 120
  g'2. b8. c'16 |  % c. 1
  d'4 d'4 d'4 c'8. d'16 |  % c. 2
  ees'4. d'8 c'4 d'8. c'16 |  % c. 3
  b4 a8. b16 c'4 d'8. ees'16 |  % c. 4
  d'2. b8. c'16 |  % c. 5
  d'4 d'4 d'4 c'8. d'16 |  % c. 6
  ees'4.. d'16 c'4 d'8. c'16 |  % c. 7
  b4 a8. b16 c'4 ees'8. d'16 |  % c. 8
  c'2. d'8. ees'16 |  % c. 9
  f'4 f'4 f'4 ees'8. d'16 |  % c. 10
  g'4. f'8 ees'4 d'8. c'16 |  % c. 11
  b4 a8. b16 c'4 f'8. ees'16 |  % c. 12
  d'2. d'8. ees'16 |  % c. 13
  f'4 f'4 f'4 ees'8. d'16 |  % c. 14
  g'4.. f'16 ees'4 d'8. c'16 |  % c. 15
  b4 a8. b16 c'4 ees'8. d'16 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <c ees g>2. <d g>4 |  % c. 1
  <b, d g>2 <b, d f>2 |  % c. 2
  <c g>2 <c f aes>2 |  % c. 3
  <d g>2 <c ees g>4 <c f aes>4 |  % c. 4
  <b, d g>2 <b, d f>2 |  % c. 5
  <b, d g>2 <b, f g>4 <c ees g>4 |  % c. 6
  <c ees aes>2 <c f aes>2 |  % c. 7
  <d g>2 <c ees g>4 <b, d f>4 |  % c. 8
  <c ees g>2. <bes, f aes>4 |  % c. 9
  <bes, d aes>2 <bes, d f>2 |  % c. 10
  <bes, ees g>2 <c ees aes>4 <d f aes>4 |  % c. 11
  <d g>2 <c ees g>4 <c f aes>4 |  % c. 12
  <b, d g>2 <b, d f>2 |  % c. 13
  <c f aes>2 <des f aes>4 <b, f g>4 |  % c. 14
  <c ees g>2 <c ees aes>4 <d f aes>4 |  % c. 15
  <d g>2 <c ees g>4 <b, d f>4 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c,8 g, ees g c' g g, d |  % c. 1
  g,8 d g d f, d g d |  % c. 2
  ees,8 g c' g aes, f f, c |  % c. 3
  g,8 d g d ees, g f, c |  % c. 4
  g,,8 g, b, d g d b, g, |  % c. 5
  g,8 d g d f, d ees, g |  % c. 6
  aes,8 ees aes c' aes, f f, c |  % c. 7
  g,8 d g d g, ees g, f |  % c. 8
  c,8 g, c ees g ees bes, f |  % c. 9
  bes,8 f aes f aes, d f d |  % c. 10
  g,8 bes, ees bes, aes, ees f, c |  % c. 11
  g,8 d g d ees, g aes, f |  % c. 12
  g,,8 g, b, d f d b, g, |  % c. 13
  aes,8 f c' f f, des g, d |  % c. 14
  c,8 g, ees, g aes, ees f, c |  % c. 15
  g,8 d g d g, ees <g,, g,>4 |  % c. 16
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
