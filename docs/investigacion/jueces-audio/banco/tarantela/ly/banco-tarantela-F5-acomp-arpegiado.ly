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
  a'8-. b'8-. a'8-. dis'4.\fermata |                % c. 2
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
  b'4.-> r4. |                                    % c. 12
  b'4->\p c''4-> b'4-> |                            % c. 13
  a'4-. b'8-. a'4-. fis'8-. |                    % c. 14
  fis4-> g4-> fis4-> |                              % c. 15
  e4-. b8-. e'4-. g'8-. |                        % c. 16
  c''8-.\< d''8-. c''8-. b'8-. c''8-. b'8-. |          % c. 17
  d''8-. e''8-. d''8-. c''8-. d''8-. c''8-. |          % c. 18
  e''4.-> dis''4.-> |                            % c. 19
  fis''4->\f g''4-> fis''4-> |                      % c. 20
  e''4.->\p ~ e''8 d''8-. c''8-. |                  % c. 21
  a'8-.\< b'8-. a'8-. e''8-. d''8-. c''8-. |           % c. 22
  b'4-> c''4-> b'4-> |                              % c. 23
  e''4.->\f r4. |                                 % c. 24
}

violinTrans = \fixed c' {
  e''8-.\f g''8-. e''8-. b'8-. e''8-. g''8-. |        % c. 25
  a'8-. c''8-. a'8-. e'8-. a'8-. c''8-. |              % c. 26
  g''8-. e''8-. b'8-. e''8-. fis''8-. g''8-. |        % c. 27
  a'8-. b'8-. c''8-. e''8-. d''8-. c''8-. |            % c. 28
  e''4-> f''4-> e''4-> |                            % c. 29
  e''4.(\> a'4.) |                                % c. 30
  a'4(\mf b'4 a'4) |                                % c. 31
  b'2.( |                                         % c. 32
  a'2.) |                                         % c. 33
  fis'4.(\p d'4.) |                               % c. 34
}

violinTDos = \fixed c' {
  b4(\p^\markup \italic "dolce, sul G" c'8 b4 a8 | % c. 35
  b4. a4.) |                                     % c. 36
  g4( b8 d'4 e'8 |                               % c. 37
  e'2.) |                                         % c. 38
  e'4.( a4. |                                     % c. 39
  d'8 e'8 d'8 b4. |                                % c. 40
  a2.) |                                          % c. 41
  b'4(\mf c''8 b'4 a'8 |                         % c. 42
  b'4. a'4.) |                                   % c. 43
  g'4( b'8 d''4 e''8 |                           % c. 44
  e''2.) |                                        % c. 45
  ees''4.(\> c''4.) |                             % c. 46
  b'4.( d''4.) |                                  % c. 47
  c''2. |                                         % c. 48
  bes'2.\p |                                      % c. 49
  c''4(\< e''8~ e''4.) |                         % c. 50
  a'4.( e''4.) |                                  % c. 51
  d''4.( b'4.) |                                  % c. 52
  a'4.( c''4.) |                                  % c. 53
  b'4.(\mf g'4.) |                                % c. 54
}

violinCodetta = \fixed c' {
  d''4->\mf ees''4-> d''4-> |                      % c. 55
  a'8-. c''8-. a'8-. d''8-. c''8-. a'8-. |            % c. 56
  g'8-. a'8-. g'8-. d''8-.\< e''8-. d''8-. |           % c. 57
  f''8-. g''8-. f''8-. e''8-. f''8-. e''8-. |          % c. 58
  c''8-. d''8-. c''8-. c''8-. b'8-. a'8-. |            % c. 59
  b'4.-> r4. |                                    % c. 60
  b'4->\f c''4-> b'4-> |                            % c. 61
  a'8-. b'8-. a'8-. gis'4.\fermata |                % c. 62
}

