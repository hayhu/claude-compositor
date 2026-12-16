\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Rondó de la cosecha"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

marcas = {
  \tempo "Allegro brillante" 4 = 132
  s1*24/1
  \bar "|."
}

% --- violin ------------------------------------------------------------
cuerdaUno = \fixed c' {
  e'8.\mf fis'16 e'8 a'8 |                                % c. 1
  gis'8 fis'16 e'16 d'8 b8 |                              % c. 2
  d'8. e'16 d'8 gis'8 |                                   % c. 3
  a'8 gis'16 fis'16 e'8 cis'8 |                           % c. 4
  d'16 e'16 fis'16 gis'16 a'8 fis'8 |                     % c. 5
  e'16 fis'16 gis'16 a'16 b'8 a'8 |                       % c. 6
  fis'8 d'8 b16 cis'16 d'16 b16 |                         % c. 7
  e'4 r4 |                                                % c. 8
  e'8. fis'16 e'8 a'8 |                                   % c. 9
  gis'8 fis'16 e'16 d'8 b8 |                              % c. 10
  d'8. e'16 d'8 gis'8 |                                   % c. 11
  a'16 b'16 cis''8 a'8 e'8 |                              % c. 12
  fis'16 a'16 d''8 cis''16 b'16 a'16 fis'16 |             % c. 13
  e'16 a'16 cis''16 e''16 d''8 b'16 gis'16 |              % c. 14
  a'8 b'16 a'16 gis'16 a'16 e'8 |                         % c. 15
  cis'16 e'16 a'16 cis''16 gis'8 r8 |                     % c. 16
  fis8\p a8 cis'4 |                                       % c. 17
  d'8. cis'16 b4 |                                        % c. 18
  b8 gis8 f8 gis8 |                                       % c. 19
  a4 gis8 fis8 |                                          % c. 20
  fis'4 e'8 d'8 |                                         % c. 21
  b8 d'8 fis'8 b'8 |                                      % c. 22
  b'8. a'16 gis'8 f'8 |                                   % c. 23
  fis'4 r4 |                                              % c. 24
  a16\mp fis'16 d'16 fis'16 a16 fis'16 d'16 fis'16 |      % c. 25
  gis16 e'16 b16 e'16 gis16 e'16 d'16 e'16 |              % c. 26
  a16 e'16 cis'16 e'16 a16 e'16 cis'16 e'16 |             % c. 27
  a16 fis'16 dis'16 fis'16 b16 fis'16 dis'16 fis'16 |     % c. 28
  b16\mf cis'16 d'16 e'16 fis'16 gis'16 a'16 b'16 |       % c. 29
  d''8 b'16 gis'16 e'16 gis'16 b'16 d''16 |               % c. 30
  d''16 cis''16 b'16 a'16 gis'16 fis'16 e'16 d'16 |       % c. 31
  d'8 b8 gis8 r8 |                                        % c. 32
  e'8.\f fis'16 e'8 a'8 |                                 % c. 33
  gis'8 fis'16 e'16 d'8 b8 |                              % c. 34
  d'8. e'16 d'8 gis'8 |                                   % c. 35
  a'8 gis'16 fis'16 e'8 cis'8 |                           % c. 36
  d'16 e'16 fis'16 gis'16 a'8 fis'8 |                     % c. 37
  e'16 fis'16 gis'16 a'16 b'8 a'8 |                       % c. 38
  fis'8 d'8 b16 cis'16 d'16 b16 |                         % c. 39
  e'4 r4 |                                                % c. 40
  e'8. fis'16 e'8 a'8 |                                   % c. 41
  gis'8 fis'16 e'16 d'8 b8 |                              % c. 42
  a'16\ff c''16 f''8 a''4 |                               % c. 43
  f''8\f d''16 a'16 gis'8 b'16 d''16 |                    % c. 44
  cis''8 a'8 b'8 gis'8 |                                  % c. 45
  a'8 e'16 cis'16 a16 cis'16 e'16 a'16 |                  % c. 46
  e''16 cis''16 a'16 e'16 cis''16 a'16 e'16 cis'16 |      % c. 47
  a'8 r4 r8 |                                             % c. 48
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 1
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 2
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 3
  r8 <cis e>8 r8 <cis e a>8 |                             % c. 4
  r8 <d fis>8 r8 <d fis a>8 |                             % c. 5
  r8 <cis e>8 r8 <cis e a>8 |                             % c. 6
  r8 <b, d a>8 r8 <d e gis>8 |                            % c. 7
  r8 <b, e gis>8 gis16 b16 d'16 b16 |                     % c. 8
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 9
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 10
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 11
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 12
  r8 <d fis a>8 r8 <d fis a>8 |                           % c. 13
  r8 <cis e a>8 r8 <d e gis>8 |                           % c. 14
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 15
  r8 <cis e a>8 r8 <b, cis f>8 |                          % c. 16
  cis4\p r4 |                                             % c. 17
  fis4 d4 |                                               % c. 18
  cis4 r4 |                                               % c. 19
  cis4 r4 |                                               % c. 20
  a4 r4 |                                                 % c. 21
  fis4 r4 |                                               % c. 22
  b4 r4 |                                                 % c. 23
  <fis a>4 cis'16 b16 a16 gis16 |                         % c. 24
  a4\mp d'4 |                                             % c. 25
  b4 gis4 |                                               % c. 26
  a4 cis'4 |                                              % c. 27
  b4 dis'4 |                                              % c. 28
  <gis, b, e>4\mf <gis, b, e>4 |                          % c. 29
  <gis, d e>4 <gis, d e>4 |                               % c. 30
  <gis, e>4 <gis, d e>4 |                                 % c. 31
  <gis, d e>8 r8 <gis, d e>8 r8 |                         % c. 32
  r8 <a, cis e>8 r8 <a, cis e>8 |                         % c. 33
  r8 <gis, d e>8 r8 <gis, d e>8 |                         % c. 34
  r8 <gis, d e>8 r8 <gis, d e>8 |                         % c. 35
  r8 <cis e>8 r8 <a, cis e>8 |                            % c. 36
  r8 <d fis>8 r8 <a, d fis>8 |                            % c. 37
  r8 <cis e>8 r8 <a, cis e>8 |                            % c. 38
  r8 <a, b, d>8 r8 <gis, d e>8 |                          % c. 39
  r8 <gis, b, e>8 r8 <gis, b, e>8 |                       % c. 40
  r8 <a, cis e>8 r8 <a, cis e>8 |                         % c. 41
  r8 <gis, d e>8 r8 <gis, d e>8 |                         % c. 42
  <f a c' f'>8\ff <a c' f'>8 <a c' f'>4 |                 % c. 43
  <a, d f>4\f <gis, d e>4 |                               % c. 44
  <a, cis e>4 <gis, d e>4 |                               % c. 45
  r8 <a cis' e'>8 r8 <a cis' e'>8 |                       % c. 46
  r8 <a cis' e'>8 r8 <a cis' e'>8 |                       % c. 47
  <a cis' e' a'>8 r4 r8 |                                 % c. 48
}

