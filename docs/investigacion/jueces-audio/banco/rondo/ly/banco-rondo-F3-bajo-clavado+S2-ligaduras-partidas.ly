\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% «Rondó brillante» para violín y piano · la mayor · 2/4 · Allegro vivace
% Forma: A1 (1–20) · T1 (21–30) · B (31–54) · R1 (55–60) · A2 (61–72) · C (73–84)
%        · C2 (85–92) · Desarrollo (93–118) · A3 (119–134) · Cadencia (135–140) · Coda (141–170)
% Plan: plan.toml · temas y genealogía: tematico.md · línea larga: particella.ly
% ============================================================================

\header {
  title = "Rondó brillante"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Allegro vivace" 4 = 132
  \mark \default
  s2*20 |                         % c. 1   A1 (c. 1–20)
  \mark \default
  s2*10 |                         % c. 21  T1 (c. 21–30)
  \mark \default
  s2*24 |                         % c. 31  B (c. 31–54)
  \mark \default
  s2*6 |                          % c. 55  R1 (c. 55–60)
  \mark \default
  s2*11 |                         % c. 61  A2 (c. 61–72)
  \tempoOculto 116 s2^\markup \italic "rit." |    % c. 72
  \mark \default
  \tempo "Poco meno mosso" 4 = 112
  s2*12 |                         % c. 73  C (c. 73–84)
  \mark \default
  s2*7 |                          % c. 85  C2 (c. 85–92)
  \tempoOculto 100 s2^\markup \italic "allarg." | % c. 92
  \mark \default
  \tempo "a tempo" 4 = 132
  s2*28 |                         % c. 93  Desarrollo (c. 93–121)
  \tempoOculto 54 s2 |            % c. 121 (silencio con calderón)
  \mark \default
  \tempoOculto 132
  s2*16 |                         % c. 122 A3 (c. 122–137)
  \mark \default
  \tempoOculto 100
  s2^\markup \bold \italic "Cadenza, a piacere" s2*10 |   % c. 138 Cadencia (c. 138–149)
  \tempoOculto 48 s2 |            % c. 149 (trino con calderón)
  \mark \default
  \tempo "a tempo" 4 = 132
  s2*10 |                         % c. 150 Coda (c. 150–183)
  \tempo "Più mosso" 4 = 144
  s2*24 |                         % c. 160 stretta
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinAUno = \fixed c' {
  a,16-.\p^\markup \italic "leggiero, sul G" a,16-. a,8-. fis8( e8) | % c. 1
  e16( d16 cis16 b,16) cis8-. a,8-. |                    % c. 2
  gis,16-. gis,16-. gis,8-. e8( d8) |               % c. 3
  cis16( b,16 cis16 d16) e8-. r8 |                      % c. 4
  a,16-. a,16-. fis8-. d16-. d16-. b8-. |            % c. 5
  fis16-. fis16-. dis'8->( cis'16 b16 a16 fis16) |        % c. 6
  a16-. a16-. a8-. f'8( e'8) |                       % c. 7   la promesa (Fa♮)
  d'16( cis'16 b16 a16) gis8-. r8 |                     % c. 8
  a16-.\mf a16-. a8-. fis'8( e'8) |                  % c. 9
  e'16( d'16 cis'16 b16) cis'8-. a8-. |                  % c. 10
  a16-. a16-. a8-. g'8( fis'8) |                     % c. 11
  fis'16( e'16 d'16 cis'16) d'8-. a'8-. |                % c. 12
  a'4->~ a'16( fis'16 e'16 d'16) |                        % c. 13
  cis'16( d'16 e'16 fis'16) e'8-. a'8-. |                % c. 14
  gis'16( fis'16 e'16 d'16) cis'8( b8) |                 % c. 15
  a16-. a16-. a8-. fis'8( e'8) |                     % c. 16  cadencia evitada
  d'16(\< e'16 fis'16 gis'16) a'8-. fis'8-. |            % c. 17
  b'4->( a'8) fis'8-. |                           % c. 18  cima de A1 (Si5)
  e'8-- a'8-- gis'16( fis'16 e'16 d'16) |               % c. 19
  cis'16(\f d'16 cis'16 b16) cis'4 |                    % c. 20  CAI en 3̂
}

violinTUno = \fixed c' {
  r8 cis''4->\sf( a'8) |                          % c. 21
  gis'16( fis'16 gis'16 a'16) gis'8-. b'8-. |            % c. 22
  r8 a'4->\sf( fis'8) |                           % c. 23
  fis'16( e'16 dis'16 e'16) fis'8-. cis''8-. |           % c. 24
  b'16-. b'16-. b'8-. gis'8( fis'8) |              % c. 25  liquidación de la célula del estribillo
  fis'16(\> e'16 dis'16 e'16) fis'8-. r8 |            % c. 26
  r8 e'16( dis'16 e'8-.) r8 |                     % c. 27
  r8. dis'16( e'8-.) r8 |                       % c. 28
  r4 b8-.\p r8 |                                % c. 29
  R2 |                                          % c. 30  cesura
}

