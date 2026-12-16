\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Gabriel Fauré, Berceuse op. 16, para violín y piano
% Fuente: primera edición, J. Hamelle, París (J. 1596 H.), IMSLP #689056, dominio público.
% Los números de compás son los que añadió quien subió el escaneo a IMSLP.
%
% Transcripción para H7 (obra de referencia en la escucha a ciegas).
% - Notas, ritmos, alteraciones, ligaduras, dinámicas y agógica: los de la fuente.
% - La fuente no da metrónomo: se usa Allegretto moderato, negra con puntillo = 58
%   (negra = 87), oculto en la partitura.
% - La fuente no da matiz inicial al piano (solo «dolcissimo sempre»): se pone un p oculto
%   para el MIDI. No hay pedal escrito, así que no se añade.
% - Sin repeticiones en la fuente. El ossia «ad libitum» de los cc. 108–111 (violín en armónicos)
%   no se transcribe: se toma el pentagrama principal.
% ============================================================================

\header {
  title = "Berceuse"
  subtitle = "pour violon et piano"
  composer = "Gabriel Fauré"
  opus = "Op. 16"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 6/8
}

% --- Marcas comunes: tempo, agógica, barras -----------------------------------
marcas = {
  \set Score.tempoHideNote = ##t
  \tempo "Allegretto moderato" 4 = 87
  s2.*59 |                                         % c. 1
  s4. \tempoOculto 81 s4 \tempoOculto 77 s8 |      % c. 60  poco rit.
  \tempoOculto 74 s4. \tempoOculto 70 s4. |        % c. 61
  \tempoOculto 87 s2.*25 |                         % c. 62  a tempo
  s2.*18 |                                         % c. 87
  \tempoOculto 83 s4 \tempoOculto 79 s4 \tempoOculto 75 s4 | % c. 105  poco rit.
  \tempoOculto 87 s2.*5 |                          % c. 106  a tempo
  s2. \bar "|." |                                % c. 111
}

