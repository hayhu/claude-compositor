\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Romanza en re menor"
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
  s1*63/2
  \bar "|."
}

% --- cello ------------------------------------------------------------
cuerdaUno = \fixed c {
  r2. |                                                   % c. 1
  r2. |                                                   % c. 2
  a4.\p d'4 e'8 |                                         % c. 3
  f'4. e'4 d'8 |                                          % c. 4
  d'4. cis'4 e'8 |                                        % c. 5
  f'4 e'8 d'4. |                                          % c. 6
  f'4\mp g'8 a'4 bes'8 |                                  % c. 7
  g'4. f'4 e'8 |                                          % c. 8
  f'4\mf a'8 gis'4 b'8 |                                  % c. 9
  a'4. r4. |                                              % c. 10
  a4.\p d'4 e'8 |                                         % c. 11
  f'4. fis'4 a'8 |                                        % c. 12
  bes'4.\mf a'4 g'8 |                                     % c. 13
  g'4 es'8 cis'4. |                                       % c. 14
  d'4\mp f'8 e'4 g'8 |                                    % c. 15
  f'4. d'4 e'8 |                                          % c. 16
  f'4 g'8 e'4 cis'8 |                                     % c. 17
  d'4.\p r4. |                                            % c. 18
  r8 f'8 g'8 a'4. |                                       % c. 19
  r8 bes'8 a'8 g'4. |                                     % c. 20
  c''2 bes'8 a'8 |                                        % c. 21
  bes'4 a'8 g'4 e'8 |                                     % c. 22
  r8 a'8 bes'8 c''4. |                                    % c. 23
  r8 bes'8 a'8 gis'4. |                                   % c. 24
  g'4\mf a'8 bes'4 c''8 |                                 % c. 25
  a'4 f'8 fis'4 a'8 |                                     % c. 26
  g'4.\f bes'4 c''8 |                                     % c. 27
  d''4. c''4 bes'8 |                                      % c. 28
  g'4.\mf e'4 cis'8 |                                     % c. 29
  e'2\p~ e'8 r8 |                                         % c. 30
  a4.\p d'4 e'8 |                                         % c. 31
  f'4. e'4 d'8 |                                          % c. 32
  d'4. cis'4 e'8 |                                        % c. 33
  f'4 e'8 d'4. |                                          % c. 34
  f'4\mp g'8 a'4 bes'8 |                                  % c. 35
  g'4. f'4 e'8 |                                          % c. 36
  f'4\p g'8 e'4 cis'8 |                                   % c. 37
  d'4. r4. |                                              % c. 38
  a2.\pp |                                                % c. 39
  bes4. a4. |                                             % c. 40
  g4. f4. |                                               % c. 41
  d2. |                                                   % c. 42
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r2. |                                                   % c. 1
  r2. |                                                   % c. 2
  r2. |                                                   % c. 3
  r2. |                                                   % c. 4
  r2. |                                                   % c. 5
  r2. |                                                   % c. 6
  r2. |                                                   % c. 7
  r2. |                                                   % c. 8
  r2. |                                                   % c. 9
  r4. e'8 cis'8 a8 |                                      % c. 10
  r8 <d' f'>4 r8 <d' f'>4 |                               % c. 11
  r8 <d' f'>4 r8 <c' fis'>4 |                             % c. 12
  r8 <d' g'>4 r8 <d' g'>4 |                               % c. 13
  r8 <es' g'>4 r8 <cis' g'>4 |                            % c. 14
  r8 <d' f'>4 r8 <cis' g'>4 |                             % c. 15
  r8 <d' f'>4 r8 <d' g'>4 |                               % c. 16
  r8 <d' f'>4 r8 <cis' e'>4 |                             % c. 17
  r8 <d' f'>4 g'8\p e'8 c'8 |                             % c. 18
  <f, a, c>4\mp <f, a, c>8 <f, a, c>4 <f, a, c>8 |        % c. 19
  <f, bes, d>4 <f, bes, d>8 <e, g, bes,>4 <e, g, bes,>8 | % c. 20
  <e, a, c>4 <e, a, c>8 <f, a, d>4 <f, a, d>8 |           % c. 21
  <f, bes, d>4 <f, bes, d>8 <e, g, bes,>4 <e, g, bes,>8 | % c. 22
  <f, a, c>4 <f, a, c>8 <f, a, c>4 <f, a, c>8 |           % c. 23
  <f, bes, d>4 <f, bes, d>8 <f, gis, cis>4 <f, gis, cis>8 |% c. 24
  <f, bes, d>4 <f, bes, d>8 <e, g, bes,>4 <e, g, bes,>8 | % c. 25
  <f, a, c>4 <f, a, c>8 <fis, a, c>4 <fis, a, c>8 |       % c. 26
  <g, bes, d>4\mf <g, bes, d>8 <e, g, bes,>4 <e, g, bes,>8 |% c. 27
  <f, bes, d>4.\f <f, bes, d>4. |                         % c. 28
  <g, bes, d>4\mf <g, bes, d>8 <e, g, cis>4 <e, g, cis>8 |% c. 29
  r4. g'8 e'8 cis'8 |                                     % c. 30
  f'4.\pp e'4. |                                          % c. 31
  d'4. cis'4. |                                           % c. 32
  bes4. a4. |                                             % c. 33
  a2. |                                                   % c. 34
  f'4.\p d'4. |                                           % c. 35
  es'4. cis'4. |                                          % c. 36
  a4. g4. |                                               % c. 37
  <f a>4. <a f'>8 <f d'>8 <d a>8 |                        % c. 38
  a4.\pp d'4 e'8 |                                        % c. 39
  f'4. e'4 d'8 |                                          % c. 40
  <g bes>4. <f a>4. |                                     % c. 41
  <fis a d'>2. |                                          % c. 42
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  d,8\p a,8 d8 f8 d8 a,8 |                                % c. 1
  d,8 bes,8 g8 d,8 a,8 f8 |                               % c. 2
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 3
  bes,,8 f,8 d8 a,8 cis8 g8 |                             % c. 4
  g,8 d8 bes8 a,8 cis8 g8 |                               % c. 5
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 6
  bes,,8 f,8 d8 g,8 d8 bes8 |                             % c. 7
  e,8 bes,8 g8 a,8 cis8 g8 |                              % c. 8
  f,8 a,8 d8 e,8 gis,8 d8 |                               % c. 9
  a,8 e8 a8 cis'8 a8 e8 |                                 % c. 10
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 11
  bes,,8 f,8 d8 d,8 fis,8 c8 |                            % c. 12
  g,8 d8 g8 bes8 g8 d8 |                                  % c. 13
  g,8 es8 bes8 a,8 cis8 g8 |                              % c. 14
  a,8 d8 f8 a,8 cis8 g8 |                                 % c. 15
  bes,,8 f,8 d8 g,8 d8 bes8 |                             % c. 16
  a,8 d8 f8 a,8 cis8 g8 |                                 % c. 17
  d,8 a,8 f8 c,8 g,8 bes,8 |                              % c. 18
  f,4.\mp c4. |                                           % c. 19
  bes,4. c4. |                                            % c. 20
  a,4. d4. |                                              % c. 21
  g,4. c4. |                                              % c. 22
  f,4. es,4. |                                            % c. 23
  bes,4. bes,4. |                                         % c. 24
  g,4. c4. |                                              % c. 25
  f,4. d,4. |                                             % c. 26
  g,4.\mf c,4. |                                          % c. 27
  bes,,4.\f f,4. |                                        % c. 28
  e,4.\mf a,4. |                                          % c. 29
  a,8\p cis8 e8 g8 e8 cis8 |                              % c. 30
  d,8\pp a,8 d8 f8 d8 a,8 |                               % c. 31
  bes,,8 g,8 d8 a,8 cis8 g8 |                             % c. 32
  g,8 d8 bes8 a,8 cis8 g8 |                               % c. 33
  d,8 a,8 f8 c,8 a,8 f8 |                                 % c. 34
  bes,,8\p f,8 d8 g,8 d8 bes8 |                           % c. 35
  g,8 es8 bes8 a,8 cis8 g8 |                              % c. 36
  a,8 d8 f8 a,8 cis8 g8 |                                 % c. 37
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 38
  <d, a,>2.\pp |                                          % c. 39
  <d, bes,>4. <d, a,>4. |                                 % c. 40
  <d, bes,>4. <d, a,>4. |                                 % c. 41
  <d, a,>2. |                                             % c. 42
}

cello = { \clef bass \global \cuerdaUno }
pianoDer = { \clef treble \global \pianoDerUno }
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