violinB = \fixed c' {
  \key e \major
  b'8-.\mf b'4-> b'8-. |                          % c. 31  tema de B
  dis'8.( e'16) fis'8-. a'8-. |                    % c. 32
  gis'8-. gis'4-> gis'8-. |                       % c. 33
  b8.( cis'16) e'8-. a'8-. |                       % c. 34
  a'16( gis'16 fis'16 e'16) fis'8-. cis''8-. |           % c. 35
  cis''4->( ais'8) b'8 |                          % c. 36
  gis'16( a'16 b'16 gis'16) e'8-. gis'8-. |              % c. 37
  fis'16( gis'16 a'16 fis'16) dis'8-. b8-. |             % c. 38
  b16(\p e'16 gis'16 e'16) b16( e'16 gis'16 e'16) |             % c. 39  bariolaje con el Mi al aire
  b16( fis'16 a16 fis'16) b16( fis'16 a16 fis'16) |             % c. 40
  b16( e'16 gis'16 e'16) b16( e'16 gis'16 e'16) |               % c. 41
  a16( e'16 a16 e'16) a16( e'16 a16 e'16) |               % c. 42
  a16(\< b16 cis'16 dis'16) e'8-. cis'8-. |              % c. 43
  dis'16( e'16 fis'16 gis'16) a'8-. fis'8-. |            % c. 44
  gis'16( a'16 b'16 cis''16) b'16( a'16 gis'16 b'16) |            % c. 45  cima de B (Re♯6)
  cis''16( b'16 ais'16 gis'16) fis'8-.\f r8 |           % c. 46
  r2 |                                            % c. 47  falsa entrada (piano solo)
  r4 fis'16(\f gis'16 ais'16 b'16) |                  % c. 48
  a'16( gis'16 fis'16 e'16) cis''8-. a'8-. |             % c. 49
  fis'16( e'16 dis'16 cis'16) a'8-. fis'8-. |            % c. 50
  gis'16( a'16 b'16 cis''16) b'8-. gis'8-. |             % c. 51
  fis'16( gis'16 a'16 gis'16) fis'8( dis'8) |            % c. 52
  e'8-. gis'8-. e'4-> |                            % c. 53  CAP en Mi
  d''16( cis''16 b'16 a'16) gis'8-. e'8-. |              % c. 54  Re6: la 7.ª de V7 de La
}

violinRUno = \fixed c' {
  \key a \major
  cis''16( b'16 a'16 gis'16) fis'16( e'16 d'16 cis'16) |        % c. 55
  b16( cis'16 d'16 e'16) fis'16( gis'16 a'16 b'16) |            % c. 56
  cis''8-. a'8-. e'8-. cis'8-. |                     % c. 57
  b'16( cis''16 d''16 b'16) gis'8-. e'8-. |              % c. 58
  d''4~\> d''4~ |                                       % c. 59
  d''4 r4\p |                                     % c. 60
}

violinADos = \fixed c' {
  cis''4~\p^\markup \italic "dolce" cis''4 |              % c. 61  contracanto (el piano canta)
  b'8( a'8 cis''4) |                                 % c. 62
  b'4~ b'4 |                                           % c. 63
  a'8~( a'4 b'8) |                              % c. 64
  d''4( b'4) |                                          % c. 65
  b'4( a'4) |                                     % c. 66
  a'4( cis''4) |                                        % c. 67
  b'4~ b'4 |                                           % c. 68
  cis'16-.\mf cis'16-. cis'8-. a'8( gis'8) |         % c. 69  la célula sobre V65/vi
  gis'16( fis'16 eis'16 fis'16) a'8-. cis''8-. |         % c. 70
  b'8->( a'16 gis'16) eis'8-. gis'8-. |              % c. 71
  gis'4(\> eis'4) |                               % c. 72  se para en el Mi♯
}

violinC = \fixed c' {
  cis8(\p^\markup \italic "dolce, sul G" cis8 cis4 | % c. 73  X a doble valor, en menor
  a4 gis4) |                                       % c. 74
  fis8( gis8 a8 cis'8 |                              % c. 75
  fis'4\< d'8 e'8\!) |                             % c. 76
  cis'4(\> eis4\!) |                              % c. 77  SC: la promesa como sensible
  fis8( fis8 fis4 |                                % c. 78  la célula sobre Fa♯
  d'4 cis'8 b8) |                                  % c. 79
  ais8(\mf b8 cis'8 e'8 |                            % c. 80
  d'8 fis'8 e'8 cis'8) |                               % c. 81
  d'4( b8 gis8) |                                 % c. 82  viio43 (Mi♯ Sol♯ Si Re)
  a4(\> gis4) |                                   % c. 83
  eis4( fis4\p) |                                 % c. 84  CAP: Mi♯ → Fa♯
}

violinCDos = \fixed c' {
  \key d \major
  \tuplet 3/2 8 { a'16(\p^\markup \italic "leggiero" d''16 a'16 fis'16 a'16 d''16) a'16( d''16 a'16 fis'16 a'16 d''16) } | % c. 85
  \tuplet 3/2 8 { g'16( a'16 g'16 a'16 g'16 a'16) g'16( e'16 g'16 a'16 g'16 e'16) } |  % c. 86
  \tuplet 3/2 8 { a'16( d''16 a'16 fis'16 a'16 d''16) a'16( fis'16 d'16 fis'16 a'16 d''16) } |    % c. 87
  \tuplet 3/2 8 { g'16(\mp b'16 d''16 b'16 g'16 b'16) d''16( b'16 g'16 b'16 d''16 b'16) } |     % c. 88
  \tuplet 3/2 8 { a'16( cis''16 a'16 g'16 a'16 cis''16) a'16( g'16 e'16 g'16 a'16 cis''16) } |  % c. 89
  \tuplet 3/2 8 { d''16( a'16 fis'16 a'16 d''16 a'16) fis'16( a'16 d''16 a'16 fis'16 a'16) } |  % c. 90
  \tuplet 3/2 8 { d''16(\> a'16 f'16 a'16 d''16 a'16) f'16( a'16 d''16 a'16 f'16 a'16) } |      % c. 91  re menor
  \tuplet 3/2 8 { cis''16( a'16 g'16 a'16 cis''16 a'16) g'16( e'16 cis'16 e'16 g'16 bes'16\!) } | % c. 92  el Si♭: ♭9
}

violinDes = \fixed c' {
  \key a \major
  d'16-.\p^\markup \italic "canon con la m.d." d'16-. d'8-. bes'8( a'8) | % c. 93
  a'16( g'16 f'16 e'16) f'8-. d'8-. |                    % c. 94
  f'16-. f'16-. f'8-. d''8( cis''8) |                % c. 95
  cis''16( b'16 a'16 g'16) e'8-. ais'8-. |               % c. 96
  b'16-.\mp b'16-. b'8-. d'8( e'8) |                  % c. 97  si menor
  fis'16( e'16 d'16 cis'16) e'8-. cis'8-. |              % c. 98
  b16-. b16-. b8-. g'8( fis'8) |                     % c. 99
  e'16( fis'16 g'16 e'16) ais8-. cis'8-. |               % c. 100
  e'16-.\< e'16-. e'8-. b'8( a'8) |                  % c. 101 Monte
  a'16( b'16 cis''16 d''16) a'8-. fis'8-. |              % c. 102
  fis'16-. fis'16-. fis'8-. b'8( a'8) |              % c. 103
  gis'16( b'16 d''16 b'16) gis'8-. e'8-. |              % c. 104 pedal de Mi
  e'16-. e'16-. e'8-. cis''8( b'8) |                 % c. 105
  gis'16-. gis'16-. gis'8-. d''8( cis''8) |          % c. 106
  b'16-.\f b'16-. b'8-. cis''8->( b'8) |         % c. 107
  cis''16-. cis''16-. cis''8-. d''8->( cis''8) |     % c. 108
  d''16-. d''16-. d''8-. e''8->( d''8) |     % c. 109
  e'16(\< fis'16 gis'16 a'16 b'16 cis''16 d''16 e''16) |        % c. 110
  a'8-.\ff a'8-. a'4-> |                          % c. 111  X aumentada, en cuatro octavas
  f''4~-> f''4~ |                                      % c. 112  CLÍMAX: Fa6, ♭9 de V, sostenido tres compases
  f''4~ f''4~ |                                        % c. 113
  f''8~( f''4 e''8) |                                 % c. 114
  e''4( d''4) |                                  % c. 115
  d''4(\f b'4) |                                 % c. 116  bajada en octavas por el viio7 de C respelado
  gis'4(\mf f'4) |                               % c. 117
  d'4(\mp b4) |                                  % c. 118
  gis4(\p f4) |                                  % c. 119
  e4-> r4 |                                      % c. 120  el Fa baja a Mi
  R2\fermata |                                   % c. 121
}

