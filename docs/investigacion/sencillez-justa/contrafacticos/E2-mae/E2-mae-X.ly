\version "2.24.4"
% E2-mae X (cima-ganada, M): la cima C6 se gasta en c. 2; se reserva: c. 2 baja a A5, y los arranques de c. 5–7 suben (G5 → A5 → C6) en lugar de bajar (G5 → F5 → B4)
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key c \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 112
  g'8 e'8 d'8 c'8 g'8 e'8 d'8 c'8 a'8 f'8 e'8 d'8 a'8 f'8 e'8 d'8 g'8 e'8 d'8 c'8 b8 c'8 e'8 f'8 g'8 e'8 d'8 c'8 b8 c'8 d'8 e'8 g'8 f'8 e'8 d'8 g'8 f'8 e'8 d'8 a'8 g'8 f'8 e'8 a'8 g'8 f'8 e'8 c''8 b'8 a'8 g'8 fis'8 e'8 d'8 c'8 g8 b8 c'8 d'8 g'4 r4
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
