\version "2.24.4"
\include "compositor.ly"

% Generado por herramientas/notas_a_ly.py a partir de notas cuantizadas (obra de un sistema externo).

\header {
  title = "Vals en la menor"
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
  s1*69/2
  \bar "|."
}

% --- violin ------------------------------------------------------------
cuerdaUno = \fixed c' {
  e'2\mp dis'4 |                                          % c. 1
  e'4 a'4 g'4 |                                           % c. 2
  f'2 e'4 |                                               % c. 3
  d'2 b4 |                                                % c. 4
  c'4 e'4 a'4 |                                           % c. 5
  a'4 g'4 f'4 |                                           % c. 6
  fis'4 e'4 dis'4 |                                       % c. 7
  e'2. |                                                  % c. 8
  e'2\mf dis'4 |                                          % c. 9
  e'4 c''4 b'4 |                                          % c. 10
  a'2 f'4 |                                               % c. 11
  d'2 e'4 |                                               % c. 12
  a'4 g'4 f'4 |                                           % c. 13
  f'4 e'4 d'4 |                                           % c. 14
  c'2 b4 |                                                % c. 15
  a4 r2 |                                                 % c. 16
  g4\p c'2 |                                              % c. 17
  d'4 e'2 |                                               % c. 18
  f'4 e'4 d'4 |                                           % c. 19
  b2. |                                                   % c. 20
  a4 d'2 |                                                % c. 21
  e'4 f'2 |                                               % c. 22
  g'4 f'4 e'4 |                                           % c. 23
  d'2. |                                                  % c. 24
  g4\mp c'2 |                                             % c. 25
  e'4 g'2 |                                               % c. 26
  a'4\mf c''2 |                                           % c. 27
  c''4 gis'2 |                                            % c. 28
  gis'2\f f'4 |                                           % c. 29
  e'2 d'4 |                                               % c. 30
  b4\mf gis4 e4 |                                         % c. 31
  r2. |                                                   % c. 32
  e'2\f dis'4 |                                           % c. 33
  e'4 e''4 d''4 |                                         % c. 34
  d''2 c''4 |                                             % c. 35
  a'2 gis'4 |                                             % c. 36
  a'4\mf e'4 c'4 |                                        % c. 37
  c'4 a'4 f'4 |                                           % c. 38
  f'4 e'4 d'4 |                                           % c. 39
  c'2\mp b4 |                                             % c. 40
  a4 c'4 d'4 |                                            % c. 41
  e'4 c'4 b4 |                                            % c. 42
  a4\p c'4 e'4 |                                          % c. 43
  f'2 e'4 |                                               % c. 44
  d'2 c'4 |                                               % c. 45
  a4\pp r2 |                                              % c. 46
}

% --- piano-der ------------------------------------------------------------
pianoDerUno = \fixed c' {
  r4 <a, c e>4 <a, c e>4 |                                % c. 1
  r4 <a, c e>4 <a, c e>4 |                                % c. 2
  r4 <a, d f>4 <a, d f>4 |                                % c. 3
  r4 <a, d f>4 <gis, d e>4 |                              % c. 4
  r4 <a, c e>4 <a, c e>4 |                                % c. 5
  r4 <a, c f>4 <a, d f>4 |                                % c. 6
  r4 <a, dis fis>4 <a, dis fis>4 |                        % c. 7
  r4 c8 cis8 d8 dis8 |                                    % c. 8
  r4 <a, c e>4 <a, c e>4 |                                % c. 9
  r4 <a, c e>4 <a, c e>4 |                                % c. 10
  r4 <a, d f>4 <a, d f>4 |                                % c. 11
  r4 <a, d f>4 <gis, d e>4 |                              % c. 12
  r4 <a, c f>4 <a, c f>4 |                                % c. 13
  r4 <a, d f>4 <a, d f>4 |                                % c. 14
  r4 <a, c e>4 <gis, d e>4 |                              % c. 15
  r4 <a, c e>4 <b, d f>4 |                                % c. 16
  r2. |                                                   % c. 17
  r2. |                                                   % c. 18
  r2. |                                                   % c. 19
  r2. |                                                   % c. 20
  r2. |                                                   % c. 21
  r2. |                                                   % c. 22
  r2. |                                                   % c. 23
  r4 e8 f8 fis8 g8 |                                      % c. 24
  r2. |                                                   % c. 25
  r4 <e g bes>4 <e g bes>4 |                              % c. 26
  r4 <f a c'>4 <f a c'>4 |                                % c. 27
  r4 <f gis c'>4 <f gis c'>4 |                            % c. 28
  <gis b d'>2\f <gis b d'>4 |                             % c. 29
  r4 <gis b d'>2 |                                        % c. 30
  r2. |                                                   % c. 31
  r4 <c c'>8 <cis cis'>8 <d d'>8 <dis dis'>8 |            % c. 32
  r4 <a, c e a>4 <a, c e a>4 |                            % c. 33
  r4 <a, c e a>4 <a, c e a>4 |                            % c. 34
  r4 <a, d f a>4 <a, d f a>4 |                            % c. 35
  r4 <a, d f a>4 <gis, d e gis>4 |                        % c. 36
  r4 <a, c e>4 <a, c e>4 |                                % c. 37
  r4 <a, c f>4 <a, d f>4 |                                % c. 38
  r4 <a, d f>4 <a, d f>4 |                                % c. 39
  r4 <a, c e>4 <gis, d e>4 |                              % c. 40
  r4 <a, c f>4 <a, c f>4 |                                % c. 41
  r4 <a, c e>4 <gis, d e>4 |                              % c. 42
  r4 <a, c e>4 r4 |                                       % c. 43
  r4 <a, d f>4 <a, c e>4 |                                % c. 44
  r4 <a, d f>4 <a, c e>4 |                                % c. 45
  <a, c e a>4\pp r2 |                                     % c. 46
}

