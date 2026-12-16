\version "2.24.4"
\include "compositor.ly"

% Control del bajo (plan: bajo-bueno.toml; 16 compases, ♩ = 60, lento): A (c. 1–4) vuelve dos veces
% (c. 5–8 y 13–16) con su mismo acompañamiento; B (c. 9–12) sobre una nota común y grados hacia la
% dominante. El bajo repite y cambia en la banda del maestro. No debe dar ningún aviso de banda del bajo.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 d''4 c''2 |                   % c. 1
  d''4 e''4 f''4 d''4 |                                     % c. 2
  e''4 g''4 f''4 d''4 |                                     % c. 3
  c''1 |                                                    % c. 4
  e''4 d''4 c''2 |                                          % c. 5
  d''4 e''4 f''4 d''4 |                                     % c. 6
  e''4 g''4 f''4 d''4 |                                     % c. 7
  c''1 |                                                    % c. 8
  g''4 a''4 b''2 |                                          % c. 9
  d'''2 b''2 |                                              % c. 10
  c'''4 b''4 a''4 g''4 |                                    % c. 11
  a''2 g''2 |                                               % c. 12
  e''4 d''4 c''2 |                                          % c. 13
  d''4 e''4 f''4 d''4 |                                     % c. 14
  e''4 g''4 f''4 d''4 |                                     % c. 15
  c''1 |                                                    % c. 16
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <g c' e'>2 <g b d'>2 |                                    % c. 1
  <a c' e'>2 <g b d'>2 |                                    % c. 2
  <g c' e'>2 <a c' f'>2 |                                   % c. 3
  <b d' g'>2 <g c' e'>2 |                                   % c. 4
  <g c' e'>2 <g b d'>2 |                                    % c. 5
  <a c' e'>2 <g b d'>2 |                                    % c. 6
  <g c' e'>2 <a c' f'>2 |                                   % c. 7
  <b d' g'>2 <g c' e'>2 |                                   % c. 8
  <b d' g'>2 <c' e' g'>2 |                                  % c. 9
  <b d' g'>2 <c' e' g'>2 |                                  % c. 10
  <c' e' g'>2 <b d' g'>2 |                                  % c. 11
  <c' fis'>2 <b d' g'>2 |                                   % c. 12
  <g c' e'>2 <g b d'>2 |                                    % c. 13
  <a c' e'>2 <g b d'>2 |                                    % c. 14
  <g c' e'>2 <a c' f'>2 |                                   % c. 15
  <b d' g'>2 <g c' e'>2 |                                   % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 b,2 |                                                  % c. 1
  a,2 g,4 f,4 |                                             % c. 2
  e,2 f,4 d,4 |                                             % c. 3
  g,2 c,2 |                                                 % c. 4
  c2 b,2 |                                                  % c. 5
  a,2 g,4 f,4 |                                             % c. 6
  e,2 f,4 d,4 |                                             % c. 7
  g,2 c,2 |                                                 % c. 8
  g,2 g,4 a,4 |                                             % c. 9
  b,2 c2 |                                                  % c. 10
  e2 d2 |                                                   % c. 11
  d2 g,2 |                                                  % c. 12
  c2 b,2 |                                                  % c. 13
  a,2 g,4 f,4 |                                             % c. 14
  e,2 f,4 d,4 |                                             % c. 15
  g,2 c,2 |                                                 % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
  \midi { }
}
