\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Vals de la marioneta"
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
  a4\mp e'2 |                                             % c. 1
  dis'4 e'4 c'4 |                                         % c. 2
  a4 f'2 |                                                % c. 3
  e'4 d'4 b4 |                                            % c. 4
  a4 c'4 f'4 |                                            % c. 5
  e'4 d'4 a4 |                                            % c. 6
  a4 b4 dis'4 |                                           % c. 7
  e'2 r4 |                                                % c. 8
  a4 e'2 |                                                % c. 9
  dis'4 e'4 a'4 |                                         % c. 10
  a'4 g'4 f'4 |                                           % c. 11
  f'2 d'4 |                                               % c. 12
  g'2 e'4 |                                               % c. 13
  f'2 d'4~ |                                              % c. 14
  d'4 b2 |                                                % c. 15
  a2. |                                                   % c. 16
  e'2.\p |                                                % c. 17
  f'2 d'4 |                                               % c. 18
  g'2 f'4 |                                               % c. 19
  e'2. |                                                  % c. 20
  a'2 e'4 |                                               % c. 21
  fis'2 a'4 |                                             % c. 22
  g'2 d'4 |                                               % c. 23
  f'2 b4 |                                                % c. 24
  a4\mp c'4 g'4 |                                         % c. 25
  f'2 c'4 |                                               % c. 26
  g4 b4 f'4 |                                             % c. 27
  e'2 b4 |                                                % c. 28
  f4 a4 e'4 |                                             % c. 29
  d'2 f'4 |                                               % c. 30
  d''8\mf c''8 b'8 a'8 gis'8 f'8 |                        % c. 31
  e'2 b4 |                                                % c. 32
  a4\mp e'2 |                                             % c. 33
  dis'4 e'4 c'4 |                                         % c. 34
  a4 f'2 |                                                % c. 35
  e'4 d'4 b4 |                                            % c. 36
  a4 c'4 f'4 |                                            % c. 37
  e'4 d'4 f'4 |                                           % c. 38
  dis'4 fis'4 a'4 |                                       % c. 39
  gis'2 b4 |                                              % c. 40
  a4\mf e'4 a'4 |                                         % c. 41
  g'2 e'4 |                                               % c. 42
  f'2 d'4 |                                               % c. 43
  f''2\f d''4 |                                           % c. 44
  c''2 b'4~ |                                             % c. 45
  b'4 gis'2 |                                             % c. 46
  a'2\mp e'4 |                                            % c. 47
  a2. |                                                   % c. 48
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r4 <a, c e>4 <a, c e>4 |                                % c. 1
  r4 <a, c e>4 <a, c e>4 |                                % c. 2
  r4 <a, d f>4 <a, d f>4 |                                % c. 3
  r4 <gis, d e>4 <gis, d e>4 |                            % c. 4
  r4 <a, c f>4 <a, c f>4 |                                % c. 5
  r4 <a, d f>4 <a, d f>4 |                                % c. 6
  r4 <a, b, dis>4 <a, b, dis>4 |                          % c. 7
  r4 <gis, b, e>4 <gis, b, e>4 |                          % c. 8
  r4 <a, c e>4 <a, c e>4 |                                % c. 9
  r4 <a, c e>4 <a, c e>4 |                                % c. 10
  r4 <a, d f>4 <a, d f>4 |                                % c. 11
  r4 <g, b, f>4 <g, b, f>4 |                              % c. 12
  r4 <g, c e>4 <g, c e>4 |                                % c. 13
  <a, c f>2 <a, d f>4~ |                                  % c. 14
  <a, d f>4 <gis, d e>2 |                                 % c. 15
  <a, c e>2. |                                            % c. 16
  r4 g,8 c8 e8 c8 |                                       % c. 17
  r4 c8 d8 f8 d8 |                                        % c. 18
  r4 b,8 f8 g8 f8 |                                       % c. 19
  r4 c8 e8 g8 e8 |                                        % c. 20
  r4 c8 e8 a8 e8 |                                        % c. 21
  r4 c8 d8 fis8 d8 |                                      % c. 22
  r4 b,8 d8 g8 d8 |                                       % c. 23
  r4 g,8 b,8 f8 b,8 |                                     % c. 24
  r4 g,8 a,8 c8 a,8 |                                     % c. 25
  r4 c8 d8 f8 d8 |                                        % c. 26
  r4 f,8 g,8 b,8 g,8 |                                    % c. 27
  r4 g,8 b,8 e8 b,8 |                                     % c. 28
  r4 e,8 a,8 c8 a,8 |                                     % c. 29
  r4 a,8 d8 f8 d8 |                                       % c. 30
  <gis, d d'>2. |                                         % c. 31
  r4 <gis, d e>4 <gis, d e>4 |                            % c. 32
  r4 e2 |                                                 % c. 33
  r4 e2 |                                                 % c. 34
  r4 f2 |                                                 % c. 35
  r4 e2 |                                                 % c. 36
  r4 f2 |                                                 % c. 37
  r4 f2 |                                                 % c. 38
  r4 dis2 |                                               % c. 39
  r4 <gis, b, e>4 <gis, b, e>4 |                          % c. 40
  r4 e2 |                                                 % c. 41
  r4 g2 |                                                 % c. 42
  r4 f2 |                                                 % c. 43
  r4 f2 |                                                 % c. 44
  <c e a>2 <d e gis>4~ |                                  % c. 45
  <d e gis>4 <gis, d e>2 |                                % c. 46
  r4 e2 |                                                 % c. 47
  <a, c e>2. |                                            % c. 48
}

