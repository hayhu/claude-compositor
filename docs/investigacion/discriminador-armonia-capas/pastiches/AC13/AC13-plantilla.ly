\version "2.24.4"
% Pieza AC13. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key bes \minor
  \time 6/4
  \partial 2.
}

melodia = \fixed c' {
  \clef treble \global \tempo "Larghetto" 4 = 116
  bes'8 c''8 des''8 a'8 bes'8 ges'8 |  % c. 0
  f'4 f'4 f'4 f'4 ges'8 f'8 ees'8 c'8 |  % c. 1
  des'2 bes4 bes'8*6/11 c''8*6/11 des''8*6/11 a'8*6/11 bes'8*6/11 a'8*6/11 aes'8*6/11 a'8*6/11 c''8*6/11 bes'8*6/11 ges'8*6/11 |  % c. 2
  f'8*6/11 ges'8*6/11 e'8*6/11 f'8*6/11 bes'8*6/11 a'8*6/11 aes'8*6/11 g'8*6/11 ges'8*6/11 f'8*6/11 e'8*6/11 ees'8*6/11 d'8*6/11 des'8*6/11 c'8*6/11 des'8*6/11 c'8*6/11 b8*6/11 c'8*6/11 f'8*6/11 e'8*6/11 ees'8*6/11 |  % c. 3
  des'2 bes4 bes'4 bes'4 bes'4 |  % c. 4
  aes'1~ aes'4. ges'8 |  % c. 5
  f'2. ees'4 f'8 ees'8 des'8 a8 |  % c. 6
  aes2 des'4 ees'4 f'8 ees'8 des'8 ees'8 |  % c. 7
  f'2. bes'8 c''8 des''8 a'8 bes'8 ges'8 |  % c. 8
  f'4 f'4 f'4 f'4 ges'8 f'8 ees'8 c'8 |  % c. 9
  des'2 bes4 bes'8*6/11 c''8*6/11 des''8*6/11 a'8*6/11 bes'8*6/11 a'8*6/11 aes'8*6/11 a'8*6/11 c''8*6/11 bes'8*6/11 ges'8*6/11 |  % c. 10
  f'8*2/3 f'''8*2/3 e'''8*2/3 ees'''8*2/3 des'''8*2/3 c'''8*2/3 bes''8*2/3 ges''8*2/3 f''8*2/3 e''8*2/3 ees''8*2/3 des''8*2/3 c''8*2/3 bes'8*2/3 a'8*2/3 ges'8*2/3 f'8*2/3 c'8*2/3 |  % c. 11
  des'2 bes4 bes'4 bes'4 bes'4 |  % c. 12
  bes'2 d'4 ees'4 d'8 ees'8 ges'8. f'16 |  % c. 13
  f'2 e'4 f'8*6/7 e'8*6/7 f'8*6/7 g'8*6/7 a'8*6/7 bes'8*6/7 c''8*6/7 |  % c. 14
  des''2 bes'8*2/3 ges'8*2/3 bes8*2/3 des'2 c'4 |  % c. 15
  f''4. des''8 bes'8*2/3 ges'8*2/3 bes8*2/3 des'2 c'4 |  % c. 16
  des'''4*4/3 bes''8*2/3 ges''8*2/3 des''8*2/3 bes'8*2/3 bes8*2/3 b2 a4 |  % c. 17
  bes2. r2. |  % c. 18
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  % c. 0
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
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % c. 0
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
