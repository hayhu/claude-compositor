\version "2.24.4"
% E4-men X (cadencias-graduadas, m): la primera cadencia completa (c. 8) lleva V7 en primera inversión (si3) y solo la última (c. 24) en estado fundamental; se pone c. 8 en estado fundamental (sol3)
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key c \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 80
  e'4 d'4 c'4 d'4 e'4 f'4 g'2 f'4 g'4 e'4 f'4 d'4 f'4 c'4 d'4 e'4 d'4 c'4 d'4 e'4 f'4 g'2 f'4 g'4 e'4 f'4 d'2 c'4 r4 b8 d8 a8 d8 g8 d8 a8 d8 b8 g8 c'8 g8 d'8 g8 fis8 g8 c'8 g8 d'8 a8 b8 g8 c'8 g8 a8 d8 c'8 d8 g8 d8 a8 d8 b8 d8 a8 d8 g8 d8 a8 d8 b8 g8 c'8 g8 d'8 g8 e'8 g8 c'8 g8 d'8 fis8 b8 g8 c'8 g8 <fis a>2 g8 b8 c'8 d'8 e'4 d'4 c'4 d'4 e'4 f'4 g'2 f'4 g'4 e'4 f'4 d'4 f'4 c'4 d'4 e'4 d'4 c'4 d'4 e'4 f'4 g'4 a'4 f'4 g'4 e'4 f'4 d'2 c'4 r4
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  c8 g8 b,8 g8 a,8 g8 b,8 g8 c8 g8 d8 g8 e8 g8 e8 g8 d8 g8 b,8 g8 c8 g8 a,8 g8 b,8 g8 d8 g8 a,8 g8 b,8 g8 c8 g8 b,8 g8 a,8 g8 b,8 g8 c8 g8 d8 g8 e8 g8 e8 g8 d8 g8 b,8 g8 c8 g8 a,8 g8 g,8 g8 g,8 f8 <c e>4 r4 g,4 fis,4 e,4 fis,4 g,4 a,4 b,2 e,4 fis,4 g,4 e,4 fis,4 a,4 e,4 fis,4 g,4 fis,4 e,4 fis,4 g,4 a,4 b,4 c4 a,4 b,4 g,4 e,4 <d, c>2 <g, b,>8 g,8 a,8 b,8 c8 g8 b,8 g8 a,8 g8 b,8 g8 c8 g8 d8 g8 e8 g8 e8 g8 d8 g8 b,8 g8 c8 g8 a,8 g8 b,8 g8 d8 g8 a,8 g8 b,8 g8 c8 g8 b,8 g8 a,8 g8 b,8 g8 c8 g8 d8 g8 e8 g8 f8 g8 d8 g8 b,8 g8 c8 g8 a,8 g8 b,8 g8 g,8 f8 <c e>4 r4
  \bar "|."
}

\score {
  <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
