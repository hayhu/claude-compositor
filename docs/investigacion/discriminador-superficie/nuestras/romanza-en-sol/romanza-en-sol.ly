\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza en sol · violín y piano · v10 (H8: composición desde modelo, Dvořák)
% Plan: plan.toml · Idioma: references/adn/dvorak.md · Procedimiento: references/modelos/romanza-dvorak.md
% v1 (romanza-en-sol-v1.ly): 80 % detectada; ver falsificador/ronda-1.md.
% ============================================================================

\header {
  title = "Romanza en sol"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 4/4
}

% --- Marcas: tempo, ensayo, agógica ------------------------------------------
marcas = {
  \tempo "Moderato" 4 = 88
  s1*2 |                                        % c. 1–2    introducción
  \mark \default
  s1*9 |                                        % c. 3–11   A1
  s1*8 |                                        % c. 12–19  A2
  \mark \default
  s1*9 |                                        % c. 20–28  B
  s2^\markup \italic "rit." \tempoOculto 80 s4 \tempoOculto 72 s4 |   % c. 29
  \mark \default
  \tempoOculto 86 s1^\markup \italic "a tempo" |                       % c. 30  A3
  s1*7 |                                        % c. 31–37
  s1*5 |                                        % c. 38–42  coda
  s2^\markup \italic "rit." \tempoOculto 76 s2 |                     % c. 43
  \tempoOculto 66 s1 |                          % c. 44
  \bar "|."
}

% --- Violín ----------------------------------------------------------------------
violinIntro = { R1*2 | }

violinA = \fixed c' {
  b4.(\mp^\markup \italic "dolce" a8) g4( e4) |       % c. 3  la cabeza: pentatónica (sol–la–si–re–mi), sin 4.º ni 7.º grado
  d4( e8 g8) a2 |                                   % c. 4
  b4.( d'8) e'4( d'8 b8) |                          % c. 5
  a2.( g8 e8) |                                     % c. 6
  d'4.( e'8) d'4( b4) |                             % c. 7  consecuente
  g4( a4) e4( d4) |                                                % c. 8
  e4.( f8) g4( a4) |                                % c. 9  IV: el fa natural, 7.ª mixolidia
  b4.( a8) a4( fis4) |                                             % c. 10  ♭VII: cadencia modal, sin sensible
  g2. r4 |                                          % c. 11
  d'2(\mp e'2) |                                                   % c. 12  A2: el tema pasa al tenor del piano; el violín borda encima
  g'2( fis'2) |                                                    % c. 13
  g'2( e'4 c'4) |                                                  % c. 14
  c'2( c'4 b8 a8) |                                                % c. 15
  b2(\< d'2) |                                                     % c. 16
  e'2( c'2) |                                                      % c. 17
  c'4( a8 c'8) e'4( a4) |                                          % c. 18
  fis4.(\mf a8) c'4( bes4) |                                       % c. 19  V7: la sensible, por fin
}

violinB = \fixed c' {
  g'4.(\p f'8) d'4( c'4) |                                         % c. 20  B: sol menor natural, la cabeza invertida (pentatónica menor)
  bes4( c'8 d'8) f'2 |                              % c. 21
  f'4.(\mp d'8) c'4( a4) |                                         % c. 22  VII (fa mayor), sin sensible
  c'4( bes8 g8) g2 |                                % c. 23
  ees'4.(\< f'8) g'4( bes'4) |                                     % c. 24  iv
  g'4( aes'8 bes'8) ees''2 |                                       % c. 25
  f''2\ff( d''4 c''4) |                             % c. 26  cima: fa6 sobre el VII, el color modal en lo más alto
  d''4.(\> c''8) bes'4( a'4) |                      % c. 27  v menor: la dominante sin sensible
  g'4( bes'4) a'4.( fis'8) |                        % c. 28  y solo aquí el fa♯
  d'2.( fis4)\p |                                                  % c. 29
}