violinDUno = \fixed c' {
  \key a \minor
  e'4->\p^\markup \italic "misterioso" f'4-> e'4-> | % c. 63
  d'8-. e'8-. d'8-. b4.-> |                        % c. 64
  b'4-> c''4-> b'4-> |                             % c. 65
  a'8-. c''8-. a'8-. e'4.-> |                      % c. 66
  g'8-.\< a'8-. g'8-. e'8-. f'8-. e'8-. |             % c. 67
  a'8-. d''8-. a'8-. f'8-. g'8-. f'8-. |              % c. 68
  c''4-> d''4-> c''4-> |                           % c. 69
  b'8-. c''8-. b'8-. d''8-. f''8-. d''8-. |           % c. 70
  e''4.->\mf r4. |                               % c. 71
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
  dis'8-. e'8-. dis'8-. c'4.-> |                   % c. 81
  fis'8-. g'8-. fis'8-. r4. |                      % c. 82
  g'8-.\< fis'8-. g'8-. r8 e'8-. g'8-. |             % c. 83
  fis'8-. g'8-. fis'8-. dis'4.-> |                 % c. 84
  c'4.->\mf dis'4.-> |                           % c. 85
  b'4->\p c''4-> b'4-> |                           % c. 86
  e''4.-> g''8-. fis''8-. e''8-. |                 % c. 87
  dis''8-.\< e''8-. dis''8-. fis''8-. g''8-. fis''8-. | % c. 88
  fis''8-. a''8-. fis''8-. c''8-. dis''8-. fis''8-. | % c. 89
  fis''4-> g''4-> fis''4-> |                       % c. 90
  a''4.->\f fis''8-. dis''8-. b'8-. |              % c. 91
  b'8-.\mf c''8-. b'8-. g'8-. a'8-. b'8-. |           % c. 92
  d''8-. e''8-. d''8-. gis'8-. a'8-. b'8-. |          % c. 93
  c''8-. d''8-. c''8-. a'8-. b'8-. c''8-. |           % c. 94
  e''4.-> a'8-. c''8-. e''8-. |                    % c. 95
  e''8-.\< fis''8-. e''8-. cis''8-. ais'8-. cis''8-. | % c. 96
  b'8-. c''8-. b'8-. fis''8-. g''8-. fis''8-. |       % c. 97
  <e c'>4.->\f <g e'>4.-> |                      % c. 98
  c'8-.\< d'8-. e'8-. g'8-. f'8-. e'8-. |             % c. 99
  <c' a'>2.-> |                                  % c. 100
  a'8-. e'8-. c'8-. e'8-. f'8-. g'8-. |               % c. 101
  e''2->\ff^"martelé" g''4->~ |                  % c. 102
  g''4 ais''2-> |                                % c. 103
  b''2.->~ |                                     % c. 104
  b''2. |                                        % c. 105
  dis''8-.\f^"sautillé" e''8-. dis''8-. a'8-. b'8-. a'8-. | % c. 106
  fis'8-. g'8-. fis'8-. dis'8-. e'8-. dis'8-. |       % c. 107
  b8-. c'8-. b8-. a8-. b8-. dis'8-. |                 % c. 108
}

violinTUnoR = \fixed c' {
  e'8-.\p^"bariolage" g'8-. e'8-. a'8-. e'8-. g'8-. | % c. 109
  a'8-. fis'8-. b'8-. fis''4.-> |                  % c. 110
  dis''8-. b'8-. a'8-. b'8-. dis''8-. fis''8-. |      % c. 111
  g'8-.^"bariolage" e'8-. b'8-. e'8-. g'8-. e'8-. |   % c. 112
  e''8-.\mf^"spicc." d''8-. b'8-. gis'8-. b'8-. e''8-. | % c. 113
  e''8-. c''8-. a'8-. e'8-. a'8-. c''8-. |            % c. 114
  e''8-. g''8-. e''8-. dis''8-. fis''8-. b'8-. |      % c. 115
  fis''8-. e''8-. dis''8-. cis''8-. b'8-. ais'8-. |   % c. 116
  b'4->\> c''4-> b'4-> |                           % c. 117
  g'8-. a'8-. g'8-. e'8-. g'8-. c''8-. |              % c. 118
  e''4.-> c''8-. b'8-. a'8-. |                     % c. 119
  b'4.->\p r4. |                                 % c. 120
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
  gis'2.~(\p |                                   % c. 133
  gis'4. fis'4.) |                               % c. 134
  e'4.( gis'4. |                                 % c. 135
  b'4. d''4. |                                   % c. 136
  cis''2.)\pp |                                  % c. 137
}

