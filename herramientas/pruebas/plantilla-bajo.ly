\version "2.24.4"
\include "compositor.ly"

% Plantilla de bajo sembrada (plan: plantilla-bajo.toml; 16 compases, ♩ = 60, lento): las cuatro frases,
% con melodías distintas, llevan el mismo bajo de lamento (do3–si2–la2–sol2–fa2–mi2–re2–do2, por
% blancas). Debe dar [plantilla de bajo] y ningún otro aviso de banda del bajo.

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
  <g c' e'>2 <g b d'>2 |                                    % c. 1
  <a c' e'>2 <g b d'>2 |                                    % c. 2
  <a c' f'>2 <g c' e'>2 |                                   % c. 3
  <a d' f'>2 <g c' e'>2 |                                   % c. 4
  <g c' e'>2 <g b d'>2 |                                    % c. 5
  <a c' e'>2 <g b d'>2 |                                    % c. 6
  <a c' f'>2 <g c' e'>2 |                                   % c. 7
  <a d' f'>2 <g c' e'>2 |                                   % c. 8
  <g c' e'>2 <g b d'>2 |                                    % c. 9
  <a c' e'>2 <g b d'>2 |                                    % c. 10
  <a c' f'>2 <g c' e'>2 |                                   % c. 11
  <a d' f'>2 <g c' e'>2 |                                   % c. 12
  <g c' e'>2 <g b d'>2 |                                    % c. 13
  <a c' e'>2 <g b d'>2 |                                    % c. 14
  <a c' f'>2 <g c' e'>2 |                                   % c. 15
  <a d' f'>2 <g c' e'>2 |                                   % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 b,2 |                                                  % c. 1
  a,2 g,2 |                                                 % c. 2
  f,2 e,2 |                                                 % c. 3
  d,2 c,2 |                                                 % c. 4
  c2 b,2 |                                                  % c. 5
  a,2 g,2 |                                                 % c. 6
  f,2 e,2 |                                                 % c. 7
  d,2 c,2 |                                                 % c. 8
  c2 b,2 |                                                  % c. 9
  a,2 g,2 |                                                 % c. 10
  f,2 e,2 |                                                 % c. 11
  d,2 c,2 |                                                 % c. 12
  c2 b,2 |                                                  % c. 13
  a,2 g,2 |                                                 % c. 14
  f,2 e,2 |                                                 % c. 15
  d,2 c,2 |                                                 % c. 16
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
