\version "2.24.4"
\include "compositor.ly"

% Control de economía (plan: economia-buena.toml; 40 compases, ♩ = 100, 1,6 min): no debe dar
% ningún aviso de economía. El tema (c. 1–8) se repite literal (c. 9–16, con el piano en
% corcheas: una capa nueva), vuelve literal tras el contraste (c. 25–32) y la coda repite su
% segunda frase (c. 33–40). Tres ideas (A, B y la coda) y un solo tempo.

global = { \key d \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Andante con moto" 4 = 100 d'4\p fis'8 a'8 d''4 cis''8 b'8 |% c. 1
  a'4 g'8 fis'8 e'2 |                                         % c. 2
  fis'4 a'8 d''8 fis''4 e''8 d''8 |                           % c. 3
  cis''2 a'2 |                                                % c. 4
  b'4 d''8 b'8 a'4 fis'4 |                                    % c. 5
  g'4 b'8 g'8 fis'4 d'4 |                                     % c. 6
  e'4 g'8 b'8 a'4 cis'4 |                                     % c. 7
  d'1 |                                                       % c. 8
  d'4\mp fis'8 a'8 d''4 cis''8 b'8 |                          % c. 9
  a'4 g'8 fis'8 e'2 |                                         % c. 10
  fis'4 a'8 d''8 fis''4 e''8 d''8 |                           % c. 11
  cis''2 a'2 |                                                % c. 12
  b'4 d''8 b'8 a'4 fis'4 |                                    % c. 13
  g'4 b'8 g'8 fis'4 d'4 |                                     % c. 14
  e'4 g'8 b'8 a'4 cis'4 |                                     % c. 15
  d'1 |                                                       % c. 16
  fis''2\mf e''4 d''4 |                                       % c. 17
  cis''4. b'8 a'2 |                                           % c. 18
  b'2 cis''4 d''4 |                                           % c. 19
  e''2. r4 |                                                  % c. 20
  g''2 fis''4 e''4 |                                          % c. 21
  d''4. cis''8 b'2 |                                          % c. 22
  a'4 b'4 cis''4 e''4 |                                       % c. 23
  a'1 |                                                       % c. 24
  d'4\p fis'8 a'8 d''4 cis''8 b'8 |                           % c. 25
  a'4 g'8 fis'8 e'2 |                                         % c. 26
  fis'4 a'8 d''8 fis''4 e''8 d''8 |                           % c. 27
  cis''2 a'2 |                                                % c. 28
  b'4 d''8 b'8 a'4 fis'4 |                                    % c. 29
  g'4 b'8 g'8 fis'4 d'4 |                                     % c. 30
  e'4 g'8 b'8 a'4 cis'4 |                                     % c. 31
  d'1 |                                                       % c. 32
  b'4\pp d''8 b'8 a'4 fis'4 |                                 % c. 33
  g'4 b'8 g'8 fis'4 d'4 |                                     % c. 34
  e'4 g'8 b'8 a'4 cis'4 |                                     % c. 35
  d'1 |                                                       % c. 36
  b'4 d''8 b'8 a'4 fis'4 |                                    % c. 37
  g'4 b'8 g'8 fis'4 d'4 |                                     % c. 38
  e'4 g'8 b'8 a'4 cis'4 |                                     % c. 39
  d'1 |                                                       % c. 40
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <fis a>4 <fis a> <fis a> <fis a> |                          % c. 1
  <e g>4 <e g> <e g> <e g> |                                  % c. 2
  <fis a>4 <fis a> <a d'> <a d'> |                            % c. 3
  <e a>4 <e a> <e g> <e g> |                                  % c. 4
  <d g>4 <d g> <d fis> <d fis> |                              % c. 5
  <b, d g>4 <b, d g> <a, d fis> <a, d fis> |                  % c. 6
  <cis e g>4 <cis e g> <cis e a> <cis e a> |                  % c. 7
  <d fis a>1 |                                                % c. 8
  <fis a>4 <fis a> <fis a> <fis a> |                          % c. 9
  <e g>4 <e g> <e g> <e g> |                                  % c. 10
  <fis a>4 <fis a> <a d'> <a d'> |                            % c. 11
  <e a>4 <e a> <e g> <e g> |                                  % c. 12
  <d g>4 <d g> <d fis> <d fis> |                              % c. 13
  <b, d g>4 <b, d g> <a, d fis> <a, d fis> |                  % c. 14
  <cis e g>4 <cis e g> <cis e a> <cis e a> |                  % c. 15
  <d fis a>1 |                                                % c. 16
  <fis a>4 <fis a> <fis a> <fis a> |                          % c. 17
  <e g>4 <e g> <e g> <e g> |                                  % c. 18
  <fis a>4 <fis a> <a d'> <a d'> |                            % c. 19
  <e a>4 <e a> <e g> <e g> |                                  % c. 20
  <d g>4 <d g> <d fis> <d fis> |                              % c. 21
  <b, d g>4 <b, d g> <a, d fis> <a, d fis> |                  % c. 22
  <cis e g>4 <cis e g> <cis e a> <cis e a> |                  % c. 23
  <d fis a>1 |                                                % c. 24
  <fis a>4 <fis a> <fis a> <fis a> |                          % c. 25
  <e g>4 <e g> <e g> <e g> |                                  % c. 26
  <fis a>4 <fis a> <a d'> <a d'> |                            % c. 27
  <e a>4 <e a> <e g> <e g> |                                  % c. 28
  <d g>4 <d g> <d fis> <d fis> |                              % c. 29
  <b, d g>4 <b, d g> <a, d fis> <a, d fis> |                  % c. 30
  <cis e g>4 <cis e g> <cis e a> <cis e a> |                  % c. 31
  <d fis a>1 |                                                % c. 32
  <fis a>4 <fis a> <fis a> <fis a> |                          % c. 33
  <e g>4 <e g> <e g> <e g> |                                  % c. 34
  <fis a>4 <fis a> <a d'> <a d'> |                            % c. 35
  <e a>4 <e a> <e g> <e g> |                                  % c. 36
  <d g>4 <d g> <d fis> <d fis> |                              % c. 37
  <b, d g>4 <b, d g> <a, d fis> <a, d fis> |                  % c. 38
  <cis e g>4 <cis e g> <cis e a> <cis e a> |                  % c. 39
  <d fis a>1 |                                                % c. 40
}