% --- piano-izq ------------------------------------------------------------
pianoIzqUno = \fixed c {
  a,4\mp r2 |                                             % c. 1
  e,4 r2 |                                                % c. 2
  d,4 r2 |                                                % c. 3
  d,4 r2 |                                                % c. 4
  a,4 r2 |                                                % c. 5
  f,4 r2 |                                                % c. 6
  b,4 r2 |                                                % c. 7
  e,4 r2 |                                                % c. 8
  a,4\mf r2 |                                             % c. 9
  e,4 r2 |                                                % c. 10
  d,4 r2 |                                                % c. 11
  d,4 r2 |                                                % c. 12
  f,4 r2 |                                                % c. 13
  b,4 r2 |                                                % c. 14
  e,4 r2 |                                                % c. 15
  a,4 r2 |                                                % c. 16
  c,4\p <e g c'>4 <e g c'>4 |                             % c. 17
  g,4 <e g c'>4 <e g c'>4 |                               % c. 18
  g,4 <f b d'>4 <f b d'>4 |                               % c. 19
  d,4 <f b d'>4 <f b d'>4 |                               % c. 20
  d,4 <f a c'>4 <f a c'>4 |                               % c. 21
  g,4 <f b d'>4 <f b d'>4 |                               % c. 22
  e,4 <g c'>4 <g c'>4 |                                   % c. 23
  g,4 <f b d'>4 <f b d'>4 |                               % c. 24
  c,4\mp <e g c'>4 <e g c'>4 |                            % c. 25
  c,4 <e g bes>4 <e g bes>4 |                             % c. 26
  f,4\mf <f a c'>4 <f a c'>4 |                            % c. 27
  f,4 <f gis c'>4 <f gis c'>4 |                           % c. 28
  <e, e>2\f <e, e>4 |                                     % c. 29
  r4 <e, e>2 |                                            % c. 30
  e,4\mf <gis b d'>4 <gis b d'>4 |                        % c. 31
  e,4 r2 |                                                % c. 32
  <a,, a,>4\f r2 |                                        % c. 33
  <e,, e,>4 r2 |                                          % c. 34
  <d,, d,>4 r2 |                                          % c. 35
  <d,, d,>4 r2 |                                          % c. 36
  a,4\mf r2 |                                             % c. 37
  f,4 r2 |                                                % c. 38
  b,4 r2 |                                                % c. 39
  e,4\mp r2 |                                             % c. 40
  f,4 r2 |                                                % c. 41
  e,4 r2 |                                                % c. 42
  a,4\p r2 |                                              % c. 43
  a,4 r2 |                                                % c. 44
  a,4 r2 |                                                % c. 45
  <a,, a,>4\pp r2 |                                       % c. 46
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
