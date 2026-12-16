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
  b2.(\mp^\markup \italic "dolce" a4) |             % c. 3  la célula: nota larga y un paso
  d'2( d2) |                                        % c. 4  la octava que cae
  e2( fis4 g4) |                                                   % c. 5
  a2( a'4 b'4) |                                                   % c. 6  la octava que sube
  g'2.( fis'4) |                                    % c. 7
  d'2( b2) |                                        % c. 8
  c'4.( b8) a2 |                                                   % c. 9
  a2( d'2) |                                        % c. 10
  b4.( a8) g2 |                                                    % c. 11  cadencia
  b2.(\mp a4) |                                     % c. 12  A2: las mismas notas, otro acompañamiento (arpa)
  d'2( d2) |                                        % c. 13  la octava que cae
  e2( fis4 g4) |                                                   % c. 14
  a2( a'4 b'4) |                                                   % c. 15  la octava que sube
  g'2.( ees'4) |                                    % c. 16  el do menor prestado: cambia una nota
  d'2( b2) |                                                       % c. 17
  c'4.( b8) a2 |                                                   % c. 18
  a2( c'2) |                                        % c. 19  V7: la 7.ª baja al si♭ de B
}

violinB = \fixed c' {
  bes2.(\mf a4) |                                   % c. 20  B: la misma célula en sol menor
  d'2 d4( e4) |                                                    % c. 21
  ees'2.( d'4) |                                    % c. 22
  a2( a'4 bes'4) |                                                 % c. 23  pedal de dominante con la bordadura mi♭
  g'4( f' ees' f') |                                               % c. 24
  aes'2(\< bes'2) |                                 % c. 25
  ees''2\ff( ees'2) |                               % c. 26  cima: la octava que cae, en mi♭
  c''2.(\> bes'4) |                                 % c. 27
  bes'2 a'4( fis'4) |                               % c. 28
  d'2.( a4)\p |                                                    % c. 29
}

violinC = \fixed c' {
  g,2(\p^\markup \italic "sul G" a,2) |             % c. 30  A3: el tema en el piano; el violín, por debajo
  a,4( b, c d) |                                                   % c. 31
  b,2( g,2) |                                                      % c. 32
  a,1 |                                             % c. 33
  ees2( g2) |                                       % c. 34
  d2( g2) |                                                        % c. 35
  e2( g2) |                                         % c. 36
  fis4( g a c') |                                                  % c. 37
  b2.(\pp c'4) |                                                   % c. 38  coda: la célula sobre el pedal de tónica
  c'2( b2) |                                        % c. 39
  d'4( c' b a) |                                                   % c. 40
  ees2( c2) |                                                      % c. 41
  d2.( g4) |                                                       % c. 42
  g'2( g2) |                                        % c. 43  la última octava que cae
  g1\fermata |                                      % c. 44
}

violin = { \global \violinIntro \violinA \violinB \violinC }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  r8 <b, d g>4 q8 r8 <b, dis g>4 q8 |               % c. 1  voz interior re–re♯
  r8 <c e g>4 q8 r8 <b, d g>4 q8 |                  % c. 2
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                 % c. 3
  r8 <a, d>4 q8 r8 <a, d>4 q8 |                                    % c. 4
  r8 <b, d g>4 q8 r8 <b, d g>4 q8 |                                % c. 5
  r8 <a, d fis>4 q8 r8 <a, d fis>4 q8 |             % c. 6
  r8 <c e g>4 q8 r8 <c e g>4 q8 |                   % c. 7
  r8 <a, d fis>4 q8 r8 <a, d fis>4 q8 |                            % c. 8
  r8 <c e g>4 q8 r8 <c e g>4 q8 |                   % c. 9
  r8 <a, c fis>4 q8 r8 <a, c fis>4 q8 |             % c. 10
  r8 <b, d g>4 q8 <b, d g>2 |                       % c. 11
  <b, d>1 |                                                        % c. 12  A2: acordes tenidos sobre el arpa
  <b, d>1 |                                                        % c. 13
  <b, d g>1 |                                                      % c. 14
  <a, d>1 |                                                        % c. 15
  <c g>1 |                                                         % c. 16
  <a, d>1 |                                                        % c. 17
  <e g>1 |                                                         % c. 18
  <a, fis>1 |                                                      % c. 19
}

pianoDerB = \fixed c' {
  r8 <bes, d g>4 q8 r8 <bes, d g>4 q8 |                            % c. 20
  r8 <a, d f>4 q8 r8 <a, d f>4 q8 |                 % c. 21
  r8 <g, bes, ees>4 q8 r8 <g, bes, ees>4 q8 |       % c. 22
  r8 <fis, a, d>4 q8 r8 <fis, a, d>4 q8 |                          % c. 23
  r8 <g, c ees>4 q8 r8 <g, c ees>4 q8 |             % c. 24
  <bes, d f>4 q q q |                               % c. 25
  <g bes ees'>4 q q q |                             % c. 26
  <ees g a>4 q q q |                                % c. 27
  <g bes d'>2 <fis a d'>2 |                         % c. 28
  <fis a c'>2 r2 |                                                 % c. 29
}

