\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Vals (music.build)"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}

marcas = {
  \tempo "Tempo di valse" 4 = 144
  s1*36/1
  \bar "|."
}

% --- violin ------------------------------------------------------------
cuerdaUno = \fixed c' {
  e'2\mf a'4 |                                            % c. 1
  gis'2 f'4 |                                             % c. 2
  d'2 g'4 |                                               % c. 3
  f'2 e'4 |                                               % c. 4
  c''4. b'8 a'4 |                                         % c. 5
  f'2 d'4 |                                               % c. 6
  c'2 b4 |                                                % c. 7
  e'2 r4 |                                                % c. 8
  e'2 a'4 |                                               % c. 9
  gis'2 f'4 |                                             % c. 10
  d'2 g'4 |                                               % c. 11
  f'2 e'4 |                                               % c. 12
  f'4\f a'4 d''4 |                                        % c. 13
  c''4 b'4 a'4 |                                          % c. 14
  gis'4 b'4 e'4 |                                         % c. 15
  a'2\mf r4 |                                             % c. 16
  g4\p e'2 |                                              % c. 17
  d'4 c'2 |                                               % c. 18
  a4 f'2 |                                                % c. 19
  e'4 d'2 |                                               % c. 20
  b4 g'2 |                                                % c. 21
  g'4 f'4 e'4 |                                           % c. 22
  fis'4 a'4 c''4 |                                        % c. 23
  b'2 r4 |                                                % c. 24
  g4\mp e'2 |                                             % c. 25
  d'4 c'2 |                                               % c. 26
  a4 f'2 |                                                % c. 27
  e'4 d'2 |                                               % c. 28
  a'2 g'4~ |                                              % c. 29
  g'4 f'2 |                                               % c. 30
  e'4 d'4 b4 |                                            % c. 31
  c'2 e'4 |                                               % c. 32
  e''2\f a''4 |                                           % c. 33
  gis''2 f''4 |                                           % c. 34
  d''2 g''4 |                                             % c. 35
  f''2 e''4 |                                             % c. 36
  c''4. b'8 a'4 |                                         % c. 37
  f'2 d'4 |                                               % c. 38
  e'4 gis'4 b'4 |                                         % c. 39
  c''2 a'4 |                                              % c. 40
  f'4 a'4 d''4 |                                          % c. 41
  c''4 b'4 a'4 |                                          % c. 42
  gis'4 b'4 e'4 |                                         % c. 43
  a'2. |                                                  % c. 44
  e'2.\p |                                                % c. 45
  d'2 b4 |                                                % c. 46
  c'2\pp b4 |                                             % c. 47
  a4 r2 |                                                 % c. 48
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r4 <a, c e>4 <a, c e>4 |                                % c. 1
  r4 <gis, b, d e>4 <gis, b, d e>4 |                      % c. 2
  r4 <g, b, d f>4 <g, b, d f>4 |                          % c. 3
  r4 <g, c e>4 <g, c e>4 |                                % c. 4
  r4 <a, c f>4 <a, c f>4 |                                % c. 5
  r4 <a, d f>4 <a, d f>4 |                                % c. 6
  r4 <gis, b, d e>4 <gis, b, d e>4 |                      % c. 7
  r4 <gis, b, d e>4 <gis, b, d e>4 |                      % c. 8
  r4 <a, c e>4 <a, c e>4 |                                % c. 9
  r4 <gis, b, d e>4 <gis, b, d e>4 |                      % c. 10
  r4 <g, b, d f>4 <g, b, d f>4 |                          % c. 11
  r4 <g, c e>4 <g, c e>4 |                                % c. 12
  r4 <a, d f>4 <a, d f>4 |                                % c. 13
  r4 <a, c e>4 <a, c e>4 |                                % c. 14
  r4 <gis, b, d e>4 <gis, b, d e>4 |                      % c. 15
  r4 <a, c e>4 r4 |                                       % c. 16
  r2. |                                                   % c. 17
  r2. |                                                   % c. 18
  r2. |                                                   % c. 19
  r2. |                                                   % c. 20
  r2. |                                                   % c. 21
  r2. |                                                   % c. 22
  r2. |                                                   % c. 23
  r2. |                                                   % c. 24
  e4 c'2 |                                                % c. 25
  b4 a2 |                                                 % c. 26
  f4 d'2 |                                                % c. 27
  c'4 b2 |                                                % c. 28
  r2 <c' f'>4 |                                           % c. 29
  r2 <gis c'>4 |                                          % c. 30
  r2 <f g b>4 |                                           % c. 31
  r2. |                                                   % c. 32
  e'2\f a'4 |                                             % c. 33
  gis'2 f'4 |                                             % c. 34
  d'2 g'4 |                                               % c. 35
  f'2 e'4 |                                               % c. 36
  c'4. b8 a4 |                                            % c. 37
  f2 d4 |                                                 % c. 38
  e4 gis4 b4 |                                            % c. 39
  c'2 a4 |                                                % c. 40
  r4 <a d'>4 <a d'>4 |                                    % c. 41
  r4 <a c'>4 <a c'>4 |                                    % c. 42
  r4 <gis b d'>4 <gis b d'>4 |                            % c. 43
  <a c' e'>4 r2 |                                         % c. 44
  e2\p a4 |                                               % c. 45
  gis2 f4 |                                               % c. 46
  <c e>2. |                                               % c. 47
  <a, c e>4 r2 |                                          % c. 48
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,2.\mp |                                               % c. 1
  gis,2. |                                                % c. 2
  g,2. |                                                  % c. 3
  c2 a,4 |                                                % c. 4
  f,2. |                                                  % c. 5
  d,2. |                                                  % c. 6
  e,2. |                                                  % c. 7
  e,2 gis,4 |                                             % c. 8
  a,2. |                                                  % c. 9
  gis,2. |                                                % c. 10
  g,2. |                                                  % c. 11
  c2 cis4 |                                               % c. 12
  d2. |                                                   % c. 13
  e,2. |                                                  % c. 14
  e,2. |                                                  % c. 15
  a,,4 r2 |                                               % c. 16
  c4\p <g c' e'>4 <g c' e'>4 |                            % c. 17
  a,4 <a c' e'>4 <a c' e'>4 |                             % c. 18
  d4 <a c' f'>4 <a c' f'>4 |                              % c. 19
  g,4 <g b f'>4 <g b f'>4 |                               % c. 20
  e,4 <g b e'>4 <g b e'>4 |                               % c. 21
  a,4 <g cis' e'>4 <g cis' e'>4 |                         % c. 22
  d4 <fis a c'>4 <fis a c'>4 |                            % c. 23
  g,4 <g b d'>4 b,4 |                                     % c. 24
  c4 <g c' e'>4 <g c' e'>4 |                              % c. 25
  a,4 <a c' e'>4 <a c' e'>4 |                             % c. 26
  d4 <a c' f'>4 <a c' f'>4 |                              % c. 27
  g,4 <g b f'>4 <g b f'>4 |                               % c. 28
  f,4 <a c' f'>4 <a c' f'>4 |                             % c. 29
  f,4 <gis c' f'>4 <gis c' f'>4 |                         % c. 30
  g,4 <g b d' f'>4 <g b d' f'>4 |                         % c. 31
  c4 <g c' e'>4 <gis b e'>4 |                             % c. 32
  a,4\f <a c' e'>4 <a c' e'>4 |                           % c. 33
  gis,4 <b d' e'>4 <b d' e'>4 |                           % c. 34
  g,4 <b d' f'>4 <b d' f'>4 |                             % c. 35
  c4 <g c' e'>4 <g c' e'>4 |                              % c. 36
  f,4 <a c'>4 <a c'>4 |                                   % c. 37
  d,4 <a d'>4 <a d'>4 |                                   % c. 38
  e,4 <gis d'>4 <gis d'>4 |                               % c. 39
  f,4 <a c'>4 <a c'>4 |                                   % c. 40
  d4 <a f'>4 <a f'>4 |                                    % c. 41
  e,4 <a c'>4 <a c'>4 |                                   % c. 42
  e,4 <gis d'>4 <gis d'>4 |                               % c. 43
  a,4 <a c' e'>4 r4 |                                     % c. 44
  a,2.\p |                                                % c. 45
  e,2. |                                                  % c. 46
  a,2. |                                                  % c. 47
  <a,, a,>4 r2 |                                          % c. 48
}

violin = { \clef treble \global \cuerdaUno }
pianoDer = { \clef treble \global \pianoDerUno }
pianoIzq = { \clef bass \global \pianoIzqUno }

partitura = <<
  \new Staff = "violin" \with { instrumentName = "Violín" shortInstrumentName = "Vl." midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" shortInstrumentName = "Pno." } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
