\version "2.24.4"
% Pieza AC25. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key f \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Prestissimo" 4 = 180
  r2 f'4 e'4 |  % c. 1
  f'4 r4 c''4 c''4 |  % c. 2
  c''4 r4 f'4 e'4 |  % c. 3
  f'4 r4 c''4 c''4 |  % c. 4
  c''4 r4 ees'4 ees'4 |  % c. 5
  ees'4 aes'4 ees'4 ees'4 |  % c. 6
  ees'4 aes'4 ees'4 e'4 |  % c. 7
  f'4 g'4 aes'4 b'4 |  % c. 8
  c''4 r4 c'4 c'4 |  % c. 9
  c'4 f'4 c'4 c'4 |  % c. 10
  c'4 f'4 c'4 c'4 |  % c. 11
  aes'4. g'8 f'8 ees'8 d'8 c'8 |  % c. 12
  b4 r4 g'4 fis'4 |  % c. 13
  g'4 r4 b'4 b'4 |  % c. 14
  b'4 r4 g'4 fis'4 |  % c. 15
  g'4 r4 d''4 d''4 |  % c. 16
  d''4 r4 f''4 f''4 |  % c. 17
  f''4 r4 f''4 f''4 |  % c. 18
  f''4 r4 f''4 r4 |  % c. 19
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  c8 f aes f c f g bes |  % c. 1
  aes,8 c f c aes, c f c |  % c. 2
  c8 f aes f des f g bes |  % c. 3
  aes,8 c f c e g bes g |  % c. 4
  c8 f aes f des g bes g |  % c. 5
  c8 ees aes ees des g bes g |  % c. 6
  c8 ees aes ees aes, c g bes |  % c. 7
  c8 f bes, e c f f aes |  % c. 8
  c8 ees g ees c ees g ees |  % c. 9
  ees8 g f aes ees g ees g |  % c. 10
  ees8 g f aes ees g c g |  % c. 11
  c8 f aes f d f aes f |  % c. 12
  d8 g b, d d g a c' |  % c. 13
  d8 g b g d g b g |  % c. 14
  d8 g b g d g a c' |  % c. 15
  d8 g b g g b d' b |  % c. 16
  g8 b d' b f b d' b |  % c. 17
  f8 b d' b f b d' b |  % c. 18
  <f b d'>4 r4 <f b d'>4 r4 |  % c. 19
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  <f, f>4 r4 <f, f>4 <c, c>4 |  % c. 1
  <f, f>4 r4 <aes, aes>4 r4 |  % c. 2
  <f, f>4 r4 <des, des>4 <c, c>4 |  % c. 3
  <f, f>4 r4 <c, c>4 r4 |  % c. 4
  <f, f>4 r4 <g, g>4 r4 |  % c. 5
  <aes, aes>4 r4 <ees, ees>4 r4 |  % c. 6
  <aes, aes>4 r4 <c, c>4 <bes,, bes,>4 |  % c. 7
  <aes, aes>4 <g, g>4 <f, f>4 <d, d>4 |  % c. 8
  c,8 c c, c c, c c, c |  % c. 9
  c,8 c c, c c, c c, c |  % c. 10
  c,8 c c, c c, c ees, ees |  % c. 11
  f,8 f f, f f, f f, f |  % c. 12
  g,8 g g, g g, g g, g |  % c. 13
  g,8 g g, g g, g g, g |  % c. 14
  g,8 g g, g g, g g, g |  % c. 15
  g,8 g g, g g, g g, g |  % c. 16
  g,8 g g, g g, g g, g |  % c. 17
  g,8 g g, g g, g g, g |  % c. 18
  <g,, g,>4 r4 <g,, g,>4 r4 |  % c. 19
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