violinAdagio = \fixed c' {
  \key e \minor
  c'2.~(\pp^\markup \italic "sul tasto" |        % c. 138
  c'2. |                                         % c. 139
  b2.)\fermata |                                 % c. 140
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
  e''4.-> a''8-. e''8-. c''8-. |                   % c. 150
  fis''4.-> r4. |                                % c. 151
  b4->\p c'4-> b4-> |                              % c. 152
  e'8-.\< f'8-. e'8-. a'8-. b'8-. c''8-. |            % c. 153
  c''8-. d''8-. c''8-. e''8-. fis''8-. a''8-. |       % c. 154
  g''4.-> fis''8-. e''8-. dis''8-. |               % c. 155
  dis''8-.\f e''8-. fis''8-. a''8-. fis''8-. dis''8-. | % c. 156
}

violinCoda = \fixed c' {
  e''4.->\f r4. |                                % c. 157
  b'8-> c''8-> r8 r4. |                           % c. 158
  b'8-> c''8-> r8 b'8-> c''8-> r8 |                % c. 159
  c''8-> r8 c''8-> r8 c''8-> r8 |                % c. 160
  b'4.-> r4. |                                   % c. 161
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
  e8 g8 b8 r4. |                               % c. 1
  r4. fis8 a8 b8 |                       % c. 2
  r8 g,16 b,16 g,16 b,16 r8 g,16 b,16 g,16 b,16 |                 % c. 3
  r8 fis,16 a,16 fis,16 a,16 r8 fis,16 a,16 fis,16 a,16 |              % c. 4
}

pianoDerTUno = \fixed c' {
  r8 g,16 b,16 g,16 b,16 r8 g16 b16 g16 b16 |             % c. 5
  r8 fis16 a16 fis16 a16 r8 a16 b16 a16 b16 |               % c. 6
  r8 a16 dis'16 a16 dis'16 r8 a16 dis'16 r8 |                   % c. 7
  r8 e16 g16 e16 g16 r4. |                            % c. 8
  r8 d'16 e'16 d'16 e'16 r8 b16 e'16 b16 e'16 |              % c. 9
  r8 c'16 e'16 c'16 e'16 r8 a16 c'16 a16 c'16 |              % c. 10
  cis'8 e'8 cis'8 b8 dis'8 b8 |                    % c. 11
  fis8 a8 dis'8 b'8-. c''8-. b'8-. |             % c. 12
  r4. e8 g8 b8 |                               % c. 13
  b,4-> c4-> b,4-> |                                % c. 14
  a'4.~ a'8( g'8 fis'8) |                           % c. 15
  r2. |                                           % c. 16
  r8 a16 d'16 a16 d'16 r8 g16 d'16 g16 d'16 |               % c. 17
  r8 b16 e'16 b16 e'16 r8 a16 e'16 a16 e'16 |               % c. 18
  r8 cis'16 fis'16 cis'16 fis'16 r8 b16 fis'16 b16 fis'16 |       % c. 19
  a8 dis'8 a8 a8 dis'8 a8 |                           % c. 20
  g8 c'8 e'8 c'8 g8 c'8 |                                  % c. 21
  r8 c'16 e'16 c'16 e'16 r8 a16 c'16 a16 c'16 |              % c. 22
  e8 g8 e8 dis8 fis8 a8 |                     % c. 23
  e8 g8 e8 r4. |                                 % c. 24
}

pianoDerTrans = \fixed c' {
  b,8 b8 c'4-> b,8 b8 |                      % c. 25
  c'4-> d'4-> c'4-> |                               % c. 26
  b,8 b8 c'4-> b,8 b8 |                      % c. 27
  a4-> b4-> a4-> |                                  % c. 28
  g8 c'8 g8 c'8 g8 c'8 |                                    % c. 29
  e'8 g'8 e'8 g'8 e'8 g'8 |                                   % c. 30
  d'8 fis'8 d'8 fis'8 d'8 fis'8 |                                 % c. 31
  d'8 g'8 d'8 g'8 d'8 g'8 |                                   % c. 32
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
  c8 fis8 c8 fis8 c8 fis8 |                                    % c. 41
  b,8 g8 b,8 g8 b,8 g8 |                                     % c. 42
  r4. d'4.~( |                                   % c. 43
  d'4. c'4. |                                    % c. 44
  c'2.) |                                        % c. 45
  g'2. |                                          % c. 46
  g'2. |                                          % c. 47
  fis'2. |                                        % c. 48
  ees'8 g'8 ees'8 g'8 ees'8 g'8 |                                   % c. 49
  e'2.( |                                         % c. 50
  g'2.) |                                         % c. 51
  g'2. |                                          % c. 52
  fis'2. |                                        % c. 53
  d'8 g'8 d'8 r4. |                               % c. 54
}