pianoDerC = \fixed c' {
  b2.( a4) |                                        % c. 30  A3: el piano canta el tema
  d'4.( e'8) d2 |                                                  % c. 31
  e4( fis g a) |                                                   % c. 32
  a4( b c' d') |                                                   % c. 33
  g'4.( f'8) ees'2 |                                               % c. 34
  d'4( c' b2) |                                                    % c. 35
  c'2.( b4) |                                       % c. 36
  a2( fis2) |                                                      % c. 37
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
  g,,8 g,8~ g,2. |                                  % c. 3  A1: el bajo baja por grados, uno por compás
  fis,,8 fis,8~ fis,2. |                            % c. 4
  e,,8 e,8~ e,2. |                                  % c. 5
  d,8 d8~ d2. |                                     % c. 6
  c,8 c8~ c2. |                                     % c. 7
  b,,8 b,8~ b,2. |                                  % c. 8
  a,,8 a,8~ a,2. |                                  % c. 9
  d,8 d8~ d2. |                                     % c. 10
  g,,8 g,8~ g,2. |                                  % c. 11
  g,,8( d, g, b, d b, g, d,) |                      % c. 12  A2: arpegios (bajo, 5.ª, 8.ª)
  fis,,8( b,, d, fis, b, fis, d, b,,) |             % c. 13
  e,,8( b,, e, g, b, g, e, b,,) |                   % c. 14
  d,8( a, d fis a fis d a,) |                       % c. 15
  c,8( g, c ees g ees c g,) |                       % c. 16
  b,,8( fis, b, d fis d b, fis,) |                  % c. 17
  a,,8( e, g, c e c g, e,) |                        % c. 18
  d,8( a, c fis a fis c a,) |                       % c. 19
}

pianoIzqB = \fixed c {
  g,,8 g,8~ g,2. |                                  % c. 20  B: sol–fa–mi♭–re, otra vez por grados
  f,,8 f,8~ f,2. |                                  % c. 21
  ees,,8 ees,8~ ees,2. |                            % c. 22
  d,8( d) ees( d) d,8( d) ees( d) |                 % c. 23  pedal de re con la bordadura ♭6̂
  c,8 c8~ c2. |                                     % c. 24
  aes,,8 aes,8~ aes,2. |                            % c. 25
  g,,8( ees, g, bes, ees bes, g, ees,) |            % c. 26
  c,8( g, c ees a ees c g,) |                       % c. 27
  d,8 d8~ d2. |                                     % c. 28
  d,1 |                                             % c. 29
}

pianoIzqC = \fixed c {
  g,,8( d, g, b, d b, g, d,) |                      % c. 30  A3
  fis,,8( d, a, d fis d a, d,) |                    % c. 31
  e,,8( b,, e, g, b, g, e, b,,) |                   % c. 32
  d,8( a, d fis a fis d a,) |                       % c. 33
  c,8( g, c ees g ees c g,) |                       % c. 34
  b,,8( g, b, d g d b, g,) |                        % c. 35
  a,,8( e, g, c e c g, e,) |                        % c. 36
  d,8( a, c fis a fis c a,) |                       % c. 37
  g,,8 g,8~ g,2. |                                  % c. 38  coda: pedal de tónica
  g,,8 g,8~ g,2. |                                  % c. 39
  g,,8 g,8~ g,2. |                                  % c. 40
  g,,8 g,8~ g,2. |                                  % c. 41
  g,,8 g,8~ g,2. |                                  % c. 42
  g,,8 g,8~ g,2. |                                  % c. 43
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
