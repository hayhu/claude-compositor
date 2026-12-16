\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Rondó en la mayor"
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
  e'8\mf cis'16 a16 cis'8 e'8 |                           % c. 1
  a'4 gis'8 fis'8 |                                       % c. 2
  e'8 d'16 b16 gis8 b8 |                                  % c. 3
  a8 cis'8 e'4 |                                          % c. 4
  fis'4 e'8 d'8 |                                         % c. 5
  cis'8 a16 cis'16 e'8 a'8 |                              % c. 6
  fis'8 dis'16 b16 dis'8 fis'8 |                          % c. 7
  e'16 b16 gis16 b16 e'4 |                                % c. 8
  a'8\f e'16 cis'16 e'8 a'8 |                             % c. 9
  cis''4 b'8 a'8 |                                        % c. 10
  d''16 a'16 fis'16 a'16 d''16 a'16 fis'16 a'16 |         % c. 11
  b'16 gis'16 e'16 gis'16 b'16 gis'16 e'16 gis'16 |       % c. 12
  cis''16 a'16 e'16 a'16 cis''16 a'16 e'16 a'16 |         % c. 13
  d''16 a'16 fis'16 a'16 d''16 b'16 fis'16 b'16 |         % c. 14
  cis''8 a'8 b'8 gis'8 |                                  % c. 15
  a'4 r4 |                                                % c. 16
  b4\p e'4 |                                              % c. 17
  gis'4 fis'8 e'8 |                                       % c. 18
  cis'4 b8 a8 |                                           % c. 19
  cis'8 b8 a8 fis8 |                                      % c. 20
  b4 e'4 |                                                % c. 21
  gis'4 fis'8 gis'8 |                                     % c. 22
  ais'4 gis'8 fis'8 |                                     % c. 23
  fis'8 dis'8 b4 |                                        % c. 24
  e16\mf fis16 gis16 a16 b16 cis'16 dis'16 e'16 |         % c. 25
  a'16 e'16 cis'16 a'16 b'16 fis'16 dis'16 a'16 |         % c. 26
  gis'16 e'16 b'16 e'16 gis'16 e'16 b'16 e'16 |           % c. 27
  fis'16 dis'16 b16 dis'16 fis'16 dis'16 b16 dis'16 |     % c. 28
  e'16\f d'16 b16 d'16 e'16 d'16 b16 gis16 |              % c. 29
  e16 gis16 b16 d'16 e'16 gis'16 b'16 d''16 |             % c. 30
  e''16\ff d''16 b'16 a'16 gis'16 fis'16 e'16 d'16 |      % c. 31
  b8\mf cis'8 d'4 |                                       % c. 32
  e'8\f cis'16 a16 cis'8 e'8 |                            % c. 33
  a'4 gis'8 fis'8 |                                       % c. 34
  e'8 d'16 b16 gis8 b8 |                                  % c. 35
  a8 cis'8 e'4 |                                          % c. 36
  fis'4 e'8 d'8 |                                         % c. 37
  cis'8 a16 cis'16 e'8 a'8 |                              % c. 38
  fis'8 dis'16 b16 dis'8 fis'8 |                          % c. 39
  e'16 b16 gis16 b16 e'4 |                                % c. 40
  a'8 e'16 cis'16 e'8 a'8 |                               % c. 41
  cis''4 b'8 a'8 |                                        % c. 42
  d''16 a'16 fis'16 a'16 d''16 a'16 fis'16 a'16 |         % c. 43
  b'16 gis'16 e'16 gis'16 b'16 gis'16 e'16 gis'16 |       % c. 44
  cis''16 a'16 e'16 a'16 cis''16 a'16 e'16 a'16 |         % c. 45
  d''16 a'16 fis'16 a'16 d''16 b'16 fis'16 b'16 |         % c. 46
  cis''16\ff a'16 e'16 a'16 b'16 gis'16 d'16 gis'16 |     % c. 47
  a'8 r8 <a e' a'>8 r8 |                                  % c. 48
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 1
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 2
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 3
  r8 <cis e a>8 e16 fis16 gis16 a16 |                     % c. 4
  r8 <d fis a>8 r8 <d fis a>8 |                           % c. 5
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 6
  r8 <dis fis a>8 r8 <dis fis a>8 |                       % c. 7
  r8 <e gis b>8 r8 <e gis b>8 |                           % c. 8
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 9
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 10
  r8 <d fis a>8 r8 <d fis a>8 |                           % c. 11
  r8 <d e gis>8 r8 <d e gis>8 |                           % c. 12
  r8 <cis e a>8 r8 <cis e a>8 |                           % c. 13
  r8 <d fis a>8 r8 <d fis b>8 |                           % c. 14
  r8 <cis e a>8 r8 <d e gis>8 |                           % c. 15
  r8 <cis e a>8 r8 <dis fis a>8 |                         % c. 16
  e,16\p b,16 gis,16 b,16 e,16 b,16 gis,16 b,16 |         % c. 17
  e,16 b,16 gis,16 b,16 e,16 b,16 gis,16 b,16 |           % c. 18
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 19
  b,16 fis16 dis16 fis16 b,16 fis16 dis16 fis16 |         % c. 20
  e,16 b,16 gis,16 b,16 e,16 b,16 gis,16 b,16 |           % c. 21
  cis,16 gis,16 e,16 gis,16 cis,16 gis,16 e,16 gis,16 |   % c. 22
  fis,16 cis16 ais,16 cis16 fis,16 cis16 ais,16 cis16 |   % c. 23
  b,16 fis16 dis16 fis16 b,16 cis16 dis16 e16 |           % c. 24
  r8 <e, gis, b,>8 r8 <e, gis, b,>8 |                     % c. 25
  r8 <e, a, cis>8 r8 <dis, fis, a,>8 |                    % c. 26
  r8 <e, gis, b,>8 r8 <e, gis, b,>8 |                     % c. 27
  r8 <dis, fis, a,>8 r8 <dis, fis, a,>8 |                 % c. 28
  r8 <d, e, gis,>8 r8 <d, e, gis,>8 |                     % c. 29
  r8 <d, e, gis,>8 r8 <d, e, gis,>8 |                     % c. 30
  <d e gis b>4\ff <d e gis b>4 |                          % c. 31
  r2 |                                                    % c. 32
  <cis e a>4\f <cis e a>4 |                               % c. 33
  <cis e a>4 <cis e a>4 |                                 % c. 34
  <d e gis>4 <d e gis>4 |                                 % c. 35
  <cis e a>4 <e, e>16 <fis, fis>16 <gis, gis>16 <a, a>16 |% c. 36
  <d fis a>4 <d fis a>4 |                                 % c. 37
  <cis e a>4 <cis e a>4 |                                 % c. 38
  <dis fis a>4 <dis fis a>4 |                             % c. 39
  <e gis b>4 <e gis b>4 |                                 % c. 40
  <cis e a>4 <cis e a>4 |                                 % c. 41
  <cis e a>4 <cis e a>4 |                                 % c. 42
  <d fis a>4 <d fis a>4 |                                 % c. 43
  <d e gis>4 <d e gis>4 |                                 % c. 44
  <cis e a>4 <cis e a>4 |                                 % c. 45
  <d fis a>4 <d fis b>4 |                                 % c. 46
  <cis e a>4\ff <d e gis>4 |                              % c. 47
  <a, cis e a>8 r8 <a, cis e a>8 r8 |                     % c. 48
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,8\mp r8 e,8 r8 |                                      % c. 1
  a,8 r8 e,8 r8 |                                         % c. 2
  e,8 r8 b,8 r8 |                                         % c. 3
  a,8 r8 e,8 r8 |                                         % c. 4
  d,8 r8 a,8 r8 |                                         % c. 5
  a,8 r8 e,8 r8 |                                         % c. 6
  b,8 r8 fis,8 r8 |                                       % c. 7
  e,8 r8 b,8 r8 |                                         % c. 8
  a,8\mf r8 e,8 r8 |                                      % c. 9
  a,8 r8 e,8 r8 |                                         % c. 10
  d,8 r8 a,8 r8 |                                         % c. 11
  e,8 r8 b,8 r8 |                                         % c. 12
  cis,8 r8 e,8 r8 |                                       % c. 13
  d,8 r8 b,8 r8 |                                         % c. 14
  e,8 r8 e,8 r8 |                                         % c. 15
  a,8 r8 b,8 r8 |                                         % c. 16
  e,2\p |                                                 % c. 17
  gis,2 |                                                 % c. 18
  a,2 |                                                   % c. 19
  b,2 |                                                   % c. 20
  e,2 |                                                   % c. 21
  cis,2 |                                                 % c. 22
  fis,2 |                                                 % c. 23
  b,4 b,4 |                                               % c. 24
  e,8\mp r8 e,8 r8 |                                      % c. 25
  a,8 r8 b,8 r8 |                                         % c. 26
  e,8 r8 b,8 r8 |                                         % c. 27
  b,8 r8 fis,8 r8 |                                       % c. 28
  e,8\f r8 e,8 r8 |                                       % c. 29
  e,8 r8 e,8 r8 |                                         % c. 30
  <e,, e,>4\ff <e,, e,>4 |                                % c. 31
  r2 |                                                    % c. 32
  a,16\f e16 cis16 e16 a,16 e16 cis16 e16 |               % c. 33
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 34
  e,16 b,16 d16 b,16 e,16 b,16 d16 b,16 |                 % c. 35
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 36
  d,16 a,16 fis16 a,16 d,16 a,16 fis16 a,16 |             % c. 37
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 38
  b,16 fis16 dis16 fis16 b,16 fis16 dis16 fis16 |         % c. 39
  e,16 b,16 gis16 b,16 e,16 b,16 gis16 b,16 |             % c. 40
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 41
  a,16 e16 cis16 e16 a,16 e16 cis16 e16 |                 % c. 42
  d,16 a,16 fis16 a,16 d,16 a,16 fis16 a,16 |             % c. 43
  e,16 b,16 d16 b,16 e,16 b,16 d16 b,16 |                 % c. 44
  cis,16 a,16 e16 a,16 cis,16 a,16 e16 a,16 |             % c. 45
  d,16 a,16 fis16 a,16 b,16 fis16 d16 fis16 |             % c. 46
  e,16\ff a,16 cis16 a,16 e,16 b,16 d16 b,16 |            % c. 47
  a,8 r8 <a,, a,>8 r8 |                                   % c. 48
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