pianoDerCodetta = \fixed c' {
  g8 b8 g8 d'4-> ees'8->~ |                     % c. 55
  ees'8 d'4-> a8 c'8 a8 |                       % c. 56
  g8 b8 g8 r4. |                                % c. 57
  b8 d'8 b8 c'8 e'8 c'8 |                        % c. 58
  e'8 a'8 e'8 c'8 d'8 fis'8 |                  % c. 59
  b8 g'8 b8 b'8-. c''8-. b'8-. |                  % c. 60
  e8 g8 b8 r4. |                               % c. 61
  r4. b8 d'8 e'8 |                       % c. 62
}

pianoDerDUno = \fixed c' {
  \key a \minor
  r2. |                                          % c. 63
  b,4-> c4-> b,4-> |                               % c. 64
  d8-. e8-. d8-. b,8-. gis,8-. b,8-. |                % c. 65
  e'4-> f'4-> e'4-> |                              % c. 66
  r4. g8-. a8-. g8-. |                             % c. 67
  f8-. g8-. f8-. a8-. bes8-. a8-. |                   % c. 68
  f8-. a8-. f8-. a8 c'8 a8 |                      % c. 69
  r8 d16 f16 d16 f16 r8 d16 f16 d16 f16 |                    % c. 70
  e4-> f4-> e4-> |                                 % c. 71
}

pianoDerDDos = \fixed c' {
  \key c \major
  r8 e16 a16 e16 a16 r8 e16 a16 e16 a16 |                    % c. 72
  a8 a'8 bes8 bes'8 a8 a'8 |              % c. 73
  r8 fis16 b16 fis16 b16 r8 fis16 b16 fis16 b16 |                  % c. 74
  b8 b'8 c'8 c''8 b8 b'8 |                % c. 75
  r8 g16 c'16 g16 c'16 r8 g16 c'16 g16 c'16 |                   % c. 76
  c'8 c''8 des'8 des''8 c'8 c''8 |        % c. 77
}

pianoDerDTres = \fixed c' {
  \key e \minor
  a8 c'8 f'8 a8 c'8 f'8 |                          % c. 78
  e8 g8 b8 e8 g8 b8 |                            % c. 79
  r8 dis8 fis8 r8 dis8 fis8 |                    % c. 80
  r8 fis8 a8 r8 fis8 a8 |                        % c. 81
  r8 dis8 fis8 r8 dis8 fis8 |                    % c. 82
  r8 b,8 e8 r8 b,8 e8 |                       % c. 83
  r8 fis8 a8 r8 fis8 a8 |                      % c. 84
  r8 fis8 a8 r8 fis8 a8 |                        % c. 85
  r4 dis16 fis16 r4 dis16 fis16 |                    % c. 86
  r4 b,16 e16 r4 b,16 e16 |                       % c. 87
  r4 fis16 a16 r4 fis16 a16 |                      % c. 88
  r8 fis8 b8 r8 fis8 b8 |                        % c. 89
  r4 dis16 fis16 r4 dis16 fis16 |                    % c. 90
  fis8 b8 fis8 fis8 b8 fis8 |                            % c. 91
  e8 g8 e8 g8 b8 g8 |                          % c. 92
  b,8 d8 e8 d8 e8 b8 |                     % c. 93
  c8 e8 a8 e8 a8 c'8 |                     % c. 94
  e8 a8 c'8 a8 c'8 e'8 |                   % c. 95
  cis'8 e'8 fis'8 cis'8 e'8 fis'8 |                     % c. 96
  dis'8 fis'8 dis'8 dis'8 fis'8 dis'8 |                        % c. 97
  e''8-. c''8-. g'8-. e''8-. c''8-. g'8-. |           % c. 98
  e'8-. g'8-. c''8-. e'8-. g'8-. c''8-. |             % c. 99
  e'8-. c''8-. e''8-. e'8-. c''8-. e''8-. |           % c. 100
  c'8-. a8-. e'8-. a8-. a'8-. c''8-. |                % c. 101
  e8 e'8 e8 e'8 g8 g'8 |                         % c. 102
  g8 g'8 ais8 ais'8 ais8 ais'8 |                        % c. 103
  e'16 g'16 e'16 g'16 e'16 g'16 e'16 g'16 e'16 g'16 e'16 g'16 |            % c. 104
  b8 b'8 c'8 c''8 b8 b'8 |                % c. 105
  r8 fis16 a16 fis16 a16 r8 fis16 a16 fis16 a16 |                  % c. 106
  r8 a,16 fis16 a,16 fis16 r8 a,16 fis16 a,16 fis16 |                 % c. 107
  r8 fis,16 b,16 fis,16 b,16 r8 fis,16 b,16 fis,16 b,16 |                % c. 108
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
  e8 a8 e8 a8 e8 a8 |                                      % c. 138
  dis8 fis8 a8 fis8 dis8 fis8 |                                % c. 139
  dis8 fis8 a8 fis8 dis8 fis8 |                        % c. 140
}

