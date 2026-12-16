\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Romanza (music.build)"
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
  a4.\mp f'4 e'8 |                                        % c. 3
  d'4 c'8 bes4 a8 |                                       % c. 4
  bes4 a8 g8 f8 e8 |                                      % c. 5
  f4 d8 a4. |                                             % c. 6
  d'4. bes'4 a'8 |                                        % c. 7
  g'4 f'8 es'4 d'8 |                                      % c. 8
  cis'4 e'8 a'4 g'8 |                                     % c. 9
  f'4 d'8 e'4. |                                          % c. 10
  a4. f'4 e'8 |                                           % c. 11
  d'4 c'8 bes4 d'8 |                                      % c. 12
  e'4 g'8 bes'4 g'8 |                                     % c. 13
  a'4. f'4 c'8 |                                          % c. 14
  f'4\mf bes'8 d''4 c''8 |                                % c. 15
  bes'4 g'8 e'4 cis'8 |                                   % c. 16
  d'4 a'8 g'4 e'8 |                                       % c. 17
  d'2\p~ d'8 r8 |                                         % c. 18
  c'8\mp f'8 a'8 c''4. |                                  % c. 19
  bes'4 a'8 g'4. |                                        % c. 20
  f'8 a'8 d''8 c''4 a'8 |                                 % c. 21
  g'2~ g'8 r8 |                                           % c. 22
  c'8 f'8 a'8 c''4 bes'8 |                                % c. 23
  bes'4 a'8 g'4 d'8 |                                     % c. 24
  e'4 g'8 bes'4 a'8 |                                     % c. 25
  a'2~ a'8 r8 |                                           % c. 26
  d'8\mf f'8 bes'8 d''4 c''8 |                            % c. 27
  bes'4 g'8 e'4. |                                        % c. 28
  cis'4 e'8 g'4 bes'8 |                                   % c. 29
  a'4 e'8 cis'4 a8 |                                      % c. 30
  f4.\p d'4 c'8 |                                         % c. 31
  bes4 a8 g4. |                                           % c. 32
  e4 cis8 a,4. |                                          % c. 33
  d4 f8 a8 d'8 f'8 |                                      % c. 34
  f'4\mf bes'8 d''4 c''8 |                                % c. 35
  bes'4\f d''8 f''4 e''8 |                                % c. 36
  d''4 bes'8 g'8 e'8 cis'8 |                              % c. 37
  d'2~ d'8 f'8 |                                          % c. 38
  bes'4 a'8 g'4 e'8 |                                     % c. 39
  d'2\p~ d'8 r8 |                                         % c. 40
  a4.\pp f4 e8 |                                          % c. 41
  d2. |                                                   % c. 42
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r2. |                                                   % c. 1
  r4 a8 f'4 e'8 |                                         % c. 2
  d'4. r4. |                                              % c. 3
  r2. |                                                   % c. 4
  r2. |                                                   % c. 5
  r4. f'4 e'8 |                                           % c. 6
  d'4. r4. |                                              % c. 7
  r2. |                                                   % c. 8
  r2. |                                                   % c. 9
  r4. e'4 g'8 |                                           % c. 10
  f'4. <d' f'>4. |                                        % c. 11
  r4. <bes d'>4. |                                        % c. 12
  r4. <c' e'>4. |                                         % c. 13
  r4. <a c'>4. |                                          % c. 14
  r4. <f' bes'>4. |                                       % c. 15
  r4. <e' g'>4. |                                         % c. 16
  r4. <cis' g'>4. |                                       % c. 17
  r4 a8 f'4 e'8 |                                         % c. 18
  f'4. r4. |                                              % c. 19
  r2. |                                                   % c. 20
  r2. |                                                   % c. 21
  r4. c'8 e'8 g'8 |                                       % c. 22
  a'4. r4. |                                              % c. 23
  r4. <d' g'>4. |                                         % c. 24
  r4. <c' e'>4. |                                         % c. 25
  r4. f'8 g'8 a'8 |                                       % c. 26
  bes'4. r4. |                                            % c. 27
  r4. <bes d'>4. |                                        % c. 28
  r4. <e' g' bes'>4. |                                    % c. 29
  r2. |                                                   % c. 30
  a4.\mp f'4 e'8 |                                        % c. 31
  d'4 c'8 bes4 a8 |                                       % c. 32
  bes4 a8 g8 f8 e8 |                                      % c. 33
  f4 d8 a4. |                                             % c. 34
  r8 <d f>8 <d f>8 r8 <d f>8 <d f>8 |                     % c. 35
  r8 <bes, d g>8 <bes, d g>8 r8 <bes, d g>8 <bes, d g>8 | % c. 36
  r8 <g, bes, d>8 <g, bes, d>8 r8 <g, cis e>8 <g, cis e>8 |% c. 37
  r8 <f bes>8 <f bes>8 r8 <f bes>8 <f bes>8 |             % c. 38
  r8 <d g>8 <d g>8 r8 <cis e>8 <cis g>8 |                 % c. 39
  r4. f'4 e'8 |                                           % c. 40
  d'4.\pp r4. |                                           % c. 41
  <d f a>2. |                                             % c. 42
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  d,8\p a,8 d8 f8 d8 a,8 |                                % c. 1
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 2
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 3
  bes,,8 g,8 d8 g8 d8 g,8 |                               % c. 4
  a,,8 e,8 g,8 cis8 g,8 e,8 |                             % c. 5
  d,8 a,8 d8 f8 a8 f8 |                                   % c. 6
  bes,,8 f,8 bes,8 d8 bes,8 f,8 |                         % c. 7
  g,,8 d,8 g,8 bes,8 g,8 d,8 |                            % c. 8
  a,,8 e,8 g,8 cis8 g,8 e,8 |                             % c. 9
  a,,8 e,8 a,8 cis8 a,8 e,8 |                             % c. 10
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 11
  bes,,8 g,8 d8 g8 d8 g,8 |                               % c. 12
  c,8 g,8 bes,8 e8 bes,8 g,8 |                            % c. 13
  f,8 c8 f8 a8 f8 c8 |                                    % c. 14
  bes,,8 f,8 bes,8 d8 bes,8 f,8 |                         % c. 15
  e,8 bes,8 g8 a,8 cis8 g8 |                              % c. 16
  a,8 d8 f8 a,8 cis8 g8 |                                 % c. 17
  d,8 a,8 f8 d4. |                                        % c. 18
  f,8 c8 a8 c'8 a8 c8 |                                   % c. 19
  e,8 c8 g8 bes8 g8 c8 |                                  % c. 20
  d,8 a,8 f8 a8 f8 a,8 |                                  % c. 21
  c,8 g,8 e8 g8 e8 g,8 |                                  % c. 22
  a,8 c8 f8 c'8 f8 c8 |                                   % c. 23
  g,8 d8 bes8 d'8 bes8 d8 |                               % c. 24
  c,8 g,8 e8 bes8 e8 g,8 |                                % c. 25
  f,8 c8 a8 f8 c8 a,8 |                                   % c. 26
  bes,,8 f,8 d8 f8 d8 f,8 |                               % c. 27
  e,8 bes,8 d8 g8 d8 bes,8 |                              % c. 28
  a,,8 e,8 g,8 cis8 g,8 e,8 |                             % c. 29
  a,,8 e,8 a,8 cis8 e8 g8 |                               % c. 30
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 31
  bes,,8 g,8 d8 g8 d8 g,8 |                               % c. 32
  a,,4. e,4. |                                            % c. 33
  d,2. |                                                  % c. 34
  bes,,4. f,4. |                                          % c. 35
  g,,4. d,4. |                                            % c. 36
  e,4. a,,4. |                                            % c. 37
  bes,,4. f,4. |                                          % c. 38
  g,,4. a,,4. |                                           % c. 39
  d,8 a,8 d8 f8 d8 a,8 |                                  % c. 40
  d,8\pp a,8 f8 a,8 f8 a,8 |                              % c. 41
  <d,, d,>2. |                                            % c. 42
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
