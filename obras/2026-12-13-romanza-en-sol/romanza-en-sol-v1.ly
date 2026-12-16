\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza en sol · violín y piano (H8: composición desde modelo, Dvořák)
% Plan: plan.toml · Modelo: references/modelos/romanza-dvorak.md · ADN: references/adn/dvorak.md
% Procedimiento central: «la misma melodía, otra armonía» (A1 síncopas, A2 arpegios, A3 pedal).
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
  s1*8 |                                        % c. 3–10   A1
  s1*8 |                                        % c. 11–18  A2
  \mark \default
  s1*8 |                                        % c. 19–26  B
  s1 |                                          % c. 27
  s2^\markup \italic "rit." \tempoOculto 80 s4 \tempoOculto 72 s4 |   % c. 28
  \mark \default
  \tempoOculto 84 s1*8 |                        % c. 29–36  A3
  s1*6 |                                        % c. 37–42  coda
  s2^\markup \italic "rit." \tempoOculto 76 s2 |                     % c. 43
  \tempoOculto 64 s1 |                          % c. 44
  \bar "|."
}

% --- Violín ----------------------------------------------------------------------
violinIntro = { R1*2 | }

violinA = \fixed c' {
  d'2.\mf( e'4) |                 % c. 3   tema: nota larga + negra
  a'2 a2 |                        % c. 4   caída de octava
  g2.( a4) |                      % c. 5
  b2 a2 |                         % c. 6
  e'2.( d'4) |                    % c. 7
  g'2 g2 |                        % c. 8   caída de octava
  c'16( b8.) a4 e2 |              % c. 9   lombardo
  fis2 a2 |                       % c. 10  semicadencia
  d'2.\mp( e'4) |                 % c. 11  A2: el mismo tema, otra armonía
  a'2 a2 |                        % c. 12
  g2.( b4) |                      % c. 13
  b4.( c'8) a4( d'4) |            % c. 14
  e'2(\< d'4 c'4) |               % c. 15
  g'2\mf g2 |                     % c. 16
  c'16( b8.) a4 d'2 |             % c. 17
  g2 r2 |                         % c. 18
}

violinB = \fixed c' {
  g'2.\mf( a'4) |                 % c. 19  sol menor
  bes'2 bes2 |                    % c. 20  la caída de octava, en ♭3̂
  ees'2.(\< g'4) |                % c. 21
  fis'2( a'4 c''4) |              % c. 22
  bes'2.( c''4) |                 % c. 23
  a'2 f'2\! |                     % c. 24
  d''2.\f( c''4) |                % c. 25  cima sobre si bemol mayor
  c''2\> a'2 |                    % c. 26
  fis'2.( e'4) |                  % c. 27
  e'4(\p d') c'( a)\! |           % c. 28
}

violinC = \fixed c' {
  d2.\p^\markup \italic "sul G, dolce"( e4) |   % c. 29  el tema una octava más grave
  a2 a,2 |                        % c. 30
  g,2.( a,4) |                    % c. 31
  b,2 a,2 |                       % c. 32
  e2.( d4) |                      % c. 33
  g2 g,2 |                        % c. 34
  c16( b,8.) a,4 d4( fis4) |      % c. 35
  g1 |                            % c. 36
  g1~\pp |                        % c. 37  coda: el piano canta la cabeza
  g1 |                            % c. 38
  d'2( e'4 d'4) |                 % c. 39  el violín la repite
  g'2 g2 |                        % c. 40
  ees'2.( d'4) |                  % c. 41  iv menor
  d'2( b2) |                      % c. 42
  c'2( b2) |                      % c. 43
  g1\fermata |                    % c. 44
}

violin = { \global \violinIntro \violinA \violinB \violinC }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  r8 <b, d g>4 q q q8 |                   % c. 1   a contratiempo
  r8 <c e g>4 q q q8 |                    % c. 2
  r8 <b, d g>4 q q q8 |                   % c. 3
  r8 <a, d>4 q q q8 |                     % c. 4
  r8 <b, e g>4 q q q8 |                   % c. 5
  r8 <b, d g>4 q8 r8 <a, d fis>4 q8 |     % c. 6
  r8 <c e g>4 q q q8 |                    % c. 7
  r8 <d g b>4 q q q8 |                    % c. 8
  r8 <c e a>4 q q q8 |                    % c. 9
  r8 <a, c d>4 q q q8 |                   % c. 10
  <g b>2.( <g c'>4) |                     % c. 11  3.as y 6.as bajo el violín
  <d' fis'>2 <d fis>2 |                   % c. 12
  <c g>1 |                                % c. 13
  <d g>2 <d fis>2 |                       % c. 14
  <e g>1 |                                % c. 15
  <e g>2 <b, e>2 |                        % c. 16
  <e a>2 <fis c'>2 |                      % c. 17
  <d g b>1 |                              % c. 18
}