pianoDerStretta = \fixed c' {
  r2. |                                          % c. 141
  r2. |                                          % c. 142
  r8 dis16 fis16 dis16 fis16 r8 dis16 fis16 dis16 fis16 |              % c. 143
  r8 e16 g16 e16 g16 r8 e16 g16 e16 g16 |                    % c. 144
  r8 d16 e16 d16 e16 r8 c16 e16 c16 e16 |            % c. 145
  r8 cis'16 fis'16 cis'16 fis'16 r8 b16 fis'16 b16 fis'16 |       % c. 146
  r8 d'16 e'16 d'16 e'16 r8 c'16 e'16 c'16 e'16 |            % c. 147
  r8 cis'16 e'16 cis'16 e'16 r8 b16 dis'16 b16 dis'16 |         % c. 148
  r8 b16 e'16 b16 e'16 r8 c'16 e'16 c'16 e'16 |             % c. 149
  r8 b16 e'16 b16 e'16 r8 c'16 e'16 c'16 e'16 |             % c. 150
  dis8 fis8 a8 r4. |                          % c. 151
  r8 e16 g16 e16 g16 r8 e16 g16 e16 g16 |                    % c. 152
  r8 c16 e16 c16 e16 r8 e16 a16 e16 a16 |                % c. 153
  r8 c'16 fis'16 c'16 fis'16 r8 c'16 fis'16 c'16 fis'16 |                % c. 154
  e'8 g'8 b'8 e'8 g'8 b'8 |                         % c. 155
  b8 fis'8 a'8 b8 fis'8 a'8 |                        % c. 156
}

pianoDerCoda = \fixed c' {
  e'8 g'8 e'8 b8-> c'8-> r8 |                     % c. 157
  e8 a8 e8 b8-> c'8-> r8 |                       % c. 158
  e8 g8 e8 e8 g8 e8 |                              % c. 159
  e8 a8 e8 e8 a8 e8 |                              % c. 160
  g8 b8 g8 r4. |                                % c. 161
  f8 a8 c'8 f8 a8 c'8 |                           % c. 162
  cis'8 e'8 cis'8 cis'8 e'8 cis'8 |                          % c. 163
  e'8 g'8 b'8 e8 g8 b8 |                   % c. 164
  fis8 a8 b8 fis8 a8 b8 |                          % c. 165
  e8 g8 b8 r4. |                           % c. 166
  a8 b8 fis'8 r4. |                           % c. 167
  e8 g8 r8 e8 g8 r8 |                     % c. 168
  a8 b8 r8 a8 b8 r8 |                     % c. 169
  e8 e'8 e8 r4. |                       % c. 170
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerTUno \pianoDerTrans \pianoDerTDos \pianoDerCodetta \pianoDerDUno \pianoDerDDos \pianoDerDTres \pianoDerTUnoR \pianoDerTDosR \pianoDerAdagio \pianoDerStretta \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqIntro = \fixed c {
  e,,8 e,8 e,,8 r4. |                              % c. 1
  b,,8 b,8 b,,8 b,8 b,,8 b,8 |                           % c. 2
  e,4-. r8 b,,4-. r8 |                            % c. 3
  << { b,4-> c4-> b,4-> } \\ { dis,2. } >> |        % c. 4
}

