\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Rondo (music.build)"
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
  a8\f cis'8 e'8 a'8 |                                    % c. 1
  cis''4 b'16 a'16 gis'16 a'16 |                          % c. 2
  b8 e'8 gis'8 b'8 |                                      % c. 3
  d''4 cis''16 b'16 a'16 b'16 |                           % c. 4
  cis''8 a'8 e'8 cis'8 |                                  % c. 5
  d'16 e'16 fis'16 gis'16 a'16 b'16 cis''16 d''16 |       % c. 6
  e''4 d''16 cis''16 b'16 a'16 |                          % c. 7
  b'8 gis'8 e'4 |                                         % c. 8
  a8 cis'8 e'8 a'8 |                                      % c. 9
  cis''4 b'16 a'16 gis'16 a'16 |                          % c. 10
  b8 e'8 gis'8 b'8 |                                      % c. 11
  d''4 cis''16 b'16 a'16 b'16 |                           % c. 12
  d''8 a'8 fis'8 d'8 |                                    % c. 13
  cis'16 d'16 e'16 fis'16 gis'16 a'16 b'16 cis''16 |      % c. 14
  e''8 d''8 b'4 |                                         % c. 15
  a'8 e'8 a8 r8 |                                         % c. 16
  b4\p e'4 |                                              % c. 17
  gis'8. fis'16 e'4 |                                     % c. 18
  fis'4 a'4 |                                             % c. 19
  gis'2 |                                                 % c. 20
  cis''4 b'4 |                                            % c. 21
  a'8. gis'16 fis'4 |                                     % c. 22
  b8 dis'8 fis'8 a'8 |                                    % c. 23
  gis'4 r4 |                                              % c. 24
  b16\mf gis'16 e'16 gis'16 b16 gis'16 e'16 gis'16 |      % c. 25
  b16 a'16 fis'16 a'16 b16 a'16 fis'16 a'16 |             % c. 26
  b16 gis'16 e'16 gis'16 b16 b'16 gis'16 b'16 |           % c. 27
  cis'16 a'16 e'16 a'16 cis'16 a'16 e'16 a'16 |           % c. 28
  cis'16\f ais'16 fis'16 ais'16 e'16 ais'16 fis'16 ais'16 |% c. 29
  dis'16 b'16 fis'16 b'16 a'16 b'16 fis'16 b'16 |         % c. 30
  e'16 fis'16 gis'16 a'16 b'16 cis''16 d''16 e''16 |      % c. 31
  d''16 b'16 gis'16 e'16 d'16 b16 gis16 e16 |             % c. 32
  a8 cis'8 e'8 a'8 |                                      % c. 33
  cis''4 b'16 a'16 gis'16 a'16 |                          % c. 34
  b8 e'8 gis'8 b'8 |                                      % c. 35
  d''4 cis''16 b'16 a'16 b'16 |                           % c. 36
  cis''8 a'8 e'8 cis'8 |                                  % c. 37
  d'16 e'16 fis'16 gis'16 a'16 b'16 cis''16 d''16 |       % c. 38
  e''4 d''16 cis''16 b'16 a'16 |                          % c. 39
  b'8 gis'8 e'4 |                                         % c. 40
  a8 cis'8 e'8 a'8 |                                      % c. 41
  cis''4 b'16 a'16 gis'16 a'16 |                          % c. 42
  b8 e'8 gis'8 b'8 |                                      % c. 43
  d''4 cis''16 b'16 a'16 b'16 |                           % c. 44
  d'16\ff fis'16 a'16 d''16 fis''8 d''8 |                 % c. 45
  e''16 cis''16 a'16 e'16 cis'16 e'16 a'16 cis''16 |      % c. 46
  gis'16 a'16 b'16 cis''16 d''16 e''16 fis''16 gis''16 |  % c. 47
  a''8 r8 <e cis' a'>8 r8 |                               % c. 48
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  <cis e a>8\mp r8 <cis e a>8 r8 |                        % c. 1
  <e a>8 r8 <e a>8 r8 |                                   % c. 2
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 3
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 4
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 5
  <d fis a>8 r8 <d fis a>8 r8 |                           % c. 6
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 7
  <b, e gis>8 r8 gis16 a16 b16 cis'16 |                   % c. 8
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 9
  <e a>8 r8 <e a>8 r8 |                                   % c. 10
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 11
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 12
  <d fis a>8 r8 <d fis a>8 r8 |                           % c. 13
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 14
  <d e gis b>8 r8 <d e gis b>8 r8 |                       % c. 15
  <cis e a>8 r4 r8 |                                      % c. 16
  r8 <gis, b, e>8 r8 <gis, b, e>8 |                       % c. 17
  r8 <b, e>8 r8 <b, e>8 |                                 % c. 18
  r8 <b, dis fis>8 r8 <b, dis fis>8 |                     % c. 19
  r8 <b, e>8 r8 <b, e>8 |                                 % c. 20
  r8 <cis e gis>8 r8 <cis e gis>8 |                       % c. 21
  r8 <cis fis a>8 r8 <cis fis a>8 |                       % c. 22
  r8 <dis fis a>8 r8 <dis fis a>8 |                       % c. 23
  r8 <e gis b>8 r4 |                                      % c. 24
  <e, gis, b,>8\mp <e, gis, b,>8 <e, gis, b,>8 <e, gis, b,>8 |% c. 25
  <b, dis fis a>8 <b, dis fis a>8 <b, dis fis a>8 <b, dis fis a>8 |% c. 26
  <e, gis, b,>8 <e, gis, b,>8 <e, gis, b,>8 <e, gis, b,>8 |% c. 27
  <a, cis e>8 <a, cis e>8 <a, cis e>8 <a, cis e>8 |       % c. 28
  <fis, ais, cis e>8 <fis, ais, cis e>8 <fis, ais, cis e>8 <fis, ais, cis e>8 |% c. 29
  <b, dis fis a>8 <b, dis fis a>8 <b, dis fis a>8 <b, dis fis a>8 |% c. 30
  <e, gis, b, d>8 <e, gis, b, d>8 <e, gis, b, d>8 <e, gis, b, d>8 |% c. 31
  <e, gis, b, d>8 <e, gis, b, d>8 <e, gis, b, d>8 <e, gis, b, d>8 |% c. 32
  <cis e a>8\mf r8 <cis e a>8 r8 |                        % c. 33
  <e a>8 r8 <e a>8 r8 |                                   % c. 34
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 35
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 36
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 37
  <d fis a>8 r8 <d fis a>8 r8 |                           % c. 38
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 39
  <b, e gis>8 r8 gis16 a16 b16 cis'16 |                   % c. 40
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 41
  <e a>8 r8 <e a>8 r8 |                                   % c. 42
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 43
  <d e gis>8 r8 <d e gis>8 r8 |                           % c. 44
  <d fis a>8\f r8 <d fis a>8 r8 |                         % c. 45
  <cis e a>8 r8 <cis e a>8 r8 |                           % c. 46
  <d e gis b>8 r8 <d e gis b>8 r8 |                       % c. 47
  <cis e a>8 r8 <e a cis'>8 r8 |                          % c. 48
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,8\mp e8 cis8 e8 |                                     % c. 1
  cis8 a8 e8 a8 |                                         % c. 2
  b,8 gis8 d8 gis8 |                                      % c. 3
  gis,8 e8 d8 e8 |                                        % c. 4
  a,8 e8 cis8 e8 |                                        % c. 5
  fis,8 d8 a,8 d8 |                                       % c. 6
  e,8 d8 b,8 d8 |                                         % c. 7
  e,8 r4 r8 |                                             % c. 8
  a,8 e8 cis8 e8 |                                        % c. 9
  cis8 a8 e8 a8 |                                         % c. 10
  b,8 gis8 d8 gis8 |                                      % c. 11
  gis,8 e8 d8 e8 |                                        % c. 12
  d8 a8 fis8 a8 |                                         % c. 13
  e,8 cis8 a,8 cis8 |                                     % c. 14
  e,8 d8 b,8 d8 |                                         % c. 15
  a,8 e,8 a,,8 r8 |                                       % c. 16
  e,2\p |                                                 % c. 17
  gis,2 |                                                 % c. 18
  a,2 |                                                   % c. 19
  gis,2 |                                                 % c. 20
  cis2 |                                                  % c. 21
  fis,2 |                                                 % c. 22
  b,2 |                                                   % c. 23
  e,4 r4 |                                                % c. 24
  e,4\mp a,4 |                                            % c. 25
  b,4 dis,4 |                                             % c. 26
  e,4 gis,4 |                                             % c. 27
  a,4 e,4 |                                               % c. 28
  fis,4 a,4 |                                             % c. 29
  b,4 dis,4 |                                             % c. 30
  e,4 gis,4 |                                             % c. 31
  b,4 gis,4 |                                             % c. 32
  a,8\mf e8 cis8 e8 |                                     % c. 33
  cis8 a8 e8 a8 |                                         % c. 34
  b,8 gis8 d8 gis8 |                                      % c. 35
  gis,8 e8 d8 e8 |                                        % c. 36
  a,8 e8 cis8 e8 |                                        % c. 37
  fis,8 d8 a,8 d8 |                                       % c. 38
  e,8 d8 b,8 d8 |                                         % c. 39
  e,8 r4 r8 |                                             % c. 40
  a,8 e8 cis8 e8 |                                        % c. 41
  cis8 a8 e8 a8 |                                         % c. 42
  b,8 gis8 d8 gis8 |                                      % c. 43
  gis,8 e8 d8 e8 |                                        % c. 44
  d8\f a8 fis8 a8 |                                       % c. 45
  e,8 cis8 a,8 cis8 |                                     % c. 46
  e,8 d8 b,8 d8 |                                         % c. 47
  <a,, a,>8 r8 <a,, a,>8 r8 |                             % c. 48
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
