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
  s2.  |  % c. 0
  s1.  |  % c. 1
  s1.  |  % c. 2
  s1.  |  % c. 3
  s1.  |  % c. 4
  f2. ees2.  |  % c. 5
  des2. c2.  |  % c. 6
  des2. c2.  |  % c. 7
  des2. f2.  |  % c. 8
  <bes des'>2. a2.  |  % c. 9
  f2. <bes des'>2.  |  % c. 10
  <bes des'>2. a2.  |  % c. 11
  f2. <des' ges'>2.  |  % c. 12
  <d' aes'>2 r4 <ges bes>2.  |  % c. 13
  <g bes des'>2. <f a>2.  |  % c. 14
  <bes des'>2 r4 <f a>2.  |  % c. 15
  <ges bes des'>2 r4 <ees a>2.  |  % c. 16
  <ges bes des'>2 r4 <ees ges>2 <c ees>4  |  % c. 17
  s1.  |  % c. 18
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8  |  % c. 0
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { bes,,2. f,2. } >>  |  % c. 1
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 } \\ { bes,,2. ges,,2. } >>  |  % c. 2
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <c a>8 <c a>8 <c a>8 <c a>8 <c a>8 } \\ { f,,2. f,2. } >>  |  % c. 3
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <ges des'>8 <ges des'>8 <ges des'>8 <ges des'>8 <ges des'>8 } \\ { bes,,2. ees,2. } >>  |  % c. 4
  << { r8 <aes des'>8 <aes des'>8 <aes des'>8 <aes des'>8 <aes des'>8 r8 <ges c'>8 <ges c'>8 <ges c'>8 <ges c'>8 <ges c'>8 } \\ { f,2. aes,,2. } >>  |  % c. 5
  << { r8 <f aes>8 <f aes>8 <f aes>8 <f aes>8 <f aes>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { des,2. f,2. } >>  |  % c. 6
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <c ges>8 <c ges>8 <c ges>8 <c ges>8 <c ges>8 } \\ { bes,,2. aes,,2. } >>  |  % c. 7
  << { r8 <f aes>8 <f aes>8 <f aes>8 <f aes>8 <f aes>8 r8 <f bes>8 <f bes>8 <f bes>8 <f bes>8 <f bes>8 } \\ { des,2. des,2. } >>  |  % c. 8
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { bes,,2. f,2. } >>  |  % c. 9
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 } \\ { bes,,2. ges,,2. } >>  |  % c. 10
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <c a>8 <c a>8 <c a>8 <c a>8 <c a>8 } \\ { f,,2. f,2. } >>  |  % c. 11
  << { r8 <des f>8 <des f>8 <des f>8 <des f>8 <des f>8 r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 } \\ { bes,,2. ges,,2. } >>  |  % c. 12
  << { r8 <d aes>8 <d aes>8 <d aes>8 <d aes>8 <d aes>8 r8 <ees ges>8 <ees ges>8 <ees ges>8 <ees ges>8 <ees ges>8 } \\ { bes,,2. ees,2. } >>  |  % c. 13
  << { r8 <g des'>8 <g des'>8 <g des'>8 <g des'>8 <g des'>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { e,2. f,2. } >>  |  % c. 14
  << { r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { ges,2. f,2. } >>  |  % c. 15
  << { r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 r8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 <ees a>8 } \\ { ees,2. f,2. } >>  |  % c. 16
  << { r8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 <des ges>8 r8 <ces ges>8 <ces ges>8 <ces ges>8 <c ees>8 <c ees>8 } \\ { ges,2. ees,2 f,4 } >>  |  % c. 17
  <bes,, f, des f>2. r2.  |  % c. 18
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