pianoIzqTUno = \fixed c {
  e,4-. r8 b,4-. r8 |                             % c. 5
  dis,4-. r8 b,,4-. r8 |                          % c. 6
  b,,4-. r8 b,4-. r8 |                           % c. 7
  e,8-. fis,8-. g,8-. b,4-. r8 |                    % c. 8
  gis,4-. r8 e,4-. r8 |                           % c. 9
  a,4-. r8 e,4-. r8 |                             % c. 10
  ais,4.-> b,4.-> |                               % c. 11
  b,,8 b,8 b,,8 r4. |                              % c. 12
  e,4-. e,8-. b,,4-. b,,8-. |                     % c. 13
  dis,4-. b,,8-. fis,4-. b,,8-. |                 % c. 14
  b,,4-. r8 fis,8 dis8 r8 |                    % c. 15
  g,4-. r8 b,4-. r8 |                             % c. 16
  fis,4.-. g,4.-. |                               % c. 17
  gis,4.-. a,4.-. |                               % c. 18
  ais,4.-. b,4.-. |                               % c. 19
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |                            % c. 20
  c,8 c8 c,8 c8 c,8 c8 |                                      % c. 21
  a,4-. r8 e,4-. r8 |                             % c. 22
  b,,4.-- b,,8 b,8 b,,8 |                          % c. 23
  e,,8 e,8 e,,8 r4. |                              % c. 24
}

pianoIzqTrans = \fixed c {
  e,4.-. e,8 b,8 e,8 |                            % c. 25
  e,4.-. e4.-. |                                  % c. 26
  e,8-. e8-. b,8-. e,8-. e8-. b,8-. |                  % c. 27
  e,4.-. e,4.-. |                                 % c. 28
  c,8( g,8 c8 e8 c8 g,8) |                             % c. 29
  cis,8( e,8 a,8 e8 a,8 e,8) |                         % c. 30
  d,8( a,8 d8 fis8 d8 a,8) |                           % c. 31
  d,8( g,8 b,8 d8 b,8 g,8) |                           % c. 32
  d,8( a,8 c8 fis8 c8 a,8) |                           % c. 33
  d,8( a,8 c8 d8 c8 a,8) |                             % c. 34
}

