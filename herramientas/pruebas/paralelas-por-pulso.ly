\version "2.24.4"
\include "compositor.ly"

% Paralelas de pulso a pulso (plan: paralelas-por-pulso.toml; 6/8, pulso de negra con puntillo). El caso
% real de lento-chelo m27 c. 34 antes de corregirlo: la voz de arriba de la m.d. va Si3 → (La3) → Si♭3 sobre
% el bajo Si2 → Si♭2: 8.as paralelas entre los dos pulsos, con una corchea de paso en medio que
% `paralelas` (nota a nota) no veía.
%   c. 1   Si3/Si2 → Si♭3/Si♭2 con La3 de paso: debe dar [paralelas] «de pulso a pulso»
%   c. 3   lo mismo con Mi3 en medio (salto de 5.ª: arpegio, no nota de paso): no debe darlo
%   c. 5   Si3/Si2 → Si♭3/Re3 (6.ª, no 8.ª) con La3 de paso: no debe darlo

global = { \key d \minor \time 6/8 }

cello = \fixed c {
  \clef bass \global
  \tempo "Lento" 4. = 50 d'4.~ d'4 r8 |                   % c. 1
  cis'4. d'4. |                                           % c. 2
  d'4.~ d'4 r8 |                                          % c. 3
  cis'4. d'4. |                                           % c. 4
  d'4.~ d'4 r8 |                                          % c. 5
  d'2. |                                                  % c. 6
  \bar "|."
}

pianoDer = \fixed c' {
  \clef bass \global
  <g, b,>4 a,8 <g, bes,>4 a,8 |                           % c. 1
  <f, a,>4. <f, a,>4. |                                   % c. 2
  <g, b,>4 e,8 <g, bes,>4 a,8 |                           % c. 3
  <f, a,>4. <f, a,>4. |                                   % c. 4
  <g, b,>4 a,8 <g, bes,>4 a,8 |                           % c. 5
  <f, a,>2. |                                             % c. 6
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  b,4. bes,4. |                                           % c. 1
  d4. d4. |                                               % c. 2
  b,4. bes,4. |                                           % c. 3
  d4. d4. |                                               % c. 4
  b,4. d4. |                                              % c. 5
  d,2. |                                                  % c. 6
  \bar "|."
}

\score {
  <<
    \new Staff = "cello" \with { midiInstrument = "cello" } \cello
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
  \midi { }
}
