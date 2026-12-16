\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Tarantela en mi menor, para violín y piano
% Plan: plan.toml (sonatina breve: Intro T1 Trans T2 Codetta · D1 D2 D3 · T1r T2r Adagio
%       Stretta Coda). Convenciones: references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Tarantela en mi menor"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key e \minor
  \time 6/8
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
% ♩. = 138 → \tempoOculto 207 (en negras); ♩. = 104 → 156; ♩. = 152 → 228.
marcas = {
  \tempo "Presto" 4. = 138
  s2. |                           % c. 1   Intro: lema
  s4. \tempoOculto 60 s4. |       % c. 2   calderón
  \tempoOculto 207 s2.*2 |        % c. 3   paso de tarantela
  \mark \default
  s2.*20 |                        % c. 5   T1 (c. 5–24)
  \mark \default
  s2.*10 |                        % c. 25  Trans (c. 25–34)
  \mark \default
  s2.*20 |                        % c. 35  T2 (c. 35–54)
  \mark \default
  s2.*7 |                         % c. 55  Codetta (c. 55–62)
  s4. \tempoOculto 60 s4. |       % c. 62  calderón
  \bar "||"
  \tempoOculto 207
  \mark \default
  s2.*9 |                         % c. 63  D1 (c. 63–71)
  \mark \default
  s2.*6 |                         % c. 72  D2 (c. 72–77)
  \mark \default
  s2.*31 |                        % c. 78  D3 (c. 78–108)
  \mark \default
  s2.*10 |                        % c. 109 T1r (c. 109–120)
  s4.^\markup \italic "rit." \tempoOculto 195 s4. |   % c. 119
  \tempoOculto 185 s4. \tempoOculto 170 s4. |   % c. 120
  \mark \default
  \tempo "Meno mosso" 4. = 104
  s2.*16 |                        % c. 121 T2r (c. 121–137)
  s4.^\markup \italic "rit." \tempoOculto 130 s4. |   % c. 137
  \bar "||"
  \tempo "Adagio" 4. = 40
  s2.*3 |                         % c. 138 Adagio (c. 138–140)
  \bar "||"
  \mark \default
  \tempo "Più presto" 4. = 152
  s2.*4 |                         % c. 141 Stretta (c. 141–156)
  s2.^\markup \italic "accel." |  % c. 145
  \tempoOculto 234 s2.*2 |        % c. 146
  \tempoOculto 240 s2.*2 |        % c. 148
  \tempoOculto 246 s2.*2 |        % c. 150
  \tempoOculto 252 s2.*5 |        % c. 152
  \mark \default
  \tempo "Prestissimo" 4. = 168
  s2.*14 |                        % c. 157 Coda (c. 157–170)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinIntro = \fixed c' {
  b'4->\f^"martelé" c''4-> b'4-> |                 % c. 1
  a'8-. b'8-. a'8-. dis'8~\fermata dis'4 |                % c. 2
  R2.*2 |                                         % c. 3
}

violinTUno = \fixed c' {
  b'4->\p c''4-> b'4-> |                            % c. 5
  a'4-.^\markup \italic "spicc." b'8-. a'4-. fis'8-. | % c. 6
  fis'4-> g'4-> fis'4-> |                           % c. 7
  e'4-. b8-. e'4-. g'8-. |                       % c. 8
  b'8-.\< c''8-. b'8-. d''8-. e''8-. d''8-. |          % c. 9
  c''8-. d''8-. c''8-. a'8-. b'8-. a'8-. |             % c. 10
  g'8-. e'8-. cis'8-. fis'8-.\mf b'8-. ais'8-. |      % c. 11
  b'8~-> b'4 r4. |                                    % c. 12
  b'4->\p c''4-> b'4-> |                            % c. 13
  a'4-. b'8-. a'4-. fis'8-. |                    % c. 14
  fis4-> g4-> fis4-> |                              % c. 15
  e4-. b8-. e'4-. g'8-. |                        % c. 16
  c''8-.\< d''8-. c''8-. b'8-. c''8-. b'8-. |          % c. 17
  d''8-. e''8-. d''8-. c''8-. d''8-. c''8-. |          % c. 18
  e''8~-> e''4 dis''8~-> dis''4 |                            % c. 19
  fis''4->\f g''4-> fis''4-> |                      % c. 20
  e''8~->\p e''4 ~ e''8 d''8-. c''8-. |                  % c. 21
  a'8-.\< b'8-. a'8-. e''8-. d''8-. c''8-. |           % c. 22
  b'4-> c''4-> b'4-> |                              % c. 23
  e''8~->\f e''4 r4. |                                 % c. 24
}

violinTrans = \fixed c' {
  e''8-.\f g''8-. e''8-. b'8-. e''8-. g''8-. |        % c. 25
  a'8-. c''8-. a'8-. e'8-. a'8-. c''8-. |              % c. 26
  g''8-. e''8-. b'8-. e''8-. fis''8-. g''8-. |        % c. 27
  a'8-. b'8-. c''8-. e''8-. d''8-. c''8-. |            % c. 28
  e''4-> f''4-> e''4-> |                            % c. 29
  e''8~(\> e''4 a'8~ a'4) |                                % c. 30
  a'4(\mf b'4 a'4) |                                % c. 31
  b'4~( b'2 |                                         % c. 32
  a'4~ a'2) |                                         % c. 33
  fis'8~(\p fis'4 d'8~ d'4) |                               % c. 34
}