% --- Violín -------------------------------------------------------------------
violinA = \fixed c' {
  R2.*2^\markup \italic "con sordina" |            % c. 1
  a4.\pp( g4 b8) |                                 % c. 3
  d'8( a4~ a8) b g |                               % c. 4
  b8( a fis e d b,) |                              % c. 5
  d8( a,4~ a,4.) |                                 % c. 6
  a4.( g4 b8) |                                    % c. 7
  d'8( a4~ a8) b g |                               % c. 8
  b8( a fis e d b,) |                              % c. 9
  d8( a,4~ a,4 cis8) |                             % c. 10
  cis'4.(\< b4 d'8)\! |                            % c. 11
  fis'8( cis'4~ cis'8 d' b) |                      % c. 12
  d'8(\> cis' a gis fis d)\! |                     % c. 13
  fis8( cis4~ cis4.) |                             % c. 14
  cis'4.(\< b8 d' fis')\! |                        % c. 15
  a'8\mf( e'4~ e'8) fis' dis' |                    % c. 16
  fis'8( e' cis' b a fis) |                        % c. 17
  a8( gis4~ gis8 a fis) |                          % c. 18
  a8( gis e cis b, a,) |                           % c. 19
  fis4.\>( d'4.\pp~ |                             % c. 20
  d'4 d'8 cis'4 b8) |                              % c. 21
  a2.~ |                                           % c. 22
  a4.~ a8 r8 r8 |                                  % c. 23
  r8 a,8\f( b, d cis d) |                          % c. 24
  fis8( e b, d cis d) |                            % c. 25
  fis4.( e4.~ |                                    % c. 26
  e2.) |                                           % c. 27
  r8 a,8\ppp( b, d cis d |                         % c. 28
  fis8 e b, d cis d) |                              % c. 29
  fis4.( e4.~ |                                    % c. 30
  e2.) |                                           % c. 31
  r8 ais,8( b,) d(\cresc cis d) |                  % c. 32
  fis8( d e) g( fis ais) |                         % c. 33
  cis'4.\!_\markup \italic "espressivo" b4( fis8) | % c. 34
  a4( g8) fis4( b,8) |                             % c. 35
  c4. d4( e8) |                                    % c. 36
  fis4.~ fis4 fis8 |                               % c. 37
  gis4.\< a4( b8) |                                % c. 38
  cis'4\!( dis'8 eis'4 fis'8) |                    % c. 39
  a4.\>( gis4.)\! |                                % c. 40
  fis4.~ fis4 fis'8 |                              % c. 41
  cis''4._\markup \italic "dolce" b'4( fis'8) |    % c. 42
  a'4( g'8) fis'4( b8) |                           % c. 43
  c'4. d'4( e'8) |                                 % c. 44
  fis'4.~ fis'4 fis'8 |                            % c. 45
  gis'4.\< a'4( b'8) |                             % c. 46
  cis''4( dis''8) eis''4( fis''8)\! |                % c. 47
  a'4.\>( gis'4.)\! |                              % c. 48
  fis'4.~ fis'4 fis8\p-\tweak minimum-length #4 \<( |                        % c. 49
  c'4.~\! c'4\> b8) |                              % c. 50
  a4( g8)\! fis4 fis8-\tweak minimum-length #4 \<( |                         % c. 51
  c'4.->~\! c'4\> b8) |                            % c. 52
  a4( g8)\! fis4 fis8( |                           % c. 53
  d'4. cis'4 b8) |                                 % c. 54
  a4( fis8 d4 e8) |                                % c. 55
  e2.\pp_\markup \italic "sempre" ( |              % c. 56
  fis4.~ fis8 d e) |                               % c. 57
  fis2.~( |                                        % c. 58
  fis4.~ fis8 fis g) |                             % c. 59
  a2.~_\markup \italic "poco rit." |               % c. 60
  a2. |                                            % c. 61
  a4.^\markup \italic "a tempo" ( g4 b8) |         % c. 62
  d'8( a4~ a8) b g |                               % c. 63
  b8( a fis e d b,) |                              % c. 64
  d8( a,4~ a,4.) |                                 % c. 65
  a4.( g4 b8) |                                    % c. 66
  d'8( a4~ a8) b g |                               % c. 67
  b8( a fis e d b,) |                              % c. 68
  d8( a,4~ a,4\< cis8) |                           % c. 69
  cis'4.( b4\! d'8) |                              % c. 70
  fis'8( cis'4~ cis'8 d' b) |                      % c. 71
  d'8(\> cis' a gis fis d)\! |                     % c. 72
  fis8( cis4~ cis4.) |                             % c. 73
  cis'4.(\< b8 d' fis')\! |                        % c. 74
  a'8\mf( e'4~ e'8) fis' dis' |                    % c. 75
  fis'8( e' cis' b a fis) |                        % c. 76
  a8( gis4~ gis8 a fis) |                          % c. 77
  a8( gis e cis b, a,) |                           % c. 78
  fis4.\>( d'4.\pp~ |                              % c. 79
  d'4 d'8 cis'4 b8) |                              % c. 80
  a2. |                                            % c. 81
  a4._\markup \italic "sempre dolce" g4( b8) |     % c. 82
  d'8( a4~ a8) b g |                               % c. 83
  b8( a fis e c e) |                               % c. 84
  g8( fis4~ fis8) g e |                            % c. 85
  g8( fis d e g b |                                % c. 86
  e'4. c'4.) |                                     % c. 87
  b2.(\< |                                         % c. 88
  b8)\! e'(\> d' cis' b) a\! |                     % c. 89
  b2.(\< |                                         % c. 90
  b8)\! e'(\> d' cis' b) a\! |                     % c. 91
  fis'4.( d'4.) |                                  % c. 92
  b4. g4. |                                        % c. 93
  fis4.( a4.~ |                                    % c. 94
  a4 g8 fis4 e8) |                                 % c. 95
  d8\p_\markup \italic "sempre" d( e g fis g |     % c. 96
  b8 a b d' cis' d') |                             % c. 97
  fis'2.~ |                                        % c. 98
  fis'2.( |                                        % c. 99
  fis'8) dis\pp( e gis fis ais |                   % c. 100
  cis'8 b cis' e' cisis' dis') |                   % c. 101
  fis'2.~ |                                        % c. 102
  fis'2.( |                                        % c. 103
  fis'8) fis( g b a cis' |                         % c. 104
  e'8_\markup \italic "poco rit." d' e' g' eis' fis') | % c. 105
  a'2.\pp~^\markup \italic "a tempo" |             % c. 106
  a'2. |                                           % c. 107
  d''2.~ |                                         % c. 108
  d''2.~ |                                         % c. 109
  d''2.~ |                                         % c. 110
  d''4.~ d''8 r8 r8 |                              % c. 111
}

