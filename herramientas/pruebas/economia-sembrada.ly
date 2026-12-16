\version "2.24.4"
\include "compositor.ly"

% Defectos de economía sembrados (plan: economia-sembrada.toml; 48 compases, ≈ 1,5 min).
%   [regreso literal]     ningún compás de la melodía vuelve: ni un regreso literal de 8 compases
%                         ni el tema (c. 1–8) en más del 17 % de la obra.
%   [ideas por minuto]    6 secciones distintas en el plan (A B C D E Coda), ninguna regreso: ≈ 4 por minuto.
%   [reexposición nueva]  el tramo del 60 al 80 % (c. 29–38) es todo material nuevo.
%   [tempo]               7 marcas de metrónomo visibles (y un \tempoOculto en el c. 16, que no cuenta);
%                         el tempo base (♩ = 120) suena el 55 % del tiempo; ♩ = 160 en los c. 17–24 y
%                         41–48: un 33 % por encima del base y más allá del techo de ♩ ≈ 144.
% La melodía es una serie de compases distintos (al azar, sin regresos): no es música, es la prueba.

global = { \key d \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Allegro" 4 = 120 b'4\p fis'4 cis''4 g''4 |          % c. 1
  e'2 b'4 fis''4 |                                            % c. 2
  d''4. g''8 e''4 cis''4 |                                    % c. 3
  b'8 d''8 fis''4 d''2 |                                      % c. 4
  fis'4 e'8 fis'8 fis'4 g'4 |                                 % c. 5
  a'4 a'4 d'2 |                                               % c. 6
  fis'8 cis''8 e''8 b'8 fis''4 fis''4 |                       % c. 7
  a''2. e''4 |                                                % c. 8
  fis''4\mf g''2 g''4 |                                       % c. 9
  d''8 d''4 d''8 d''4 a'4 |                                   % c. 10
  a'4 e''4 b'4 fis'4 |                                        % c. 11
  e''2 e''4 b'4 |                                             % c. 12
  fis''4. b'8 d''4 a''4 |                                     % c. 13
  b'8 b'8 e'4 g'2 |                                           % c. 14
  e'4 g'8 d''8 g'4 b'4 |                                      % c. 15
  \tempoOculto 116 g'4 d''4 fis''2 |                          % c. 16
  \tempo "Più mosso" 4 = 160 d'8\f g'8 g'8 a'8 d'4 e'4 |      % c. 17
  e''2. d''4 |                                                % c. 18
  cis''4 d''2 b'4 |                                           % c. 19
  cis''8 b'4 cis''8 g'4 b'4 |                                 % c. 20
  e'4 e'4 a'4 a'4 |                                           % c. 21
  d'2 fis'4 a'4 |                                             % c. 22
  b'4. e''8 cis''4 a'4 |                                      % c. 23
  a'8 d'8 fis'4 g'2 |                                         % c. 24
  \tempo "Tempo I" 4 = 120 d'4\mp e'8 a'8 e'4 fis'4 |         % c. 25
  g''4 fis''4 a''2 |                                          % c. 26
  g'8 e'8 a'8 g'8 cis''4 cis''4 |                             % c. 27
  a''2. d''4 |                                                % c. 28
  \tempo "Meno mosso" 4 = 100 e'4 g'2 fis'4 |                 % c. 29
  g'8 b'4 e''8 d''4 g'4 |                                     % c. 30
  fis''4 b'4 b'4 a'4 |                                        % c. 31
  cis''2 a'4 cis''4 |                                         % c. 32
  \tempo "Tempo I" 4 = 120 g'4.\mf fis'8 cis''4 d''4 |        % c. 33
  b'8 fis'8 d'4 g'2 |                                         % c. 34
  g''4 cis''8 g''8 e''4 a'4 |                                 % c. 35
  g'4 cis''4 g''2 |                                           % c. 36
  \tempo "Più mosso" 4 = 150 a''8 g''8 e''8 d''8 d''4 e''4 |  % c. 37
  fis''2. fis''4 |                                            % c. 38
  fis'4 d'2 d'4 |                                             % c. 39
  g'8 g'4 e'8 d'4 d'4 |                                       % c. 40
  \tempo "Presto" 4 = 160 b'4\f g'4 a'4 a'4 |                 % c. 41
  b'2 d''4 g''4 |                                             % c. 42
  cis''4. fis'8 fis'4 a'4 |                                   % c. 43
  a''8 g''8 g''4 a''2 |                                       % c. 44
  cis''4 cis''8 g''8 a''4 g''4 |                              % c. 45
  fis''4 b'4 fis'2 |                                          % c. 46
  fis''8 g''8 a''8 fis''8 b'4 fis''4 |                        % c. 47
  cis''2. g'4 |                                               % c. 48
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  <fis a d'>2 <g b d'>2 |                                     % c. 1
  <e g cis'>2 <fis a d'>2 |                                   % c. 2
  <g b e'>2 <a cis' e'>2 |                                    % c. 3
  <fis a d'>1 |                                               % c. 4
  <fis a d'>2 <g b d'>2 |                                     % c. 5
  <e g cis'>2 <fis a d'>2 |                                   % c. 6
  <g b e'>2 <a cis' e'>2 |                                    % c. 7
  <fis a d'>1 |                                               % c. 8
  <fis a d'>2 <g b d'>2 |                                     % c. 9
  <e g cis'>2 <fis a d'>2 |                                   % c. 10
  <g b e'>2 <a cis' e'>2 |                                    % c. 11
  <fis a d'>1 |                                               % c. 12
  <fis a d'>2 <g b d'>2 |                                     % c. 13
  <e g cis'>2 <fis a d'>2 |                                   % c. 14
  <g b e'>2 <a cis' e'>2 |                                    % c. 15
  <fis a d'>1 |                                               % c. 16
  <fis a d'>2 <g b d'>2 |                                     % c. 17
  <e g cis'>2 <fis a d'>2 |                                   % c. 18
  <g b e'>2 <a cis' e'>2 |                                    % c. 19
  <fis a d'>1 |                                               % c. 20
  <fis a d'>2 <g b d'>2 |                                     % c. 21
  <e g cis'>2 <fis a d'>2 |                                   % c. 22
  <g b e'>2 <a cis' e'>2 |                                    % c. 23
  <fis a d'>1 |                                               % c. 24
  <fis a d'>2 <g b d'>2 |                                     % c. 25
  <e g cis'>2 <fis a d'>2 |                                   % c. 26
  <g b e'>2 <a cis' e'>2 |                                    % c. 27
  <fis a d'>1 |                                               % c. 28
  <fis a d'>2 <g b d'>2 |                                     % c. 29
  <e g cis'>2 <fis a d'>2 |                                   % c. 30
  <g b e'>2 <a cis' e'>2 |                                    % c. 31
  <fis a d'>1 |                                               % c. 32
  <fis a d'>2 <g b d'>2 |                                     % c. 33
  <e g cis'>2 <fis a d'>2 |                                   % c. 34
  <g b e'>2 <a cis' e'>2 |                                    % c. 35
  <fis a d'>1 |                                               % c. 36
  <fis a d'>2 <g b d'>2 |                                     % c. 37
  <e g cis'>2 <fis a d'>2 |                                   % c. 38
  <g b e'>2 <a cis' e'>2 |                                    % c. 39
  <fis a d'>1 |                                               % c. 40
  <fis a d'>2 <g b d'>2 |                                     % c. 41
  <e g cis'>2 <fis a d'>2 |                                   % c. 42
  <g b e'>2 <a cis' e'>2 |                                    % c. 43
  <fis a d'>1 |                                               % c. 44
  <fis a d'>2 <g b d'>2 |                                     % c. 45
  <e g cis'>2 <fis a d'>2 |                                   % c. 46
  <g b e'>2 <a cis' e'>2 |                                    % c. 47
  <fis a d'>1 |                                               % c. 48
}

