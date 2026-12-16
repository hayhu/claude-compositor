\version "2.24.4"
\include "compositor.ly"

% Forma de catálogo (plan: forma-catalogo.toml; 72 compases, 3/4, ♩ = 144, romántico). Nueve secciones de 8
% compases, cada una con su tonalidad, su ritmo de la melodía, su contorno y su figura del piano; el tema
% (c. 1–8) no vuelve. Debe dar [forma de catálogo] y no [un solo ritmo] (cada sección tiene su ritmo).

global = { \key c \major \time 3/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Allegro" 4 = 144 c''2 e''4 |                      % c. 1
  g''2 e''4 |                                               % c. 2
  f''2 d''4 |                                               % c. 3
  e''2 c''4 |                                               % c. 4
  c''2 g''4 |                                               % c. 5
  a''2 g''4 |                                               % c. 6
  f''2 d''4 |                                               % c. 7
  c''2 c''4 |                                               % c. 8
  a''4. b''8 c'''4 |                                        % c. 9
  d'''4. c'''8 b''4 |                                       % c. 10
  c'''4. d'''8 e'''4 |                                      % c. 11
  e'''4. d'''8 c'''4 |                                      % c. 12
  f'''4. e'''8 d'''4 |                                      % c. 13
  c'''4. b''8 a''4 |                                        % c. 14
  gis'''4. b''8 c'''4 |                                     % c. 15
  a''4. a''8 a''4 |                                         % c. 16
  f''8 g''8 a''8 bes''8 c'''8 d'''8 |                       % c. 17
  c'''8 bes''8 a''8 g''8 f''8 g''8 |                        % c. 18
  a''8 bes''8 c'''8 d'''8 e'''8 f'''8 |                     % c. 19
  f'''8 e'''8 d'''8 c'''8 bes''8 a''8 |                     % c. 20
  bes''8 c'''8 d'''8 c'''8 bes''8 a''8 |                    % c. 21
  g''8 a''8 bes''8 a''8 g''8 f''8 |                         % c. 22
  c'''8 bes''8 a''8 g''8 e''8 g''8 |                        % c. 23
  f''8 a''8 c'''8 a''8 f''8 f''8 |                          % c. 24
  d''4 a''4 f''4 |                                          % c. 25
  g''4 d'''4 bes''4 |                                       % c. 26
  a''4 e''4 cis'''4 |                                       % c. 27
  f''4 d''4 a''4 |                                          % c. 28
  bes''4 f''4 d'''4 |                                       % c. 29
  g''4 e''4 cis'''4 |                                       % c. 30
  a''4 cis'''4 e''4 |                                       % c. 31
  d''4 a''4 d''4 |                                          % c. 32
  g''2. |                                                   % c. 33
  b''2. |                                                   % c. 34
  d'''2. |                                                  % c. 35
  g'''2. |                                                  % c. 36
  e'''2. |                                                  % c. 37
  c'''2. |                                                  % c. 38
  a''2. |                                                   % c. 39
  g''2. |                                                   % c. 40
  e''8 fis''8 g''4 e''4 |                                   % c. 41
  a''8 b''8 c'''4 a''4 |                                    % c. 42
  b''8 a''8 g''4 b''4 |                                     % c. 43
  fis''8 g''8 a''4 fis''4 |                                 % c. 44
  c'''8 b''8 a''4 c'''4 |                                   % c. 45
  g''8 fis''8 e''4 g''4 |                                   % c. 46
  dis'''8 c'''8 b''4 fis''4 |                               % c. 47
  e''8 g''8 e''4 e''4 |                                     % c. 48
  bes''4 f'''2 |                                            % c. 49
  g'''4 d'''2 |                                             % c. 50
  ees'''4 a'''2 |                                           % c. 51
  f'''4 c'''2 |                                             % c. 52
  d'''4 g'''2 |                                             % c. 53
  bes''4 ees'''2 |                                          % c. 54
  c'''4 f'''2 |                                             % c. 55
  bes''4 bes''2 |                                           % c. 56
  g''16 a''16 bes''16 c'''16 d'''4 g''4 |                   % c. 57
  ees'''16 d'''16 c'''16 bes''16 a''4 d'''4 |               % c. 58
  bes''16 c'''16 d'''16 ees'''16 fis'''4 bes''4 |           % c. 59
  d'''16 c'''16 bes''16 a''16 g''4 d'''4 |                  % c. 60
  c'''16 d'''16 ees'''16 fis'''16 g'''4 c'''4 |             % c. 61
  a''16 bes''16 c'''16 d'''16 ees'''4 a''4 |                % c. 62
  d'''16 ees'''16 fis'''16 ees'''16 d'''4 a''4 |            % c. 63
  g''16 a''16 bes''16 a''16 g''4 g''4 |                     % c. 64
  ees''2 f''8 g''8 |                                        % c. 65
  bes''2 aes''8 g''8 |                                      % c. 66
  c'''2 bes''8 aes''8 |                                     % c. 67
  g''2 aes''8 bes''8 |                                      % c. 68
  d'''2 c'''8 bes''8 |                                      % c. 69
  aes''2 g''8 f''8 |                                        % c. 70
  f''2 g''8 d'''8 |                                         % c. 71
  ees''2 ees''8 ees''8 |                                    % c. 72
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
  <a' c'' e''>2. |                                          % c. 9
  <d'' f'' a''>2. |                                         % c. 10
  <e'' gis'' b''>2. |                                       % c. 11
  <a' c'' e''>2. |                                          % c. 12
  <f'' a'' c'''>2. |                                        % c. 13
  <d'' f'' a''>2. |                                         % c. 14
  <e'' gis'' b''>2. |                                       % c. 15
  <a' c'' e''>2. |                                          % c. 16
  r2. |                                                     % c. 17
  r2. |                                                     % c. 18
  r2. |                                                     % c. 19
  r2. |                                                     % c. 20
  r2. |                                                     % c. 21
  r2. |                                                     % c. 22
  r2. |                                                     % c. 23
  r2. |                                                     % c. 24
  <d' f' a'>4 <d' f' a'>4 <d' f' a'>4 |                     % c. 25
  <g' bes' d''>4 <g' bes' d''>4 <g' bes' d''>4 |            % c. 26
  <a' cis'' e''>4 <a' cis'' e''>4 <a' cis'' e''>4 |         % c. 27
  <d' f' a'>4 <d' f' a'>4 <d' f' a'>4 |                     % c. 28
  <bes' d'' f''>4 <bes' d'' f''>4 <bes' d'' f''>4 |         % c. 29
  <g' bes' d''>4 <g' bes' d''>4 <g' bes' d''>4 |            % c. 30
  <a' cis'' e''>4 <a' cis'' e''>4 <a' cis'' e''>4 |         % c. 31
  <d' f' a'>4 <d' f' a'>4 <d' f' a'>4 |                     % c. 32
  r8 <g' b' d''>4 <g' b' d''>4 <g' b' d''>8 |               % c. 33
  r8 <c'' e'' g''>4 <c'' e'' g''>4 <c'' e'' g''>8 |         % c. 34
  r8 <d'' fis'' a''>4 <d'' fis'' a''>4 <d'' fis'' a''>8 |   % c. 35
  r8 <g' b' d''>4 <g' b' d''>4 <g' b' d''>8 |               % c. 36
  r8 <e'' g'' b''>4 <e'' g'' b''>4 <e'' g'' b''>8 |         % c. 37
  r8 <c'' e'' g''>4 <c'' e'' g''>4 <c'' e'' g''>8 |         % c. 38
  r8 <d'' fis'' a''>4 <d'' fis'' a''>4 <d'' fis'' a''>8 |   % c. 39
  r8 <g' b' d''>4 <g' b' d''>4 <g' b' d''>8 |               % c. 40
  r4 <e' g' b'>4 <e' g' b'>4 |                              % c. 41
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 42
  r4 <b' dis'' fis''>4 <b' dis'' fis''>4 |                  % c. 43
  r4 <e' g' b'>4 <e' g' b'>4 |                              % c. 44
  r4 <c'' e'' g''>4 <c'' e'' g''>4 |                        % c. 45
  r4 <a' c'' e''>4 <a' c'' e''>4 |                          % c. 46
  r4 <b' dis'' fis''>4 <b' dis'' fis''>4 |                  % c. 47
  r4 <e' g' b'>4 <e' g' b'>4 |                              % c. 48
  <bes' d'' f''>2. |                                        % c. 49
  <ees'' g'' bes''>2. |                                     % c. 50
  <f'' a'' c'''>2. |                                        % c. 51
  <bes' d'' f''>2. |                                        % c. 52
  <g'' bes'' d'''>2. |                                      % c. 53
  <ees'' g'' bes''>2. |                                     % c. 54
  <f'' a'' c'''>2. |                                        % c. 55
  <bes' d'' f''>2. |                                        % c. 56
  r2. |                                                     % c. 57
  r2. |                                                     % c. 58
  r2. |                                                     % c. 59
  r2. |                                                     % c. 60
  r2. |                                                     % c. 61
  r2. |                                                     % c. 62
  r2. |                                                     % c. 63
  r2. |                                                     % c. 64
  <ees' g' bes'>4 <ees' g' bes'>4 <ees' g' bes'>4 |         % c. 65
  <aes' c'' ees''>4 <aes' c'' ees''>4 <aes' c'' ees''>4 |   % c. 66
  <bes' d'' f''>4 <bes' d'' f''>4 <bes' d'' f''>4 |         % c. 67
  <ees' g' bes'>4 <ees' g' bes'>4 <ees' g' bes'>4 |         % c. 68
  <c'' ees'' g''>4 <c'' ees'' g''>4 <c'' ees'' g''>4 |      % c. 69
  <aes' c'' ees''>4 <aes' c'' ees''>4 <aes' c'' ees''>4 |   % c. 70
  <bes' d'' f''>4 <bes' d'' f''>4 <bes' d'' f''>4 |         % c. 71
  <ees' g' bes'>4 <ees' g' bes'>4 <ees' g' bes'>4 |         % c. 72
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
  a,2. |                                                    % c. 9
  d2. |                                                     % c. 10
  e2. |                                                     % c. 11
  a,2. |                                                    % c. 12
  f2. |                                                     % c. 13
  d2. |                                                     % c. 14
  e2. |                                                     % c. 15
  a,2. |                                                    % c. 16
  f8 a8 c'8 f'8 c'8 a8 |                                    % c. 17
  bes8 d'8 f'8 bes'8 f'8 d'8 |                              % c. 18
  c'8 e'8 g'8 c''8 g'8 e'8 |                                % c. 19
  f8 a8 c'8 f'8 c'8 a8 |                                    % c. 20
  d'8 f'8 a'8 d''8 a'8 f'8 |                                % c. 21
  bes8 d'8 f'8 bes'8 f'8 d'8 |                              % c. 22
  c'8 e'8 g'8 c''8 g'8 e'8 |                                % c. 23
  f8 a8 c'8 f'8 c'8 a8 |                                    % c. 24
  d,4 a,4 d,4 |                                             % c. 25
  g,4 d4 g,4 |                                              % c. 26
  a,4 e4 a,4 |                                              % c. 27
  d,4 a,4 d,4 |                                             % c. 28
  bes,4 f4 bes,4 |                                          % c. 29
  g,4 d4 g,4 |                                              % c. 30
  a,4 e4 a,4 |                                              % c. 31
  d,4 a,4 d,4 |                                             % c. 32
  g,2 d4 |                                                  % c. 33
  c2 g4 |                                                   % c. 34
  d2 a4 |                                                   % c. 35
  g,2 d4 |                                                  % c. 36
  e2 b4 |                                                   % c. 37
  c2 g4 |                                                   % c. 38
  d2 a4 |                                                   % c. 39
  g,2 d4 |                                                  % c. 40
  e,2. |                                                    % c. 41
  a,2. |                                                    % c. 42
  b,2. |                                                    % c. 43
  e,2. |                                                    % c. 44
  c2. |                                                     % c. 45
  a,2. |                                                    % c. 46
  b,2. |                                                    % c. 47
  e,2. |                                                    % c. 48
  bes,2. |                                                  % c. 49
  ees2. |                                                   % c. 50
  f2. |                                                     % c. 51
  bes,2. |                                                  % c. 52
  g2. |                                                     % c. 53
  ees2. |                                                   % c. 54
  f2. |                                                     % c. 55
  bes,2. |                                                  % c. 56
  g8 bes8 d'8 g'8 d'8 bes8 |                                % c. 57
  c'8 ees'8 g'8 c''8 g'8 ees'8 |                            % c. 58
  d'8 fis'8 a'8 d''8 a'8 fis'8 |                            % c. 59
  g8 bes8 d'8 g'8 d'8 bes8 |                                % c. 60
  ees'8 g'8 bes'8 ees''8 bes'8 g'8 |                        % c. 61
  c'8 ees'8 g'8 c''8 g'8 ees'8 |                            % c. 62
  d'8 fis'8 a'8 d''8 a'8 fis'8 |                            % c. 63
  g8 bes8 d'8 g'8 d'8 bes8 |                                % c. 64
  ees,4 bes,4 ees,4 |                                       % c. 65
  aes,4 ees4 aes,4 |                                        % c. 66
  bes,4 f4 bes,4 |                                          % c. 67
  ees,4 bes,4 ees,4 |                                       % c. 68
  c4 g4 c4 |                                                % c. 69
  aes,4 ees4 aes,4 |                                        % c. 70
  bes,4 f4 bes,4 |                                          % c. 71
  ees,4 bes,4 ees,4 |                                       % c. 72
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
