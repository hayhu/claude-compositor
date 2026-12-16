\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Examen fijo · lento-chelo · método m25
% Nocturno en re menor para violonchelo y piano (6/8, negra con puntillo = 50)
% ============================================================================

\header {
  title = "Nocturno en re menor"
  subtitle = "para violonchelo y piano"
  composer = "Compositor (examen m25)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

% --- Marcas comunes ------------------------------------------------------------
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2.*2 |                                   % c. 1   Intro (c. 1–2)
  \mark \default
  s2.*15 |                                  % c. 3   A (c. 3–18)
  s4. s4.^\markup \italic "poco rit." |     % c. 18
  \mark \default
  \tempoOculto 75
  s2.*9 |                                   % c. 19  B (c. 19–27)
  s2.*2 |                                   % c. 28  RT (c. 28–30)
  s4.^\markup \italic "poco rit." \tempoOculto 70 s8 \tempoOculto 62 s4 |  % c. 30
  \mark \default
  \tempoOculto 75
  s2.^\markup \italic "a tempo" |           % c. 31  A2 (c. 31–40)
  s2.*4 |                                   % c. 32
  \tempoOculto 70 s2.^\markup \italic "allargando" |  % c. 36
  s2. |                                     % c. 37
  \tempoOculto 72 s2. |                     % c. 38
  s2. |                                     % c. 39
  s4.^\markup \italic "poco rit." \tempoOculto 66 s4. |  % c. 40
  \tempoOculto 75
  s2.^\markup \italic "a tempo" |           % c. 41  Coda (c. 41–44)
  s2. |                                     % c. 42
  s4.^\markup \italic "rit." \tempoOculto 64 s8 \tempoOculto 56 s4 |  % c. 43
  \tempoOculto 48 s2.\fermata |             % c. 44
  \bar "|."
}

% --- Violonchelo ---------------------------------------------------------------
celloIntro = \fixed c {
  R2.*2 |                                   % c. 1
}

celloA = \fixed c {
  a'4\p^\markup \italic "dolce"( bes'8 a'4.) |   % c. 3
  g'4( a'8 f'4.) |                          % c. 4
  f'8( g' f' bes'4.) |                      % c. 5
  a'4.( g'4.) |                             % c. 6
  f'4.~ f'4 a'8 |                           % c. 7
  bes'4(\< a'8 g'4.)\mp |                   % c. 8
  f'4.(\> d'4.)\p |                         % c. 9
  f'4( e'4.) r8 |                           % c. 10
  a'4( bes'8 a'4.) |                        % c. 11
  g'4( a'8 f'4.) |                          % c. 12
  f'8( g' f' bes'4.) |                      % c. 13
  a'4.( g'4.) |                             % c. 14
  f'4.~ f'4 a'8 |                           % c. 15
  c''4(\< bes'8 g'4.)\mp |                  % c. 16
  d'8(\> e' f' e'4.) |                      % c. 17
  d'4.\p r4. |                              % c. 18
}

celloB = \fixed c {
  \key f \major
  R2. |                                     % c. 19
  d'4.(\p f'4.~ |                           % c. 20
  f'4. c'4.) |                              % c. 21
  e'4( d'8 c'4 bes8) |                      % c. 22
  a4.( c'4.) |                              % c. 23
  d'4.~ d'4. |                              % c. 24
  f'4.~\< f'4. |                            % c. 25
  g'4( f'8 g'4.)\mf |                       % c. 26
  f'4(\> d'8 b4.) |                         % c. 27
}

celloRT = \fixed c {
  \key d \minor
  \clef bass
  a,4(\p bes,8 a,4.) |                      % c. 28
  a4(\< bes8 a cis' e') |                   % c. 29
  \clef tenor
  g'4.~ g'8( f' e')\mf |                    % c. 30
}

celloAdos = \fixed c {
  a'4(\mf^\markup \italic "appassionato" bes'8 a'4.) |   % c. 31
  g'4( a'8 f'4.) |                          % c. 32
  f'8(\< g' f' bes'4.) |                    % c. 33
  a'4.( g'4.) |                             % c. 34
  f'8( a' cis'' d''4.)\f |                  % c. 35
  ees''4.\ff~ ees''4 d''8 |                 % c. 36
  d''4.( cis''4.) |                         % c. 37
  d''4.\f~ d''4 c''8 |                      % c. 38
  bes'4.(\> a'4.) |                        % c. 39
  \clef bass
  e'4( cis'8 d'4.)\p |                   % c. 40
}