violinTDos = \fixed c' {
  b4(\p^\markup \italic "dolce, sul G" c'8 b4 a8 | % c. 35
  b8~ b4 a8~ a4) |                                     % c. 36
  g4( b8 d'4 e'8 |                               % c. 37
  e'4~ e'2) |                                         % c. 38
  e'8~( e'4 a8~ a4 |                                     % c. 39
  d'8 e'8 d'8 b8~ b4 |                                % c. 40
  a4~ a2) |                                          % c. 41
  b'4(\mf c''8 b'4 a'8 |                         % c. 42
  b'8~ b'4 a'8~ a'4) |                                   % c. 43
  g'4( b'8 d''4 e''8 |                           % c. 44
  e''4~ e''2) |                                        % c. 45
  ees''8~(\> ees''4 c''8~ c''4) |                             % c. 46
  b'8~( b'4 d''8~ d''4) |                                  % c. 47
  c''4~ c''2 |                                         % c. 48
  bes'4~\p bes'2 |                                      % c. 49
  c''4(\< e''8~ e''8~ e''4) |                         % c. 50
  a'8~( a'4 e''8~ e''4) |                                  % c. 51
  d''8~( d''4 b'8~ b'4) |                                  % c. 52
  a'8~( a'4 c''8~ c''4) |                                  % c. 53
  b'8~(\mf b'4 g'8~ g'4) |                                % c. 54
}

violinCodetta = \fixed c' {
  d''4->\mf ees''4-> d''4-> |                      % c. 55
  a'8-. c''8-. a'8-. d''8-. c''8-. a'8-. |            % c. 56
  g'8-. a'8-. g'8-. d''8-.\< e''8-. d''8-. |           % c. 57
  f''8-. g''8-. f''8-. e''8-. f''8-. e''8-. |          % c. 58
  c''8-. d''8-. c''8-. c''8-. b'8-. a'8-. |            % c. 59
  b'8~-> b'4 r4. |                                    % c. 60
  b'4->\f c''4-> b'4-> |                            % c. 61
  a'8-. b'8-. a'8-. gis'8~\fermata gis'4 |                % c. 62
}

violinDUno = \fixed c' {
  \key a \minor
  e'4->\p^\markup \italic "misterioso" f'4-> e'4-> | % c. 63
  d'8-. e'8-. d'8-. b8~-> b4 |                        % c. 64
  b'4-> c''4-> b'4-> |                             % c. 65
  a'8-. c''8-. a'8-. e'8~-> e'4 |                      % c. 66
  g'8-.\< a'8-. g'8-. e'8-. f'8-. e'8-. |             % c. 67
  a'8-. d''8-. a'8-. f'8-. g'8-. f'8-. |              % c. 68
  c''4-> d''4-> c''4-> |                           % c. 69
  b'8-. c''8-. b'8-. d''8-. f''8-. d''8-. |           % c. 70
  e''8~->\mf e''4 r4. |                               % c. 71
}

violinDDos = \fixed c' {
  \key c \major
  e''8-.\mf^"sautillé" f''8-. e''8-. a'8-. e''8-. g''8-. | % c. 72
  f''4-. r8 d''4-. r8 |                          % c. 73
  fis''8-.\< g''8-. fis''8-. b'8-. fis''8-. a''8-. |  % c. 74
  g''4-. r8 e''4-. r8 |                          % c. 75
  g''8-. a''8-. g''8-. c''8-. g''8-. bes'8-. |        % c. 76
  a'4-.\f r8 <a' f''>4-. r8 |                    % c. 77
}

violinDTres = \fixed c' {
  \key e \minor
  <a' f''>4.->\f c''8-. d''8-. c''8-. |            % c. 78
  b'4-> c''4-> b'4-> |                             % c. 79
  fis'4->\p g'4-> fis'4-> |                        % c. 80
  dis'8-. e'8-. dis'8-. c'8~-> c'4 |                   % c. 81
  fis'8-. g'8-. fis'8-. r4. |                      % c. 82
  g'8-.\< fis'8-. g'8-. r8 e'8-. g'8-. |             % c. 83
  fis'8-. g'8-. fis'8-. dis'8~-> dis'4 |                 % c. 84
  c'8~->\mf c'4 dis'8~-> dis'4 |                           % c. 85
  b'4->\p c''4-> b'4-> |                           % c. 86
  e''8~-> e''4 g''8-. fis''8-. e''8-. |                 % c. 87
  dis''8-.\< e''8-. dis''8-. fis''8-. g''8-. fis''8-. | % c. 88
  fis''8-. a''8-. fis''8-. c''8-. dis''8-. fis''8-. | % c. 89
  fis''4-> g''4-> fis''4-> |                       % c. 90
  a''8~->\f a''4 fis''8-. dis''8-. b'8-. |              % c. 91
  b'8-.\mf c''8-. b'8-. g'8-. a'8-. b'8-. |           % c. 92
  d''8-. e''8-. d''8-. gis'8-. a'8-. b'8-. |          % c. 93
  c''8-. d''8-. c''8-. a'8-. b'8-. c''8-. |           % c. 94
  e''8~-> e''4 a'8-. c''8-. e''8-. |                    % c. 95
  e''8-.\< fis''8-. e''8-. cis''8-. ais'8-. cis''8-. | % c. 96
  b'8-. c''8-. b'8-. fis''8-. g''8-. fis''8-. |       % c. 97
  <e c'>4.->\f <g e'>4.-> |                      % c. 98
  c'8-.\< d'8-. e'8-. g'8-. f'8-. e'8-. |             % c. 99
  <c' a'>2.-> |                                  % c. 100
  a'8-. e'8-. c'8-. e'8-. f'8-. g'8-. |               % c. 101
  e''4~->\ff^"martelé" e''4 g''4->~ |                  % c. 102
  g''4 ais''4~-> ais''4 |                                % c. 103
  b''4~-> b''2~ |                                     % c. 104
  b''4~ b''2 |                                        % c. 105
  dis''8-.\f^"sautillé" e''8-. dis''8-. a'8-. b'8-. a'8-. | % c. 106
  fis'8-. g'8-. fis'8-. dis'8-. e'8-. dis'8-. |       % c. 107
  b8-. c'8-. b8-. a8-. b8-. dis'8-. |                 % c. 108
}

