\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza en sol · violín y piano · v2 (H8: composición desde modelo, Dvořák)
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
  r4 d'8.(\mp^\markup \italic "dolce" e'16) g'4.( a'8) |   % c. 3   impulso + nota larga
  b'4( a'8 g') e'4( d'8 b) |      % c. 4   suspiros
  r4 d'8.( e'16) a'4.( b'8) |     % c. 5   el impulso, más alto
  c''4( b'8 a'~ a'4 g'4) |        % c. 6
  fis'2~ fis'8 eis'16( fis') fis'8( g') |   % c. 7   bordadura cromática
  e'4( g'8 fis') b'4.( a'8) |     % c. 8   cadencia rota (vi)
  a'4( g'8 e') d'4.( b8) |        % c. 9
  c'4( b8 a) fis4( a4) |          % c. 10
  g2 r2 |                         % c. 11  CAP
  r4 d'8.(\mp e'16) g'4.(\< a'8) |        % c. 12  A2: el mismo impulso, sobre V42/IV
  c''4( b'8 a') e'4( d'8 c'8)\! |         % c. 13
  r4 ees'8.(\mf d'16) c'4.( d'8) |        % c. 14  iv prestado
  bes'4( a'8 g') e'4( g'8 e') |           % c. 15  7.ª disminuida
  d'4.( b8) c'4( a4) |                    % c. 16
  b2 r4 d'8( e') |                        % c. 17
  g'4.( f'8) ees'4( d'4) |                % c. 18  V7/IV → iv
  a2( c'2) |                              % c. 19  la dominante común abre a sol menor
}

violinB = \fixed c' {
  bes4\mf d'8.( ees'16) bes'4.( a'8) |    % c. 20  el impulso, en menor
  a'4( fis'8 d') c''4.( a'8) |            % c. 21  lamento: el bajo baja por semitonos
  bes'4( a'8 f') d''4.( c''8) |           % c. 22
  c''4(\< g'8 e') g'2 |                   % c. 23
  g'4( f'8 ees') bes'4.( cis''8) |        % c. 24  sexta aumentada
  d''4.( c''8) \tuplet 5/4 { fis'16( g' a' bes' c'' } d''4)\! |   % c. 25  floreo
  ees''1\f |                                % c. 26  cima: cadencia rota a mi bemol
  c''4(\> a'8 g') ees'4.( g'8) |          % c. 27
  bes'4( a'8 g') fis'4( a'8 c'') |        % c. 28
  a'2( fis'4 d'4)\! |                     % c. 29
}

violinC = \fixed c' {
  r4 d8.(\p^\markup \italic "sul G" e16) g4.( a8) |   % c. 30  el tema, una octava más grave
  b4( a8 g) e4( d8 b,) |          % c. 31
  r4 d8.( e16) a4.( b8) |         % c. 32
  c'4( b8 a~ a4 g4) |             % c. 33
  fis2~ fis8 eis16( fis) a8( g) | % c. 34
  ees4( g8 f) c'4.( bes8) |       % c. 35  el do menor del lamento
  b4( a8 g) d'4( c'4) |           % c. 36
  b2 r2 |                         % c. 37
  R1 |                            % c. 38  coda: el piano canta la cabeza
  r2 r4 d'8(\pp e') |             % c. 39
  g'2.( a'4) |                    % c. 40
  c''4.( bes'8) g'4( ees'4) |     % c. 41  iv prestado
  d'1 |                           % c. 42
  c'2( b2) |                      % c. 43
  g1\fermata |                    % c. 44
}

violin = { \global \violinIntro \violinA \violinB \violinC }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  r8 <b, d g>4 q8 r8 <b, dis g>4 q8 |     % c. 1   voz interior re–re♯
  r8 <c e g>4 q8 r8 <b, d g>4 q8 |        % c. 2
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |       % c. 3
  r8 <d g>4 q8 r8 <b, e g>4 q8 |          % c. 4
  r8 <c e g>4 q8 r8 <c e a>4 q8 |         % c. 5   IV con 6.ª añadida
  r8 <c e g>4 q8 r8 <e a>4 q8 |           % c. 6
  <a, d>2 <a, c d>2 |                     % c. 7
  <b, e g>4 r8 q8 q4 r4 |                 % c. 8
  <c e a>2 <g, b, d>2 |                   % c. 9
  <a, d>2 q2 |                              % c. 10
  <g, b, g>2 r8 <b, d g>4. |              % c. 11
  <b, d>1 |                               % c. 12  V42/IV
  <c e>1 |                                % c. 13
  <c ees g>1 |                            % c. 14
  <e g>1 |                                % c. 15
  <d g>2 <d fis>2 |                       % c. 16
  <d g>1 |                                % c. 17
  <b, d>2 <c ees>2 |                      % c. 18
  <a, d fis>1 |                           % c. 19
}

