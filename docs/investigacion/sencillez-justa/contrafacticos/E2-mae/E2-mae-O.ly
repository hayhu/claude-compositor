\version "2.24.4"
% E2-mae O: burgmuller-op100-1, c. 1–8
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key c \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 112
  g'8 e'8 d'8 c'8 g'8 e'8 d'8 c'8 c''8 a'8 g'8 f'8 c''8 a'8 g'8 f'8 g'8 e'8 d'8 c'8 b8 c'8 e'8 f'8 g'8 e'8 d'8 c'8 b8 c'8 d'8 e'8 g'8 f'8 e'8 d'8 g'8 f'8 e'8 d'8 f'8 e'8 d'8 c'8 f'8 e'8 d'8 c'8 b8 a8 c'8 b8 d'8 c'8 b8 a8 g8 b8 c'8 d'8 g'4 r4
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  <c, e, g,>1 <c, f, a,>1 <c, e, g,>1 ~ <c, e, g,>1 <b,, f, g,>1 <c, e, g,>1 <d, fis, c>1 <g, b,>2. r4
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
