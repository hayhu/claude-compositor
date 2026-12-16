\version "2.24.4"
% Pieza AC20. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key aes \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Adagio cantabile" 4 = 36
  c4 bes,4 |  % c. 1
  ees4. des8 |  % c. 2
  c8 ees8 aes8 bes8 |  % c. 3
  ees4. e8 |  % c. 4
  f4 bes,8. c32 des32 |  % c. 5
  ees4 a,4 |  % c. 6
  des4 c16 bes,16 aes,16 g,16 |  % c. 7
  bes,4 aes,8*2/3 aes,16*2/3 c16*2/3 ees16*2/3 aes16*2/3 |  % c. 8
  c'4 bes4 |  % c. 9
  ees'4. des'8 |  % c. 10
  c'8 ees'8 aes'8 bes'8 |  % c. 11
  ees'4. e'8 |  % c. 12
  f'4 bes8. c'32 des'32 |  % c. 13
  ees'4 a4 |  % c. 14
  des'4 c'16 bes16 aes16 g16 |  % c. 15
  bes4 aes8 r16. c32 |  % c. 16
  c'4~ c'16 aes'16 g'16 f'16 |  % c. 17
  c''4~ c''16 aes'16 g'16 f'16 |  % c. 18
  c'4~ c'16 aes'16 g'16 f'16 |  % c. 19
  ees'8 d'4 f'16. ees'32 |  % c. 20
  ees'4 f8. aes32 c'32 |  % c. 21
  c'32 bes32 g'8 f'32 ees'32 d'32 c'32 bes32 a32 c'32 bes32 aes32 f32 |  % c. 22
  ees8 r16 bes,16 g,16 bes,16 g,16 ees,16 |  % c. 23
  aes,8 aes,8 aes,8 aes,8 |  % c. 24
  g,8 r4 bes,16. ees32 |  % c. 25
  ees16 d16 d16 c16 c16 b,16 b,16 bes,16 |  % c. 26
  bes,2 |  % c. 27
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
