\version "2.24.4"
\include "compositor.ly"

% Cadencias repetidas (plan: cadencias-sembradas.toml). Las cuatro frases empiezan distinto
% (c. 1–2, 5–6, 9–10 y 13–14), pero las cuatro cierran con la misma fórmula: IV → Cad64 → V7 → I,
% con el mismo ritmo y la misma voz superior (Sol–Si → Do) en los c. 3–4, 7–8, 11–12 y 15–16.

global = { \key c \major \time 4/4 }

violin = \fixed c' {
  \clef treble \global
  e'4\p g' e' c' |                            % c. 1
  f'2 a'4 c'' |                               % c. 2
  g'8 e' c' e' d' f' g' b |                   % c. 3
  c'1 |                                       % c. 4
  a'4\mf e' c' a |                            % c. 5
  c'4 f' a' f' |                              % c. 6
  g'8 e' c' e' d' f' g' b |                   % c. 7
  c'1 |                                       % c. 8
  b2\p g'4. e'8 |                             % c. 9
  a'4 c'' f'2 |                               % c. 10
  g'8 e' c' e' d' f' g' b |                   % c. 11
  c'1 |                                       % c. 12
  e'2.\f g'4 |                                % c. 13
  f'8 a' c'' a' f'2 |                         % c. 14
  g'8 e' c' e' d' f' g' b |                   % c. 15
  c'1 |                                       % c. 16
}

pianoDer = \fixed c' {
  \clef treble \global
  <e g c'>1 |                                 % c. 1
  <f a c'>1 |                                 % c. 2
  <e g c'>2 <d f b>2 |                        % c. 3
  <e g c'>1 |                                 % c. 4
  <e a c'>1 |                                 % c. 5
  <f a c'>1 |                                 % c. 6
  <e g c'>2 <d f b>2 |                        % c. 7
  <e g c'>1 |                                 % c. 8
  <e g b>1 |                                  % c. 9
  <f a c'>1 |                                 % c. 10
  <e g c'>2 <d f b>2 |                        % c. 11
  <e g c'>1 |                                 % c. 12
  <g c' e'>1 |                                % c. 13
  <f a c'>1 |                                 % c. 14
  <e g c'>2 <d f b>2 |                        % c. 15
  <e g c'>1 |                                 % c. 16
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 g, |                                     % c. 1
  f,2 a, |                                    % c. 2
  g,1 |                                       % c. 3
  c2 g, |                                     % c. 4
  a,2 e |                                     % c. 5
  f,2 a, |                                    % c. 6
  g,1 |                                       % c. 7
  c2 g, |                                     % c. 8
  e2 b, |                                     % c. 9
  f,2 a, |                                    % c. 10
  g,1 |                                       % c. 11
  c2 g, |                                     % c. 12
  e2 g, |                                     % c. 13
  f,2 a, |                                    % c. 14
  g,1 |                                       % c. 15
  c1 |                                        % c. 16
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
}