violinTUnoR = \fixed c' {
  e'8-.\p^"bariolage" g'8-. e'8-. a'8-. e'8-. g'8-. | % c. 109
  a'8-. fis'8-. b'8-. fis''8~-> fis''4 |                  % c. 110
  dis''8-. b'8-. a'8-. b'8-. dis''8-. fis''8-. |      % c. 111
  g'8-.^"bariolage" e'8-. b'8-. e'8-. g'8-. e'8-. |   % c. 112
  e''8-.\mf^"spicc." d''8-. b'8-. gis'8-. b'8-. e''8-. | % c. 113
  e''8-. c''8-. a'8-. e'8-. a'8-. c''8-. |            % c. 114
  e''8-. g''8-. e''8-. dis''8-. fis''8-. b'8-. |      % c. 115
  fis''8-. e''8-. dis''8-. cis''8-. b'8-. ais'8-. |   % c. 116
  b'4->\> c''4-> b'4-> |                           % c. 117
  g'8-. a'8-. g'8-. e'8-. g'8-. c''8-. |              % c. 118
  e''8~-> e''4 c''8-. b'8-. a'8-. |                     % c. 119
  b'8~->\p b'4 r4. |                                 % c. 120
}

violinTDosR = \fixed c' {
  \key e \major
  \pizz r8\p <b e'>8^"pizz." r8 r8 <b e'>8 r8 |      % c. 121
  r8 <b dis'>8 r8 r8 <b dis'>8 r8 |                   % c. 122
  r8 <b e'>8 r8 r8 <b e'>8 r8 |                       % c. 123
  r8 <a e'>8 r8 r8 <a e'>8 r8 |                       % c. 124
  r8 <cis' e'>8 r8 r8 <cis' e'>8 r8 |                 % c. 125
  r8 <b e'>8 r8 r8 <b e'>8 r8 |                       % c. 126
  r8 <b dis'>8 r8 r8 <b dis'>8 r8 |                   % c. 127
  r8\mp <b e'>8 r8 r8 <b e'>8 r8 |                    % c. 128
  r8 <a e'>8 r8 r8 <a e'>8 r8 |                       % c. 129
  r8 <fis cis'>8 r8 r8 <fis cis'>8 r8 |               % c. 130
  \arco "violin" <gis' e''>4.(\p^"arco" <b' gis''>4.) | % c. 131
  <b' fis''>2. |                                 % c. 132
  gis'4~(\p gis'2~ |                                   % c. 133
  gis'8~ gis'4 fis'8~ fis'4) |                               % c. 134
  e'8~( e'4 gis'8~ gis'4 |                                 % c. 135
  b'8~ b'4 d''8~ d''4 |                                   % c. 136
  cis''4~\pp cis''2) |                                  % c. 137
}

violinAdagio = \fixed c' {
  \key e \minor
  c'4~(\pp^\markup \italic "sul tasto" c'2~ |        % c. 138
  c'4~ c'2 |                                         % c. 139
  b4~\fermata b2) |                                 % c. 140
}

violinStretta = \fixed c' {
  b,4->\f^"martelé" c4-> b,4-> |                   % c. 141
  a4-.^"sautillé" b8-. a4-. fis8-. |             % c. 142
  fis'4-> g'4-> fis'4-> |                          % c. 143
  e'4-. b8-. e'4-. g'8-. |                       % c. 144
  d''8-. e''8-. d''8-. c''8-. d''8-. c''8-. |         % c. 145
  e''8-. fis''8-. e''8-. dis''8-. b'8-. fis''8-. |    % c. 146
  b'8-. d''8-. e''8-. c''8-. e''8-. a''8-. |          % c. 147
  cis''8-. e''8-. fis''8-. b'8-. fis'8-. b'8-. |      % c. 148
  b'8-. c''8-. b'8-. c''8-. d''8-. c''8-. |           % c. 149
  e''8~-> e''4 a''8-. e''8-. c''8-. |                   % c. 150
  fis''8~-> fis''4 r4. |                                % c. 151
  b4->\p c'4-> b4-> |                              % c. 152
  e'8-.\< f'8-. e'8-. a'8-. b'8-. c''8-. |            % c. 153
  c''8-. d''8-. c''8-. e''8-. fis''8-. a''8-. |       % c. 154
  g''8~-> g''4 fis''8-. e''8-. dis''8-. |               % c. 155
  dis''8-.\f e''8-. fis''8-. a''8-. fis''8-. dis''8-. | % c. 156
}

violinCoda = \fixed c' {
  e''8~->\f e''4 r4. |                                % c. 157
  b'8-> c''8-> r8 r4. |                           % c. 158
  b'8-> c''8-> r8 b'8-> c''8-> r8 |                % c. 159
  c''8-> r8 c''8-> r8 c''8-> r8 |                % c. 160
  b'8~-> b'4 r4. |                                   % c. 161
  f''8-. c''8-. a'8-. c''8-. d''8-. f''8-. |          % c. 162
  g''8-. fis''8-. e''8-. cis''8-. e''8-. cis''8-. |   % c. 163
  b'8-. fis''8-. g''8-. e''8-. b'8-. g'8-. |          % c. 164
  a'8-. b'8-. a'8-. g'8-. fis'8-. dis'8-. |           % c. 165
  <g, e b e'>4.->\ff r4. |                       % c. 166
  <b, fis dis'>4.-> r4. |                        % c. 167
  <g, e b e'>4-> r8 <g, e b e'>4-> r8 |          % c. 168
  <b, fis dis'>4-> r8 <b, fis dis'>4-> r8 |      % c. 169
  <e e'>4.->\fermata r4. |                       % c. 170
}