pianoDerB = \fixed c' {
  r8 <g bes d'>4 q q q8 |                 % c. 19
  r8 <g bes ees'>4 q q q8 |               % c. 20
  r8 <ees g c'>4 q q q8 |                 % c. 21
  r8 <d a c'>4 q q q8 |                   % c. 22
  r8 <ees g bes>4 q q q8 |                % c. 23
  r8 <c f a>4 q q q8 |                    % c. 24
  r8 <bes d' f'>4 q q q8 |                % c. 25
  r8 <ees g c'>4 q8 r8 <ees a c'>4 q8 |   % c. 26
  r8 <a c' d'>4 q q q8 |                  % c. 27
  <c' fis'>1 |                            % c. 28
}

pianoDerC = \fixed c' {
  <b d' g'>1 |                            % c. 29  acordes en el agudo
  <a c' e'>1 |                            % c. 30
  <c' e' g'>1 |                           % c. 31
  <b d' g'>1 |                            % c. 32
  <b e' g'>1 |                            % c. 33
  <b d' g'>1 |                            % c. 34
  <a c' e'>2 <a c' d'>2 |                 % c. 35
  <g b d'>1 |                             % c. 36
  <b d'>2.( <c' e'>4) |                   % c. 37  la cabeza del tema
  <c' ees'>2 <c ees>2 |                   % c. 38  caída de octava en iv menor
  <b, d g>1 |                             % c. 39
  <b, d g>1 |                             % c. 40
  <c ees g>1 |                            % c. 41
  <b, d g>1 |                             % c. 42
  <c e g>2 <b, d g>2 |                    % c. 43
  <b, d g>1\fermata |                     % c. 44
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda -----------------------------------------------------------
pianoIzqA = \fixed c {
  <g, d>1 |                               % c. 1   bordón de quinta vacía
  <g, d>1 |                               % c. 2
  g,4 g2. |                               % c. 3   baja por grados
  fis,4 fis2. |                           % c. 4
  e,4 e2. |                               % c. 5
  d,4 d2. |                               % c. 6
  c,4 c2. |                               % c. 7
  b,,4 b,2. |                             % c. 8
  a,,4 a,2. |                             % c. 9
  d,4 d2. |                               % c. 10
  g,8 d g b d' b g d |                    % c. 11
  d,8 a, d fis a fis d a, |               % c. 12
  e,8 c e g c' g e c |                    % c. 13
  d,8 b, d g d, a, d fis |                % c. 14
  a,8 e a c' e' c' a e |                  % c. 15
  e,8 b, e g b g e b, |                   % c. 16
  c,8 a, c e d, a, c fis |                % c. 17
  g,8 d g b d'2 |                         % c. 18
}

pianoIzqB = \fixed c {
  g,8 g g, g g, g g, g |                  % c. 19  octavas
  ees,8 ees ees, ees ees, ees ees, ees |  % c. 20
  c,8 c c, c c, c c, c |                  % c. 21
  d,8 d d, d d, d d, d |                  % c. 22
  ees,8 ees ees, ees ees, ees ees, ees |  % c. 23
  f,8 f f, f f, f f, f |                  % c. 24
  bes,,8 bes, bes,, bes, bes,, bes, bes,, bes, |  % c. 25
  c,8 c c, c c, c c, c |                  % c. 26
  d,8 d d, d d, d d, d |                  % c. 27
  d,1 |                                   % c. 28
}

pianoIzqC = \fixed c {
  <g, d>1 |                               % c. 29  bordón
  <g, d>1 |                               % c. 30
  <g, d>1 |                               % c. 31
  <g, d>1 |                               % c. 32
  <g, d>1 |                               % c. 33
  <g, d>1 |                               % c. 34
  c,2 d,2 |                               % c. 35
  g,1 |                                   % c. 36
  <g, d>1 |                               % c. 37
  <g, d>1 |                               % c. 38
  <g, d>1 |                               % c. 39
  <g, d>1 |                               % c. 40
  <g, d>1 |                               % c. 41
  <g, d>1 |                               % c. 42
  <g, d>1 |                               % c. 43
  <g,, d,>1\fermata |                     % c. 44
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas y pedal ----------------------------------------------------------
pianoDin = {
  s1\p | s1 | s1*8 |                      % c. 1–10
  s1\mp | s1*7 |                          % c. 11–18
  s1\mf | s1*5 |                          % c. 19–24
  s1\f | s1\> | s1\mp | s1 |              % c. 25–28
  s1\p | s1*7 |                           % c. 29–36
  s1\pp | s1*7 |                          % c. 37–44
}

pianoPedal = {
  s1*10 |                                                                 % c. 1–10
  s1\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |      % c. 11–13
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |  % c. 14–16
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |                     % c. 17–18
  s1\sustainOff | s1*9 |                                                  % c. 19–28
  s1\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |      % c. 29–31
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |  % c. 32–34
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |                     % c. 35–36
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |  % c. 37–39
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |  % c. 40–42
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn |                     % c. 43–44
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