celloCoda = \fixed c {
  a4(\p bes8 a4.) |                         % c. 41
  f4.(\> ees8 d4~ |                         % c. 42
  d2.\pp~ |                                 % c. 43
  d2.)\fermata |                            % c. 44
}

cello = { \clef tenor \global \celloIntro \celloA \celloB \celloRT \celloAdos \celloCoda }

% --- Piano: mano derecha ---------------------------------------------------------
pianoDerIntro = \fixed c' {
  <d' f'>4. r8 <d' a'>4 |                   % c. 1
  <a d'>4( <a ees'>8 <a d'>4.) |            % c. 2
}

pianoDerA = \fixed c' {
  <d' f'>4. r8 <d' a'>4 |                   % c. 3
  <d' bes'>4. r8 <d' a'>4 |                 % c. 4
  <d' bes'>4. r8 <g' bes'>4 |               % c. 5
  <cis' e'>4. r8 <cis' e'>4 |               % c. 6
  <d' f'>4 <d' g'>8 <d' a'>4. |             % c. 7
  <d' g'>4. r8 <d' bes'>4 |                 % c. 8
  <f' a'>4. r8 <d' f'>8 b'8 |               % c. 9
  <cis' a'>4. r8 <e' g'>4 |                 % c. 10
  <d' f'>4. r8 <d' a'>4 |                   % c. 11
  <e' bes'>4. r8 <d' a'>4 |                 % c. 12
  <d' bes'>4. r8 <g' bes'>4 |               % c. 13
  <cis' e'>4. r8 <cis' e'>4 |               % c. 14
  <d' f'>4 <d' g'>8 <d' a'>4. |             % c. 15
  g'4. r8 <d' bes'>4 |                      % c. 16
  <d' f'>4. r8 <e' g'>8 f'8 |               % c. 17
  <d' f'>4. a4( bes8) |                     % c. 18
}

pianoDerB = \fixed c' {
  \key f \major
  c'4.~ c'8( d' e') |                       % c. 19
  f'4.~ f'4 e'8 |                           % c. 20
  d'4.( c'4 a8) |                           % c. 21
  g4.~ g4 c'8 |                             % c. 22
  c'4.( ees'4.) |                           % c. 23
  d'4.~ d'8( c' bes) |                      % c. 24
  a4.( c'4 d'8) |                           % c. 25
  e'2 f'4~ |                                % c. 26
  f'2. |                                    % c. 27
}

pianoDerRT = \fixed c' {
  \key d \minor
  <cis' e'>4.~ <cis' e'>4 d'8 |             % c. 28
  cis'4.~ cis'4 d'8 |                       % c. 29
  e'2. |                                    % c. 30
}

pianoDerAdos = \fixed c' {
  d'4.( a'4.) |                             % c. 31
  bes'4.( f'4 g'8) |                        % c. 32
  a'4.( g'8 f' e') |                        % c. 33
  a'4.( e'4.) |                             % c. 34
  <d' f'>4. <f' a'>4. |                     % c. 35
  <ees g bes>4. <ees g bes>4. |             % c. 36
  <e g a>2. |                              % c. 37
  f4.( g8 f e) |                           % c. 38
  <d g>4. <d f>4. |                         % c. 39
  <g a>4. <f a>4. |                         % c. 40
}

pianoDerCoda = \fixed c' {
  f4.~ f8( e d) |                           % c. 41
  <a, d>4. r8 <d g>4 |                      % c. 42
  <bes, d g>2. |                            % c. 43
  <a, d fis>2.\fermata |                    % c. 44
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerB \pianoDerRT \pianoDerAdos \pianoDerCoda }

% --- Piano: mano izquierda -------------------------------------------------------
pianoIzqIntro = \fixed c {
  d,8 a, f d a f |                          % c. 1
  d,8 a, f d a f |                          % c. 2
}