violinATres = \fixed c' {
  a16-.\f^\markup \italic "brillante" a16-. a8-. fis'16( gis'16 fis'16 e'16) | % c. 122 ornamentado
  e'16( d'16 cis'16 ais16) b8-. fis8-. |                 % c. 123
  gis16-. gis16-. gis8-. e'16( fis'16 e'16 d'16) |        % c. 124
  cis'8\trill( b16 cis'16) e'8-. a'8-. |             % c. 125
  a16-. a16-. fis'8-. d'16-. d'16-. b'8-. |          % c. 126
  fis'16-. fis'16-. dis''8->( cis''16 b'16 a'16 fis'16) | % c. 127
  a16-. a16-. a8-. fis'8\trill( e'8) |                % c. 128 adornado, sin la promesa
  d'16( cis'16 b16 a16) gis8-. r8 |                     % c. 129
  a'16-.\mf a'16-. a'8-. d''8( cis''8) |             % c. 130 una 8.ª arriba, con 4.ª
  e''16( d''16 cis''16 b'16) cis''8-. a'8-. |            % c. 131
  cis''16( b'16 a'16 g'16) e'8-. a'8-. |                 % c. 132
  d''16( cis''16 b'16 a'16) b'8-. fis'8-. |              % c. 133
  b'4->( a'8) fis'8 |                             % c. 134
  e'8--\< a'8-- cis''8-- e''8-- |                    % c. 135
  d''16( cis''16 b'16 a'16) gis'8( b'8) |                % c. 136
  b'4~\f b'4 |                                % c. 137
}

violinCad = \fixed c' {
  a,16-.\f_\markup \italic "sul G" a,16-. a,8-. fis8( e8) | % c. 138 la célula en la cuerda Sol
  e16( d16 cis16 b,16) cis8-. a,8-. |                    % c. 139
  <gis, e>8(\p^\markup \italic "come una memoria" <gis, e>8 <gis, e>4 | % c. 140 el tema de C en la menor, en 6.as
  <e c'>4 <d b>4) |                               % c. 141
  <c a>8( <d b>8 <e c'>8 <gis e'>8 |                 % c. 142
  <c' a'>4 <a f'>4) |                             % c. 143
  f'8( e'8) r4\fermata |                          % c. 144 la promesa, como pregunta
  f'8(\pp e'8) r4\fermata |                       % c. 145
  b16(\p\< e'16 d'16 e'16) gis'16( e'16 b'16 e'16) |           % c. 146  bariolaje con el Mi al aire, por el V7
  d''16( e'16 gis'16 e'16) b'16(\f e'16 d''16 e'16) |           % c. 147
  e''16( e'16 d''16 e'16) b'16( e'16 gis'16 b'16) |          % c. 148
  b'4~\trill\fermata b'4 |                             % c. 149 trino en 2̂
}

violinCoda = \fixed c' {
  \key f \major
  r4 f'16-.\pp f'16-. f'8-. |                      % c. 150  imita al piano medio compás después, en Fa
  d''8( c''8\trill) c''16( bes'16 a'16 g'16) |          % c. 151
  a'8( g'8) g'16-. g'16-. g'8-. |                   % c. 152
  c''8( bes'8) a'16( g'16 a'16 bes'16) |                % c. 153
  bes'4( d''4) |                                 % c. 154  contracanto
  d''4~ d''4 |                                   % c. 155
  c''4( a'4) |                                   % c. 156
  c''8(\< a'8 f'8 dis'8) |                          % c. 157  alemana, en el 8.º compás
  e'4->( a'8 cis''8) |                            % c. 158  Fa → Mi
  b'16( cis''16 d''16 b'16) gis'8-. e'8-.\! |           % c. 159
  \key a \major
  e'8-.\f e'4-> e'8-. |                          % c. 160  stretta: el tema de B, en La, en el violín
  gis8.( a16) b8-. d'8-. |                        % c. 161
  cis'8-. cis'4-> cis'8-. |                      % c. 162
  e8.( fis16) a8-. d'8-. |                        % c. 163
  fis16( a16 b16 a16) fis16( a16 b16 a16) |                % c. 164  bariolaje con el La al aire
  a16( e'16 cis'16 e'16) a16( e'16 cis'16 e'16) |              % c. 165  bariolaje con el Mi al aire
  b'16( cis''16 d''16 b'16) gis'8-. e'8-. |             % c. 166
  d''16( cis''16 b'16 a'16) gis'8-. e'8-. |             % c. 167
  a16-.\p a16-. a8-. f'8( e'8) |                     % c. 168 la promesa, por última vez
  d'16( cis'16 b16 a16) gis8-. r8 |                     % c. 169
  a,16-.\f^\markup \italic "sul G" a,16-. a,8-. fis8( e8) | % c. 170 corregida: Fa♯
  e16( gis16 b16 e'16 gis'16 b'16 d''16 cis''16) |            % c. 171
  e''4~->\< e''4 |                                     % c. 172 5̂
  d''4~-> d''4 |                                        % c. 173 4̂
  cis''4~-> cis''4 |                                      % c. 174 3̂
  b'4~->\trill b'4 |                                   % c. 175 2̂
  a'4->\! r4 |                                      % c. 176 1̂
  fis'16( gis'16 a'16 b'16) a'8-. fis'8-. |              % c. 177
  gis'16( a'16 b'16 cis''16) d''8-. b'8-. |              % c. 178
  cis''16( b'16 a'16 gis'16) a'8-. e'8-. |               % c. 179
  d'16-.\ff d'16-. fis'8-. a'8-. d''8-. |              % c. 180
  <b gis'>8-> <e' d''>8-> r8 <e' b'>8 |            % c. 181
  <a e' cis''>4-> r4 |                            % c. 182
  <a, e a>4-> r4 |                                % c. 183
}