pianoDerB = \fixed c' {
  \tuplet 3/2 { <bes, d g>8 q q } \tuplet 3/2 { <bes, d g>8 q q } \tuplet 3/2 { <bes, d g>8 q q } \tuplet 3/2 { <bes, d g>8 q q } |  % c. 20
  \tuplet 3/2 { <a, c d>8 q q } \tuplet 3/2 { <a, c d>8 q q } \tuplet 3/2 { <a, c d>8 q q } \tuplet 3/2 { <a, c d>8 q q } |  % c. 21
  \tuplet 3/2 { <d f>8 q q } \tuplet 3/2 { <d f>8 q q } \tuplet 3/2 { <d f>8 q q } \tuplet 3/2 { <d f>8 q q } |  % c. 22
  \tuplet 3/2 { <g, c>8 q q } \tuplet 3/2 { <g, c>8 q q } \tuplet 3/2 { <g, c>8 q q } \tuplet 3/2 { <g, c>8 q q } |  % c. 23
  \tuplet 3/2 { <g, c>8 q q } \tuplet 3/2 { <g, c>8 q q } \tuplet 3/2 { <g, bes, cis>8 q q } \tuplet 3/2 { <g, bes, cis>8 q q } |  % c. 24  iv6 → sexta aumentada alemana
  <bes, d g>2 <a, c fis>2 |                 % c. 25
  \tuplet 3/2 { <bes, ees g>8 q q } \tuplet 3/2 { <bes, ees g>8 q q } \tuplet 3/2 { <bes, ees g>8 q q } \tuplet 3/2 { <bes, ees g>8 q q } |  % c. 26  cima
  r8 <ees a>4 q8 r4 q4 |                  % c. 27
  <d g bes>2 <d a>2 |                     % c. 28
  <a c' d'>1 |                              % c. 29
}

pianoDerC = \fixed c' {
  b'8( a') g'4 <b d' g'>2 |                 % c. 30  acordes por encima del violín
  <b d' g'>2 <b e' g'>2 |                 % c. 31
  c''8( b') a'4 <c' e' g'>2 |               % c. 32
  <c' e' g'>2 <e' a'>2 |                    % c. 33
  a'8( g' fis' e') d'2 |                    % c. 34
  <c' ees' g'>1 |                         % c. 35
  <d' g'>2 <d' fis' a'>2 |                % c. 36
  <d' g'>2 g'8( fis' e' d') |               % c. 37
  r4 <b d'>8.( <c' e'>16) <d' g'>4.( <e' a'>8) |   % c. 38  la cabeza del tema
  <ees' g'>4( <d' f'>8 <c' ees'>8) <b d'>2 |       % c. 39
  <b d'>1 |                               % c. 40
  <g c' ees'>1 |                          % c. 41
  <g b>1 |                                % c. 42
  <e g>2 <d g>2 |                         % c. 43
  <b, d>1\fermata |                       % c. 44
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda -----------------------------------------------------------
pianoIzqA = \fixed c {
  g,,8 g,8~ g,2. |                        % c. 1   sol grave corto + octava tenida
  g,,8 g,8~ g,4 g,,4 g,4 |                % c. 2
  g,,8 g,8~ g,2 d,4 |                     % c. 3
  b,,8 b,8~ b,4 e,8 e8~ e4 |              % c. 4
  c,8 c8~ c4 g,,4 e,4 |                   % c. 5
  c,8 c8~ c4 cis,2 |                      % c. 6   do–do♯–re
  d,8 d8~ d2 d,4 |                          % c. 7
  e,8 e8~ e4 b,,4 e,4 |                   % c. 8
  c,8 c8~ c4 d,8 d8~ d4 |                 % c. 9
  d,4 a,8( d) a,4 d,4 |                     % c. 10
  g,,8 g,8~ g,2. |                        % c. 11
  f,8( d g b) d'2 |                       % c. 12
  e,8( c g c') g2 |                       % c. 13
  c,8( g, c ees) g2 |                     % c. 14
  cis,8( g, bes, e) g2 |                  % c. 15
  d,8( g, b, d) d,4 a,,4 |                  % c. 16
  g,,8( d g b) d'2 |                      % c. 17
  g,,8( f, b, d) c,8( g, c ees) |         % c. 18
  d,8( a, d fis) a,4( d,4) |              % c. 19
}

pianoIzqB = \fixed c {
  g,,8 g,8~ g,2 d,4 |                     % c. 20  lamento: sol–fa♯–fa–mi–mi♭–re
  fis,,8 fis,8~ fis,2 d,4 |               % c. 21
  f,,4 f,2 a,,4 |                         % c. 22
  e,,8 e,8~ e,4 g,,4 c,4 |                % c. 23
  ees,,8 ees,8~ ees,2. |                  % c. 24
  d,,8 d,8~ d,2 d,4 |                     % c. 25
  ees,,8( bes,, ees, g, bes, g, ees, bes,,) |   % c. 26
  c,8 c8~ c2 c,4 |                        % c. 27
  d,8 d8~ d2 d,4 |                        % c. 28
  d,1 |                                   % c. 29
}

pianoIzqC = \fixed c {
  g,,8( d, g, b,) d2 |                    % c. 30
  b,,8( g, d) r8 e,8( b, e) r8 |          % c. 31
  c,8( g, c e) g2 |                       % c. 32
  c,8( g, c) r8 cis,8( a, e) r8 |         % c. 33
  d,8( a, d fis) a2 |                     % c. 34
  ees,8( g, c ees) g2 |                   % c. 35
  d,8( g, b, d) d,8( a, d a) |            % c. 36
  g,,2 g,2 |                              % c. 37
  g,,8 g,8~ g,2. |                        % c. 38
  g,,8 g,8~ g,2. |                        % c. 39
  <g,, d,>1 |                             % c. 40
  g,,8 g,8~ g,2. |                        % c. 41
  <g,, d,>1 |                             % c. 42
  g,,8 g,8~ g,2. |                        % c. 43
  <g,, d,>1\fermata |                     % c. 44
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
