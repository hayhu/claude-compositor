\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza en sol · violín y piano · v4 (H8: composición desde modelo, Dvořák)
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
  d4.(\mp^\markup \italic "dolce" a8) b4.( d'8) |                  % c. 3  el impulso: arpegio que sube con puntillo
  e'2~ \tuplet 3/2 { e'4( d' c') } |                % c. 4  IV64 sobre el pedal; el tresillo cae
  b2 a4( g4) |                                      % c. 5
  e'4.( fis'8) g'4( e'4) |                          % c. 6  IV: el bajo deja el pedal
  d'2.~ d'8( c'8) |                                 % c. 7  V, respiración
  b4.( c'8) d'4( g'4) |                             % c. 8  I6: la frase se alarga (4 + 5)
  g'4( fis'8 e'8) e'2 |                             % c. 9  vi: el bajo baja por quintas, mi–la–re–sol
  \tuplet 3/2 { c'4( d' c') } a4( d'4) |                           % c. 10
  g2. r4 |                                          % c. 11  cadencia
  g4(\mp b4 d'4. g'8) |                                            % c. 12  A2: el impulso una cuarta más arriba
  g'2( f'8 ees' d' ees') |                                         % c. 13  iv64 prestado sobre el pedal
  d'2( b4 d'4) |                                                   % c. 14
  d'4.( c'8) b4( g4) |                                             % c. 15  V42/IV
  c'4( e'4) g'4.( e'8) |                            % c. 16  IV6
  d'2( c'4 a4) |                                    % c. 17  V65
  b4.( c'8) d'4( b4) |                              % c. 18
  fis4.( a8) c'4( bes4) |                                          % c. 19  V7: la 7.ª baja al si♭ de B
}

violinB = \fixed c' {
  d'2~\mf d'8( c' bes a) |                                         % c. 20  B: una línea nueva que baja desde el re, en sol menor
  c'4( g4) ees'2~ |                                                % c. 21  iv64 sobre el pedal; el mi♭ se queda (6–5 en el c. 22)
  ees'8( d' c' bes) bes4( a4) |                                    % c. 22
  g'4.( f'8) ees'4.( bes'8) |                       % c. 23  VI: el bajo baja por terceras, mi♭–do–la
  c''2(\< \tuplet 3/2 { bes'4 aes' g') } |          % c. 24
  a'4.( bes'8) c''4( d''4) |                        % c. 25  sube por grados hacia la cima
  ees''2\ff( d''2) |                                % c. 26  cima: mi♭6, 9.ª menor sobre el re, que resuelve
  c''4.(\> bes'8) a'4( fis'4) |                     % c. 27
  g'4( bes'4) a'4.( fis'8) |                        % c. 28
  d'2.( a4)\p |                                     % c. 29
}

violinC = \fixed c' {
  g,2(\p^\markup \italic "sul G" d2) |                             % c. 30  A3: el tema en el piano; el violín, por debajo
  c2( e2) |                                         % c. 31
  d2( b,2) |                                        % c. 32
  c2.( e4) |                                        % c. 33
  g2( ees2) |                                       % c. 34
  d2( g2) |                                         % c. 35
  e2( g2) |                                         % c. 36
  fis2( a4 g4) |                                                   % c. 37
  d4.(\pp a8) b4.( d'8) |                                          % c. 38  coda: el impulso sobre el pedal de tónica
  ees'2( d'2) |                                     % c. 39  iv64: el mi♭ prestado
  b4( a g a) |                                      % c. 40
  ees'2( c'2) |                                     % c. 41
  d'2.( b4) |                                       % c. 42
  c'2( b2) |                                        % c. 43
  g1\fermata |                                      % c. 44
}

violin = { \global \violinIntro \violinA \violinB \violinC }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  r8 <b, d g>4 q8 r8 <b, dis g>4 q8 |               % c. 1  voz interior re–re♯
  r8 <c e g>4 q8 r8 <b, d g>4 q8 |                  % c. 2
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                 % c. 3  A1: pedal de tónica
  r8 <c e g>4 q8 r8 <c e g>4 q8 |                   % c. 4  IV64
  r8 <b, d g>4 q8 r8 <b, d>4 q8 |                   % c. 5
  r8 <c e g>4 q8 r8 <c e>4 q8 |                     % c. 6
  <a, d fis>2 <a, c fis>2 |                         % c. 7
  r8 <d g>4 q8 r8 <d g>4 q8 |                       % c. 8
  r8 <e g b>4 q8 r8 <e g b>4 q8 |                   % c. 9
  <c e g>2 <c fis>2 |                                              % c. 10
  <b, d g>2 r2 |                                                   % c. 11
  <b, d>1 |                                         % c. 12  A2: acordes tenidos sobre el arpa
  <c ees>1 |                                        % c. 13  iv64 prestado
  <g b>1 |                                                         % c. 14
  <d g>1 |                                                         % c. 15
  <c e>1 |                                                         % c. 16
  <a, c>1 |                                                        % c. 17
  <g, b,>1 |                                                       % c. 18
  <a, c>1 |                                         % c. 19
}

