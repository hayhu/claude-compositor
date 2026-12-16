\version "2.24.4"
% Pieza AC10. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key des \major
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Lento sostenuto" 4 = 50
  f'4. ees'8 des'8. f16 |  % c. 1
  aes2 des'8 f'8 |  % c. 2
  bes'4.. aes'16 e'16 f'16 c'16 des'16 |  % c. 3
  a2. |  % c. 4
  bes4. r16 c''16 bes'16 f'16 aes'16 ges'16 |  % c. 5
  f'4 ees'4 f'8 ges'8 |  % c. 6
  ges''4. c'16 des'16 d'16 ees'16 f'16 ges'16 |  % c. 7
  g'4~ g'32 aes'32 bes'32 aes'32 f'4.~ |  % c. 8
  f'8 ges'8. des'16 ees'8 f'8 c'8 |  % c. 9
  ees'8 des'16 r32 bes'32 bes'16*2/3 aes'16*2/3 ges'16*2/3 f'4 f'16*2/3 f'16*2/3 f'16*2/3 |  % c. 10
  f'8 ges'8. des'16 f'16. ees'32 ees'16*2/3 des'16*2/3 ees'16*2/3 f'16 r32 c'32 |  % c. 11
  ees'8 des'16 r16 bes'8. ces''16 bes'16*2/3 a'16*2/3 bes'16*2/3 f''16 r32 bes'32 |  % c. 12
  bes'8 ces''8 ges'8 bes'16*2/3 aes'16*2/3 bes'16*2/3 aes'16*2/3 ges'16*2/3 aes'16*2/3 bes'16 r32 f'32 |  % c. 13
  aes'8 ges'16 r32 ees''32 ees''16*2/3 des''16*2/3 ces''16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 bes'16*2/3 |  % c. 14
  bes'16*4/5 ces''16*4/5 bes'16*4/5 aes'16*4/5 bes'16*4/5 ces''16 r32 ges'32 bes'16 r32 aes'32 aes'16*2/3 ges'16*2/3 r32*2/3 aes'32*2/3 aes'16*2/3 bes'16*2/3 r32*2/3 f'32*2/3 |  % c. 15
  aes'8 r8 ges'4 ges'8 ges'8 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  aes,2. |  % c. 1
  aes,4.~ aes,4. |  % c. 2
  ges,4. bes,4. |  % c. 3
  a,4. c4. |  % c. 4
  des4. ees4. |  % c. 5
  des4. ces4. |  % c. 6
  bes,4. c4. |  % c. 7
  des4. c4. |  % c. 8
  des4. c4. |  % c. 9
  des2. |  % c. 10
  des4. des4 c8 |  % c. 11
  des4. f4. |  % c. 12
  ges4. ges4. |  % c. 13
  ges4. f4. |  % c. 14
  ees4. ges4. |  % c. 15
  f4. ges4. |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  des,8 aes, des f des aes, |  % c. 1
  des,8 aes, f bes,, f, des |  % c. 2
  bes,,8 ges, des c, g, e |  % c. 3
  f,,8 c, a, f, c ees |  % c. 4
  bes,,8 f, des ges, bes, ees |  % c. 5
  aes,,8 aes, f des, aes, f |  % c. 6
  bes,,8 ges, des aes,, ees, ges, |  % c. 7
  g,,8 ees, bes, aes,, ees, ges, |  % c. 8
  des,8 aes, f aes,, ees, ges, |  % c. 9
  des,8 aes, f f, des aes |  % c. 10
  bes,,8 f, des ees, ges, aes,, |  % c. 11
  des,8 aes, f bes,, f, des |  % c. 12
  ges,,8 des, bes, ees, bes, des |  % c. 13
  aes,,8 ees, aes, bes,, f, des |  % c. 14
  ges,8 bes, ees aes,, ees, c |  % c. 15
  des,8 aes, f des, ges, bes, |  % c. 16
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