violinC = \fixed c' {
  g1\p^\markup \italic "sul G" |                                     % c. 30  A3: el tema en el piano; el violín, por debajo
  c2( d2) |                                                        % c. 31
  g2( e2) |                                                        % c. 32
  a,2( c2) |                                                       % c. 33
  b,2( d2) |                                                       % c. 34
  c2( c2) |                                                        % c. 35
  c2( e2) |                                                        % c. 36
  d2( a2) |                                                        % c. 37
  b4.(\pp a8) g4( e4) |                             % c. 38  coda: la cabeza sobre el bordón
  d4( e8 g8) a2 |                                   % c. 39
  b4.( a8) g4( e4) |                                % c. 40  eco
  d4( e8 g8) a2 |                                   % c. 41
  a'4( g'4) f'2 |                                                  % c. 42  ♭VII
  e'4( d'4) b2 |                                    % c. 43
  g1\fermata |                                      % c. 44
}

violin = { \global \violinIntro \violinA \violinB \violinC }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  r4 <b, d>4 r4 <b, d>4 |                           % c. 1  danza: acordes en 2 y 4 sobre el bordón
  r4 <c e>4 r4 <b, d>4 |                            % c. 2
  r8 <g, b,>8 r8 q8 r8 <g, b,>8 r8 q8 |                            % c. 3
  r8 <g, c>8 r8 q8 r8 <fis, c>8 r8 q8 |                            % c. 4
  r8 <g, b,>8 r8 q8 r8 <g, c>8 r8 q8 |                             % c. 5
  r8 <g, c>8 r8 q8 r8 <fis, c>8 r8 q8 |                            % c. 6
  r8 <g, b,>8 r8 q8 r8 <g, d>8 r8 q8 |                             % c. 7
  r8 <g, b,>8 r8 q8 r8 <e, c>8 r8 q8 |                             % c. 8
  r8 <e, g,>8 r8 q8 r8 <e, g,>8 r8 q8 |                            % c. 9
  r8 <g, b,>8 r8 q8 r8 <fis, c>8 r8 q8 |                           % c. 10
  <g, b,>2 r2 |                                                    % c. 11
  b,4.( a,8) g,4( e,4) |                                           % c. 12  A2: la mano derecha calla
  d,4( e,8 g,8) a,2 |                                              % c. 13
  b,4.( d8) e4( d8 b,8) |                                          % c. 14
  a,2.( g,8 e,8) |                                                 % c. 15
  d4.( e8) d4( b,4) |                                              % c. 16
  g,4( a,4) e,4( d,4) |                                            % c. 17
  e,4.( f,8) g,4( a,4) |                                           % c. 18
  <a, c>1 |                                         % c. 19
}

pianoDerB = \fixed c' {
  <g, bes,>8 q4 q8 <bes, d>8 q4 q8 |                               % c. 20
  <g, bes,>8 q4 q8 <a, f>8 q4 q8 |                                 % c. 21
  <a, f>8 q4 q8 <a, c>8 q4 q8 |                                    % c. 22
  <g, c>8 q4 q8 <g, bes,>8 q4 q8 |                                 % c. 23
  <c ees>8 q4 q8 <bes, ees>8 q4 q8 |                               % c. 24
  <bes, ees>8 q4 q8 <c ees g>8 q4 q8 |                             % c. 25
  <c' f' a'>4 q q q |                                              % c. 26
  <f a d'>4 q q q |                                                % c. 27
  <g bes>2 <fis a c'>2 |                            % c. 28
  <fis a c'>2 r2 |                                  % c. 29
}