violin = { \global \violinIntro \violinTUno \violinTrans \violinTDos \violinCodetta \violinDUno \violinDDos \violinDTres \violinTUnoR \violinTDosR \violinAdagio \violinStretta \violinCoda }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerIntro = \fixed c' {
  <e g b>4.-> r4. |                               % c. 1
  r4. <fis a b>4.\fermata |                       % c. 2
  r8 <g, b, e>8-. q8-. r8 q8-. q8-. |                 % c. 3
  r8 <fis, a, b,>8-. q8-. r8 q8-. q8-. |              % c. 4
}

pianoDerTUno = \fixed c' {
  r8 <g, b, e>8-. q8-. r8 <g b>8-. q8-. |             % c. 5
  r8 <fis a>8-. q8-. r8 <a b>8-. q8-. |               % c. 6
  r8 <a dis'>8-. q8-. r8 q8-. r8 |                   % c. 7
  r8 <e g>8-. q8-. r4. |                            % c. 8
  r8 <d' e'>8-. q8-. r8 <b e'>8-. q8-. |              % c. 9
  r8 <c' e'>8-. q8-. r8 <a c'>8-. q8-. |              % c. 10
  <cis' e'>4.-> <b dis'>4.-> |                    % c. 11
  <fis a dis'>4.-. b'8-. c''8-. b'8-. |             % c. 12
  r4. <e g b>4.-. |                               % c. 13
  b,4-> c4-> b,4-> |                                % c. 14
  a'4.~ a'8( g'8 fis'8) |                           % c. 15
  r2. |                                           % c. 16
  r8 <a d'>8-. q8-. r8 <g d'>8-. q8-. |               % c. 17
  r8 <b e'>8-. q8-. r8 <a e'>8-. q8-. |               % c. 18
  r8 <cis' fis'>8-. q8-. r8 <b fis'>8-. q8-. |       % c. 19
  <a dis'>4.-> q4.-> |                           % c. 20
  <g c' e'>2. |                                  % c. 21
  r8 <c' e'>8-. q8-. r8 <a c'>8-. q8-. |              % c. 22
  <e g>4.-- <dis fis a>4.-- |                     % c. 23
  <e g>4.-> r4. |                                 % c. 24
}

pianoDerTrans = \fixed c' {
  <b, b>4-> c'4-> <b, b>4-> |                      % c. 25
  c'4-> d'4-> c'4-> |                               % c. 26
  <b, b>4-> c'4-> <b, b>4-> |                      % c. 27
  a4-> b4-> a4-> |                                  % c. 28
  <g c'>2.-- |                                    % c. 29
  <e' g'>2.-- |                                   % c. 30
  <d' fis'>2.-- |                                 % c. 31
  <d' g'>2.-- |                                   % c. 32
  r2. |                                           % c. 33
  r2. |                                           % c. 34
}

pianoDerTDos = \fixed c' {
  r2. |                                           % c. 35
  r2. |                                           % c. 36
  r4. d4.( |                                      % c. 37
  e4. g4.) |                                      % c. 38
  g2. |                                           % c. 39
  g4.( fis4.) |                                   % c. 40
  <c fis>2. |                                    % c. 41
  <b, g>2. |                                     % c. 42
  r4. d'4.~( |                                   % c. 43
  d'4. c'4. |                                    % c. 44
  c'2.) |                                        % c. 45
  g'2. |                                          % c. 46
  g'2. |                                          % c. 47
  fis'2. |                                        % c. 48
  <ees' g'>2. |                                   % c. 49
  e'2.( |                                         % c. 50
  g'2.) |                                         % c. 51
  g'2. |                                          % c. 52
  fis'2. |                                        % c. 53
  <d' g'>4.-- r4. |                               % c. 54
}

pianoDerCodetta = \fixed c' {
  <g b>4.-. d'4-> ees'8->~ |                     % c. 55
  ees'8 d'4-> <a c'>4.-. |                       % c. 56
  <g b>4.-. r4. |                                % c. 57
  <b d'>4.-. <c' e'>4.-. |                        % c. 58
  <e' a'>4.-. <c' d' fis'>4.-. |                  % c. 59
  <b g'>4.-. b'8-. c''8-. b'8-. |                  % c. 60
  <e g b>4.-> r4. |                               % c. 61
  r4. <b d' e'>4.\fermata |                       % c. 62
}

pianoDerDUno = \fixed c' {
  \key a \minor
  r2. |                                          % c. 63
  b,4-> c4-> b,4-> |                               % c. 64
  d8-. e8-. d8-. b,8-. gis,8-. b,8-. |                % c. 65
  e'4-> f'4-> e'4-> |                              % c. 66
  r4. g8-. a8-. g8-. |                             % c. 67
  f8-. g8-. f8-. a8-. bes8-. a8-. |                   % c. 68
  f8-. a8-. f8-. <a c'>4.-> |                      % c. 69
  r8 <d f>8-. q8-. r8 q8-. q8-. |                    % c. 70
  e4-> f4-> e4-> |                                 % c. 71
}

pianoDerDDos = \fixed c' {
  \key c \major
  r8 <e a>8-. q8-. r8 q8-. q8-. |                    % c. 72
  <a a'>4-> <bes bes'>4-> <a a'>4-> |              % c. 73
  r8 <fis b>8-. q8-. r8 q8-. q8-. |                  % c. 74
  <b b'>4-> <c' c''>4-> <b b'>4-> |                % c. 75
  r8 <g c'>8-. q8-. r8 q8-. q8-. |                   % c. 76
  <c' c''>4-> <des' des''>4-> <c' c''>4-> |        % c. 77
}