pianoIzqA = \fixed c {
  d,8 a, f f,8 a, d |                       % c. 3
  d,8 bes, g d a f |                        % c. 4
  bes,,8 f, d g,,8 d, bes, |                % c. 5
  a,,8 e, a, a, e a |                       % c. 6
  bes,,8 f, d d, a, f |                     % c. 7
  g,,8 d, bes, bes,, g, d |                 % c. 8
  f,8 d a gis,8 d f |                       % c. 9
  a,4. cis,8 a, e |                         % c. 10
  d,8 a, f f,8 a, d |                       % c. 11
  cis,8 g, e d, a, f |                      % c. 12
  bes,,8 f, d g,,8 d, bes, |                % c. 13
  a,,8 e, a, a, e a |                       % c. 14
  bes,,8 f, d d, a, f |                     % c. 15
  g,,8 d, bes, bes,, g, d |                 % c. 16
  bes,,8 f, d cis,8 a, e |                  % c. 17
  d,2. |                                    % c. 18
}

pianoIzqB = \fixed c {
  \key f \major
  f,8 <c a> q f,8 <c a> q |                 % c. 19
  d8 <f bes> q bes,8 <d f> q |              % c. 20
  bes,8 <d f> q a,8 <c f> q |               % c. 21
  c,4.~ c,8 <c g> q |                       % c. 22
  f,8 <c f> q a,8 <c f> q |                 % c. 23
  bes,8 <f bes> q g,8 <d bes> q |           % c. 24
  a,8 <c f> q a,8 <c f> q |                 % c. 25
  bes,8 <c g> q bes,8 <c g> q |             % c. 26
  a,8 <c f> q gis,8 d d |                   % c. 27
}

pianoIzqRT = \fixed c {
  \key d \minor
  a,8 e a a,,4. |                           % c. 28
  a,,8 e, a, a,, e, a, |                    % c. 29
  a,,8 e, cis cis,8 a, e |                  % c. 30
}

pianoIzqAdos = \fixed c {
  d,8 a, f f,8 a, d |                       % c. 31
  g,8 d bes bes,8 f d |                     % c. 32
  d8 f a g,8 e bes |                        % c. 33
  a,8 e cis' a,8 e cis' |                   % c. 34
  f,8 d a f,8 d a |                         % c. 35
  g,,8 bes, ees g,8 ees bes |               % c. 36
  a,,8 e, a, a,8 e a |                      % c. 37
  bes,,8 f, bes, f,8 bes, f |               % c. 38
  g,,8 d, bes, a,,4. |                      % c. 39
  a,,8 e, a, d,4. |                         % c. 40
}

pianoIzqCoda = \fixed c {
  d,8 a, f f,8 a, d |                       % c. 41
  d,8 a, f d, bes, g |                      % c. 42
  d,2. |                                    % c. 43
  <d, a,>2.\fermata |                       % c. 44
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqB \pianoIzqRT \pianoIzqAdos \pianoIzqCoda }

% --- Piano: dinámicas --------------------------------------------------------------
pianoDin = {
  s2.\pp | s2. |                            % c. 1–2
  s2.\p | s2.*4 | s2.\< | s2.\> | s2.\p |   % c. 3–10
  s2.*5 | s2.\< | s2.\> | s4. s4.\p |       % c. 11–18
  s2.\mp | s2.\< | s2. | s2.\mf | s2. | s2.\< | s2. | s2.\mf | s2.\> | % c. 19–27
  s2.\p | s2.\< | s2. |                     % c. 28–30
  s2.\mf | s2. | s2.\< | s2. | s2.\f | s2.\ff | s2. | s2.\f | s2.\> | s2.\p |   % c. 31–40
  s2.\p | s2.\> | s2.\pp | s2. |            % c. 41–44
}

% --- Piano: pedal ------------------------------------------------------------------
P = { s4.\sustainOff\sustainOn }
H = { s4. }
pianoPedal = {
  s4.\sustainOn \H | \P \H |                % c. 1–2
  \P \H | \P \P | \P \P | \P \H | \P \P | \P \P | \P \P | \P \P |   % c. 3–10
  \P \H | \P \P | \P \P | \P \H | \P \P | \P \P | \P \P | \P s4.\sustainOff |   % c. 11–18
  s4.\sustainOn \H | \P \P | \P \P | \P \H | \P \P | \P \P | \P \H | \P \H | \P \P |   % c. 19–27
  \P \H | \P \H | \P \P |                   % c. 28–30
  \P \P | \P \P | \P \P | \P \H | \P \H | \P \H | \P \H | \P \H | \P \P | \P \P |   % c. 31–40
  \P \H | \P \P | \P \H | \P s4 s8\sustainOff |   % c. 41–44
}

% --- Ensamblaje ----------------------------------------------------------------------
partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