pianoDerC = \fixed c' {
  b4.( a8) g4( e4) |                                % c. 30  A3: el piano canta el tema
  d4( e8 g8) a2 |                                   % c. 31
  b4.( d'8) e'4( d'8 b8) |                          % c. 32
  a2.( g8 e8) |                                     % c. 33
  d'4.( e'8) d'4( b4) |                             % c. 34
  g4( a4) e4( d4) |                                                % c. 35
  e4.( f8) g4( a4) |                                % c. 36
  b4.( a8) a4( fis4) |                                             % c. 37
  r4 <b, d>4 r4 <b, d>4 |                           % c. 38  coda
  r4 <b, d>4 r4 <b, d>4 |                           % c. 39
  r4 <b, d>4 r4 <b, e>4 |                           % c. 40
  r4 <b, d>4 r4 <b, d>4 |                           % c. 41
  r4 <a, c f>4 r4 <a, c f>4 |                       % c. 42
  <c e g>2 <b, d g>2 |                              % c. 43
  <b, d g>1\fermata |                               % c. 44
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda -----------------------------------------------------------
pianoIzqA = \fixed c {
  g,,4 r4 <g,, d,>4 r4 |                            % c. 1  bordón de dudy: sol grave y la quinta, en 1 y 3
  g,,4 r4 <g,, d,>4 r4 |                            % c. 2
  <g,, g,>2 <e,, e,>2 |                                            % c. 3
  <c, c>2 <a,, a,>2 |                                              % c. 4
  <g,, g,>2 <c, c>2 |                                              % c. 5
  <a,, a,>2 <d, d>2 |                                              % c. 6
  <g,, g,>2 <b,, b,>2 |                                            % c. 7
  <e, e>2 <a,, a,>2 |                                              % c. 8
  <c, c>1 |                                                        % c. 9
  <d, d>2 <d, d>2 |                                                % c. 10
  <g,, g,>2 r2 |                                                   % c. 11
  <g,, g,>2 <e,, e,>2 |                                            % c. 12  A2: el tema, una octava abajo, en el tenor
  <c, c>2 <a,, a,>2 |                                              % c. 13
  <g,, g,>2 <c, c>2 |                                              % c. 14
  <a,, a,>2 <d, fis,>2 |                                           % c. 15
  <g,, g,>2 <b,, b,>2 |                                            % c. 16
  <e, e>2 <a,, a,>2 |                                              % c. 17
  <c, c>2 <cis, cis>2 |                                            % c. 18
  d,8( a, c fis a2) |                               % c. 19
}

pianoIzqB = \fixed c {
  <g,, g,>2 <bes,, bes,>2 |                                        % c. 20  el bordón, ahora en menor
  <ees, ees>2 <d, d>2 |                                            % c. 21
  <d, d>2 <f, f>2 |                                                % c. 22
  <ees, ees>2 <bes,, bes,>2 |                                      % c. 23
  <c, c>2 <ees, ees>2 |                                            % c. 24
  <ees, ees>2 <c, c>2 |                                            % c. 25
  f,8( c f a c' a f c) |                            % c. 26
  d,4( a,8 d f2) |                                  % c. 27
  d,8( bes, d g) d,8( a, c d) |                                    % c. 28
  d,1 |                                             % c. 29
}

pianoIzqC = \fixed c {
  <g,, g,>2 <e,, e,>2 |                                            % c. 30
  <c, c>2 <a,, a,>2 |                                              % c. 31
  <g,, g,>2 <c, c>2 |                                              % c. 32
  <a,, a,>2 <d, d>2 |                                              % c. 33
  <g,, g,>2 <f,, f,>2 |                                            % c. 34
  <e,, e,>2 <a,, a,>2 |                                            % c. 35
  <c, c>2 <cis, cis>2 |                                            % c. 36
  <d, d>2 <d, d>2 |                                                % c. 37
  g,,4 r4 <g,, d,>4 r4 |                            % c. 38
  g,,4 r4 <g,, d,>4 r4 |                            % c. 39
  g,,4 r4 <g,, d,>4 d,4 |                           % c. 40
  g,,4 r4 <g,, d,>4 r4 |                            % c. 41
  f,,4 r4 <f,, c,>4 r4 |                            % c. 42
  c,2 g,,2 |                                        % c. 43
  g,,1\fermata |                                    % c. 44
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas y pedal ----------------------------------------------------------
pianoDin = {
  s1\p | s1*10 |                          % c. 1–11
  s1\mp | s1*3 | s1\< | s1*2 | s1\mf |      % c. 12–19
  s1\p | s1 | s1\mp | s1 |                % c. 20–23
  s1\< | s1 | s1\ff | s1\f | s1\> | s1 |    % c. 24–29
  s1\p | s1*7 |                           % c. 30–37
  s1\pp | s1*6 |                          % c. 38–44
}

pianoPedal = {
  s1*11 |                                                     % c. 1–11
  s1\sustainOn | s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn |   % c. 12–19
  s1\sustainOff | s1*5 | s1\sustainOn | s1\sustainOff | s1*2 |   % c. 20–29
  s1\sustainOn | s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn s1\sustainOff\sustainOn |  % c. 30–44
}

% --- Ensamblaje -------------------------------------------------------------------------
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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