pianoDerDTres = \fixed c' {
  \key e \minor
  <a c' f'>4.-> q4.-> |                          % c. 78
  <e g b>4.-> q4.-> |                            % c. 79
  r8 <dis fis a>4-> r8 q4-> |                    % c. 80
  r8 <fis a>4-> r8 q4-> |                        % c. 81
  r8 <dis fis a>4-> r8 q4-> |                    % c. 82
  r8 <b, e g>4-> r8 q4-> |                       % c. 83
  r8 <fis a b>4-> r8 q4-> |                      % c. 84
  r8 <fis a>4-> r8 q4-> |                        % c. 85
  r4 <dis fis a>8-> r4 q8-> |                    % c. 86
  r4 <b, e g>8-> r4 q8-> |                       % c. 87
  r4 <fis a b>8-> r4 q8-> |                      % c. 88
  r8 <fis b>4-> r8 q4-> |                        % c. 89
  r4 <dis fis a>8-> r4 q8-> |                    % c. 90
  <fis b>4.-> q4.-> |                            % c. 91
  <e g>4.-> <g b>4.-> |                          % c. 92
  <b, d e>4.-> <d e b>4.-> |                     % c. 93
  <c e a>4.-> <e a c'>4.-> |                     % c. 94
  <e a c'>4.-> <a c' e'>4.-> |                   % c. 95
  <cis' e' fis'>4.-> q4.-> |                     % c. 96
  <dis' fis'>4.-> q4.-> |                        % c. 97
  e''8-. c''8-. g'8-. e''8-. c''8-. g'8-. |           % c. 98
  e'8-. g'8-. c''8-. e'8-. g'8-. c''8-. |             % c. 99
  e'8-. c''8-. e''8-. e'8-. c''8-. e''8-. |           % c. 100
  c'8-. a8-. e'8-. a8-. a'8-. c''8-. |                % c. 101
  <e e'>2-> <g g'>4->~ |                         % c. 102
  <g g'>4 <ais ais'>2-> |                        % c. 103
  <e' g' b'>8-> q8-. q8-. q8-> q8-. q8-. |            % c. 104
  <b b'>4-> <c' c''>4-> <b b'>4-> |                % c. 105
  r8 <fis a>8-. q8-. r8 q8-. q8-. |                  % c. 106
  r8 <a, fis>8-. q8-. r8 q8-. q8-. |                 % c. 107
  r8 <fis, b,>8-. q8-. r8 q8-. q8-. |                % c. 108
}

pianoDerTUnoR = \fixed c' {
  <b, b>4-> <c c'>4-> <b, b>4-> |                  % c. 109
  <a, a>4-> <b, b>8-. <a, a>4-> <fis, fis>8-. |  % c. 110
  <fis, fis>4-> <g, g>4-> <fis, fis>4-> |          % c. 111
  <e, e>4-> <b,, b,>8-. <e, e>4-> <g, g>8-. |    % c. 112
  <b, b>8-. <c c'>8-. <b, b>8-. <d d'>8-. <e e'>8-. <d d'>8-. | % c. 113
  <c c'>8-. <d d'>8-. <c c'>8-. <a, a>8-. <b, b>8-. <a, a>8-. | % c. 114
  <g, g>8-. <e, e>8-. <cis, cis>8-. <fis, fis>8-. <b, b>8-. <ais, ais>8-. | % c. 115
  <b, b>4.-> r4. |                               % c. 116
  r8 <e g>8-. q8-. r8 q8-. q8-. |                    % c. 117
  r8 <c' e'>8-. q8-. r8 q8-. q8-. |                  % c. 118
  r8 <c' fis'>8-. q8-. r8 q8-. q8-. |                % c. 119
  <dis' fis'>4.-- r4. |                          % c. 120
}

pianoDerTDosR = \fixed c' {
  \key e \major
  gis4( a8 gis4 fis8 |                           % c. 121
  gis4. fis4.) |                                 % c. 122
  e4( gis8 b4 cis'8 |                            % c. 123
  cis'2.) |                                      % c. 124
  cis'8( dis'8 cis'8 fis4. |                       % c. 125
  b4. gis4. |                                    % c. 126
  fis2.) |                                       % c. 127
  e'4( gis'8 b'4 cis''8 |                        % c. 128
  cis''2.) |                                     % c. 129
  cis''4.( a'4.) |                               % c. 130
  e2. |                                          % c. 131
  a4.( fis4.) |                                  % c. 132
  gis4.( e4.) |                                  % c. 133
  <a b>2. |                                      % c. 134
  <gis b>2. |                                    % c. 135
  <e gis>2. |                                    % c. 136
  <e a>2. |                                      % c. 137
}

pianoDerAdagio = \fixed c' {
  \key e \minor
  <e a>2. |                                      % c. 138
  <dis fis a>2. |                                % c. 139
  <dis fis a>2.\fermata |                        % c. 140
}

pianoDerStretta = \fixed c' {
  r2. |                                          % c. 141
  r2. |                                          % c. 142
  r8 <dis fis a>8-. q8-. r8 q8-. q8-. |              % c. 143
  r8 <e g>8-. q8-. r8 q8-. q8-. |                    % c. 144
  r8 <d e b>8-. q8-. r8 <c e a>8-. q8-. |            % c. 145
  r8 <cis' fis'>8-. q8-. r8 <b fis'>8-. q8-. |       % c. 146
  r8 <d' e'>8-. q8-. r8 <c' e'>8-. q8-. |            % c. 147
  r8 <cis' e'>8-. q8-. r8 <b dis'>8-. q8-. |         % c. 148
  r8 <b e'>8-. q8-. r8 <c' e'>8-. q8-. |             % c. 149
  r8 <b e'>8-. q8-. r8 <c' e'>8-. q8-. |             % c. 150
  <dis fis a>4.-> r4. |                          % c. 151
  r8 <e g>8-. q8-. r8 q8-. q8-. |                    % c. 152
  r8 <c e>8-. q8-. r8 <e a>8-. q8-. |                % c. 153
  r8 <c' fis'>8-. q8-. r8 q8-. q8-. |                % c. 154
  <e' g' b'>4.-> q4.-> |                         % c. 155
  <b fis' a'>4.-> q4.-> |                        % c. 156
}