violin = {
  \global
  \violinAUno \violinTUno \violinB \violinRUno \violinADos \violinC
  \violinCDos \violinDes \violinATres \violinCad \violinCoda
}

% --- Piano: mano derecha ------------------------------------------------------
pianoDerAUno = \fixed c' {
  r4 r8 <cis' e'>8-. |                 % c. 1
  r4 r8 <a cis'>8-. |                     % c. 2
  r4 r8 <b e'>8-. |                   % c. 3
  R2 |                                % c. 4
  r4 r8 <a fis'>8-. |                     % c. 5
  r8 <fis a>8-. r8 <fis a>8-. |                     % c. 6
  r8 <a cis'>8-. r8 <a cis'>8-. |                   % c. 7
  r8 <gis b>8-. r4 |                                % c. 8
  r4 a,16-. a,16-. a,8-. |                          % c. 9   imita la cabeza
  fis8( e8) <a, e>8-. r8 |                        % c. 10
  r8 cis8-. a,16-. a,16-. a,8-. |                          % c. 11
  fis8( e8) <d fis>8-. r8 |                        % c. 12
  r8 <d fis>8-. <d fis>8-. r8 |                         % c. 13
  r8 <a, cis e>8-. r8 <a, cis e>8-. |               % c. 14
  r8 <b, e>8-. r8 <b, e>8-. |                       % c. 15
  r8 <a, e>8-. r8 <a, cis>8-. |                     % c. 16
  a4( fis4) |                                      % c. 17  contracanto que baja
  fis2 |                                     % c. 18
  <a, cis>8-. r8 <b, e>8-. r8 |                 % c. 19
  <a, cis e>4-> r4 |                              % c. 20
}

pianoDerTUno = \fixed c' {
  r8 <cis' e'>8-. r8 <cis' e'>8-. |                 % c. 21
  r8 <gis cis'>8-. r8 <gis cis'>8-. |               % c. 22
  r8 <a cis'>8-. r8 <a cis'>8-. |                   % c. 23
  r8 <cis' fis'>8-. r8 <cis' fis'>8-. |             % c. 24
  r8 <dis fis>8-. r8 <dis fis>8-. |                 % c. 25  acordes a contratiempo
  r8 <fis a>8-. r8 <fis a>8-. |                     % c. 26
  r8 <fis a>8-. r4 |                               % c. 27
  r8 <fis a>8-. r4 |                               % c. 28
  r8 <dis fis a>8-. r4 |                           % c. 29
  R2 |                                            % c. 30  cesura
}

pianoDerB = \fixed c' {
  \key e \major
  <gis, b, e>8-. q8-. q8-. q8-. |                   % c. 31  acordes repetidos en corcheas (por debajo del violín)
  <fis, b,>8-. q8-. q8-. q8-. |                     % c. 32
  <gis, b, e>8-. q8-. q8-. q8-. |                   % c. 33
  <a, cis e>8-. q8-. q8-. q8-. |                    % c. 34
  <a, cis fis>8-. q8-. q8-. q8-. |                  % c. 35
  <cis e fis>8-. q8-. q8-. q8-. |                   % c. 36
  <b, e>8-. q8-. q8-. q8-. |                        % c. 37
  <fis, b,>8-. q8-. q8-. q8-. |                     % c. 38
  b,8-. b,4-> b,8-. |                           % c. 39  el tema de B en el tenor, en octavas
  dis8.( e16) fis8-. a8-. | % c. 40
  gis8-. gis4-> gis8-. |                       % c. 41
  b,8.( cis16) e8-. a8-. |    % c. 42
  <fis a>2 |                               % c. 43
  <fis b>2 |                                      % c. 44
  <e gis>2 |                           % c. 45
  <cis' e'>4 r4 |                                 % c. 46
  e16-. e16-. e8-. cis'8( b8) |                      % c. 47  falsa entrada del estribillo, en Mi
  b16( a16 gis16 fis16) <cis' e'>8-. r8 |               % c. 48
  <a cis' e'>8-. r8 <a cis' e'>8-. r8 |           % c. 49
  <fis a cis'>8-. r8 <fis a cis'>8-. r8 |       % c. 50
  <gis b e'>8-. r8 <gis b e'>8-. r8 |             % c. 51
  <fis a b>8-. r8 <fis a b>8-. r8 |               % c. 52
  <gis b>4-> r4 |                              % c. 53
  r8 <gis b>8-. r8 <gis b>8-. |                     % c. 54
}

pianoDerRUno = \fixed c' {
  \key a \major
  <b e'>2 |                                       % c. 55
  <e gis>2 |                                       % c. 56
  <e a>2 |                                  % c. 57
  <b e'>2 |                                       % c. 58
  <gis b e'>2~ |                                      % c. 59
  <gis b e'>4 r4 |                                    % c. 60
}