pianoIzqTDos = \fixed c {
  g,8( b,8 d8 g8 d8 b,8) |                             % c. 35
  a,8( d8 fis8 c'8 fis8 d8) |                          % c. 36
  b,8( d8 g8 d'8 g8 d8) |                              % c. 37
  c8( g8 e'8 g8 c'8 g8) |                              % c. 38
  cis4.( e8 a8 e8) |                               % c. 39
  d8( g8 b8 d'8 b8 g8) |                               % c. 40
  d,2. |                                          % c. 41
  g,8( d8 b8 d'8 b8 d8) |                              % c. 42
  a,8( d8 fis8 c'8 fis8 d8) |                         % c. 43
  b,8( d8 g8 b8 g8 d8) |                               % c. 44
  c8( e8 g8 c'8 g8 e8) |                               % c. 45
  ees8( g8 c'8 ees'8 c'8 g8) |                         % c. 46
  d4.( g8 b8 g8) |                                 % c. 47
  d,8( a,8 d8 a8 d'8 a8) |                             % c. 48
  ees,2. |                                        % c. 49
  c8( g8 a8 e'8 a8 g8) |                               % c. 50
  cis8( e8 a8 e'8 a8 e8) |                             % c. 51
  d4.( g8 b8 g8) |                                 % c. 52
  d,8( a,8 d8 a8 d'8 a8) |                             % c. 53
  g,4.-> r4. |                                    % c. 54
}

pianoIzqCodetta = \fixed c {
  g,4-. g8-. d,4-. d8-. |                         % c. 55
  fis,4-. r8 a,4-. r8 |                           % c. 56
  g,4-. g8-. b,4-. b8-. |                         % c. 57
  g,4.-. c4.-. |                                  % c. 58
  c4.-. d4.-. |                                   % c. 59
  g,4-. d8-. g4-. r8 |                            % c. 60
  e,,8 e,8 e,,8 r4. |                              % c. 61
  r4. e,8 e8 e,8 |                          % c. 62
}

pianoIzqDUno = \fixed c {
  \key a \minor
  a,8-. e8-. c8-. a,8-. b,8-. a,8-. |                 % c. 63
  gis,8-. e8-. d8-. b,8-. gis,8-. fis,8-. |           % c. 64
  e,8-. b,8-. gis,8-. e,8-. a,8-. b,8-. |             % c. 65
  c8-. a,8-. e,8-. a,8-. b,8-. c8-. |                 % c. 66
  cis8-. e8-. a8-. g8-. e8-. cis8-. |                 % c. 67
  d8-. a,8-. f,8-. a,8-. d8-. e8-. |                  % c. 68
  f8-. c8-. a,8-. c8-. f8-. fis8-. |                  % c. 69
  g,8-. d8-. f8-. g8-. f8-. d8-. |                    % c. 70
  c8-. g,8-. e,8-. c,8-. e,8-. g,8-. |                % c. 71
}

pianoIzqDDos = \fixed c {
  \key c \major
  cis,4.-> r4. |                                 % c. 72
  d,8 d8 d,8 a,,8 a,8 a,,8 |                      % c. 73
  dis,4.-> r4. |                                 % c. 74
  e,8 e8 e,8 b,,8 b,8 b,,8 |                      % c. 75
  e,4.-> r4. |                                   % c. 76
  f,8 f8 f,8 a,,8 a,8 a,,8 |                      % c. 77
}

pianoIzqDTres = \fixed c {
  \key e \minor
  a,,8 a,8 a,,8 a,,8 a,8 a,,8 |                           % c. 78
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |                           % c. 79
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 80
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 81
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 82
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 83
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 84
  b,,8-. b,8-. b,,8-. b,8-. b,,8-. b,8-. |            % c. 85
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 86
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 87
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 88
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 89
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 90
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |            % c. 91
  g,8 g8 r8 g,8 g8 r8 |                    % c. 92
  gis,8 gis8 r8 gis,8 gis8 r8 |            % c. 93
  a,8 a8 r8 a,8 a8 r8 |                    % c. 94
  c8 c'8 r8 a,8 a8 r8 |                    % c. 95
  ais,8 ais8 r8 ais,8 ais8 r8 |            % c. 96
  b,8 b8 r8 b,,8 b,8 r8 |                  % c. 97
  c,8 c8 c,8 c8 c,8 c8 |                                   % c. 98
  c,4.-> c4.-> |                                 % c. 99
  c,8 c8 c,8 c8 c,8 c8 |                                   % c. 100
  c,4.-> c4.-> |                                 % c. 101
  c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 |        % c. 102
  c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 c,16-> c16 c,16 c16 |        % c. 103
  b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 | % c. 104
  b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 b,,16-> b,16 b,,16 b,16 | % c. 105
  b,,8 b,8 b,,8 r4. |                             % c. 106
  b,,8 b,8 r8 b,,8 b,8 r8 |                % c. 107
  b,,16 b,16 r8 r8 b,,16 b,16 r8 r8 |          % c. 108
}

pianoIzqTUnoR = \fixed c {
  <e, e>4.-> <b,, b,>4.-> |                      % c. 109
  <dis, dis>4.-> <b,, b,>4.-> |                  % c. 110
  <b,, b,>4.-> b,,4.-> |                         % c. 111
  <e, e>4.-> <g, g>4.-> |                        % c. 112
  <d, d>4-> r8 <b,, b,>4-> r8 |                  % c. 113
  <c, c>4-> r8 <e, e>4-> r8 |                    % c. 114
  <ais,, ais,>4-> r8 <b,, b,>4-> r8 |            % c. 115
  <b,, b,>2.-> |                                 % c. 116
  g,4-. r8 b,4-. r8 |                            % c. 117
  c4-. r8 g,4-. r8 |                             % c. 118
  a,4-. r8 c4-. r8 |                             % c. 119
  b,,4.-- r4. |                                  % c. 120
}

pianoIzqTDosR = \fixed c {
  \key e \major
  e,8( b,8 e8 gis8 e8 b,8) |                          % c. 121
  fis,8( a,8 b,8 fis8 b,8 a,8) |                      % c. 122
  gis,8( b,8 e8 gis8 e8 b,8) |                        % c. 123
  a,8( e8 a8 cis'8 a8 e8) |                           % c. 124
  ais,8( e8 fis8 cis'8 fis8 e8) |                     % c. 125
  b,4.( <e gis>4.) |                             % c. 126
  b,,8( fis,8 a,8 b,8 a,8 fis,8) |                    % c. 127
  gis,8( e8 b8 e'8 b8 e8) |                           % c. 128
  a,8( e8 a8 cis'8 a8 e8) |                           % c. 129
  a,8( cis8 fis8 cis'8 fis8 cis8) |                   % c. 130
  b,,4.( <e gis b>4.) |                          % c. 131
  b,,8( fis,8 a,8 dis8 a,8 fis,8) |                   % c. 132
  e,8( b,8 e8 gis8 e8 b,8) |                          % c. 133
  fis,8( a,8 b,8 dis8 b,8 a,8) |                      % c. 134
  gis,8( b,8 e8 gis8 e8 b,8) |                        % c. 135
  e,8( b,8 d8 e8 d8 b,8) |                            % c. 136
  a,8( e8 a8 cis'8 a8 e8) |                           % c. 137
}

pianoIzqAdagio = \fixed c {
  \key e \minor
  c2. |                                          % c. 138
  b,2. |                                         % c. 139
  b,,2.\fermata |                                % c. 140
}

pianoIzqStretta = \fixed c {
  e,8-. b,16 g16 b,16 g16 b,,8-. b,16 g16 b,16 g16 |       % c. 141
  dis,8-. a,16 fis16 a,16 fis16 b,,8-. a,16 fis16 a,16 fis16 | % c. 142
  b,,8 b,8 r8 b,,8 b,8 r8 |                % c. 143
  e,8 e8 r8 g,8 g8 r8 |                    % c. 144
  gis,8 gis8 r8 a,8 a8 r8 |                % c. 145
  ais,8 ais8 r8 b,8 b8 r8 |                % c. 146
  gis,,8 gis,8 r8 a,,8 a,8 r8 |            % c. 147
  ais,,8 ais,8 r8 b,,8 b,8 r8 |            % c. 148
  g,8 g8 r8 a,8 a8 r8 |                    % c. 149
  g,,8 g,8 r8 a,,8 a,8 r8 |                % c. 150
  b,,8 b,8 b,,8 r4. |                             % c. 151
  g,,8 g,8 r8 g,,8 g,8 r8 |                % c. 152
  c,8 c8 c,8 c,8 c8 c,8 |                             % c. 153
  a,,8 a,8 r8 a,,8 a,8 r8 |                % c. 154
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |                           % c. 155
  b,,16 b,16 b,8-. b,,8-. b,8-. b,,8-. b,8-. |       % c. 156
}

pianoIzqCoda = \fixed c {
  e,,8 e,8 e,,8 r8 e,8-. e8-. |                    % c. 157
  e,4-. r8 e4-. r8 |                             % c. 158
  e,,8 e,8 e,,8 r8 e,8-. e8-. |                    % c. 159
  e,4-. r8 e4-. r8 |                             % c. 160
  e,,8 e,8 e,,8 r4. |                             % c. 161
  a,,8 a,8 a,,8 a,,8 a,8 a,,8 |                           % c. 162
  ais,,8 ais,8 ais,,8 ais,,8 ais,8 ais,,8 |                       % c. 163
  b,,8 b,8 b,,8 b,,8 b,8 b,,8 |                           % c. 164
  b,,16 b,16 b,8-. b,,8-. b,8-. b,,8-. b,8-. |       % c. 165
  e,,8 e,8 e,,8 r4. |                             % c. 166
  b,,8 b,8 b,,8 r4. |                             % c. 167
  e,,8 e,8 r8 e,,8 e,8 r8 |                       % c. 168
  b,,8 b,8 r8 b,,8 b,8 r8 |                       % c. 169
  e,,8 e,8 e,,8 r4. |                     % c. 170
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
