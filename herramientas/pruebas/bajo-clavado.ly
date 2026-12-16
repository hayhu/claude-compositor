\version "2.24.4"
\include "compositor.ly"

% Bajo clavado sembrado (plan: bajo-clavado.toml; 16 compases, ♩ = 60, lento): el bajo del piano se
% queda en redondas, casi siempre en la misma nota (do2 cuatro compases, fa2 y sol2 dos), sin línea.
% Debe dar [bajo clavado]; si el plan declara las secciones como pedal (bajo.tipo = "pedal"), no.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 g''2 e''2 |                        % c. 1
  f''4 g''4 a''2 |                                          % c. 2
  g''2. f''4 |                                              % c. 3
  e''1 |                                                    % c. 4
  d''4 e''8 f''8 g''2 |                                     % c. 5
  a''2 c'''2 |                                              % c. 6
  b''4 a''4 g''4 f''4 |                                     % c. 7
  e''1 |                                                    % c. 8
  f''2 a''4 g''4 |                                          % c. 9
  e''4 c''4 d''2 |                                          % c. 10
  f''4. e''8 d''2 |                                         % c. 11
  c''1 |                                                    % c. 12
  e''4 g''2 f''4 |                                          % c. 13
  d''2 g'2 |                                                % c. 14
  a'4 b'4 c''4 d''4 |                                       % c. 15
  c''1 |                                                    % c. 16
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <g c' e'>1 |                                              % c. 1
  <g c' e'>1 |                                              % c. 2
  <g c' e'>1 |                                              % c. 3
  <g c' e'>1 |                                              % c. 4
  <a c' f'>1 |                                              % c. 5
  <a c' f'>1 |                                              % c. 6
  <b d' g'>1 |                                              % c. 7
  <b d' g'>1 |                                              % c. 8
  <g c' e'>1 |                                              % c. 9
  <g c' e'>1 |                                              % c. 10
  <g c' e'>1 |                                              % c. 11
  <g c' e'>1 |                                              % c. 12
  <a c' f'>1 |                                              % c. 13
  <b d' g'>1 |                                              % c. 14
  <b f' g'>1 |                                              % c. 15
  <g c' e'>1 |                                              % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c,1 |                                                     % c. 1
  c,1 |                                                     % c. 2
  c,1 |                                                     % c. 3
  c,1 |                                                     % c. 4
  f,1 |                                                     % c. 5
  f,1 |                                                     % c. 6
  g,1 |                                                     % c. 7
  g,1 |                                                     % c. 8
  c,1 |                                                     % c. 9
  c,1 |                                                     % c. 10
  c,1 |                                                     % c. 11
  c,1 |                                                     % c. 12
  f,1 |                                                     % c. 13
  g,1 |                                                     % c. 14
  g,1 |                                                     % c. 15
  c,1 |                                                     % c. 16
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
