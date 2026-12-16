\version "2.24.4"
% E2-men X (cima-ganada, m): los arranques de c. 5–7 suben por terceras hasta la cima (D5 → F5 → A5); se invierten (A5 → F5 → D5): la cima llega al principio de la frase y la secuencia baja
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key c \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 96
  e'4 d'4 c'4 b4 a8 c'8 b8 d'8 c'4 g4 g'4 f'4 e'4 c'4 b4 <fis a>4 g4 r4 a'4 g'4 f'4 r4 f'4 e'4 d'4 r4 d'4 c'4 b4 a4 d'8 f'8 e'8 g'8 <a f'>8 c'8 b8 d'8 <c' e'>4 d'4 c'4 b4 a8 c'8 b8 d'8 c'4 g4 a'4 g'4 <b f'>4 <c' e'>4 d'8 f'8 b8 d'8 c'4 r4
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  c8 g8 f8 g8 e8 g8 c8 e8 f8 d8 g8 f8 e8 f8 e8 d8 e8 g8 d8 g8 c8 g8 e8 g8 d8 g8 c8 d8 b,8 d8 g,4 f8 g8 e8 g8 d8 g8 fis8 g8 d8 g8 c8 g8 b,8 g8 fis8 g8 f8 g8 e8 g8 d8 g8 c8 g8 b,8 g8 c8 cis8 d4 g4 c8 g8 f8 g8 e8 g8 c8 e8 f8 d8 g8 f8 e8 f8 e8 c8 f8 c'8 e8 c'8 d8 g8 c8 g8 f8 a8 g8 f8 e8 g8 c4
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
