\version "2.24.4"
% Pieza AC18. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key des \major
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Sostenuto" 4 = 66
  f'8. des'16 aes2 bes4 |  % c. 1
  c'2. des'4 |  % c. 2
  ees'8. f'16 ges'2 f'4 |  % c. 3
  f'4. ees'8 des'4 ees'16*4/7 f'16*4/7 ees'16*4/7 d'16*4/7 ees'16*4/7 f'16*4/7 ges'16*4/7 |  % c. 4
  f'8. des'16 aes2 bes4 |  % c. 5
  c'2. des'4 |  % c. 6
  ees'8. f'16 ges'2 f'4 |  % c. 7
  f'4. ees'8 des'4 c'8 des'8 |  % c. 8
  ees'4 ees'2 f'4 |  % c. 9
  ges'8 f'8 ees'8 des'8 f'2 |  % c. 10
  ees'8 ces'8 bes8 aes8 bes4 bes8. ces'16 |  % c. 11
  aes4 ees'4 des'4 e'4 |  % c. 12
  ees'4 ees'2 f'4 |  % c. 13
  ges'8 f'8 ees'8 des'8 f'2~ |  % c. 14
  f'8 des'8 c'8 bes8 c'4 c'8 des'8 |  % c. 15
  bes4 f'4 ees'4 ges'4 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <f aes>4 <des f>2. |  % c. 1
  <ees ges>2 <ees aes>4 <f aes>4 |  % c. 2
  <ges des'>2 <bes des'>4 <aes des'>4 |  % c. 3
  <aes des'>4 <ges c'>4 <f aes>4 <ges c'>4 |  % c. 4
  <f aes>4 <des f>2 <des ges>4 |  % c. 5
  <c ees ges>2 <ees aes>4 <des f aes>4 |  % c. 6
  <ges des'>2 <beses des'>4 <aes des'>4 |  % c. 7
  <aes des'>4 <ges c'>4 <f aes>2 |  % c. 8
  <aes c'>2. <aes des'>4 |  % c. 9
  <ges bes>2 <f bes des'>2 |  % c. 10
  <ees ges>4 <ces ees>4 <des g>2 |  % c. 11
  <c ges>4 <ges c'>4 <f aes>4 <bes des'>4 |  % c. 12
  <ees aes c'>2. <f aes des'>4 |  % c. 13
  <ges bes>2 <aes des'>2 |  % c. 14
  <f aes>4 <c ees>2. |  % c. 15
  <des f>4 <f bes des'>4 <ges bes des'>4 <aes c' ees'>4 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  des,8 aes, f aes des' aes bes, f |  % c. 1
  aes,8 ees ges c' ges, ees f, aes |  % c. 2
  ees,8 bes, des ges ges, bes, aes, f |  % c. 3
  aes,8 f c ges des, f aes, ges |  % c. 4
  des,8 aes, des f aes f bes, ges |  % c. 5
  aes,8 ees ges c' ges, c f, des |  % c. 6
  ees,8 bes, des ges ges, beses, aes, f |  % c. 7
  aes,8 f c ges des, aes, f aes |  % c. 8
  aes,8 ees ges, c ees aes f, des |  % c. 9
  ees,8 bes, des ges des, bes, f bes |  % c. 10
  ces,8 ges, ees ces bes,,8 ees, g, des |  % c. 11
  aes,,8 ees, c ges f, aes, g, des |  % c. 12
  aes,8 ees ges, c ees c' f, aes |  % c. 13
  ees,8 bes, des ges aes, des f aes |  % c. 14
  aes,8 f aes, ees ges c ees ges |  % c. 15
  bes,8 f bes des' ees, bes, <aes,, aes,>4 |  % c. 16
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