pianoDerCoda = \fixed c' {
  <e' g'>4.-> b8-> c'8-> r8 |                     % c. 157
  <e a>4.-> b8-> c'8-> r8 |                       % c. 158
  <e g>4.-> q4.-> |                              % c. 159
  <e a>4.-> q4.-> |                              % c. 160
  <g b>4.-> r4. |                                % c. 161
  <f a c'>4.-> q4.-> |                           % c. 162
  <cis' e'>4.-> q4.-> |                          % c. 163
  <e' g' b'>4.-> <e g b>4.-> |                   % c. 164
  <fis a b>4.-> q4.-> |                          % c. 165
  <e g b e'>4.-> r4. |                           % c. 166
  <a b fis'>4.-> r4. |                           % c. 167
  <e g b e'>4-> r8 q4-> r8 |                     % c. 168
  <a b fis'>4-> r8 q4-> r8 |                     % c. 169
  <e e'>4.->\fermata r4. |                       % c. 170
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerTUno \pianoDerTrans \pianoDerTDos \pianoDerCodetta \pianoDerDUno \pianoDerDDos \pianoDerDTres \pianoDerTUnoR \pianoDerTDosR \pianoDerAdagio \pianoDerStretta \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqIntro = \fixed c {
  <e,, e,>4.-> r4. |                              % c. 1
  <e,, e,>2.\fermata |                           % c. 2
  e,,4-. r8 e,,4-. r8 |                            % c. 3
  << { b,4-> c4-> b,4-> } \\ { e,,2. } >> |        % c. 4
}

pianoIzqTUno = \fixed c {
  e,4-. r8 b,4-. r8 |                             % c. 5
  e,4-. r8 e,4-. r8 |                          % c. 6
  e,4-. r8 b,4-. r8 |                           % c. 7
  e,8-. e,8-. e,8-. b,4-. r8 |                    % c. 8
  gis,4-. r8 e,4-. r8 |                           % c. 9
  e,4-. r8 e,4-. r8 |                             % c. 10
  e,4.-> e,4.-> |                               % c. 11
  <e, e>4.-> r4. |                              % c. 12
  e,4-. e,8-. b,,4-. b,,8-. |                     % c. 13
  b,,4-. b,,8-. fis,4-. b,,8-. |                 % c. 14
  b,,4-. r8 <fis, dis>4-. r8 |                    % c. 15
  b,,4-. r8 b,,4-. r8 |                             % c. 16
  fis,4.-. g,4.-. |                               % c. 17
  fis,4.-. fis,4.-. |                               % c. 18
  fis,4.-. fis,4.-. |                               % c. 19
  <fis, fis>4.-> q4.-> |                            % c. 20
  <c, c>2. |                                      % c. 21
  c,4-. r8 c,4-. r8 |                             % c. 22
  c,4.-- <c, c>4.-- |                          % c. 23
  <c, c>4.-> r4. |                              % c. 24
}

pianoIzqTrans = \fixed c {
  e,4.-. <e, b,>4.-. |                            % c. 25
  e,4.-. e4.-. |                                  % c. 26
  e,8-. e8-. b,8-. e,8-. e8-. b,8-. |                  % c. 27
  e,4.-. e,4.-. |                                 % c. 28
  c,8( g,8 c8 e8 c8 g,8) |                             % c. 29
  c,8( c,8 a,8 e8 a,8 c,8) |                         % c. 30
  c,8( a,8 d8 fis8 d8 a,8) |                           % c. 31
  c,8( c,8 b,8 d8 b,8 c,8) |                           % c. 32
  d,8( a,8 c8 fis8 c8 a,8) |                           % c. 33
  d,8( a,8 c8 d8 c8 a,8) |                             % c. 34
}

