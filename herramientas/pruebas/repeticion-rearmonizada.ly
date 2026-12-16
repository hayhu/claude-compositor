\version "2.24.4"
\include "compositor.ly"

% Repetición rearmonizada sembrada (plan: repeticion-rearmonizada.toml; 16 compases, ♩ = 60, lento): la
% misma frase de 4 compases suena cuatro veces; la 2.ª (c. 5–8) sobre la menor y mi menor y la 3.ª
% (c. 9–12) sobre fa y re menor, con otro bajo; la 4.ª (c. 13–16) repite el acompañamiento de la 1.ª.
% 8 de 12 compases repetidos cambian la armonía: debe dar [repetición rearmonizada] en c. 5–12.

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
  e''4 d''4 c''2 |                                          % c. 9
  d''4 e''4 f''4 d''4 |                                     % c. 10
  e''4 g''4 f''4 d''4 |                                     % c. 11
  c''1 |                                                    % c. 12
  e''4 d''4 c''2 |                                          % c. 13
  d''4 e''4 f''4 d''4 |                                     % c. 14
  e''4 g''4 f''4 d''4 |                                     % c. 15
  c''1 |                                                    % c. 16
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <g c' e'>1 |                                              % c. 1
  <b d' g'>1 |                                              % c. 2
  <g c' e'>1 |                                              % c. 3
  <g c' e'>1 |                                              % c. 4
  <a c' e'>1 |                                              % c. 5
  <g b e'>1 |                                               % c. 6
  <a c' e'>1 |                                              % c. 7
  <a c' e'>1 |                                              % c. 8
  <a c' f'>1 |                                              % c. 9
  <a d' f'>1 |                                              % c. 10
  <a c' f'>1 |                                              % c. 11
  <a c' f'>1 |                                              % c. 12
  <g c' e'>1 |                                              % c. 13
  <b d' g'>1 |                                              % c. 14
  <g c' e'>1 |                                              % c. 15
  <g c' e'>1 |                                              % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 g,2 |                                                  % c. 1
  g,2 b,2 |                                                 % c. 2
  c2 e2 |                                                   % c. 3
  c2 g,2 |                                                  % c. 4
  a,2 e,2 |                                                 % c. 5
  e,2 b,2 |                                                 % c. 6
  a,2 c2 |                                                  % c. 7
  a,2 e,2 |                                                 % c. 8
  f,2 c2 |                                                  % c. 9
  d,2 a,2 |                                                 % c. 10
  f,2 a,2 |                                                 % c. 11
  f,2 c2 |                                                  % c. 12
  c2 g,2 |                                                  % c. 13
  g,2 b,2 |                                                 % c. 14
  c2 e2 |                                                   % c. 15
  c2 g,2 |                                                  % c. 16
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