violin = { \global \violinA }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerA = \fixed c' {
  r8 <d fis a>( a,) r8 s4 |                        % c. 1
  r8 <d fis a>( a,) r8 s4 |                        % c. 2
  r8 <d fis a>( a,) r8 s4 |                        % c. 3
  r8 <d fis a>( a,) r8 s4 |                        % c. 4
  r8 <d fis a>( a,) r8 s4 |                        % c. 5
  r8 <d fis a>( a,) r8 s4 |                        % c. 6
  r8 <d fis a>( a,) r8 s4 |                        % c. 7
  r8 <d fis a>( a,) r8 s4 |                        % c. 8
  r8 <d fis a>( a,) r8 s4 |                        % c. 9
  r8 <d fis a>( a,) r8 <a, cis eis>8 s8 |          % c. 10
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 11
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 12
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 13
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 14
  r8 <cis fis a>( a,) r8 <fis a>( b,) |            % c. 15
  r8 <e a>( a,) r8 <dis a>( a,) |                  % c. 16
  r8 <e a>( a,) r8 <fis a>( bis,) |                % c. 17
  r8 <cis gis>( gis,) r8 <fis a>( bis,) |          % c. 18
  r8 <cis gis>( gis,) r8 cis( fis) |                 % c. 19
  r8 d8( a,) << { eis4. } \\ { s8 d( a,) } >> |      % c. 20
  << { fis4. gis4. } \\ { s8 d( a,) s8 e( d) } >> | % c. 21
  r8 <cis e a>( a,) r8 <d e>( b,) |                % c. 22
  r8 <cis e a>( a,) r8 <d e>( b,) |                % c. 23
  r8 <cis e a>4 r4 r8 |                            % c. 24
  R2. |                                            % c. 25
  r8 <cis fis a>( a,) r8 <d e>( b,) |              % c. 26
  r8 <cis fis a>( a,) r8 <d e>( b,) |              % c. 27
  r8 <cis e a>4 r4 r8 |                            % c. 28
  R2. |                                            % c. 29
  r8 <d fis ais>( ais,) r8 <a, e fis>8 s8 |        % c. 30
  r8 <d fis ais>( ais,) r8 <a, e fis>8 s8 |        % c. 31
  r8 <cis e ais>4 r4 r8 |                          % c. 32
  R2. |                                            % c. 33
  r8 <cis fis>( cis') r8 <fis b>( b,) |            % c. 34
  r8 <b, e>( b) r8 <fis b>( b,) |                  % c. 35
  r8 c( <e g>) r8 b,( <e g>) |                     % c. 36
  r8 ais,( <e fis>) r8 b,( fis) |                  % c. 37
  r8 b,( <fis gis>) r8 <fis a>( cis) |             % c. 38
  r8 <cis eis>( gis,) r8 cis8 s8 |                 % c. 39
  r8 s8 dis8 r8 b,8( eis) |                        % c. 40
  r8 a,( fis) r8 <ais, cis>( fis) |                % c. 41
  r8 <cis fis>( cis') r8 <fis b>( b,) |            % c. 42
  r8 <b, e>( b) r8 <fis b>( b,) |                  % c. 43
  r8 c( <e g>) r8 b,( <e g>) |                     % c. 44
  r8 ais,( <e fis>) r8 b,( fis) |                  % c. 45
  r8 b,( <fis gis>) r8 <fis a>( cis) |             % c. 46
  r8 <cis eis>( gis,) r8 cis8 s8 |                 % c. 47
  << { dis4.( eis4.) } \\ { s8 a,8 s8 s8 cis( b,) } >> | % c. 48
  r8 a,( fis) r8 <fis a>( a,) |                    % c. 49
  r8 c( <fis a>) r8 <fis a>( b,) |                 % c. 50
  r8 b,( <e g>) r8 <e fis>( cis) |                 % c. 51
  r8 c( <fis a>) r8 <fis a>( b,) |                 % c. 52
  r8 b,( <e g>) r8 cis( <e fis>) |                 % c. 53
  r8 d( fis) r8 <e g>( a,) |                       % c. 54
  r8 <d fis>( a,) r8 b,( d) |                      % c. 55
  r8 d( fis) r8 fis( d) |                          % c. 56
  r8 d( fis) r4 r8 |                               % c. 57
  r8 d( fis) r8 fis( d) |                          % c. 58
  r8 d( fis) r4 r8 |                               % c. 59
  r8 g( a) r8 a( g) |                              % c. 60
  << { s8 g( a) s8 g( a) } \\ { b,4. cis } >> |    % c. 61
  r8^\markup \italic "a tempo" <d fis a>( a,) r8 s4 | % c. 62
  r8 <d fis a>( a,) r8 s4 |                        % c. 63
  r8 <d fis a>( a,) r8 s4 |                        % c. 64
  r8 <d fis a>( a,) r8 s4 |                        % c. 65
  r8 <d fis a>( a,) r8 s4 |                        % c. 66
  r8 <d fis a>( a,) r8 s4 |                        % c. 67
  r8 <d fis a>( a,) r8 s4 |                        % c. 68
  r8 <d fis a>( a,) r8 <a, cis eis>8 s8 |          % c. 69
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 70
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 71
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 72
  r8 <cis fis a>( a,) r8 <b, d fis>( gis,) |       % c. 73
  r8 <cis fis a>( a,) r8 <fis a>( b,) |            % c. 74
  r8 <e a>( a,) r8 <dis a>( a,) |                  % c. 75
  r8 <e a>( a,) r8 <fis a>( bis,) |                % c. 76
  r8 <cis gis>( gis,) r8 <fis a>( bis,) |          % c. 77
  r8 <cis gis>( gis,) r8 cis( fis) |                 % c. 78
  r8 d8( a,) << { eis4. } \\ { s8 d( a,) } >> |      % c. 79
  << { fis4. gis4. } \\ { s8 d( a,) s8 e( d) } >> | % c. 80
  r8 <a, cis e>( a) r8 <cis e a>( a,) |            % c. 81
  r8 <a, c d>( a) r8 <cis d g>( g,) |              % c. 82
  r8 <c d>( a) r8 <cis e g>( g,) |                 % c. 83
  r8 <c d>( a) r8 <cis e g>( g,) |                 % c. 84
  r8 <c d>( a) r8 <cis e g>( g,) |                 % c. 85
  r8 <c d>( a) r8 <cis e g>( g,) |                 % c. 86
  r8 <c d>( fis) r8 <d a>( c) |                    % c. 87
  r8 <b, d>( g) r8 <dis fis>( b,) |                % c. 88
  r8 <e gis>( b,) r8 <e g>( cis) |                 % c. 89
  r8 <fis a>( b,) r8 <dis a>( b,) |                % c. 90
  r8 <d gis>( b,) r8 <e g>( cis) |                 % c. 91
  r8 <d fis>( a,) r8 ais,( d) |                    % c. 92
  r8 d( b,) r8 d( g,) |                            % c. 93
  d8( s8 a, c dis c) |                             % c. 94
  b,8( g, b, cis g,) cis |                         % c. 95
  <fis, d>4 r8 r4 r8 |                             % c. 96
  R2. |                                            % c. 97
  r8 <d fis>8 s8 s4. |                             % c. 98
  r8 <d fis>8 s8 s4. |                             % c. 99
  r8 <dis fis>4 r4 r8 |                            % c. 100
  R2. |                                            % c. 101
  r8 <dis fis>8 s8 s4. |                           % c. 102
  r8 <d fis>8 s8 s4. |                             % c. 103
  r8 <d fis>4 r4 r8 |                              % c. 104
  R2. |                                            % c. 105
  r8 <cis fis a>( a,) r8 a,( cis) |                % c. 106
  r8 <cis g a>( a,) r8 <g, a,>( cis) |             % c. 107
  r8 <d fis>( a,) r8 <b, d e>( g,) |               % c. 108
  r8 <d fis>( a,) r8 <b, d e>( g,) |               % c. 109
  r8 <a, d fis>4 r4 r8 |                           % c. 110
  <fis d'>4.~ <fis d'>8 r8 r8 |                    % c. 111
}

pianoDer = { \clef treble \global \pianoDerA }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqA = \fixed c {
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 1
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 2
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 3
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 4
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 5
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 6
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 7
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 8
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 9
  << { s4. s4 eis8 } \\ { d,4.( a,) } >> |          % c. 10
  fis,4.( cis) |                                   % c. 11
  fis,4.( cis) |                                   % c. 12
  fis,4.( cis) |                                   % c. 13
  fis,4.( cis) |                                   % c. 14
  fis,4.( d |                                      % c. 15
  cis4. bis, |                                     % c. 16
  cis4. dis) |                                     % c. 17
  e4.( dis |                                       % c. 18
  e4. fis) |                                       % c. 19
  b,2.( |                                          % c. 20
  e,2.) |                                          % c. 21
  a,4.( e) |                                       % c. 22
  a,4.( e) |                                       % c. 23
  a,4. r4 r8 |                                     % c. 24
  R2. |                                            % c. 25
  g,4.( a,) |                                      % c. 26
  g,4.( a,) |                                      % c. 27
  g,4. r4 r8 |                                     % c. 28
  R2. |                                            % c. 29
  << { s4. s4 fis8 } \\ { fis,4.( cis) } >> |       % c. 30
  << { s4. s4 fis8 } \\ { fis,4.( cis) } >> |       % c. 31
  fis,4. r4 r8 |                                   % c. 32
  R2. |                                            % c. 33
  d,4. d |                                         % c. 34
  cis4. d |                                        % c. 35
  e4. d |                                          % c. 36
  cis4. d->~ |                                     % c. 37
  d4. cis |                                        % c. 38
  << { s4. s4 fis8 } \\ { b,4. a, } >> |            % c. 39
  << { s8 fis8 s8 s4. } \\ { b,4. cis } >> |        % c. 40
  fis4. e, |                                       % c. 41
  d,4. d |                                         % c. 42
  cis4. d |                                        % c. 43
  e4. d |                                          % c. 44
  cis4. d->~ |                                     % c. 45
  d4. cis |                                        % c. 46
  << { s4. s4 fis8 } \\ { b,4. a, } >> |            % c. 47
  << { s4 fis8 s4. } \\ { b,4. cis } >> |           % c. 48
  fis4. e |                                        % c. 49
  dis4. dis, |                                     % c. 50
  e,4. ais, |                                      % c. 51
  a,4. dis |                                       % c. 52
  e4. ais, |                                       % c. 53
  b,4. cis |                                       % c. 54
  d4. g |                                          % c. 55
  << { b4.( bes) } \\ { fis2. } >> |               % c. 56
  <fis a>4. r4 r8 |                                % c. 57
  << { b4.( bes) } \\ { fis2. } >> |               % c. 58
  <fis a>4. r4 r8 |                                % c. 59
  << { d'4.( cis') } \\ { e2. } >> |               % c. 60
  a,2. |                                           % c. 61
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 62
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 63
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 64
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 65
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 66
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 67
  << { s4. s8 <g b d'>( e) } \\ { d,4.( a,) } >> |  % c. 68
  << { s4. s4 eis8 } \\ { d,4.( a,) } >> |          % c. 69
  fis,4.( cis) |                                   % c. 70
  fis,4.( cis) |                                   % c. 71
  fis,4.( cis) |                                   % c. 72
  fis,4.( cis) |                                   % c. 73
  fis,4.( d |                                      % c. 74
  cis4. bis, |                                     % c. 75
  cis4. dis) |                                     % c. 76
  e4.( dis |                                       % c. 77
  e4. fis) |                                       % c. 78
  b,2.( |                                          % c. 79
  e,2.) |                                          % c. 80
  a,4. g, |                                        % c. 81
  fis,4. e, |                                      % c. 82
  << { s8 fis8 s8 s4. } \\ { d,4. a, } >> |        % c. 83
  << { s8 fis8 s8 s4. } \\ { d,4. a, } >> |        % c. 84
  << { s8 fis8 s8 s4. } \\ { d,4. a, } >> |        % c. 85
  << { s8 fis8 s8 s4. } \\ { d,4. a, } >> |        % c. 86
  << { s8 fis8 s8 s4. } \\ { d,4. fis, } >> |      % c. 87
  g,4. b, |                                        % c. 88
  e4. a, |                                         % c. 89
  dis4. b, |                                       % c. 90
  e4. a, |                                         % c. 91
  d4. fis, |                                       % c. 92
  g,4. b, |                                        % c. 93
  << { s8 fis8 s8 s4. } \\ { a,2. } >> |           % c. 94
  a,,2. |                                          % c. 95
  d,4 r8 r4 r8 |                                   % c. 96
  R2. |                                            % c. 97
  << { s8 s8 fis8 r8 fis( d) } \\ { b,4. d } >> |   % c. 98
  << { s8 s8 fis8 r8 fis( d) } \\ { ais,4. d } >> | % c. 99
  << { s8 fis4 } \\ { b,4. } >> r4 r8 |            % c. 100
  R2. |                                            % c. 101
  << { s8 s8 fis8 r8 fis( dis) } \\ { b,4. dis } >> | % c. 102
  << { s8 s8 fis8 r8 fis( d) } \\ { bes,4. d } >> | % c. 103
  << { s8 fis4 } \\ { a,4. } >> r4 r8 |            % c. 104
  R2. |                                            % c. 105
  fis,4. a, |                                      % c. 106
  e,4. a, |                                        % c. 107
  d,4. a, |                                        % c. 108
  d,4. a, |                                        % c. 109
  d,4. r4 r8 |                                     % c. 110
  <d a>4.~ <d a>8 r8 r8 |                          % c. 111
}

pianoIzq = { \clef bass \global \pianoIzqA }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.-\tweak stencil ##f \p _\markup \italic "dolcissimo sempre" |   % c. 1
  s2.*32 |                                         % c. 2
  s2._\markup \italic "sempre legato" |           % c. 34
  s2.*25 |                                         % c. 35
  s4. s4._\markup \italic "poco rit." |           % c. 60
  s2. |                                            % c. 61
  s2._\markup \italic "sempre dolcissimo" |       % c. 62
  s2.*11 |                                         % c. 63
  s2._\markup \italic "sempre legato" |           % c. 74
  s2.*12 |                                         % c. 75
  s2. |                                            % c. 87
  s4. s4.\< |                                    % c. 88
  s4\> s4 s8\! s8 |                            % c. 89
  s8 s4.\< s4 |                                  % c. 90
  s4\> s4 s8\! s8 |                            % c. 91
  s2.*6 |                                          % c. 92
  s2.\pp_\markup \italic "sempre" |              % c. 98
  s2.*13 |                                         % c. 99
}

% --- Piano: pedal (la fuente no lo escribe) -------------------------------------
pianoPedal = {
  s2.*111 |                                        % c. 1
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
