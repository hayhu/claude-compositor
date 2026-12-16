% Generado por herramientas/cuaderno.py: el candidato c06 (entrada a contratiempo (silencio en la parte fuerte)),
% c. 41–48 de bocetos.ly. No lo edites: edita bocetos.ly y vuelve a medir.
% Los comentarios «% c. N» son los de bocetos.ly; el candidato empieza en el c. 1.
\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Bocetos de F5: 10 candidatos de tema 1 para el violín sobre la armonía del antecedente
% del plan (c. 5–12):  i | V65 | V7 | i | V65/iv | iv | viio7/V V | SC:V
% Cada candidato ocupa 8 compases, con su marca de ensayo; el piano es el mismo en todos
% (paso de tarantela provisional). Generado con un script; los rangos, en candidatos.toml.
% Medir:  python -m herramientas.cuaderno elegir obras/2026-12-14-tarantela-en-mi/bocetos.ly \
%           --plan obras/2026-12-14-tarantela-en-mi/plan.toml --candidatos obras/2026-12-14-tarantela-en-mi/candidatos.toml
% ============================================================================

\header {
  title = "Bocetos: Tarantela en mi menor"
  subtitle = "tema 1: 10 candidatos"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key e \minor
  \time 6/8
}

marcas = {
  \tempo "Presto" 4. = 138
  \mark \default
  s2.*8 |                        % c. 1   salto de 4.ª y notas repetidas
  \mark \default
  s2.*8 |                        % c. 9   síncopa
  \mark \default
  s2.*8 |                        % c. 17  hemiolia en la cabeza (5–♭6–5)
  \mark \default
  s2.*8 |                        % c. 25  golpeteo de notas repetidas
  \mark \default
  s2.*8 |                        % c. 33  negra-corchea con salto de 6.ª
  \mark \default
  s2.*8 |                        % c. 41  entrada a contratiempo (silencio en la parte fuerte)
  \mark \default
  s2.*8 |                        % c. 49  cuerda Sol, grave
  \mark \default
  s2.*8 |                        % c. 57  llamada: notas repetidas y caída de 6.ª
  \mark \default
  s2.*8 |                        % c. 65  suspiro (apoyatura en parte fuerte)
  \mark \default
  s2.*8 |                        % c. 73  bordadura de semitono y caída de 5.ª
  \mark \default
  s2.*8 |                        % c. 81  hemiolia y bordadura en disminución
  \mark \default
  s2.*8 |                        % c. 89  hemiolia que se comprime a negra-corchea
  \bar "|."
}

