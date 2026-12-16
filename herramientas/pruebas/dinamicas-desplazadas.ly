\version "2.24.4"
\include "compositor.ly"

% Error sembrado: pianoDin tiene un compás de más (4 frente a 3), así que su última dinámica
% cae después del final de la música. Debe dar un error de «longitud» en piano-din.
% (Fallo real de la obra 1: el ff del clímax sonaba dos compases tarde.)

global = { \key c \major \time 3/4 }

pianoDer = \fixed c' {
  \clef treble \global
  r4 <e g>4 q |                   % c. 1
  r4 <f a>4 q |                   % c. 2
  <e g c'>2. |                    % c. 3
}

pianoIzq = \fixed c {
  \clef bass \global
  c,2. |                          % c. 1
  f,2. |                          % c. 2
  c,2. |                          % c. 3
}

pianoDin = {
  s2.\p | s2.\< | s2. | s2.\f |   % c. 1–4: un compás de más
}

\score {
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \pianoIzq
  >>
  \layout { }
}