pianoDerDos = \fixed c' {
  s2 |                                                    % c. 1
  s2 |                                                    % c. 2
  s2 |                                                    % c. 3
  s2 |                                                    % c. 4
  s2 |                                                    % c. 5
  s2 |                                                    % c. 6
  s2 |                                                    % c. 7
  s2 |                                                    % c. 8
  s2 |                                                    % c. 9
  s2 |                                                    % c. 10
  s2 |                                                    % c. 11
  s2 |                                                    % c. 12
  s2 |                                                    % c. 13
  s2 |                                                    % c. 14
  s2 |                                                    % c. 15
  s2 |                                                    % c. 16
  a,2 |                                                   % c. 17
  b,2 |                                                   % c. 18
  b,2 |                                                   % c. 19
  fis,2 |                                                 % c. 20
  fis2 |                                                  % c. 21
  d2 |                                                    % c. 22
  f2 |                                                    % c. 23
  s2 |                                                    % c. 24
  s2 |                                                    % c. 25
  s2 |                                                    % c. 26
  s2 |                                                    % c. 27
  s2 |                                                    % c. 28
  s2 |                                                    % c. 29
  s2 |                                                    % c. 30
  s2 |                                                    % c. 31
  s2 |                                                    % c. 32
  s2 |                                                    % c. 33
  s2 |                                                    % c. 34
  s2 |                                                    % c. 35
  s2 |                                                    % c. 36
  s2 |                                                    % c. 37
  s2 |                                                    % c. 38
  s2 |                                                    % c. 39
  s2 |                                                    % c. 40
  s2 |                                                    % c. 41
  s2 |                                                    % c. 42
  s2 |                                                    % c. 43
  s2 |                                                    % c. 44
  s2 |                                                    % c. 45
  s2 |                                                    % c. 46
  s2 |                                                    % c. 47
  s2 |                                                    % c. 48
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,8\mf r8 a,8 r8 |                                      % c. 1
  e8 r8 e8 r8 |                                           % c. 2
  e8 r8 e8 r8 |                                           % c. 3
  a,8 r8 a,8 r8 |                                         % c. 4
  d8 r8 d8 r8 |                                           % c. 5
  cis8 r8 cis8 r8 |                                       % c. 6
  b,8 r8 e8 r8 |                                          % c. 7
  e8 r8 e8 r8 |                                           % c. 8
  a,8 r8 a,8 r8 |                                         % c. 9
  e8 r8 e8 r8 |                                           % c. 10
  e8 r8 e8 r8 |                                           % c. 11
  a,8 r8 a,8 r8 |                                         % c. 12
  d8 r8 d8 r8 |                                           % c. 13
  e8 r8 e8 r8 |                                           % c. 14
  a,8 r8 a,8 r8 |                                         % c. 15
  a,8 r8 cis8 r8 |                                        % c. 16
  fis,8\p cis8 a,8 cis8 |                                 % c. 17
  d8 b8 fis8 b8 |                                         % c. 18
  cis8 b8 f8 b8 |                                         % c. 19
  fis,8 cis8 a,8 cis8 |                                   % c. 20
  d8 a8 fis8 a8 |                                         % c. 21
  b,8 fis8 d8 fis8 |                                      % c. 22
  cis8 b8 f8 b8 |                                         % c. 23
  fis,8 cis8 a,8 cis8 |                                   % c. 24
  d2\mp |                                                 % c. 25
  d2 |                                                    % c. 26
  cis2 |                                                  % c. 27
  dis2 |                                                  % c. 28
  <e,, e,>8\mf e,8 <e,, e,>8 e,8 |                        % c. 29
  <e,, e,>8 e,8 <e,, e,>8 e,8 |                           % c. 30
  <e,, e,>8 e,8 <e,, e,>8 e,8 |                           % c. 31
  <e,, e,>8 e,8 <e,, e,>8 e,8 |                           % c. 32
  <a,, a,>8\f r8 a,8 r8 |                                 % c. 33
  <e, e>8 r8 e8 r8 |                                      % c. 34
  <e, e>8 r8 e8 r8 |                                      % c. 35
  <a,, a,>8 r8 a,8 r8 |                                   % c. 36
  <d, d>8 r8 d8 r8 |                                      % c. 37
  <cis, cis>8 r8 cis8 r8 |                                % c. 38
  <b,, b,>8 r8 <e, e>8 r8 |                               % c. 39
  <e, e>8 r8 e8 r8 |                                      % c. 40
  <a,, a,>8 r8 a,8 r8 |                                   % c. 41
  <e, e>8 r8 e8 r8 |                                      % c. 42
  <f,, f,>2\ff |                                          % c. 43
  <f,, f,>4\f <e, e>4 |                                   % c. 44
  <e, e>4 <e, e>4 |                                       % c. 45
  <a,, a,>8 r8 e,8 r8 |                                   % c. 46
  <a,, a,>8 r8 a,8 r8 |                                   % c. 47
  <a,,, a,,>8 r4 r8 |                                     % c. 48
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
