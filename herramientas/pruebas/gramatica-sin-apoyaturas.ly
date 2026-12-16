\version "2.24.4"
\include "compositor.ly"

% Sin apoyaturas (plan: gramatica-sin-apoyaturas.toml): el control con el tiempo fuerte siempre en nota del
% acorde (c. 7, 15, 27, 30 y 31), y sus compases 1–16 otra vez al final (48 compases: en el romántico el aviso
% pide al menos 80 notas en tiempo fuerte). Debe dar [sin apoyaturas], y solo ese aviso de gramática local.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 c''8 g''8 g''4 e''4 |         % c. 1
  f''4 a''4 a''4 c'''4 |                                    % c. 2
  g''4 e''4 d''4 b'4 |                                      % c. 3
  d''1 |                                                    % c. 4
  e''4 g''4 c'''4 b''8 a''8 |                               % c. 5
  c'''4 a''4 f''4 d''4 |                                    % c. 6
  e''4 c''4 d''4 f''4 |                                     % c. 7
  e''2 r2 |                                                 % c. 8
  g''4 e''4 gis''4 b''4 |                                   % c. 9
  c'''4 a''4 a''4 f''4 |                                    % c. 10
  a''4 fis''4 g''2 |                                        % c. 11
  d''2 r2 |                                                 % c. 12
  c''4 e''8 g''8 a''4 c'''4 |                               % c. 13
  aes''4 f''4 e''4 g''4 |                                   % c. 14
  f''4 a''4 d''4 b'4 |                                      % c. 15
  c''1 |                                                    % c. 16
  e''4 g''4 bes''4 g''4 |                                   % c. 17
  a''4 c'''4 f''4 a''4 |                                    % c. 18
  b''4 g''4 d''4 f''4 |                                     % c. 19
  e''2 r2 |                                                 % c. 20
  c'''4 g''4 e''4 g''4 |                                    % c. 21
  a''4 f''4 a''4 c'''4 |                                    % c. 22
  g''4 d''4 aes''4 f''4 |                                   % c. 23
  e''1 |                                                    % c. 24
  g''4 e''4 f''4 a''4 |                                     % c. 25
  g''4 c'''4 c'''4 a''4 |                                   % c. 26
  c'''4 a''4 a''4 f''4 |                                    % c. 27
  g''1 |                                                    % c. 28
  e''4 c''8 a''8 a''4 f''4 |                                % c. 29
  d''4 f''4 fis''4 fis''4 |                                 % c. 30
  g''4 e''4 f''4 d''4 |                                     % c. 31
  e''1 |                                                    % c. 32
  e''4 c''8 g''8 g''4 e''4 |                                % c. 33
  f''4 a''4 a''4 c'''4 |                                    % c. 34
  g''4 e''4 d''4 b'4 |                                      % c. 35
  d''1 |                                                    % c. 36
  e''4 g''4 c'''4 b''8 a''8 |                               % c. 37
  c'''4 a''4 f''4 d''4 |                                    % c. 38
  e''4 c''4 d''4 f''4 |                                     % c. 39
  e''2 r2 |                                                 % c. 40
  g''4 e''4 gis''4 b''4 |                                   % c. 41
  c'''4 a''4 a''4 f''4 |                                    % c. 42
  a''4 fis''4 g''2 |                                        % c. 43
  d''2 r2 |                                                 % c. 44
  c''4 e''8 g''8 a''4 c'''4 |                               % c. 45
  aes''4 f''4 e''4 g''4 |                                   % c. 46
  f''4 a''4 d''4 b'4 |                                      % c. 47
  c''1 |                                                    % c. 48
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 1
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 2
  <e' g' c''>4 q <d' g' b'>4 q |                            % c. 3
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 4
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 5
  <c' e' a'>4 q <d' f' a'>4 q |                             % c. 6
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 7
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 8
  <e' g' c''>4 q <d' gis' b'>4 q |                          % c. 9
  <c' e' a'>4 q <c' f' a'>4 q |                             % c. 10
  <c' d' a'>4 q <d' g' b'>4 q |                             % c. 11
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 12
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 13
  <c' f' aes'>4 q <e' g' c''>4 q |                          % c. 14
  <d' f' a'>4 q <d' f' b'>4 q |                             % c. 15
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 16
  <e' g' c''>4 q <e' g' bes'>4 q |                          % c. 17
  <c' f' a'>4 q <d' f' a'>4 q |                             % c. 18
  <d' g' b'>4 q <d' f' b'>4 q |                             % c. 19
  <c' e' a'>4 q <c' e' a'>4 q |                             % c. 20
  <e' g' c''>4 q <e' g' b'>4 q |                            % c. 21
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 22
  <d' g' b'>4 q <d' f' aes'>4 q |                           % c. 23
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 24
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 25
  <e' g' c''>4 q <c' e' a'>4 q |                            % c. 26
  <c' f' a'>4 q <c' f' a'>4 q |                             % c. 27
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 28
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 29
  <d' f' a'>4 q <c' ees' fis'>4 q |                         % c. 30
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 31
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 32
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 33
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 34
  <e' g' c''>4 q <d' g' b'>4 q |                            % c. 35
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 36
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 37
  <c' e' a'>4 q <d' f' a'>4 q |                             % c. 38
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 39
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 40
  <e' g' c''>4 q <d' gis' b'>4 q |                          % c. 41
  <c' e' a'>4 q <c' f' a'>4 q |                             % c. 42
  <c' d' a'>4 q <d' g' b'>4 q |                             % c. 43
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 44
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 45
  <c' f' aes'>4 q <e' g' c''>4 q |                          % c. 46
  <d' f' a'>4 q <d' f' b'>4 q |                             % c. 47
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 48
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 c2 |                                                   % c. 1
  f,2 d2 |                                                  % c. 2
  g,2 g,2 |                                                 % c. 3
  g,2 g,2 |                                                 % c. 4
  c2 c2 |                                                   % c. 5
  a,2 f,2 |                                                 % c. 6
  g,2 g,2 |                                                 % c. 7
  c2 c2 |                                                   % c. 8
  c2 e2 |                                                   % c. 9
  a,2 f,2 |                                                 % c. 10
  fis,2 g,2 |                                               % c. 11
  g,2 g,2 |                                                 % c. 12
  c2 f,2 |                                                  % c. 13
  f,2 c2 |                                                  % c. 14
  f,2 g,2 |                                                 % c. 15
  c2 c2 |                                                   % c. 16
  c2 c2 |                                                   % c. 17
  f,2 d2 |                                                  % c. 18
  g,2 g,2 |                                                 % c. 19
  a,2 a,2 |                                                 % c. 20
  c2 e2 |                                                   % c. 21
  f,2 d2 |                                                  % c. 22
  g,2 b,2 |                                                 % c. 23
  c2 c2 |                                                   % c. 24
  c2 f,2 |                                                  % c. 25
  c2 a,2 |                                                  % c. 26
  f,2 f,2 |                                                 % c. 27
  c2 c2 |                                                   % c. 28
  c2 f,2 |                                                  % c. 29
  f,2 aes,2 |                                               % c. 30
  g,2 g,2 |                                                 % c. 31
  c2 c2 |                                                   % c. 32
  c2 c2 |                                                   % c. 33
  f,2 d2 |                                                  % c. 34
  g,2 g,2 |                                                 % c. 35
  g,2 g,2 |                                                 % c. 36
  c2 c2 |                                                   % c. 37
  a,2 f,2 |                                                 % c. 38
  g,2 g,2 |                                                 % c. 39
  c2 c2 |                                                   % c. 40
  c2 e2 |                                                   % c. 41
  a,2 f,2 |                                                 % c. 42
  fis,2 g,2 |                                               % c. 43
  g,2 g,2 |                                                 % c. 44
  c2 f,2 |                                                  % c. 45
  f,2 c2 |                                                  % c. 46
  f,2 g,2 |                                                 % c. 47
  c2 c2 |                                                   % c. 48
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
