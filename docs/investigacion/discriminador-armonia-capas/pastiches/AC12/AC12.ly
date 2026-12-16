\version "2.24.4"
% Pieza AC12. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key f \minor
  \time 3/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro scherzando" 4 = 95
  c'8 c'16 des'16 c'8 |  % c. 1
  c'8 c'16 des'16 c'8 |  % c. 2
  b8 b16 d'16 c'16 b16 |  % c. 3
  c'8 g4 |  % c. 4
  c'8 g8 c'8 |  % c. 5
  bes8 aes16 g16 f8 |  % c. 6
  g16 bes16 g16 bes16 e16 g16 |  % c. 7
  f16 aes16 c'16 f'16 aes'16 bes'16 |  % c. 8
  c''8 c''16 des''16 c''8 |  % c. 9
  c''8 c''16 des''16 c''8 |  % c. 10
  c''16 b'16 f''16 b'16 f''16 b'16 |  % c. 11
  c''8 g'4 |  % c. 12
  c''8 g'8 c''8 |  % c. 13
  bes'8 aes'16 g'16 f'8 |  % c. 14
  g'16 bes'16 g'16 bes'16 e'16 g'16 |  % c. 15
  f'8 f16 g16 aes16 bes16 |  % c. 16
  c'8 c8 c'8 |  % c. 17
  c8 c'8 c8 |  % c. 18
  bes8 aes16 g16 aes16 bes16 |  % c. 19
  g4. |  % c. 20
  c'8 c8 c'8 |  % c. 21
  des'8 des8 des'8 |  % c. 22
  c'16 bes16 aes16 bes16 aes16 g16 |  % c. 23
  f8 f'16 g'16 aes'16 bes'16 |  % c. 24
  c''8 c'8 c''8 |  % c. 25
  c'8 c''8 c'8 |  % c. 26
  bes'8 aes'16 g'16 aes'16 bes'16 |  % c. 27
  g'4. |  % c. 28
  c''8 c'8 c''8 |  % c. 29
  des''8 des'8 des''8 |  % c. 30
  des'16 b16 bes16 b16 bes16 aes16 |  % c. 31
  bes8 bes8 bes8 |  % c. 32
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  r8 <f aes>8-. <f aes>8-. |  % c. 1
  r8 <f aes>8-. <f aes>8-. |  % c. 2
  r8 <d f>8-. <d f>8-. |  % c. 3
  r8 <c e>8-. <c e>8-. |  % c. 4
  r8 <bes, e>8-. <bes, e>8-. |  % c. 5
  r8 <bes, des f>8-. <bes, des>8-. |  % c. 6
  s4. |  % c. 7
  s4. |  % c. 8
  r8 <f aes c'>8-. <f aes c'>8-. |  % c. 9
  r8 <f aes c'>8-. <f aes c'>8-. |  % c. 10
  r8 <f b d'>8-. <f b d'>8-. |  % c. 11
  r8 <e g c'>8-. <e g c'>8-. |  % c. 12
  r8 <e g bes c'>8-. <e g bes c'>8-. |  % c. 13
  r8 <des f bes>8-. <des f bes>8-. |  % c. 14
  r8 <e g bes>8-. <e g bes>8-. |  % c. 15
  <aes c'>8-. r4 |  % c. 16
  s4. |  % c. 17
  s4. |  % c. 18
  s4. |  % c. 19
  s4. |  % c. 20
  s4. |  % c. 21
  s4. |  % c. 22
  s4. |  % c. 23
  r8 <aes c'>8-. r8 |  % c. 24
  r8 <c ees aes>8-. <c ees aes>8-. |  % c. 25
  r8 <c ees aes>8-. <c ees aes>8-. |  % c. 26
  r8 <g bes des'>8-. <g bes des'>8-. |  % c. 27
  s4. |  % c. 28
  r8 <c ees aes>8-. <c ees aes>8-. |  % c. 29
  r8 <des f aes>8-. <des f aes>8-. |  % c. 30
  r8 <des f>8-. <des f>8-. |  % c. 31
  <ees g>8 <des g>8 <des g>8 |  % c. 32
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  <f, f>8-. r4 |  % c. 1
  <aes, aes>8-. r4 |  % c. 2
  <g, g>8-. r4 |  % c. 3
  <c, c>8-. r4 |  % c. 4
  <c, c>8-. r4 |  % c. 5
  <des, des>8-. r4 |  % c. 6
  c,8-. <e g bes>8-. <e g bes>8-. |  % c. 7
  <f, f>8-. <c f aes>8-. r8 |  % c. 8
  <f, f>8-. r4 |  % c. 9
  <aes, aes>8-. r4 |  % c. 10
  <g, g>8-. r4 |  % c. 11
  <c, c>8-. r4 |  % c. 12
  <c, c>8-. g,8-. r8 |  % c. 13
  <des, des>8-. r4 |  % c. 14
  <c, c>8-. r4 |  % c. 15
  <f, f>8-. r4 |  % c. 16
  aes,8-. <c ees>8-. r8 |  % c. 17
  c,8-. <ees aes>8-. r8 |  % c. 18
  ees,8-. <g bes des'>8-. r8 |  % c. 19
  ees'16 bes16 g16 ees16 bes,16 g,16 |  % c. 20
  f,8-. <c f aes>8-. r8 |  % c. 21
  des,8-. <des f aes>8-. r8 |  % c. 22
  c,8-. <g, e bes>8-. <g, e bes>8-. |  % c. 23
  f,8-. <c f aes>8-. r8 |  % c. 24
  <aes,, aes,>8-. r4 |  % c. 25
  <c, c>8-. r4 |  % c. 26
  <ees, ees>8-. r4 |  % c. 27
  ees,16 bes,16 ees16 g16 bes16 ees'16 |  % c. 28
  <aes,, aes,>8-. r4 |  % c. 29
  <des, des>8-. r4 |  % c. 30
  <bes,, bes,>8-. r4 |  % c. 31
  <ees, ees>8-. r4 |  % c. 32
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
