\version "2.24.4"
\include "compositor.ly"

% Control de los avisos de forma (plan: forma-buena.toml; 52 compases, 3/4, ♩ = 132, romántico). A (16) B (16)
% A (16) coda (4): el tema vuelve entero; A alterna cuatro ritmos (blanca–negra, tres negras, negra con
% puntillo–corchea–negra, blanca con puntillo) y B corre en corcheas, en la menor. No debe dar ningún aviso de
% forma.

global = { \key c \major \time 3/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Allegro" 4 = 132 g''2 e''4 |                      % c. 1
  f''4 e''4 d''4 |                                          % c. 2
  e''4. f''8 g''4 |                                         % c. 3
  d''2. |                                                   % c. 4
  g''2 e''4 |                                               % c. 5
  a''4 g''4 f''4 |                                          % c. 6
  e''4. d''8 c''4 |                                         % c. 7
  c''2. |                                                   % c. 8
  g''2 b''4 |                                               % c. 9
  c'''4 b''4 a''4 |                                         % c. 10
  b''4. a''8 g''4 |                                         % c. 11
  a''2. |                                                   % c. 12
  g''2 e''4 |                                               % c. 13
  f''4 g''4 a''4 |                                          % c. 14
  e''4. d''8 e''4 |                                         % c. 15
  c''2. |                                                   % c. 16
  a'8 b'8 c''8 d''8 e''8 c''8 |                             % c. 17
  d''8 c''8 b'8 a'8 c''4 |                                  % c. 18
  e''8 f''8 gis''8 a''8 gis''8 f''8 |                       % c. 19
  e''4 d''8 c''8 e''4 |                                     % c. 20
  c''8 d''8 e''8 f''8 gis''8 e''8 |                         % c. 21
  f''8 e''8 d''8 c''8 e''4 |                                % c. 22
  b'8 c''8 d''8 e''8 f''8 d''8 |                            % c. 23
  c''4 b'8 a'8 a'4 |                                        % c. 24
  a'8 b'8 c''8 d''8 e''8 c''8 |                             % c. 25
  d''8 c''8 b'8 a'8 c''4 |                                  % c. 26
  e''8 f''8 gis''8 a''8 gis''8 f''8 |                       % c. 27
  e''4 d''8 c''8 e''4 |                                     % c. 28
  f''8 e''8 d''8 c''8 b'8 c''8 |                            % c. 29
  d''8 c''8 b'8 a'8 b'4 |                                   % c. 30
  gis''8 f''8 e''8 d''8 c''8 b'8 |                          % c. 31
  a'4 c''8 b'8 a'4 |                                        % c. 32
  g''2 e''4 |                                               % c. 33
  f''4 e''4 d''4 |                                          % c. 34
  e''4. f''8 g''4 |                                         % c. 35
  d''2. |                                                   % c. 36
  g''2 e''4 |                                               % c. 37
  a''4 g''4 f''4 |                                          % c. 38
  e''4. d''8 c''4 |                                         % c. 39
  c''2. |                                                   % c. 40
  g''2 b''4 |                                               % c. 41
  c'''4 b''4 a''4 |                                         % c. 42
  b''4. a''8 g''4 |                                         % c. 43
  a''2. |                                                   % c. 44
  g''2 e''4 |                                               % c. 45
  f''4 g''4 a''4 |                                          % c. 46
  e''4. d''8 e''4 |                                         % c. 47
  c''2. |                                                   % c. 48
  g''2 e''4 |                                               % c. 49
  f''4 e''4 d''4 |                                          % c. 50
  e''4. d''8 c''4 |                                         % c. 51
  c''2. |                                                   % c. 52
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 1
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 2
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 3
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 4
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 5
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 6
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 7
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 8
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 9
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 10
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 11
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 12
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 13
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 14
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 15
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 16
  <a' c'' e''>2. |                                          % c. 17
  <d'' f'' a''>2. |                                         % c. 18
  <e'' gis'' b''>2. |                                       % c. 19
  <a' c'' e''>2. |                                          % c. 20
  <f'' a'' c'''>2. |                                        % c. 21
  <d'' f'' a''>2. |                                         % c. 22
  <e'' gis'' b''>2. |                                       % c. 23
  <a' c'' e''>2. |                                          % c. 24
  <a' c'' e''>2. |                                          % c. 25
  <d'' f'' a''>2. |                                         % c. 26
  <e'' gis'' b''>2. |                                       % c. 27
  <a' c'' e''>2. |                                          % c. 28
  <f'' a'' c'''>2. |                                        % c. 29
  <d'' f'' a''>2. |                                         % c. 30
  <e'' gis'' b''>2. |                                       % c. 31
  <a' c'' e''>2. |                                          % c. 32
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 33
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 34
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 35
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 36
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 37
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 38
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 39
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 40
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 41
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 42
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 43
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 44
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 45
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 46
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 47
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 48
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 49
  r4 <f' a' c''>4 <f' a' c''>4 |                            % c. 50
  r4 <g' b' d''>4 <g' b' d''>4 |                            % c. 51
  r4 <c' e' g'>4 <c' e' g'>4 |                              % c. 52
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c,2. |                                                    % c. 1
  f,2. |                                                    % c. 2
  g,2. |                                                    % c. 3
  c,2. |                                                    % c. 4
  a,2. |                                                    % c. 5
  f,2. |                                                    % c. 6
  g,2. |                                                    % c. 7
  c,2. |                                                    % c. 8
  c,2. |                                                    % c. 9
  f,2. |                                                    % c. 10
  g,2. |                                                    % c. 11
  c,2. |                                                    % c. 12
  a,2. |                                                    % c. 13
  f,2. |                                                    % c. 14
  g,2. |                                                    % c. 15
  c,2. |                                                    % c. 16
  a,2. |                                                    % c. 17
  d2. |                                                     % c. 18
  e2. |                                                     % c. 19
  a,2. |                                                    % c. 20
  f2. |                                                     % c. 21
  d2. |                                                     % c. 22
  e2. |                                                     % c. 23
  a,2. |                                                    % c. 24
  a,2. |                                                    % c. 25
  d2. |                                                     % c. 26
  e2. |                                                     % c. 27
  a,2. |                                                    % c. 28
  f2. |                                                     % c. 29
  d2. |                                                     % c. 30
  e2. |                                                     % c. 31
  a,2. |                                                    % c. 32
  c,2. |                                                    % c. 33
  f,2. |                                                    % c. 34
  g,2. |                                                    % c. 35
  c,2. |                                                    % c. 36
  a,2. |                                                    % c. 37
  f,2. |                                                    % c. 38
  g,2. |                                                    % c. 39
  c,2. |                                                    % c. 40
  c,2. |                                                    % c. 41
  f,2. |                                                    % c. 42
  g,2. |                                                    % c. 43
  c,2. |                                                    % c. 44
  a,2. |                                                    % c. 45
  f,2. |                                                    % c. 46
  g,2. |                                                    % c. 47
  c,2. |                                                    % c. 48
  a,2. |                                                    % c. 49
  f,2. |                                                    % c. 50
  g,2. |                                                    % c. 51
  c,2. |                                                    % c. 52
  \bar "|."
}

\score {
  <<
    \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } \violin
    \new PianoStaff \with { instrumentName = "Piano" } <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
  \midi { }
}
