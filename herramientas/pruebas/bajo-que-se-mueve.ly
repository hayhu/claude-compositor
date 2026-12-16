\version "2.24.4"
\include "compositor.ly"

% Prueba de H6: el bajo que se mueve dentro de un compás (regla nueva de linea_bajo).
% c. 1: el bajo salta raíz → 5.ª en negras a la vez que la melodía: 8.as paralelas (fallo real
%       de «El camino alto», c. 3, que el bajo «con pedal» no veía).
% c. 2: vals (bajo y acorde en los tiempos 2–3): el acorde no es el bajo; sin aviso.
% c. 3: arpegio en corcheas sobre Do: el bajo sigue siendo Do; sin aviso.

global = { \key c \major \time 3/4 }

pianoDer = \fixed c' {
  \clef treble \global
  d'4 a'4 r4 |                    % c. 1
  c''4 e''4 d''4 |                % c. 2
  c''4 g''4 c''4 |                % c. 3
}

pianoIzq = \fixed c {
  \clef bass \global
  d4 a4 r4 |                      % c. 1
  c4 <e g>4 q |                   % c. 2
  c8 g8 c'8 g8 e'8 g8 |           % c. 3
}

\score {
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoDer
    \new Staff = "piano-izq" \pianoIzq
  >>
  \layout { }
}