pianoDerADos = \fixed c' {
  a16-. a16-. a8-. fis'8( e'8) |                     % c. 61  el piano canta el estribillo
  e'16( d'16 cis'16 b16) cis'8-. a8-. |                  % c. 62
  gis16-. gis16-. gis8-. e'8( d'8) |                 % c. 63
  cis'16( b16 cis'16 d'16) e'8-. r8 |                   % c. 64
  a,16-. a,16-. fis8-. d16-. d16-. b8-. |          % c. 65  reharmonizado: ii65
  fis16-. fis16-. dis'8->( cis'16 b16 a16 fis16) | % c. 66
  a16-. a16-. a8-. fis'8( e'8) |                       % c. 67  cabeza normal (sin la promesa)
  d'16( cis'16 b16 a16) gis8-. r8 |                     % c. 68
  r8 <gis b cis'>4 q8 |                           % c. 69
  r8 <a cis'>4 q8 |                               % c. 70
  r8 <b cis'>4 q8 |                               % c. 71
  <gis b>2 |                                      % c. 72
}

pianoDerC = \fixed c' {
  r4 a,4( |  % c. 73  contracanto
  cis2) |  % c. 74
  r4 r8 a,8( |  % c. 75
  b,4 cis4) |  % c. 76
  b,2 |  % c. 77
  a,2 |  % c. 78
  a,2 |                                   % c. 79
  cis2 |                                         % c. 80
  d2 |                                           % c. 81
  eis,2( |                                       % c. 82
  fis,4 gis,4 |                                  % c. 83
  a,2) |                                         % c. 84
}

pianoDerCDos = \fixed c' {
  \key d \major
  a,8( a,8 a,4 |                                   % c. 85  el piano canta (X aumentada, en Re)
  fis4 e4) |                                       % c. 86
  d8( e8 fis8 a8 |                                   % c. 87
  b4 a8 g8) |                                      % c. 88
  e4( a,4) |                                      % c. 89
  a,8( a,8 a,4 |                                   % c. 90
  f4 e4) |                                         % c. 91  Fa♮: re menor
  e8( g8 f8 cis8) |                                  % c. 92
}

pianoDerDes = \fixed c' {
  \key a \major
  r4 d16-. d16-. d8-. |                             % c. 93  canon a medio compás
  bes8( a8) a16( g16 f16 e16) |                          % c. 94
  f8-. d8-. f16-. f16-. f8-. |                       % c. 95
  d'8( cis'8) cis'16( b16 ais16 g16) |                     % c. 96
  fis8-. e8-. r8 <d fis>8-. |                      % c. 97
  r8 <cis fis>4 q8 |                              % c. 98
  r8 <d fis>4 q8 |                                % c. 99
  r8 <cis fis>4 q8 |                              % c. 100
  <e g>4 r4 |                                     % c. 101
  <d fis a>4 r4 |                                 % c. 102
  <fis a>4 r4 |                                   % c. 103
  r8 <e b>4 q8 |                                  % c. 104
  r8 <gis d'>4 q8 |                               % c. 105
  r8 <e b>4 q8 |                                  % c. 106
  r8 <gis d'>4 q8 |                               % c. 107
  r8 <a cis'>4 q8 |                                % c. 108
  r8 <gis b>4 q8 |                             % c. 109
  <e b>8-. r8 r4 |                           % c. 110
  <a, a>8-. q8-. q4-> |                           % c. 111  en octavas con el violín
  <f f'>16-> q16 q16 q16 q16-> q16 q16 q16 |                        % c. 112  octavas: el ♭9 contra el Mi del bajo
  <f f'>16-> q16 q16 q16 q16-> q16 q16 q16 |                        % c. 113
  <gis b>16 <d' f'>16 <gis b>16 <d' f'>16 <gis b>16 <d' f'>16 <gis b>16 <d' e'>16 | % c. 114  vuelve el trémolo de 7.ª disminuida
  <gis b>16 <b e'>16 <gis b>16 <b e'>16 <gis b>16 <b e'>16 <gis b>16 <b e'>16 | % c. 115
  <d d'>4( <b, b>4) |                            % c. 116
  <gis, gis>4( <f, f>4) |                        % c. 117
  R2 |                                           % c. 118
  R2 |                                           % c. 119
  <b, d>4-> r4 |                                 % c. 120
  R2\fermata |                                   % c. 121
}

pianoDerATres = \fixed c' {
  r8 <cis e>8-. r8 <cis e>8-. |                 % c. 122
  r8 <cis e>8-. r8 <b, d>8-. |                    % c. 123
  r8 <b, e>8-. r8 <b, e>8-. |                       % c. 124
  r8 <cis e>8-. r8 <cis e>8-. |                 % c. 125
  r8 <d fis>8-. r8 <d fis>8-. |                 % c. 126
  r8 <fis a>8-. r8 <fis a>8-. |                 % c. 127
  r8 <a cis'>8-. r8 <a cis'>8-. |                   % c. 128
  r8 <gis b>8-. r4 |                                % c. 129
  r8 <cis e>8-. r8 <cis e>8-. |                 % c. 130
  <e e'>16-. q16-. q8-. <a a'>16( <gis gis'>16 <a a'>8) |      % c. 131 la m.d. contesta la célula, en octavas
  r8 <e a>8-. r8 <e a>8-. |                  % c. 132
  r8 <a d'>8-. r8 <a d'>8-. |                       % c. 133
  r8 <b d'>8-. r8 <fis b>8-. |                      % c. 134
  <a cis'>4 <a cis' e'>4 |                     % c. 135
  <b e'>4 <b e'>4 |                               % c. 136
  <gis b e'>2 |                           % c. 137
}

pianoDerCad = {
  R2*11 |                                         % c. 138–148
  R2\fermata |                                    % c. 149
}