pianoIzq = \fixed c {
  \clef bass \global
  d2 a,2 |                                                    % c. 1
  a,2 cis2 |                                                  % c. 2
  d2 fis2 |                                                   % c. 3
  a,2 a,2 |                                                   % c. 4
  g,2 d2 |                                                    % c. 5
  g,2 d2 |                                                    % c. 6
  a,2 a,2 |                                                   % c. 7
  d1 |                                                        % c. 8
  d8 a fis a d a fis a |                                      % c. 9
  a,8 e cis e a, e cis e |                                    % c. 10
  d8 a fis a d a fis a |                                      % c. 11
  a,8 e cis e a, e g e |                                      % c. 12
  g,8 d b d g, d fis d |                                      % c. 13
  g,8 d b d d a fis a |                                       % c. 14
  a,8 e g e a, e g e |                                        % c. 15
  d1 |                                                        % c. 16
  d2 a,2 |                                                    % c. 17
  a,2 cis2 |                                                  % c. 18
  d2 fis2 |                                                   % c. 19
  a,2 a,2 |                                                   % c. 20
  g,2 d2 |                                                    % c. 21
  g,2 d2 |                                                    % c. 22
  a,2 a,2 |                                                   % c. 23
  d1 |                                                        % c. 24
  d8 a fis a d a fis a |                                      % c. 25
  a,8 e cis e a, e cis e |                                    % c. 26
  d8 a fis a d a fis a |                                      % c. 27
  a,8 e cis e a, e g e |                                      % c. 28
  g,8 d b d g, d fis d |                                      % c. 29
  g,8 d b d d a fis a |                                       % c. 30
  a,8 e g e a, e g e |                                        % c. 31
  d1 |                                                        % c. 32
  d2 a,2 |                                                    % c. 33
  a,2 cis2 |                                                  % c. 34
  d2 fis2 |                                                   % c. 35
  a,2 a,2 |                                                   % c. 36
  g,2 d2 |                                                    % c. 37
  g,2 d2 |                                                    % c. 38
  a,2 a,2 |                                                   % c. 39
  d1 |                                                        % c. 40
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
