\version "2.24.4"
% Pieza AC26. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key c \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andantino cantabile" 4 = 80
  c'2 ees'4 c'4 |  % c. 1
  f'1 |  % c. 2
  g'4. f'16*2/3 ees'16*2/3 d'16*2/3 c'4 c'4 |  % c. 3
  bes4 g2. |  % c. 4
  c'4 c'4 ees'4. d'16 c'16 |  % c. 5
  bes1 |  % c. 6
  g8 c'8 b8 c'8 g4 f8. ees32 f32 |  % c. 7
  g1 |  % c. 8
  g'4 g'4 g'4. f'16 ees'16 |  % c. 9
  d'1 |  % c. 10
  g'4 g'4 g'4. f'16 ees'16 |  % c. 11
  d'1 |  % c. 12
  c'4 c'8 d'8 f'8 ees'8 d'8 c'8 |  % c. 13
  ees'2. ees'4 |  % c. 14
  d'4 c'4 g4 c'8. d'32 c'32 |  % c. 15
  g2. aes4 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <ees g>2 <ees g>2 |  % c. 1
  <c f>2 <c aes>2 |  % c. 2
  <ees g>2 <f aes>2 |  % c. 3
  <bes, ees>2 <bes, ees>2 |  % c. 4
  <ees aes>2 <f aes>2 |  % c. 5
  <d aes>2 <f aes>2 |  % c. 6
  <c ees>2 <c ees>4 <b, d>4 |  % c. 7
  <b, d>2 <b, d f>2 |  % c. 8
  <ees g bes>2 <ees g c'>2 |  % c. 9
  <d f bes>2 <d f bes>2 |  % c. 10
  <g bes>2 <aes c'>2 |  % c. 11
  <d g b>2 <d f b>2 |  % c. 12
  <ees g>2 <f aes>2 |  % c. 13
  <g bes>2 <aes c'>2 |  % c. 14
  <f aes>2 <c ees>4 <b, d f>4 |  % c. 15
  <c ees>2. <c f>4 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c8 g c' g bes,8 g c' g |  % c. 1
  aes,8 f c' f aes,8 f c' f |  % c. 2
  g,8 g c' g f,8 f aes f |  % c. 3
  ees,8 bes, g bes, g,8 bes, ees bes, |  % c. 4
  aes,8 ees aes ees f,8 c aes c |  % c. 5
  bes,8 f bes f d8 f aes f |  % c. 6
  ees8 g c' g g,8 ees b, f |  % c. 7
  g,8 d g b g,8 d f b |  % c. 8
  ees,8 bes, g bes, c8 g c' g |  % c. 9
  bes,8 f bes d' aes,8 f bes d' |  % c. 10
  g,8 ees bes ees aes,8 ees c' ees |  % c. 11
  g,8 d g b g,8 d f b |  % c. 12
  c8 g c' g f,8 c d aes |  % c. 13
  ees,8 bes, g bes, c8 aes c' aes |  % c. 14
  f,8 d aes d g,8 c b, f |  % c. 15
  c8 g c' g c4 <c f aes>4 |  % c. 16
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