pianoDerCoda = \fixed c' {
  \key f \major
  f16-. f16-. f8-. d'8( c'8) |                      % c. 150  el piano canta el antecedente del estribillo en Fa, pp
  c'16( bes16 a16 g16) a8-. f8-. |                      % c. 151
  e16-. e16-. e8-. c'8( bes8) |                     % c. 152
  a16( g16 a16 bes16) c'8-. r8 |                       % c. 153
  f16-. f16-. d'8-. bes16-. bes16-. g'8-. |          % c. 154
  d'16-. d'16-. b'8->( a'16 g'16 f'16 d'16) |            % c. 155
  f16-. f16-. f8-. d'8( c'8) |                      % c. 156
  <f a c'>4 <f a c'>4 |                          % c. 157  sexta alemana (el Re♯, en el violín)
  <a cis'>4 <a cis' e'>4 |                       % c. 158
  <b e'>4 <b e'>8-. r8 |                         % c. 159
  \key a \major
  \clef bass <cis, cis>16-. q16-. <a, a>16( <gis, gis>16) <cis, cis>16-. q16-. <a, a>16( <gis, gis>16) | % c. 160  la célula comprimida, en octavas
  <e,, e,>16-. q16-. <cis, cis>16( <b,, b,>16) <e,, e,>16-. q16-. <cis, cis>16( <b,, b,>16) | % c. 161
  <a,, a,>16-. q16-. <fis, fis>16( <e, e>16) <a,, a,>16-. q16-. <fis, fis>16( <e, e>16) | % c. 162
  <d,, d,>16-. q16-. <b,, b,>16( <a,, a,>16) <d,, d,>16-. q16-. <b,, b,>16( <a,, a,>16) | % c. 163
  <fis,, fis,>16-. q16-. <dis, dis>16( <cis, cis>16) <fis,, fis,>16-. q16-. <dis, dis>16( <e, e>16) | % c. 164
  <e,, e,>16-. q16-. <cis, cis>16( <b,, b,>16) <e,, e,>16-. q16-. <cis, cis>16( <b,, b,>16) | % c. 165
  \clef treble <e, e>16-. q16-. <cis cis'>16( <b, b>16) <e, e>16-. q16-. <cis cis'>16( <b, b>16) | % c. 166
  <e, e>16-. q16-. <cis cis'>16( <b, b>16) <e, e>8-. r8 | % c. 167
  r8 <d f>8-. r8 <d f>8-. |                         % c. 168
  r8 <b, e>8-. r4 |                                % c. 169
  r2 |                        % c. 170 diálogo: la célula, con Fa♯
  r2 |                       % c. 171
  a16( cis'16 e'16 a'16 e'16 cis'16 a16 cis'16) |               % c. 172
  a16( d'16 fis'16 a'16 fis'16 d'16 a16 d'16) |                 % c. 173
  e16( a16 cis'16 e'16 cis'16 a16 e16 a16) |                    % c. 174
  gis16( b16 d'16 e'16 d'16 b16 gis16 b16) |                    % c. 175
  <a cis' e'>4-> r4 |                          % c. 176
  <fis a d'>8-> r8 <fis a d'>8-> r8 |             % c. 177 martillos
  <e b e'>8-> r8 <e b e'>8-> r8 |                 % c. 178
  <e a cis'>8-> r8 <e a cis'>8-> r8 |             % c. 179
  <fis a>8-> r8 <fis a d'>8-> r8 |             % c. 180
  <e b e'>8-> <e b e'>8-> r8 <e b e'>8 |           % c. 181
  <e a cis' e'>4-> r4 |                          % c. 182
  <a cis' e' a'>4-> r4 |                          % c. 183
}

pianoDer = {
  \clef treble \global
  \pianoDerAUno \pianoDerTUno \pianoDerB \pianoDerRUno \pianoDerADos \pianoDerC
  \pianoDerCDos \pianoDerDes \pianoDerATres \pianoDerCad \pianoDerCoda
}

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAUno = \fixed c {
  a,8-. r8 e,8-. r8 |                             % c. 1
  e,8-. r8 e,8-. r8 |                           % c. 2
  e,4-. r4 |                                      % c. 3
  e,8-. r8 e,8-. e,8-. |                        % c. 4
  d4-. r8 d8-. |                                  % c. 5
  b,8-. r8 d8-. r8 |                            % c. 6
  d8-. r8 d8-. r8 |                               % c. 7
  d4-. r4 |                                      % c. 8
  a,4 cis4 |                                      % c. 9   bajo de lamento: La–Sol♯–Sol–Fa♯–Mi
  a,4 a,4 |                                     % c. 10
  a,2 |                                      % c. 11
  a,2 |                                         % c. 12
  fis,4 b,4 |                                           % c. 13  ii43: el lamento llega a Fa♯ (sin Fa♮)
  fis,4 e4 |                                        % c. 14
  fis,8 b,8 e8 d8 |                                 % c. 15
  fis,4 fis,4 |                                       % c. 16
  d4 fis4 |                                       % c. 17
  d2 |                                          % c. 18
  e4 d4 |                                        % c. 19
  a,8-> e,8 d4 |                                % c. 20
}

pianoIzqTUno = \fixed c {
  <a, a>16-. q16-. q8-. <fis fis'>8( <e e'>8) |      % c. 21  la célula en octavas
  <a, a>4 r8 <a, a>8-. |                  % c. 22
  <a, a>16-. q16-. q8-. <d d'>8( <cis cis'>8) |  % c. 23
  <a, a>4 r8 <a, a>8-. |                  % c. 24
  b,2 |                                          % c. 25  pedal de Si en blancas
  b,2 |                                          % c. 26
  b,2 |                                          % c. 27
  b,2 |                                          % c. 28
  b,,2 |                                          % c. 29
  R2 |                                            % c. 30  cesura
}

pianoIzqB = \fixed c {
  \key e \major
  b,,4 b,4 |                                       % c. 31  sube por grados
  b,,4 b,,4 |                                     % c. 32
  gis,4 e4 |                                      % c. 33
  gis,4 gis,4 |                                      % c. 34
  gis,4 gis,4 |                                      % c. 35
  gis,4 fis4 |                          % c. 36
  b,4 b,,4 |                                      % c. 37
  b,,4 r4 |                                       % c. 38
  b,,2 |                                           % c. 39
  b,,2 |                                         % c. 40
  gis,2 |                                         % c. 41
  gis,2 |                                           % c. 42
  gis,4 gis,4 |                                     % c. 43
  b,4 gis,4 |                                      % c. 44
  gis,4 b,4 |                                     % c. 45
  gis,4 fis4 |                                    % c. 46
  r2 |                                            % c. 47
  gis,4 fis,4 |                                   % c. 48
  a,8-. r8 a,8-. r8 |                             % c. 49
  a,8-. r8 a,8-. r8 |                             % c. 50
  a,8-. r8 a,8-. r8 |                             % c. 51
  a,8-. r8 a,8-. r8 |                           % c. 52
  e,4-> e4 |                                      % c. 53
  e,8-. r8 e8-. r8 |                              % c. 54
}

