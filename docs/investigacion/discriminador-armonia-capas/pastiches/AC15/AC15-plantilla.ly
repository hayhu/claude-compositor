\version "2.24.4"
% Pieza AC15. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \minor
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro appassionato" 4 = 120
  a4 f8 d4.~ |  % c. 1
  d4. f8 a8. d'16 |  % c. 2
  c'2~ c'8. bes16 |  % c. 3
  a4. r4 r16 a16 |  % c. 4
  a4 r16 f16 e8 d8 r8 |  % c. 5
  r4 f8 a8 d'8. f'16 |  % c. 6
  e'2~ e'8. d'16 |  % c. 7
  a4 b2 |  % c. 8
  c'4. bes4 a8 |  % c. 9
  g4. a4 r16 f16 |  % c. 10
  c2. |  % c. 11
  c32*6/7 d32*6/7 c32*6/7 b,32*6/7 c32*6/7 d32*6/7 e32*6/7 f32*6/7 g32*6/7 a32*6/7 bes32*6/7 c'32*6/7 d'32*6/7 e'32*6/7 f'32*6/7 g'32*6/7 a'32*6/7 bes'32*6/7 c''32*6/7 d''32*6/7 e''32*6/7 f''32*6/7 g''32*6/7 a''32*6/7 bes''32*6/7 c'''32*6/7 d'''32*6/7 e'''32*6/7 |  % c. 12
  f'''4 r2 |  % c. 13
  b4. c'4 r16 a16 |  % c. 14
  e4 f''4*8/13 e''32*12/13 c''32*12/13 a'32*12/13 f'32*12/13 e'32*12/13 c'32*12/13 a32*12/13 f32*12/13 e32*12/13 c32*12/13 a,32*12/13 f,32*12/13 |  % c. 15
  e,4 e,32*4/7 f,32*4/7 e,32*4/7 dis,32*4/7 e,32*4/7 fis,32*4/7 gis,32*4/7 a,32*4/7 b,32*4/7 c32*4/7 d32*4/7 e32*4/7 fis32*4/7 gis32*4/7 a32*4/7 b32*4/7 c'32*4/7 d'32*4/7 e'32*4/7 fis'32*4/7 gis'32*4/7 a'32*4/7 b'32*4/7 c''32*4/7 d''32*4/7 e''32*4/7 fis''32*4/7 gis''32*4/7 |  % c. 16
  a''4 r2 |  % c. 17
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