violinCand = \fixed c' {
  % --- c01: salto de 4.ª y notas repetidas
  b8-.\p^"spicc." e'-. e'-. e'4->( dis'8) |   % c. 1
  e'8( fis' e') dis'-. b-. a-. |              % c. 2
  b8-. fis'-. fis'-. fis'4->( e'8) |          % c. 3
  e'8( g' fis') e'-. b-. g-. |                % c. 4
  gis8-.\< e'-. e'-. d'-. e'-. b-. |          % c. 5
  c'8-. a'-. a'-. g'-. a'-. e'-. |            % c. 6
  g'8(\mf fis' e') dis'( e' fis') |           % c. 7
  b'4.-> ~ b'4 r8 |                           % c. 8
  % --- c02: síncopa
  e'8-.\p g'4-> g'8( fis' e') |               % c. 9
  dis'8-. fis'4-> fis'8( e' dis') |           % c. 10
  b8-. a'4-> a'8( g' fis') |                  % c. 11
  g'8( fis' e') b4. |                         % c. 12
  e'8-.\< b'4-> b'8( a' gis') |               % c. 13
  a'8-. c''4-> c''8( b' a') |                 % c. 14
  g'8(\mf fis' e') fis'( g' a') |             % c. 15
  fis'4.-> ~ fis'4 r8 |                       % c. 16
  % --- c03: hemiolia en la cabeza (5–♭6–5)
  b'4->\p c''-> b'-> |                        % c. 17
  a'8( g' fis') dis'( e' fis') |              % c. 18
  fis'4-> g'-> fis'-> |                       % c. 19
  e'8( fis' g') b'( a' g') |                  % c. 20
  d''8-.\< d''-. e''-. d''-. c''-. b'-. |     % c. 21
  c''8-. c''-. d''-. c''-. b'-. a'-. |        % c. 22
  g'8(\mf a' g') fis'( g' a') |               % c. 23
  b'4.-> r4. |                                % c. 24
  % --- c04: golpeteo de notas repetidas
  g'8-.\p g'-. g'-. g'-. fis'-. e'-. |        % c. 25
  fis'8-. fis'-. fis'-. fis'-. a'-. fis'-. |  % c. 26
  a'8-. a'-. a'-. a'-. g'-. fis'-. |          % c. 27
  g'8-. g'-. b'-. e''4.-> |                   % c. 28
  d''8-.\< d''-. d''-. d''-. b'-. gis'-. |    % c. 29
  c''8-. c''-. c''-. c''-. a'-. e'-. |        % c. 30
  cis''8(\mf b' ais') b'( cis'' dis'') |      % c. 31
  e''4.->( dis''4) r8 |                       % c. 32
  % --- c05: negra-corchea con salto de 6.ª
  e'4-.\p e'8-. c''4->( b'8) |                % c. 33
  b'8( a' fis') dis'4-. e'8-. |               % c. 34
  fis'4-. fis'8-. dis''4->( cis''8) |         % c. 35
  b'8( a' g') e'4. |                          % c. 36
  gis'4-.\< gis'8-. e''4->( d''8) |           % c. 37
  a'4-. a'8-. f''4->( e''8) |                 % c. 38
  e''8(\mf cis'' ais') b'( cis'' dis'') |     % c. 39
  fis''4.-> ~ fis''4 r8 |                     % c. 40
  % --- c06: entrada a contratiempo (silencio en la parte fuerte)
  r8 b-.\p e'-. g'4->( fis'8) |               % c. 41
  r8 fis-. b-. dis'4->( e'8) |                % c. 42
  r8 b-. fis'-. a'4->( g'8) |                 % c. 43
  fis'8( g' fis') e'4. |                      % c. 44
  r8 gis-.\< d'-. e'4->( d'8) |               % c. 45
  r8 a-. c'-. e'4->( f'8) |                   % c. 46
  e'8(\mf g' fis') e'( dis' cis') |           % c. 47
  dis'4.-> ~ dis'4 r8 |                       % c. 48
  % --- c07: cuerda Sol, grave
  e8-.\p e-. g-. b4-> a8 |                    % c. 49
  fis8-. fis-. a-. b4-> a8 |                  % c. 50
  dis8-. dis-. fis-. a4-> g8 |                % c. 51
  g8( fis e) b,4. |                           % c. 52
  e8-.\< gis-. b-. d'4-> c'8 |                % c. 53
  c'8-. e'-. a-. c'4-> b8 |                   % c. 54
  ais8(\mf b cis') dis'( cis' b) |            % c. 55
  b4. ~ b4 r8 |                               % c. 56
  % --- c08: llamada: notas repetidas y caída de 6.ª
  e''8-.\p e''-. e''-. g'4.-> |               % c. 57
  fis''8-. fis''-. fis''-. a'4.-> |           % c. 58
  dis''8-. dis''-. dis''-. fis'4.-> |         % c. 59
  e'8( fis' g') b'4. |                        % c. 60
  d''8-.\< d''-. b'-. gis'-. b'-. d''-. |     % c. 61
  c''8-. c''-. a'-. e'-. a'-. c''-. |         % c. 62
  cis''8(\mf b' ais') b'( cis'' dis'') |      % c. 63
  e''4.->( dis''4) r8 |                       % c. 64
  % --- c09: suspiro (apoyatura en parte fuerte)
  fis'4.->(\p e'8) b-. g-. |                  % c. 65
  e'4.->( dis'8) a-. fis-. |                  % c. 66
  c''4.->( b'8) fis'-. dis'-. |               % c. 67
  g'8( fis' e') e'4. |                        % c. 68
  f''4.->(\< e''8) d''-. b'-. |               % c. 69
  d''4.->( c''8) a'-. e'-. |                  % c. 70
  cis''8(\mf b' ais') b'( cis'' dis'') |      % c. 71
  e''4.->( dis''4) r8 |                       % c. 72
  % --- c10: bordadura de semitono y caída de 5.ª
  b'8-.\p c''-. b'-. e'4-> fis'8 |            % c. 73
  a'8-. b'-. a'-. dis'4-> e'8 |               % c. 74
  fis'8-. g'-. fis'-. b4-> dis'8 |            % c. 75
  e'8( fis' g') b'4. |                        % c. 76
  d''8-.\< e''-. d''-. gis'4-> a'8 |          % c. 77
  c''8-. d''-. c''-. e'4-> fis'8 |            % c. 78
  g'8(\mf fis' e') dis'( e' fis') |           % c. 79
  b'4.-> ~ b'4 r8 |                           % c. 80
  % --- c11: hemiolia y bordadura en disminución
  b'4->\p c''-> b'-> |                        % c. 81
  a'8-. b'-. a'-. fis'-. dis'-. fis'-. |      % c. 82
  fis'4-> g'-> fis'-> |                       % c. 83
  e'8-. fis'-. e'-. b-. g-. b-. |             % c. 84
  gis'8-.\< a'-. gis'-. d''-. e''-. d''-. |   % c. 85
  c''8-. d''-. c''-. a'-. b'-. a'-. |         % c. 86
  g'8-.\mf a'-. g'-. ais'( b' cis'') |        % c. 87
  b'4.-> r4. |                                % c. 88
  % --- c12: hemiolia que se comprime a negra-corchea
  b'4->\p c''-> b'-> |                        % c. 89
  a'8-. dis''-. b'-. fis'-. a'-. dis'-. |     % c. 90
  fis'4-> g'-> fis'-> |                       % c. 91
  e'8-. fis'-. g'-. b'-. a'-. g'-. |          % c. 92
  d''4->\< e''8-. d''4-> e''8-. |             % c. 93
  c''4-> d''8-. c''4-> a'8-. |                % c. 94
  g'8-.\mf a'-. g'-. ais'( b' cis'') |        % c. 95
  b'4.-> r4. |                                % c. 96
}

violin = { \global \violinCand }

pianoDerCand = \fixed c' {
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 1
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 2
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 3
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 4
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 5
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 6
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 7
  <b, dis fis>4. r4. |                        % c. 8
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 9
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 10
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 11
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 12
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 13
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 14
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 15
  <b, dis fis>4. r4. |                        % c. 16
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 17
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 18
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 19
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 20
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 21
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 22
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 23
  <b, dis fis>4. r4. |                        % c. 24
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 25
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 26
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 27
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 28
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 29
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 30
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 31
  <b, dis fis>4. r4. |                        % c. 32
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 33
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 34
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 35
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 36
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 37
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 38
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 39
  <b, dis fis>4. r4. |                        % c. 40
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 41
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 42
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 43
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 44
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 45
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 46
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 47
  <b, dis fis>4. r4. |                        % c. 48
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 49
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 50
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 51
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 52
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 53
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 54
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 55
  <b, dis fis>4. r4. |                        % c. 56
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 57
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 58
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 59
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 60
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 61
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 62
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 63
  <b, dis fis>4. r4. |                        % c. 64
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 65
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 66
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 67
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 68
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 69
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 70
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 71
  <b, dis fis>4. r4. |                        % c. 72
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 73
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 74
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 75
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 76
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 77
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 78
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 79
  <b, dis fis>4. r4. |                        % c. 80
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 81
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 82
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 83
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 84
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 85
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 86
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 87
  <b, dis fis>4. r4. |                        % c. 88
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 89
  r8 <fis, a, b,>-. q-. r8 q-. q-. |          % c. 90
  r8 <a, dis fis>-. q-. r8 q-. q-. |          % c. 91
  r8 <g, b, e>-. q-. r8 q-. q-. |             % c. 92
  r8 <b, d e>-. q-. r8 q-. q-. |              % c. 93
  r8 <a, c e>-. q-. r8 q-. q-. |              % c. 94
  <cis e g>4.-. <b, dis fis>4.-. |            % c. 95
  <b, dis fis>4. r4. |                        % c. 96
}

pianoDer = { \clef treble \global \pianoDerCand }

pianoIzqCand = \fixed c {
  e,4-. r8 b,,4-. r8 |                        % c. 1
  dis,4-. r8 b,,4-. r8 |                      % c. 2
  b,,4-. r8 fis,4-. r8 |                      % c. 3
  e,4-. r8 b,,4-. r8 |                        % c. 4
  gis,4-. r8 e,4-. r8 |                       % c. 5
  a,4-. r8 e,4-. r8 |                         % c. 6
  ais,4.-. b,4.-. |                           % c. 7
  b,,4. r4. |                                 % c. 8
  e,4-. r8 b,,4-. r8 |                        % c. 9
  dis,4-. r8 b,,4-. r8 |                      % c. 10
  b,,4-. r8 fis,4-. r8 |                      % c. 11
  e,4-. r8 b,,4-. r8 |                        % c. 12
  gis,4-. r8 e,4-. r8 |                       % c. 13
  a,4-. r8 e,4-. r8 |                         % c. 14
  ais,4.-. b,4.-. |                           % c. 15
  b,,4. r4. |                                 % c. 16
  e,4-. r8 b,,4-. r8 |                        % c. 17
  dis,4-. r8 b,,4-. r8 |                      % c. 18
  b,,4-. r8 fis,4-. r8 |                      % c. 19
  e,4-. r8 b,,4-. r8 |                        % c. 20
  gis,4-. r8 e,4-. r8 |                       % c. 21
  a,4-. r8 e,4-. r8 |                         % c. 22
  ais,4.-. b,4.-. |                           % c. 23
  b,,4. r4. |                                 % c. 24
  e,4-. r8 b,,4-. r8 |                        % c. 25
  dis,4-. r8 b,,4-. r8 |                      % c. 26
  b,,4-. r8 fis,4-. r8 |                      % c. 27
  e,4-. r8 b,,4-. r8 |                        % c. 28
  gis,4-. r8 e,4-. r8 |                       % c. 29
  a,4-. r8 e,4-. r8 |                         % c. 30
  ais,4.-. b,4.-. |                           % c. 31
  b,,4. r4. |                                 % c. 32
  e,4-. r8 b,,4-. r8 |                        % c. 33
  dis,4-. r8 b,,4-. r8 |                      % c. 34
  b,,4-. r8 fis,4-. r8 |                      % c. 35
  e,4-. r8 b,,4-. r8 |                        % c. 36
  gis,4-. r8 e,4-. r8 |                       % c. 37
  a,4-. r8 e,4-. r8 |                         % c. 38
  ais,4.-. b,4.-. |                           % c. 39
  b,,4. r4. |                                 % c. 40
  e,4-. r8 b,,4-. r8 |                        % c. 41
  dis,4-. r8 b,,4-. r8 |                      % c. 42
  b,,4-. r8 fis,4-. r8 |                      % c. 43
  e,4-. r8 b,,4-. r8 |                        % c. 44
  gis,4-. r8 e,4-. r8 |                       % c. 45
  a,4-. r8 e,4-. r8 |                         % c. 46
  ais,4.-. b,4.-. |                           % c. 47
  b,,4. r4. |                                 % c. 48
  e,4-. r8 b,,4-. r8 |                        % c. 49
  dis,4-. r8 b,,4-. r8 |                      % c. 50
  b,,4-. r8 fis,4-. r8 |                      % c. 51
  e,4-. r8 b,,4-. r8 |                        % c. 52
  gis,4-. r8 e,4-. r8 |                       % c. 53
  a,4-. r8 e,4-. r8 |                         % c. 54
  ais,4.-. b,4.-. |                           % c. 55
  b,,4. r4. |                                 % c. 56
  e,4-. r8 b,,4-. r8 |                        % c. 57
  dis,4-. r8 b,,4-. r8 |                      % c. 58
  b,,4-. r8 fis,4-. r8 |                      % c. 59
  e,4-. r8 b,,4-. r8 |                        % c. 60
  gis,4-. r8 e,4-. r8 |                       % c. 61
  a,4-. r8 e,4-. r8 |                         % c. 62
  ais,4.-. b,4.-. |                           % c. 63
  b,,4. r4. |                                 % c. 64
  e,4-. r8 b,,4-. r8 |                        % c. 65
  dis,4-. r8 b,,4-. r8 |                      % c. 66
  b,,4-. r8 fis,4-. r8 |                      % c. 67
  e,4-. r8 b,,4-. r8 |                        % c. 68
  gis,4-. r8 e,4-. r8 |                       % c. 69
  a,4-. r8 e,4-. r8 |                         % c. 70
  ais,4.-. b,4.-. |                           % c. 71
  b,,4. r4. |                                 % c. 72
  e,4-. r8 b,,4-. r8 |                        % c. 73
  dis,4-. r8 b,,4-. r8 |                      % c. 74
  b,,4-. r8 fis,4-. r8 |                      % c. 75
  e,4-. r8 b,,4-. r8 |                        % c. 76
  gis,4-. r8 e,4-. r8 |                       % c. 77
  a,4-. r8 e,4-. r8 |                         % c. 78
  ais,4.-. b,4.-. |                           % c. 79
  b,,4. r4. |                                 % c. 80
  e,4-. r8 b,,4-. r8 |                        % c. 81
  dis,4-. r8 b,,4-. r8 |                      % c. 82
  b,,4-. r8 fis,4-. r8 |                      % c. 83
  e,4-. r8 b,,4-. r8 |                        % c. 84
  gis,4-. r8 e,4-. r8 |                       % c. 85
  a,4-. r8 e,4-. r8 |                         % c. 86
  ais,4.-. b,4.-. |                           % c. 87
  b,,4. r4. |                                 % c. 88
  e,4-. r8 b,,4-. r8 |                        % c. 89
  dis,4-. r8 b,,4-. r8 |                      % c. 90
  b,,4-. r8 fis,4-. r8 |                      % c. 91
  e,4-. r8 b,,4-. r8 |                        % c. 92
  gis,4-. r8 e,4-. r8 |                       % c. 93
  a,4-. r8 e,4-. r8 |                         % c. 94
  ais,4.-. b,4.-. |                           % c. 95
  b,,4. r4. |                                 % c. 96
}

pianoIzq = { \clef bass \global \pianoIzqCand }

pianoDin = {
  s2.\pp s2.*7 |                        % c. 1–8
  s2.\pp s2.*7 |                        % c. 9–16
  s2.\pp s2.*7 |                        % c. 17–24
  s2.\pp s2.*7 |                        % c. 25–32
  s2.\pp s2.*7 |                        % c. 33–40
  s2.\pp s2.*7 |                        % c. 41–48
  s2.\pp s2.*7 |                        % c. 49–56
  s2.\pp s2.*7 |                        % c. 57–64
  s2.\pp s2.*7 |                        % c. 65–72
  s2.\pp s2.*7 |                        % c. 73–80
  s2.\pp s2.*7 |                        % c. 81–88
  s2.\pp s2.*7 |                        % c. 89–96
}

pianoPedal = {
  s2.*8 |                              % c. 1–8
  s2.*8 |                              % c. 9–16
  s2.*8 |                              % c. 17–24
  s2.*8 |                              % c. 25–32
  s2.*8 |                              % c. 33–40
  s2.*8 |                              % c. 41–48
  s2.*8 |                              % c. 49–56
  s2.*8 |                              % c. 57–64
  s2.*8 |                              % c. 65–72
  s2.*8 |                              % c. 73–80
  s2.*8 |                              % c. 81–88
  s2.*8 |                              % c. 89–96
}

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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>
% --- recorte del cuaderno: c06 = c. 41–48 de bocetos.ly
\include "recortar.ly"
\header { piece = "Candidato c06 (c. 41–48 de bocetos.ly)" }
partitura = \recortarCompases #(ly:make-moment 30) #(ly:make-moment 36) \partitura
audio = \recortarCompases #(ly:make-moment 30) #(ly:make-moment 36) \audio


\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
