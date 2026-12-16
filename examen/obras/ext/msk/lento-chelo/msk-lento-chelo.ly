\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Romanza de la barcaza"
  subtitle = "para violonchelo y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

marcas = {
  \tempo "Lento cantabile" 4. = 50
  s1*30/1
  \bar "|."
}

% --- cello ------------------------------------------------------------
cuerdaUno = \fixed c {
  a4.\p d'4 e'8 |                                         % c. 1
  f'4 e'8 d'4. |                                          % c. 2
  bes4. g'4 f'8 |                                         % c. 3
  e'4 d'8 cis'4. |                                        % c. 4
  a'4 g'8 f'4 e'8 |                                       % c. 5
  d'4 f'8 bes'4. |                                        % c. 6
  g'4 f'8 e'4 d'8 |                                       % c. 7
  e'4. a4. |                                              % c. 8
  a4. f'4. |                                              % c. 9
  g'4 f'8 e'4. |                                          % c. 10
  a'4. g'4 f'8 |                                          % c. 11
  g'4 f'8 d'4 b8 |                                        % c. 12
  d'4. g'4 bes'8 |                                        % c. 13
  a'4 f'8 e'4.~ |                                         % c. 14
  e'4 d'4.~ d'8 |                                         % c. 15
  a4. r4. |                                               % c. 16
  c'4\mp f'8 a'4. |                                       % c. 17
  bes'4 a'8 g'4. |                                        % c. 18
  e'4 f'8 g'4 bes'8 |                                     % c. 19
  a'2 r4 |                                                % c. 20
  d'4 g'8 bes'4. |                                        % c. 21
  c''4 bes'8 g'4 e'8 |                                    % c. 22
  f'4 a'8 c''4 bes'8 |                                    % c. 23
  a'2 r4 |                                                % c. 24
  d'4\mf g'8 bes'4 f'8 |                                  % c. 25
  d''4.\f bes'4 gis'8 |                                   % c. 26
  a'4\mf f'8 e'4 d'8 |                                    % c. 27
  cis'4 e'8 a4. |                                         % c. 28
  a4.\p d'8 e'8 f'8 |                                     % c. 29
  g'4 f'8 d'4. |                                          % c. 30
  bes4 d'8 g'4 a'8 |                                      % c. 31
  g'4 e'8 cis'4. |                                        % c. 32
  a'4 g'8 f'4 e'8 |                                       % c. 33
  d'4 f'8 bes'4. |                                        % c. 34
  a'4 g'8 f'4. |                                          % c. 35
  e'4 g'8 bes'4 g'8 |                                     % c. 36
  g'4 f'8 es'4. |                                         % c. 37
  d'4. cis'4. |                                           % c. 38
  d'4.\pp a4. |                                           % c. 39
  d2. |                                                   % c. 40
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r8 <a d' f'>8 r4 <a d' f'>8 r8 |                        % c. 1
  r8 <bes d' f'>8 r4 <bes d' f'>8 r8 |                    % c. 2
  r8 <bes d' g'>8 r4 <bes d' g'>8 r8 |                    % c. 3
  r8 <a cis' g'>8 r4 <a cis' g'>8 r8 |                    % c. 4
  r8 <d' f'>8 r4 <d' f'>8 r8 |                            % c. 5
  r8 <d' f'>8 r4 <d' f'>8 r8 |                            % c. 6
  r8 <bes d' g'>8 r4 <bes d' g'>8 r8 |                    % c. 7
  r8 <cis' e' a'>8 r8 e'8 d'8 cis'8 |                     % c. 8
  r8 <d' f' a'>8 r4 <d' f' a'>8 r8 |                      % c. 9
  r8 <cis' g' a'>8 r4 <cis' g' a'>8 r8 |                  % c. 10
  r8 <c' f' a'>8 r4 <c' f' a'>8 r8 |                      % c. 11
  r8 <b f' g'>8 r4 <b f' g'>8 r8 |                        % c. 12
  r8 <d' g'>8 r4 <d' g'>8 r8 |                            % c. 13
  r8 <d' f' a'>8 r4 <a cis' g'>8 r8 |                     % c. 14
  r8 <a d'>8 r4 <a d' f'>8 r8 |                           % c. 15
  r8 <a d' f'>8 r8 g'4 e'8 |                              % c. 16
  a'4.\mp f'4. |                                          % c. 17
  g'4. f'4. |                                             % c. 18
  e'4. g'4. |                                             % c. 19
  a'2 c'8 f'8 |                                           % c. 20
  g'4. d'4. |                                             % c. 21
  e'4. g'4. |                                             % c. 22
  a'4. f'4. |                                             % c. 23
  f'2 c'8 d'8 |                                           % c. 24
  g'4. f'4. |                                             % c. 25
  <d f gis d' f'>4.\f <d f gis d'>4. |                    % c. 26
  <d' f' a'>4.\mp <a cis' g'>4. |                         % c. 27
  <g cis' e'>4. a8 cis'8 e'8 |                            % c. 28
  r8 <a d' f'>8 r4 <a d'>8 r8 |                           % c. 29
  r8 <bes d' f'>8 r4 <bes d' f'>8 r8 |                    % c. 30
  r8 <bes d' g'>8 r4 <bes d' g'>8 r8 |                    % c. 31
  r8 <a cis' g'>8 r4 <a cis' g'>8 r8 |                    % c. 32
  r8 <d' f'>8 r4 <d' f'>8 r8 |                            % c. 33
  r8 <d' f'>8 r4 <d' f'>8 r8 |                            % c. 34
  r8 <f' g'>8 r4 <bes f' g'>8 r8 |                        % c. 35
  r8 <d' g'>8 r4 <d' g'>8 r8 |                            % c. 36
  r8 <bes es' g'>8 r4 <bes es' g'>8 r8 |                  % c. 37
  r8 <a d' f'>8 r4 <a cis' g'>8 r8 |                      % c. 38
  r8 <a d' f'>8 r4 <a d' f'>8 r8 |                        % c. 39
  <f a d'>2. |                                            % c. 40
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
  <c' f'>2. |                                             % c. 17
  f'2. |                                                  % c. 18
  c'2. |                                                  % c. 19
  <f c'>2. |                                              % c. 20
  d'2. |                                                  % c. 21
  <bes c'>2. |                                            % c. 22
  f'2. |                                                  % c. 23
  <c' d'>2. |                                             % c. 24
  f'2. |                                                  % c. 25
  s2. |                                                   % c. 26
  s2. |                                                   % c. 27
  s2. |                                                   % c. 28
  s2. |                                                   % c. 29
  s2. |                                                   % c. 30
  s2. |                                                   % c. 31
  s2. |                                                   % c. 32
  s2. |                                                   % c. 33
  s2. |                                                   % c. 34
  s2. |                                                   % c. 35
  s2. |                                                   % c. 36
  s2. |                                                   % c. 37
  s2. |                                                   % c. 38
  s2. |                                                   % c. 39
  s2. |                                                   % c. 40
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  d,8\p a,8 d8 f8 d8 a,8 |                                % c. 1
  d,8 bes,8 d8 f8 d8 bes,8 |                              % c. 2
  g,8 d8 g8 bes8 g8 d8 |                                  % c. 3
  a,8 e8 g8 cis'8 g8 e8 |                                 % c. 4
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 5
  bes,,8 f,8 bes,8 d8 bes,8 f,8 |                         % c. 6
  e,8 d8 g8 bes8 g8 d8 |                                  % c. 7
  a,,8 e,8 a,8 cis8 a,8 e,8 |                             % c. 8
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 9
  cis,8 a,8 cis8 e8 cis8 a,8 |                            % c. 10
  c,8 a,8 c8 f8 c8 a,8 |                                  % c. 11
  b,,8 g,8 b,8 d8 b,8 g,8 |                               % c. 12
  bes,,8 g,8 bes,8 d8 bes,8 g,8 |                         % c. 13
  a,,8 f,8 a,8 a,,8 e,8 g,8 |                             % c. 14
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 15
  d,8 a,8 d8 c,8 g,8 bes,8 |                              % c. 16
  f,4.\mp <f c'>4. |                                      % c. 17
  g,4. <g d'>4. |                                         % c. 18
  c,4. <c g>4. |                                          % c. 19
  f,4. <f c'>4. |                                         % c. 20
  g,4. <g d'>4. |                                         % c. 21
  c,4. <c g>4. |                                          % c. 22
  a,,4. <a, e>4. |                                        % c. 23
  d,4. <d a>4. |                                          % c. 24
  g,,4. <g, d>4. |                                        % c. 25
  <bes,,, bes,,>2.\f |                                    % c. 26
  a,,4.\mp a,,4. |                                        % c. 27
  a,,4. <a, e>4. |                                        % c. 28
  d,16\p a,16 d16 f16 d16 a,16 d,16 a,16 d16 f16 d16 a,16 |% c. 29
  d,16 bes,16 d16 f16 d16 bes,16 d,16 bes,16 d16 f16 d16 bes,16 |% c. 30
  g,16 d16 g16 bes16 g16 d16 g,16 d16 g16 bes16 g16 d16 | % c. 31
  a,,16 e,16 g,16 cis16 g,16 e,16 a,,16 e,16 g,16 cis16 g,16 e,16 |% c. 32
  d,16 a,16 d16 f16 d16 a,16 d,16 a,16 d16 f16 d16 a,16 | % c. 33
  bes,,16 f,16 bes,16 d16 bes,16 f,16 bes,,16 f,16 bes,16 d16 bes,16 f,16 |% c. 34
  g,,16 d,16 f,16 bes,16 f,16 d,16 g,,16 d,16 f,16 bes,16 f,16 d,16 |% c. 35
  e,16 d16 g16 bes16 g16 d16 e,16 d16 g16 bes16 g16 d16 | % c. 36
  g,16 es16 g16 bes16 g16 es16 g,16 es16 g16 bes16 g16 es16 |% c. 37
  a,,16 f,16 a,16 d16 a,16 f,16 a,,16 e,16 g,16 cis16 g,16 e,16 |% c. 38
  d,16\pp a,16 d16 f16 d16 a,16 d,16 a,16 d16 f16 d16 a,16 |% c. 39
  <d,, d,>2. |                                            % c. 40
}

cello = { \clef bass \global \cuerdaUno }
pianoDer = { \clef treble \global << \pianoDerUno \\ \pianoDerDos >> }
pianoIzq = { \clef bass \global \pianoIzqUno }

partitura = <<
  \new Staff = "cello" \with { instrumentName = "Violonchelo" shortInstrumentName = "Vc." midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" shortInstrumentName = "Pno." } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
