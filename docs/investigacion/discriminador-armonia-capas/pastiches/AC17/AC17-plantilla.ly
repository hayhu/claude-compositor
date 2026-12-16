\version "2.24.4"
% Pieza AC17. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro vivace" 4 = 152
  b4 d'8 d'8 |  % c. 1
  g'8 g'8 b'4 |  % c. 2
  d''16 c''16 d''16 c''16 a'8 r8 |  % c. 3
  d''16 c''16 d''16 c''16 a'8 r8 |  % c. 4
  b4 d'8 d'8 |  % c. 5
  g'8 g'8 b'4 |  % c. 6
  d''16 c''16 d''16 c''16 a'8 a'16 b'16 |  % c. 7
  g'4 r4 |  % c. 8
  b'16 a'16 g'16 fis'16 e'16 fis'16 g'16 a'16 |  % c. 9
  b'8 b'8 e''4 |  % c. 10
  e''16 dis''16 e''16 dis''16 b'8 r8 |  % c. 11
  e''16 dis''16 e''16 dis''16 b'8 r8 |  % c. 12
  b'16 a'16 g'16 fis'16 e'16 fis'16 g'16 a'16 |  % c. 13
  b'8 b'8 e''4 |  % c. 14
  cis''2 |  % c. 15
  d''4 d'4 |  % c. 16
  b4 d'8 d'8 |  % c. 17
  g'8 g'8 b'4 |  % c. 18
  d''16 c''16 d''16 c''16 a'4 |  % c. 19
  d''16 c''16 d''16 c''16 a'4 |  % c. 20
  b4 d'8 d'8 |  % c. 21
  g'8 g'8 b'4 |  % c. 22
  d''16 c''16 d''16 c''16 a'8 a'16 b'16 |  % c. 23
  g'4 r4 |  % c. 24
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