pianoIzqTDos = \fixed c {
  d,8( d,8 d8 g8 d8 d,8) |                             % c. 35
  d,8( d,8 fis8 c'8 fis8 d,8) |                          % c. 36
  b,8( d8 g8 d'8 g8 d8) |                              % c. 37
  b,8( g8 e'8 g8 c'8 g8) |                              % c. 38
  b,4.( <b, a>4.) |                               % c. 39
  b,8( b,8 b8 d'8 b8 b,8) |                               % c. 40
  d,2. |                                          % c. 41
  d,8( d8 b8 d'8 b8 d8) |                              % c. 42
  d,8( d,8 fis8 c'8 fis8 d,8) |                         % c. 43
  d,8( d,8 g8 b8 g8 d,8) |                               % c. 44
  c8( e8 g8 c'8 g8 e8) |                               % c. 45
  c8( c8 c'8 ees'8 c'8 c8) |                         % c. 46
  c4.( <c b>4.) |                                 % c. 47
  c8( a,8 d8 a8 d'8 a8) |                             % c. 48
  ees,2. |                                        % c. 49
  ees,8( g8 a8 e'8 a8 g8) |                               % c. 50
  ees,8( ees,8 a8 e'8 a8 ees,8) |                             % c. 51
  ees,4.( <ees, b>4.) |                                 % c. 52
  d,8( a,8 d8 a8 d'8 a8) |                             % c. 53
  d,4.-> r4. |                                    % c. 54
}

pianoIzqCodetta = \fixed c {
  d,4-. g8-. d,4-. d8-. |                         % c. 55
  d,4-. r8 d,4-. r8 |                           % c. 56
  g,4-. g8-. b,4-. b8-. |                         % c. 57
  g,4.-. g,4.-. |                                  % c. 58
  g,4.-. g,4.-. |                                   % c. 59
  g,4-. d8-. g4-. r8 |                            % c. 60
  <e,, e,>4.-> r4. |                              % c. 61
  r4. <e,, e,>4.\fermata |                          % c. 62
}

pianoIzqDUno = \fixed c {
  \key a \minor
  e,,8-. e8-. e,,8-. e,,8-. e,,8-. e,,8-. |                 % c. 63
  e,,8-. e8-. d8-. e,,8-. e,,8-. e,,8-. |           % c. 64
  e,8-. b,8-. gis,8-. e,8-. a,8-. b,8-. |             % c. 65
  c8-. e,8-. e,8-. e,8-. b,8-. c8-. |                 % c. 66
  e,8-. e,8-. a8-. g8-. e,8-. e,8-. |                 % c. 67
  d8-. e,8-. e,8-. e,8-. d8-. e8-. |                  % c. 68
  f8-. c8-. a,8-. c8-. f8-. fis8-. |                  % c. 69
  a,8-. d8-. f8-. g8-. f8-. d8-. |                    % c. 70
  c8-. g,8-. a,8-. a,8-. a,8-. g,8-. |                % c. 71
}

pianoIzqDDos = \fixed c {
  \key c \major
  a,4.-> r4. |                                 % c. 72
  <d, d>4.-> <a,, a,>4.-> |                      % c. 73
  a,,4.-> r4. |                                 % c. 74
  <a,, a,>4.-> <a,, a,>4.-> |                      % c. 75
  a,,4.-> r4. |                                   % c. 76
  <f, f>4.-> <a,, a,>4.-> |                      % c. 77
}

pianoIzqDTres = \fixed c {
  \key e \minor
  <a,, a,>4.-> q4.-> |                           % c. 78
  <a,, a,>4.-> q4.-> |                           % c. 79
  a,,8-. b,8-. a,,8-. b,8-. a,,8-. b,8-. |            % c. 80
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 81
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 82
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 83
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 84
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 85
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 86
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 87
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 88
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 89
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 90
  <b,, b,>4-> b,,8 <b,, b,>4-> b,,8 |            % c. 91
  <b,, b,>4-> r8 <b,, b,>4-> r8 |                    % c. 92
  <gis, gis>4-> r8 <gis, gis>4-> r8 |            % c. 93
  <gis, gis>4-> r8 <gis, gis>4-> r8 |                    % c. 94
  <gis, gis>4-> r8 <gis, gis>4-> r8 |                    % c. 95
  <gis, gis>4-> r8 <gis, gis>4-> r8 |            % c. 96
  <b, b>4-> r8 <b,, b,>4-> r8 |                  % c. 97
  <b,, b,>2.-> |                                   % c. 98
  b,,4.-> c4.-> |                                 % c. 99
  <b,, b,>2.-> |                                   % c. 100
  c,4.-> c4.-> |                                 % c. 101
  c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 |        % c. 102
  c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 |        % c. 103
  c,16-> b,16 c,16 b,16 c,16-> b,16 c,16 b,16 c,16-> b,16 c,16 b,16 | % c. 104
  b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 | % c. 105
  <b,, b,>4.-> r4. |                             % c. 106
  <b,, b,>4-. r8 <b,, b,>4-. r8 |                % c. 107
  <b,, b,>8-. r8 r8 <b,, b,>8-. r8 r8 |          % c. 108
}

pianoIzqTUnoR = \fixed c {
  <e, e>4.-> <b,, b,>4.-> |                      % c. 109
  <b,, b,>4.-> <b,, b,>4.-> |                  % c. 110
  <b,, b,>4.-> b,,4.-> |                         % c. 111
  <b,, b,>4.-> <b,, b,>4.-> |                        % c. 112
  <d, d>4-> r8 <b,, b,>4-> r8 |                  % c. 113
  <b,, b,>4-> r8 <b,, b,>4-> r8 |                    % c. 114
  <b,, b,>4-> r8 <b,, b,>4-> r8 |            % c. 115
  <b,, b,>2.-> |                                 % c. 116
  g,4-. r8 b,4-. r8 |                            % c. 117
  g,4-. r8 g,4-. r8 |                             % c. 118
  g,4-. r8 g,4-. r8 |                             % c. 119
  g,4.-- r4. |                                  % c. 120
}

pianoIzqTDosR = \fixed c {
  \key e \major
  e,8( b,8 e8 gis8 e8 b,8) |                          % c. 121
  e,8( e,8 e,8 fis8 e,8 e,8) |                      % c. 122
  e,8( e,8 e8 gis8 e8 e,8) |                        % c. 123
  e,8( e8 a8 cis'8 a8 e8) |                           % c. 124
  ais,8( e8 fis8 cis'8 fis8 e8) |                     % c. 125
  ais,4.( <ais, gis>4.) |                             % c. 126
  ais,8( fis,8 a,8 b,8 a,8 fis,8) |                    % c. 127
  ais,8( e8 b8 e'8 b8 e8) |                           % c. 128
  a,8( e8 a8 cis'8 a8 e8) |                           % c. 129
  a,8( a,8 fis8 cis'8 fis8 a,8) |                   % c. 130
  a,4.( <e gis b>4.) |                          % c. 131
  a,8( fis,8 a,8 dis8 a,8 fis,8) |                   % c. 132
  e,8( b,8 e8 gis8 e8 b,8) |                          % c. 133
  e,8( e,8 e,8 dis8 e,8 e,8) |                      % c. 134
  e,8( e,8 e8 gis8 e8 e,8) |                        % c. 135
  e,8( b,8 d8 e8 d8 b,8) |                            % c. 136
  a,8( e8 a8 cis'8 a8 e8) |                           % c. 137
}

pianoIzqAdagio = \fixed c {
  \key e \minor
  a,2. |                                          % c. 138
  a,2. |                                         % c. 139
  a,2.\fermata |                                % c. 140
}

pianoIzqStretta = \fixed c {
  e,8-. <b, g>8-. q8-. b,,8-. <b, g>8-. q8-. |       % c. 141
  b,,8-. <a, fis>8-. q8-. b,,8-. <a, fis>8-. q8-. | % c. 142
  <b,, b,>4-. r8 <b,, b,>4-. r8 |                % c. 143
  <b,, b,>4-. r8 <b,, b,>4-. r8 |                    % c. 144
  <gis, gis>4-. r8 <a, a>4-. r8 |                % c. 145
  <gis, gis>4-. r8 <gis, gis>4-. r8 |                % c. 146
  <gis, gis>4-. r8 <gis, gis>4-. r8 |            % c. 147
  <gis, gis>4-. r8 <gis, gis>4-. r8 |            % c. 148
  <g, g>4-. r8 <a, a>4-. r8 |                    % c. 149
  <g, g>4-. r8 <g, g>4-. r8 |                % c. 150
  <g, g>4.-> r4. |                             % c. 151
  <g, g>4-. r8 <g, g>4-. r8 |                % c. 152
  <c, c>4.-> q4.-> |                             % c. 153
  <c, c>4-. r8 <c, c>4-. r8 |                % c. 154
  <c, c>4.-> q4.-> |                           % c. 155
  <c, c>8-. b,8-. c,8-. b,8-. c,8-. b,8-. |       % c. 156
}

pianoIzqCoda = \fixed c {
  <e,, e,>4.-> r8 e,8-. e8-. |                    % c. 157
  e,,4-. r8 e4-. r8 |                             % c. 158
  <e,, e,>4.-> r8 e,8-. e8-. |                    % c. 159
  e,,4-. r8 e4-. r8 |                             % c. 160
  <e,, e,>4.-> r4. |                             % c. 161
  <e,, e,>4.-> q4.-> |                           % c. 162
  <e,, e,>4.-> q4.-> |                       % c. 163
  <e,, e,>4.-> q4.-> |                           % c. 164
  <b,, b,>8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |       % c. 165
  <b,, b,>4.-> r4. |                             % c. 166
  <b,, b,>4.-> r4. |                             % c. 167
  <b,, b,>4-> r8 q4-> r8 |                       % c. 168
  <b,, b,>4-> r8 q4-> r8 |                       % c. 169
  <b,, b,>4.->\fermata r4. |                     % c. 170
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqTUno \pianoIzqTrans \pianoIzqTDos \pianoIzqCodetta \pianoIzqDUno \pianoIzqDDos \pianoIzqDTres \pianoIzqTUnoR \pianoIzqTDosR \pianoIzqAdagio \pianoIzqStretta \pianoIzqCoda }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\f | s2. | s2.\pp | s2. |                    % c. 1–4
  s2.\p | s2.*3 | s2.\< | s2. | s2.\mf | s2. |    % c. 5–12
  s2.\p | s2.*3 | s2.\< | s2.*2 | s2.\f |         % c. 13–20
  s2.\p | s2.\< | s2. | s2.\f |                   % c. 21–24
  s2.*4 | s2.\> | s2. | s2.\mf | s2.*2 | s2.\p |  % c. 25–34
  s2.*7 |                                         % c. 35–41
  s2.\mf | s2.*3 | s2.\> | s2.*2 |                % c. 42–48
  s2.\pp | s2.\< | s2.*3 | s2.\mf |                % c. 49–54
  s2.\mf | s2. | s2.\< | s2.*3 | s2.\f | s2. |    % c. 55–62
  s2.\p | s2.*3 | s2.\< | s2.*3 | s2.\mf |         % c. 63–71
  s2.\mf | s2. | s2.\< | s2.*2 | s2.\f |          % c. 72–77
  s2.\f | s2. | s2.\p | s2.*2 | s2.\< | s2. | s2.\mf | s2.\p | s2. | s2.\< | s2.*2 | s2.\f |   % c. 78–91
  s2.\mf | s2.*3 | s2.\< | s2. | s2.\f | s2.\< | s2.*2 | s2.\ff | s2.*3 | s2.\f | s2.*2 |   % c. 92–108
  s2.\f | s2.*7 | s2.\> | s2.*2 | s2.\p |         % c. 109–120
  s2.\p | s2.*6 | s2.\mp | s2.*4 | s2.\p | s2.\> | s2.*2 | s2.\pp |   % c. 121–137
  s2.\pp | s2.*2 |                                % c. 138–140
  s2.\f | s2.*10 | s2.\p | s2.\< | s2.*2 | s2.\f |     % c. 141–156
  s2.\f | s2.*8 | s2.\ff | s2.*4 |                               % c. 157–170
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2.*20 |                                        % c. 1–20
  s2.\sustainOn | s2.\sustainOff | s2.*6 |        % c. 21–28
  s2.\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 29–33
  s2.\sustainOff\sustainOn |                      % c. 34
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 35–39
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 40–44
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 45–49
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s4. s4.\sustainOff |   % c. 50–54
  s2.*8 |                                         % c. 55–62
  s2.*15 |                                        % c. 63–77
  s2.*20 |                                        % c. 78–97
  s2.\sustainOn | s2. | s2.\sustainOff\sustainOn | s2. |   % c. 98–101
  s2.\sustainOff\sustainOn | s2. | s2.\sustainOff\sustainOn | s2. |   % c. 102–105
  s2.\sustainOff | s2.*2 |                     % c. 106–108
  s2.*12 |                                        % c. 109–120
  s2.\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 121–137
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2. |   % c. 138–140
  s2.\sustainOff | s2.*15 |                    % c. 141–156
  s2.*14 |                                        % c. 157–170
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