pianoIzq = \fixed c {
  \clef bass \global
  d1 |                                                        % c. 1
  a,1 |                                                       % c. 2
  e1 |                                                        % c. 3
  d1 |                                                        % c. 4
  d1 |                                                        % c. 5
  a,1 |                                                       % c. 6
  e1 |                                                        % c. 7
  d1 |                                                        % c. 8
  d1 |                                                        % c. 9
  a,1 |                                                       % c. 10
  e1 |                                                        % c. 11
  d1 |                                                        % c. 12
  d1 |                                                        % c. 13
  a,1 |                                                       % c. 14
  e1 |                                                        % c. 15
  d1 |                                                        % c. 16
  d1 |                                                        % c. 17
  a,1 |                                                       % c. 18
  e1 |                                                        % c. 19
  d1 |                                                        % c. 20
  d1 |                                                        % c. 21
  a,1 |                                                       % c. 22
  e1 |                                                        % c. 23
  d1 |                                                        % c. 24
  d1 |                                                        % c. 25
  a,1 |                                                       % c. 26
  e1 |                                                        % c. 27
  d1 |                                                        % c. 28
  d1 |                                                        % c. 29
  a,1 |                                                       % c. 30
  e1 |                                                        % c. 31
  d1 |                                                        % c. 32
  d1 |                                                        % c. 33
  a,1 |                                                       % c. 34
  e1 |                                                        % c. 35
  d1 |                                                        % c. 36
  d1 |                                                        % c. 37
  a,1 |                                                       % c. 38
  e1 |                                                        % c. 39
  d1 |                                                        % c. 40
  d1 |                                                        % c. 41
  a,1 |                                                       % c. 42
  e1 |                                                        % c. 43
  d1 |                                                        % c. 44
  d1 |                                                        % c. 45
  a,1 |                                                       % c. 46
  e1 |                                                        % c. 47
  d1 |                                                        % c. 48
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
