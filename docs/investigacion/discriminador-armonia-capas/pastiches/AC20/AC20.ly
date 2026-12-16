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
  r2 |  % c. 1
  r2 |  % c. 2
  r2 |  % c. 3
  r2 |  % c. 4
  r2 |  % c. 5
  r2 |  % c. 6
  r2 |  % c. 7
  r2 |  % c. 8
  <ees aes>4 <des g>4 |  % c. 9
  <c ees aes>4 <bes, ees g>4 |  % c. 10
  <c ees aes>4 <des f aes>4 |  % c. 11
  <ees g bes>4. <g c'>8 |  % c. 12
  <aes c'>4 <des f>4 |  % c. 13
  <g c'>4 <c f>4 |  % c. 14
  <f bes>4 <c ees>8 <bes, ees>8 |  % c. 15
  <des g>4 <c ees>8 r8 |  % c. 16
  r16 <f aes>8. r16 <f aes>8. |  % c. 17
  r16 <c' f'>8. r16 <aes des'>8. |  % c. 18
  r16 <ees f>8. r16 <d f>8. |  % c. 19
  r16 <f aes>8. r16 <d f aes>8. |  % c. 20
  r16 <g bes>8. r16 <c ees>8. |  % c. 21
  r16 <ees g>8. r16 <aes, d>8. |  % c. 22
  <g, bes,>8 r8 r4 |  % c. 23
  r2 |  % c. 24
  r2 |  % c. 25
  r2 |  % c. 26
  r2 |  % c. 27
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  << { r16 c ees c r16 bes, des bes, } \\ { aes,4 g,4 } >> |  % c. 1
  << { r16 c ees c r16 ees g ees } \\ { aes,4 bes,4 } >> |  % c. 2
  << { r16 ees aes ees r16 f aes f } \\ { c4 des4 } >> |  % c. 3
  << { r16 g bes g r16 g c g } \\ { ees4 bes,4 } >> |  % c. 4
  << { r16 c f c r16 des f des } \\ { aes,4 bes,4 } >> |  % c. 5
  << { r16 g c' g r16 c f c } \\ { ees,2 } >> |  % c. 6
  << { r16 f bes f r16 bes, ees bes, } \\ { des4 ees,4 } >> |  % c. 7
  << { r16 g, bes, des <c ees>4 } \\ { ees,4 aes,,4 } >> |  % c. 8
  << { r16 c ees c r16 bes, des bes, } \\ { <aes,, aes,>4 <g,, g,>4 } >> |  % c. 9
  << { r16 c ees c r16 ees g ees } \\ { <aes,, aes,>4 <bes,, bes,>4 } >> |  % c. 10
  << { r16 ees aes ees r16 f aes f } \\ { <c, c>4 <des, des>4 } >> |  % c. 11
  << { r16 g bes g r16 g c g } \\ { <ees, ees>4 <bes,, bes,>4 } >> |  % c. 12
  << { r16 c f c r16 des f des } \\ { <aes,, aes,>4 <bes,, bes,>4 } >> |  % c. 13
  << { r16 g c' g r16 c f c } \\ { <ees,, ees,>2 } >> |  % c. 14
  << { r16 f bes f r16 bes, ees bes, } \\ { <des, des>4 <ees,, ees,>4 } >> |  % c. 15
  << { r16 g, bes, des <c ees>4 } \\ { <ees,, ees,>4 <aes,, aes,>4 } >> |  % c. 16
  f,8 c8 des,8 aes,8 |  % c. 17
  aes,,8 f,8 bes,,8 f,8 |  % c. 18
  a,,8 ees,8 bes,,8 aes,8 |  % c. 19
  bes,,8 f,8 bes,,8 f,8 |  % c. 20
  ees,8 bes,8 aes,8 c8 |  % c. 21
  bes,,8 <ees g>8 bes,,8 f,8 |  % c. 22
  <ees,, ees,>2 |  % c. 23
  f,8 <c f>8 d,8 <ces f>8 |  % c. 24
  ees,8 <g, bes,>8 r8 <g, bes, ees>8 |  % c. 25
  bes,,8 <ees g>8 bes,,8 <d aes>8 |  % c. 26
  <ees, bes, ees g>4 <ees, g, des>4 |  % c. 27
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
