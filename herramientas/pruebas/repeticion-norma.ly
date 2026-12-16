\version "2.24.4"
\include "compositor.ly"

% Repetición «de maestro» (analisis_repeticion.py; plan: repeticion-norma.toml; 32 compases, ♩ = 60): la 2.ª frase
% (c. 9–16) repite la cabeza del tema (c. 9–12 = c. 1–4) y recompone la continuación (c. 13–16) sobre el mismo
% acompañamiento; el regreso (c. 25–32) trae la cabeza literal (c. 25–28) y otra continuación nueva (c. 29–32),
% también sobre el acompañamiento del tema. Debe dar la 2.ª frase 50 % literal (c. 1–4 100 %, c. 5–8 0 %) con el
% patrón 100 % igual, y el regreso del tema «melodía variada sobre lo mismo».

global = { \key d \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 d'4\p fis'8 a'8 d''4 cis''8 b'8 |    % c. 1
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
  d''2 cis''4 b'4 |                                           % c. 13
  a'4. g'8 fis'2 |                                            % c. 14
  e'8 fis'8 g'4 a'4 b'8 cis''8 |                              % c. 15
  d''2 a'2 |                                                  % c. 16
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
  b'2 a'4 g'4 |                                               % c. 29
  fis'4. e'8 d'4 e'4 |                                        % c. 30
  g'4 fis'8 e'8 a'4 cis'4 |                                   % c. 31
  d'2. r4 |                                                   % c. 32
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
  d2 a,2 |                                                    % c. 9
  a,2 cis2 |                                                  % c. 10
  d2 fis2 |                                                   % c. 11
  a,2 a,2 |                                                   % c. 12
  g,2 d2 |                                                    % c. 13
  g,2 d2 |                                                    % c. 14
  a,2 a,2 |                                                   % c. 15
  d1 |                                                        % c. 16
  d8 a fis a d a fis a |                                      % c. 17
  a,8 e cis e a, e cis e |                                    % c. 18
  d8 a fis a d a fis a |                                      % c. 19
  a,8 e cis e a, e g e |                                      % c. 20
  g,8 d b d g, d fis d |                                      % c. 21
  g,8 d b d d a fis a |                                       % c. 22
  a,8 e g e a, e g e |                                        % c. 23
  d1 |                                                        % c. 24
  d2 a,2 |                                                    % c. 25
  a,2 cis2 |                                                  % c. 26
  d2 fis2 |                                                   % c. 27
  a,2 a,2 |                                                   % c. 28
  g,2 d2 |                                                    % c. 29
  g,2 d2 |                                                    % c. 30
  a,2 a,2 |                                                   % c. 31
  d1 |                                                        % c. 32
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