pianoDerDos = \fixed c' {
  s2. |                                                   % c. 1
  s2. |                                                   % c. 2
  s2. |                                                   % c. 3
  s2. |                                                   % c. 4
  s2. |                                                   % c. 5
  s2. |                                                   % c. 6
  s2. |                                                   % c. 7
  s2. |                                                   % c. 8
  s2. |                                                   % c. 9
  s2. |                                                   % c. 10
  s2. |                                                   % c. 11
  s2. |                                                   % c. 12
  s2. |                                                   % c. 13
  s2. |                                                   % c. 14
  s2. |                                                   % c. 15
  s2. |                                                   % c. 16
  s2. |                                                   % c. 17
  s2. |                                                   % c. 18
  s2. |                                                   % c. 19
  s2. |                                                   % c. 20
  s2. |                                                   % c. 21
  s2. |                                                   % c. 22
  s2. |                                                   % c. 23
  s2. |                                                   % c. 24
  s2. |                                                   % c. 25
  s2. |                                                   % c. 26
  s2. |                                                   % c. 27
  s2. |                                                   % c. 28
  s2. |                                                   % c. 29
  s2. |                                                   % c. 30
  s2. |                                                   % c. 31
  s2. |                                                   % c. 32
  s4 <a, c>4 <a, c>4 |                                    % c. 33
  s4 <a, c>4 <a, c>4 |                                    % c. 34
  s4 <a, d>4 <a, d>4 |                                    % c. 35
  s4 <gis, d>4 <gis, d>4 |                                % c. 36
  s4 <a, c>4 <a, c>4 |                                    % c. 37
  s4 <a, d>4 <a, d>4 |                                    % c. 38
  s4 <a, b,>4 <a, b,>4 |                                  % c. 39
  s2. |                                                   % c. 40
  s4 <a, c>4 <a, c>4 |                                    % c. 41
  s4 <a, cis>4 <a, cis>4 |                                % c. 42
  s4 <a, d>4 <a, d>4 |                                    % c. 43
  s4 <bes, d>4 <bes, d>4 |                                % c. 44
  s2. |                                                   % c. 45
  s2. |                                                   % c. 46
  s4 <a, c>4 <a, c>4 |                                    % c. 47
  s2. |                                                   % c. 48
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,,4\mp r2 |                                            % c. 1
  c,4 r2 |                                                % c. 2
  d,4 r2 |                                                % c. 3
  e,4 r2 |                                                % c. 4
  f,4 r2 |                                                % c. 5
  d,4 r2 |                                                % c. 6
  dis,4 r2 |                                              % c. 7
  e,4 r2 |                                                % c. 8
  a,,4 r2 |                                               % c. 9
  c,4 r2 |                                                % c. 10
  d,4 r2 |                                                % c. 11
  g,,4 r2 |                                               % c. 12
  c,4 r2 |                                                % c. 13
  f,,2 f,,4~ |                                            % c. 14
  f,,4 e,,2 |                                             % c. 15
  a,,4 r2 |                                               % c. 16
  c,2.\p |                                                % c. 17
  c,2. |                                                  % c. 18
  b,,2. |                                                 % c. 19
  c,2. |                                                  % c. 20
  a,,2 a,4 |                                              % c. 21
  d,2 d4 |                                                % c. 22
  g,,2 g,4 |                                              % c. 23
  g,,2 g,4 |                                              % c. 24
  a,,2\mp a,4 |                                           % c. 25
  d,2 d4 |                                                % c. 26
  g,,2 g,4 |                                              % c. 27
  c,2 c4 |                                                % c. 28
  f,,2 f,4 |                                              % c. 29
  b,,2 b,4 |                                              % c. 30
  <e,, e,>2. |                                            % c. 31
  <e,, e,>2. |                                            % c. 32
  a,,4\mp r2 |                                            % c. 33
  c,4 r2 |                                                % c. 34
  d,4 r2 |                                                % c. 35
  e,4 r2 |                                                % c. 36
  f,4 r2 |                                                % c. 37
  d,4 r2 |                                                % c. 38
  dis,4 r2 |                                              % c. 39
  e,4 r2 |                                                % c. 40
  a,,4\mf r2 |                                            % c. 41
  cis,4 r2 |                                              % c. 42
  d,4 r2 |                                                % c. 43
  <bes,,, bes,,>2.\f |                                    % c. 44
  e,,2 e,,4~ |                                            % c. 45
  e,,4 e,,2 |                                             % c. 46
  a,,4\mp r2 |                                            % c. 47
  <a,,, a,,>2. |                                          % c. 48
}

violin = { \clef treble \global \cuerdaUno }
pianoDer = { \clef treble \global << \pianoDerUno \\ \pianoDerDos >> }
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