pianoDerB = \fixed c' {
  r8 <g, bes,>4 q8 r8 <bes, d>4 q8 |                               % c. 20
  r8 <c ees g>4 q8 r8 <c ees g>4 q8 |               % c. 21
  r8 <bes, d g>4 q8 r8 <bes, d g>4 q8 |             % c. 22
  <ees g bes>4 q q q |                              % c. 23
  <ees g>4 q q q |                                                 % c. 24
  <ees g a c'>4 q q q |                             % c. 25
  <fis a c'>4 q q q |                               % c. 26
  <fis a c'>2 q2 |                                  % c. 27
  <g bes>2 <fis a c'>2 |                                           % c. 28
  <fis a c'>2 r2 |                                  % c. 29
}

pianoDerC = \fixed c' {
  d4.( a8) b4.( d'8) |                                             % c. 30  A3: el piano canta el tema
  e'2~ \tuplet 3/2 { e'4( d' c') } |                % c. 31
  b2 a4( g4) |                                      % c. 32
  e'4.( fis'8) g'4( e'4) |                          % c. 33
  ees'4.( d'8) c'4( a4) |                           % c. 34  iv: la vuelta se oscurece
  b4.( c'8) d'4( b4) |                              % c. 35
  c'4( e'4) \tuplet 3/2 { d'4( c' a) } |            % c. 36
  a2( fis2) |                                       % c. 37
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                 % c. 38  coda
  r8 <c ees g>4 q8 r8 <b, d g>4 q8 |                % c. 39
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                 % c. 40
  r8 <c ees g>4 q8 r8 <c ees g>4 q8 |               % c. 41
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                 % c. 42
  r8 <c e g>4 q8 r8 <b, d g>4 q8 |                  % c. 43
  <b, d g>1\fermata |                               % c. 44
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda -----------------------------------------------------------
pianoIzqA = \fixed c {
  g,,8 g,8~ g,2. |                                  % c. 1  sol grave corto + octava tenida
  g,,8 g,8~ g,4 g,,4 g,4 |                          % c. 2
  g,,8 g,8~ g,2. |                                  % c. 3  A1: pedal de tónica tres compases
  g,,4. g,8~ g,2 |                                                 % c. 4
  g,,2 r4 g,,4 |                                                   % c. 5
  c,8 c8~ c2. |                                     % c. 6
  d,4 a,4 d4 a,4 |                                  % c. 7
  b,,4 d,4 g,4 d,4 |                                % c. 8
  e,4 b,4 e4 b,4 |                                  % c. 9  por quintas: mi–la–re–sol
  a,,4 e,4 d,4 a,4 |                                % c. 10
  g,,2 r2 |                                         % c. 11
  g,,8( d, g, b, d2) |                                             % c. 12  A2: arpegios
  g,,8( c, ees, g, c4 ees,4) |                                     % c. 13  iv64 sobre el pedal
  g,,4( d,8 g, b,2) |                                              % c. 14
  f,8( b, d g d4 b,8 g,) |                                         % c. 15  V42/IV
  e,8( c e g c'2) |                                                % c. 16  IV6
  fis,4( a,8 c d2) |                                               % c. 17  V65
  g,8( d g b g d g, d) |                                           % c. 18
  d,8( a, c fis a2) |                                              % c. 19
}

pianoIzqB = \fixed c {
  g,,4 d,4 g,2 |                                                   % c. 20  B: pedal de sol
  g,,8 g,8~ g,2. |                                  % c. 21
  g,,2. g,4 |                                                      % c. 22
  ees,4 bes,4 ees4 bes,4 |                          % c. 23  por terceras: mi♭–do–la
  c,4 g,4 c4 g,4 |                                  % c. 24
  a,,4 ees,4 a,4 ees,4 |                            % c. 25
  d,8( a, d fis a fis d a,) |                       % c. 26
  d,4( a,8 c fis2) |                                               % c. 27
  d,8( bes, d g) d,8( a, c fis) |                   % c. 28
  d,1 |                                             % c. 29
}

pianoIzqC = \fixed c {
  g,,8( d, g, b, d b, g, d,) |                      % c. 30  A3
  g,,8( c, e, g, c2) |                                             % c. 31
  g,,8( d, g, b, d b, g, d,) |                      % c. 32
  c,4( g,8 c e2) |                                                 % c. 33
  c,8( g, c ees g ees c g,) |                       % c. 34
  b,,8( g, b, d g2) |                                              % c. 35
  a,,8( e, g, c e c g, e,) |                        % c. 36
  d,8( a, c fis a2) |                                              % c. 37
  g,,8 g,8~ g,2. |                                  % c. 38  coda: pedal de tónica
  g,,2 g,2 |                                                       % c. 39
  g,,4. d,8 g,2 |                                                  % c. 40
  g,,8 g,8~ g,2. |                                  % c. 41
  g,,2. d,4 |                                                      % c. 42
  g,,1 |                                                           % c. 43
  g,,1\fermata |                                    % c. 44
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas y pedal ----------------------------------------------------------
pianoDin = {
  s1\p | s1*10 |                          % c. 1–11
  s1\mp | s1*7 |                          % c. 12–19
  s1\mf | s1*3 |                          % c. 20–23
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
