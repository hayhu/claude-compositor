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
  % c. 21
  % c. 22
  % c. 23
  % c. 24
  % c. 25
  % c. 26
  % c. 27
  % c. 28
  % c. 29
  % c. 30
  % c. 31
  % c. 32
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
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
  % c. 21
  % c. 22
  % c. 23
  % c. 24
  % c. 25
  % c. 26
  % c. 27
  % c. 28
  % c. 29
  % c. 30
  % c. 31
  % c. 32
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