pianoIzqRUno = \fixed c {
  \key a \major
  e,16-. e,16-. e,8-. cis8( b,8) | % c. 55  la célula en el tenor, sobre el pedal
  e,4 r8 e,8 |                                    % c. 56
  e,16-. e,16-. e,8-. cis8( b,8) | % c. 57
  e,4 r4 |                                        % c. 58
  e,2~ |                                          % c. 59
  e,4 r4 |                                        % c. 60
}

pianoIzqADos = \fixed c {
  a,8( cis8 e8 cis8) |                               % c. 61  bajo que camina
  a,8( a,8 a,8 e8) |                             % c. 62
  a,8( a,8 a,8 a,8) |                                  % c. 63
  a,8( a,8 a8 a,8) |                                  % c. 64
  d8( a,8 d8 a,8) |                                  % c. 65
  a,8( fis8 b8 fis8) |                               % c. 66
  a,8( a,8 cis'8 a,8) |                                 % c. 67
  a,8( b,8 e8) r8 |                                 % c. 68
  eis,8( gis,8 cis8 gis,8) |                         % c. 69  Mi♯: la promesa, en el bajo
  eis,8( eis,8 cis8 eis,8) |                             % c. 70
  eis,8( eis,8 gis8 eis,8) |                             % c. 71
  cis4 eis,4 |                                    % c. 72
}

pianoIzqC = \fixed c {
  \tuplet 3/2 { fis,8( cis8 fis8) } \tuplet 3/2 { cis8( a,8 cis8) } |  % c. 73  arpegios en tresillos
  \tuplet 3/2 { fis,8( cis8 eis8) } \tuplet 3/2 { cis8( fis,8 cis8) } |  % c. 74
  \tuplet 3/2 { fis,8( cis8 a8) } \tuplet 3/2 { fis8( cis8 fis,8) } |     % c. 75
  \tuplet 3/2 { fis,8( fis8 fis,8) } \tuplet 3/2 { fis8( fis,8 fis,8) } |  % c. 76
  \tuplet 3/2 { cis8( gis,8 cis8) } \tuplet 3/2 { gis8( cis8 gis,8) } |  % c. 77
  \tuplet 3/2 { gis,8( cis8 fis8) } \tuplet 3/2 { cis8( gis,8 gis,8) } |  % c. 78
  \tuplet 3/2 { gis,8( gis,8 fis8) } \tuplet 3/2 { cis8( gis,8 gis,8) } |       % c. 79
  \tuplet 3/2 { gis,8( cis8 e8) } \tuplet 3/2 { fis8( e8 cis8) } |      % c. 80
  \tuplet 3/2 { b,,8( fis,8 b,8) } \tuplet 3/2 { d8( b,8 fis,8) } |     % c. 81
  \tuplet 3/2 { b,,8( b,,8 gis8) } \tuplet 3/2 { b8( gis8 b,,8) } |          % c. 82
  \tuplet 3/2 { b,,8( b,,8 a8) } \tuplet 3/2 { b,,8( b,,8 b8) } |       % c. 83
  b,,4 r4 |  % c. 84
}

pianoIzqCDos = \fixed c {
  \key d \major
  d,8( a,8 fis8 a,8) |                               % c. 85  arpegios de corchea
  d,8( a,8 e8 a,8) |                               % c. 86
  d,8( d,8 a,8 d8) |                               % c. 87
  d,8( d8 g8 d8) |                                   % c. 88
  a,8( e8 g8 e8) |                                 % c. 89
  a,8( a,8 d8 fis8) |                                % c. 90
  a,8( a,8 d8 f8) |                                  % c. 91
  a,4 a,4 |                                   % c. 92
}

pianoIzqDes = \fixed c {
  \key a \major
  d8 e8 f8 d8 |                                      % c. 93  corcheas que caminan
  d8 d8 a8 d8 |                                    % c. 94
  d8 d8 d8 f8 |                                     % c. 95
  d8 e8 a8 e8 |                                     % c. 96
  b,4 fis,4 |                                     % c. 97
  fis,4 r8 fis,8 |                                % c. 98
  fis,4 fis,4 |                                        % c. 99
  fis,4 cis4 |                                    % c. 100
  cis4 e16-. e16-. e8-. |                           % c. 101 Monte: la m.i. contesta la cabeza
  cis4 cis16-. cis16-. cis8-. |                       % c. 102
  cis4 cis16-. cis16-. cis8-. |                     % c. 103
  e4 cis4 |                                        % c. 104
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 105 trémolo medido sobre el pedal de Mi
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 106
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 107
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 108
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 109
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                 % c. 110
  <e,, e,>4-> q4-> |                              % c. 111  Mi1/Mi2 en negras marcadas
  <e,, e,>4-> q4-> |                              % c. 112
  <e,, e,>4-> q4-> |                              % c. 113
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                % c. 114  vuelve el trémolo del pedal
  e,,16 e,16 e,,16 e,16 e,,16 e,16 e,,16 e,16 |                % c. 115
  <e,, e,>4 q4 |                                  % c. 116
  <e,, e,>4 q4 |                                  % c. 117
  <e,, e,>4( <e,, e,>4) |                          % c. 118  la bajada pasa al bajo
  <e,, e,>4( <e,, e,>4) |                    % c. 119  el Fa baja a Mi en el bajo
  <e,, e,>4-> r4 |                               % c. 120
  R2\fermata |                                   % c. 121
}

pianoIzqATres = \fixed c {
  <a, e a>8-.\arpeggio r8 <a, e a>8-.\arpeggio r8 |   % c. 122 bajo de jenízaros
  <a, cis e>8-.\arpeggio r8 <d fis>8-.\arpeggio r8 | % c. 123
  <a, e>8-.\arpeggio r8 <a, e>8-.\arpeggio r8 |        % c. 124
  <a, e a>8-.\arpeggio r8 <a, e a>4\arpeggio |         % c. 125
  <a, a>8-.\arpeggio r8 <a, fis a>8-.\arpeggio r8 |      % c. 126
  <a, fis a>8-.\arpeggio r8 <a, fis a>8-.\arpeggio r8 | % c. 127
  <a, a, cis>8-.\arpeggio r8 <a, a, cis>8-.\arpeggio r8 | % c. 128
  <e, b, e>4\arpeggio r4 |                            % c. 129
  <e, e e>8-.\arpeggio r8 <e, e e>8-.\arpeggio r8 |   % c. 130
  e,8-. r8 e,4-. |                                  % c. 131
  e,8-. r8 <e, cis>8-. r8 |                           % c. 132
  fis,8-. r8 <fis, d>8-. r8 |                         % c. 133
  fis,8-. r8 <fis, b>8-. r8 |                               % c. 134
  fis,8( fis,8 cis8 e8) |                                    % c. 135
  <fis, b, d>8-. r8 <fis, b, d>8-. r8 |                   % c. 136
  <e, e>2 |                                   % c. 137
}

pianoIzqCad = {
  R2*11 |                                         % c. 138–148
  R2\fermata |                                    % c. 149
}

pianoIzqCoda = \fixed c {
  \key f \major
  <f, a, c>2 |                                   % c. 150  Fa mayor (♭VI)
  <f, bes, c>4 <f, a, c>4 |                      % c. 151
  <f, c>2 |                                    % c. 152
  <a, c f>2 |                                    % c. 153
  <a, d f>2 |                                  % c. 154
  <a, d f>2 |                                   % c. 155
  <a, f a>2 |                                   % c. 156
  f,2 |                                          % c. 157  alemana
  f,2 |                                          % c. 158  Fa → Mi
  f,4 b,8 r8 |                                   % c. 159
  \key a \major
  f,4-> r4 |                                    % c. 160  bajo en la parte fuerte
  b,,4-> r4 |                                    % c. 161
  b,,4-> r4 |                                   % c. 162
  b,,4-> r4 |                                     % c. 163
  b,,4-> r4 |                                    % c. 164
  <e,, e,>4-> r4 |                               % c. 165
  <e,, e,>4-> r4 |                               % c. 166
  <e,, e,>4-> r4 |                               % c. 167
  <e,, e,>4 r4 |                                    % c. 168
  e,4 r4 |                                        % c. 169
  <e, e>4 <a, a>16-. q16-. q8-. |                                    % c. 170
  <e, e>8-. <fis fis'>8( <e e'>4) |                                        % c. 171
  <e, e>8 q8 q8 q8 |                               % c. 172 octavas bajo el descenso 5–4–3–2–1
  <d, d>8 q8 q8 q8 |                                 % c. 173
  <d, d>8 q8 q8 q8 |                                 % c. 174
  <d, d>8 q8 q8 q8 |                                 % c. 175
  <d, d>4-> r4 |                                % c. 176
  <fis, fis>8-> r8 <fis, fis>8-> r8 |                     % c. 177
  <fis, fis>8-> r8 <fis, fis>8-> r8 |                     % c. 178
  <fis, fis>8-> r8 <fis, fis>8-> r8 |                 % c. 179
  <fis, fis>8-> r8 <fis, fis>8-> r8 |                     % c. 180
  <e, e>8-> <e, e>8-> r8 <e, e>8 |                 % c. 181
  <e, e>4-> r4 |                                % c. 182
  <e, e>4-> r4 |                                % c. 183
}

pianoIzq = {
  \clef bass \global
  \pianoIzqAUno \pianoIzqTUno \pianoIzqB \pianoIzqRUno \pianoIzqADos \pianoIzqC
  \pianoIzqCDos \pianoIzqDes \pianoIzqATres \pianoIzqCad \pianoIzqCoda
}

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2\p s2*7 | s2\mf s2*7 | s2\< s2*2 | s2\f |                       % c. 1–20   A1
  s2\f s2*4 | s2\> s2*2 | s2\p | s2 |                               % c. 21–30  T1
  s2\mf s2*7 | s2\p s2*3 | s2\< s2*2 | s2\f | s2\p s2 | s2\f s2*5 | % c. 31–54  B
  s2\f s2*3 | s2\> s2\p |                                           % c. 55–60  R1
  s2\p s2*7 | s2\mf s2*2 | s2\> |                                   % c. 61–72  A2
  s2\p s2*2 | s2\mf | s2\p s2*3 | s2\mf s2*2 | s2\p |               % c. 73–84  C
  s2\p s2*3 | s2\mp s2*2 | s2\> |                                   % c. 85–92  C2
  s2\p s2*3 | s2\mp s2*3 | s2\< s2*5 | s2\f s2*2 | s2\< |           % c. 93–110 Des
  s2\ff s2*4 | s2\f | s2\mf | s2\mp | s2\p | s2 s2 |                % c. 111–121
  s2\f s2*7 | s2\mf s2*4 | s2\< s2 | s2\f |                         % c. 122–137 A3
  s2*12 |                                                           % c. 138–149 Cad
  s2\pp s2*6 | s2\< s2*2 |                                          % c. 150–159 Coda (Fa)
  s2\f s2*7 |                                                       % c. 160–167 stretta
  s2\p s2 | s2\f s2 |                                               % c. 168–171
  s2\< s2*3 | s2\! s2*3 |                                           % c. 172–179
  s2\ff s2*3 |                                                      % c. 180–183 martillos
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2*72 |                                                           % c. 1–72
  s2\sustainOn                                                      % c. 73
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 74–77
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 78–81
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 82–85
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 86–89
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 90–92
  s2\sustainOff                                                     % c. 93
  s2*28 |                                                           % c. 94–121
  s2*28 |                                                           % c. 122–149
  s2\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn
  s2\sustainOff\sustainOn |                                         % c. 150–159
  s2\sustainOff s2*11 |                                             % c. 160–171
  s2\sustainOn s2\sustainOff\sustainOn s2\sustainOff\sustainOn
  s2\sustainOff\sustainOn |                                         % c. 172–175
  s2\sustainOff s2*7 |                                              % c. 176–183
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
