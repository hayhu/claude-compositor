\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Lamento «El camino alto» · violín y piano
% Plan: plan.toml (48 compases, re menor → re mayor, a a' b a'' + intro y coda)
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Lamento «El camino alto»"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

#(set-global-staff-size 18)
\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

% --- Marcas comunes: tempo, ensayo, agógica (una línea por sección) -----------
marcas = {
  \tempo "Lento" 4. = 46
  s2.*2 |                                                    % c. 1   Intro
  \mark \default
  s2.*8 |                                                    % c. 3   a
  \mark \default
  s2.*7 |                                                    % c. 11  a'
  \tempoOculto 64 s2.^\markup \italic "poco rit." |          % c. 18
  \tempoOculto 60 s2. \bar "||" |                            % c. 19
  \mark \default \tempoOculto 72
  s2.^\markup \italic "poco animato" |                       % c. 20  b
  s2.*6 |                                                    % c. 21
  s2. |                                                      % c. 27  corte
  \tempoOculto 69 s2. |                                      % c. 28
  \tempoOculto 64 s2.^\markup \italic "allargando" |         % c. 29
  \tempoOculto 54 s2. |                                      % c. 30  clímax
  \tempoOculto 58 s2. \bar "||" |                            % c. 31
  \mark \default \tempoOculto 66
  s2.^\markup \italic "tranquillo, ampio" |                  % c. 32  a''
  s2.*8 |                                                    % c. 33
  \tempoOculto 60 s2. \bar "||" |                            % c. 41
  \mark \default \tempoOculto 64
  s2. |                                                      % c. 42  Coda
  s2.*4 |                                                    % c. 43
  \tempoOculto 56 s2.^\markup \italic "rit." |               % c. 47
  \tempoOculto 44 s2.\fermata \bar "|." |                    % c. 48
}

% ============================================================================
% VIOLÍN
% ============================================================================
violinIntro = {
  R2.*2 |                                     % c. 1
}

violinA = \fixed c' {
  f8.\p^\markup \italic "espressivo" ( e16 d8 a4.) |   % c. 3
  a8.( g16 e8 a4.) |                          % c. 4
  bes8.( a16 g8 d'4.) |                       % c. 5
  e'8.( d'16 a8 e'4.) |                       % c. 6
  f'8.\<( e'16 d'8 a4.) |                     % c. 7
  d'8.\mp( c'16 bes8 g'4 f'8) |               % c. 8
  e'8.\>( d'16 bes8 a8 e'8 cis'8) |           % c. 9
  d'8.\p( e'16 f'8~ f'4) r8 |                 % c. 10
}

violinAp = \fixed c' {
  f'8.\mp( e'16 d'8 a'4.) |                   % c. 11
  a'8( gis'8 a'8 e'4.) |                      % c. 12
  e'8( d'8 c'8 a'4.) |                        % c. 13
  g'4( f'8 d'4 bes8) |                        % c. 14
  r8 bes8\<( d'8 f'4 d'8) |                   % c. 15
  c'8( d'8 bes8 g'4.) |                       % c. 16
  a'8.\mf( g'16 f'8 c'4.) |                   % c. 17
  d'8.\>( c'16 bes8 g8 c'8 e'8) |             % c. 18
  f'4.\p~ f'4 r8 |                            % c. 19
}

violinB = \fixed c' {
  a8\mf\<( c'8 d'8~ d'8 c'8 a8) |             % c. 20
  g8( bes8 d'8~ d'8 c'8 bes8) |               % c. 21
  b8\f( d'8 e'8~ e'8 d'8 b8) |                % c. 22
  e'4.\>( a4.) |                              % c. 23
  d'8\mp\<( c'8 bes8 g'8 f'8 d'8) |           % c. 24
  e'8( d'8 b8 gis'8 fis'8 e'8) |              % c. 25
  g'4.\f~ g'8( f'8 e'8) |                     % c. 26
  e'8( g'8 e'8) r4. |                         % c. 27
  fis'8\f\<( e'8 d'8) <d' a'>4.-- |           % c. 28
  bes'8( g'8 d''8 c''4 bes'8) |               % c. 29
  ees''2.->\ff |                              % c. 30
  d''4.\>( cis''8 a'8 e'8) |                  % c. 31
}

violinApp = \fixed c' {
  \key d \major
  r4. fis8.\p( e16 d8) |                      % c. 32
  a4. a8.( g16 e8) |                          % c. 33
  a4. b8.( a16 fis8) |                        % c. 34
  a4. e'8.( d'16 b8) |                        % c. 35
  d'4.\< fis'8.( e'16 d'8) |                  % c. 36
  g'8.( f'16 d'8 bes4.) |                     % c. 37
  e'8.\mf( d'16 b8 cis'8 e'8 g'8) |           % c. 38
  f'4.\p~ f'8( e'8 d'8) |                     % c. 39
  e'4.( g'8 e'8 cis'8) |                      % c. 40
  d'2.\mp |                                   % c. 41
}

violinCoda = \fixed c' {
  fis'8.\p( e'16 d'8 a'4.) |                  % c. 42
  g'8.( fis'16 e'8 b4.) |                     % c. 43
  fis'4\>( e'8 d'4 a8) |                      % c. 44
  c'8( b8 a8 b4.) |                           % c. 45
  a4.\pp( cis'4.) |                           % c. 46
  d'4.( a'4.~ |                               % c. 47
  a'2.)\fermata |                             % c. 48
}

violin = { \global \violinIntro \violinA \violinAp \violinB \violinApp \violinCoda }

% ============================================================================
% PIANO: MANO DERECHA
% ============================================================================
pianoDerIntro = \fixed c' {
  r4. f8.( e16 d8) |                          % c. 1
  <a, e>4.( <cis e>4.) |                       % c. 2
}

pianoDerA = \fixed c' {
  \clef bass
  r8 <d, f, a,>8 q r8 q q |                   % c. 3
  r8 <e, a, c>8 q r8 q q |                    % c. 4
  r8 <g, bes, d>8 q r8 q q |                  % c. 5
  r8 <e, a, cis>8 q r8 q q |                  % c. 6
  r8 <f, a, d>8 q r8 q q |                    % c. 7
  r8 <f, bes, d>8 q r8 <bes, d>8 q |          % c. 8
  r8 <g, bes, e>8 q r8 <g, e>8 q |            % c. 9
  r8 <f, a, d>8 q r8 q q |                    % c. 10
}

pianoDerAp = \fixed c' {
  \clef treble
  <a, d>4. q |                                % c. 11
  <a, e>4. q |                                % c. 12
  <a, fis>4. q |                              % c. 13
  <bes, g>4. q |                              % c. 14
  <bes, f>4. q |                              % c. 15
  <bes, e>4. q |                              % c. 16
  <a, f>4. q |                                % c. 17
  <bes, f>4. <g, bes, c>4. |                  % c. 18
  <f, a, c>4. q |                             % c. 19
}

pianoDerB = \fixed c' {
  r8 <a, c d>4 r8 q4 |                        % c. 20
  r8 <g, bes, d>4 r8 q4 |                     % c. 21
  r8 <b, d e>4 r8 q4 |                        % c. 22
  r8 <a, cis e>4 r8 q4 |                      % c. 23
  r8 <d g>4 r8 q4 |                           % c. 24
  r8 <d e>4 r8 q4 |                           % c. 25
  r8 <c g bes>4 r8 q4 |                       % c. 26
  r8 <e a>8 r8 r4. |                          % c. 27
  <c d a>8 q q q q q |                        % c. 28
  <bes, d g>8 q q q q q |                     % c. 29
  <bes, ees g>8 q q q q q |                   % c. 30
  <a, d f>8 q q <g, e>8 q q |                 % c. 31
}

pianoDerApp = \fixed c' {
  \key d \major
  fis'8.( e'16 d'8 a'4.) |                    % c. 32
  a'8.( g'16 e'8 a'4.) |                      % c. 33
  b'8.( a'16 fis'8 d''4.) |                   % c. 34
  e''8.( d''16 cis''8 e''4.) |                % c. 35
  \clef bass
  r8 <fis, a, d>8 q r8 q q |                  % c. 36
  r8 <g, bes, d>8 q r8 q q |                  % c. 37
  r8 <g, b, e>8 q r8 <g, e>8 q |              % c. 38
  r8 <f, bes, d>8 q r8 q q |                  % c. 39
  r8 <g, b,>8 q r8 <g, e>8 q |               % c. 40
  r8 <fis, a, d>8 q r8 q q |                  % c. 41
}

pianoDerCoda = \fixed c' {
  \clef treble
  <fis, a, d>2. |                             % c. 42
  <b, e g>2. |                                % c. 43
  <a, d fis>2. |                              % c. 44
  <a, fis>4. <b, d g>4. |                     % c. 45
  <g, a, e>2. |                               % c. 46
  <fis, a, d>2. |                             % c. 47
  <fis, a, d>2.\fermata |                     % c. 48
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerAp \pianoDerB \pianoDerApp \pianoDerCoda }

% ============================================================================
% PIANO: MANO IZQUIERDA
% ============================================================================
pianoIzqIntro = \fixed c {
  d,4( a,8 d4 a,8) |                          % c. 1
  a,,4( e,8 a,4 e,8) |                        % c. 2
}

pianoIzqA = \fixed c {
  d,4. f,4. |                                 % c. 3
  c,4. e,4. |                                 % c. 4
  bes,,4. bes,4. |                            % c. 5
  a,,4. a,4. |                                % c. 6
  d,4. f,4. |                                 % c. 7
  bes,,4. d,4. |                              % c. 8
  g,4. a,,4. |                                % c. 9
  d,4. a,4. |                                 % c. 10
}

pianoIzqAp = \fixed c {
  d,8( a,8 d8 f8 d8 a,8) |                    % c. 11
  cis,8( a,8 e8 a8 e8 a,8) |                  % c. 12
  c,8( a,8 d8 a8 d8 a,8) |                    % c. 13
  bes,,8( g,8 d8 g8 d8 g,8) |                 % c. 14
  bes,,8( f,8 d8 f8 d8 f,8) |                 % c. 15
  c,8( g,8 c8 g8 c8 g,8) |                    % c. 16
  f,8( c8 f8 a8 f8 c8) |                      % c. 17
  bes,,8( f,8 d8) c,8( g,8 c8) |              % c. 18
  f,8( c8 f8 a8 f8 c8) |                      % c. 19
}

pianoIzqB = \fixed c {
  <fis,, fis,>4. q |                          % c. 20
  <g,, g,>4. q |                              % c. 21
  <gis,, gis,>4. q |                          % c. 22
  <a,, a,>4. q |                              % c. 23
  <bes,, bes,>4. q |                          % c. 24
  <b,, b,>4. q |                              % c. 25
  <c, c>4. q |                                % c. 26
  <cis, cis>4. r4. |                          % c. 27
  <d, d>8 q q q q q |                         % c. 28
  <g,, g,>8 q q q q q |                       % c. 29
  <g,, g,>8 q q q q q |                       % c. 30
  <a,, a,>4. q |                              % c. 31
}

pianoIzqApp = \fixed c {
  \key d \major
  d,8( a,8 fis8 a8 fis8 a,8) |                % c. 32
  cis,8( a,8 e8 g8 e8 a,8) |                  % c. 33
  b,,8( fis,8 d8 fis8 d8 fis,8) |             % c. 34
  a,,8( e,8 a,8 e8 a,8 e,8) |                 % c. 35
  d,4. a,4. |                                 % c. 36
  bes,,4. g,4. |                              % c. 37
  g,4. a,,4. |                                % c. 38
  bes,,4. f,4. |                              % c. 39
  g,4. a,,4. |                                % c. 40
  d,4. a,4. |                                 % c. 41
}

pianoIzqCoda = \fixed c {
  d,4. <fis, d>4. |                           % c. 42
  d,4. <b, e>4. |                             % c. 43
  d,4. <fis, d>4. |                           % c. 44
  d,4. d4. |                                  % c. 45
  a,,4. a,4. |                                % c. 46
  d,2. |                                      % c. 47
  <d,, d,>2.\fermata |                        % c. 48
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqAp \pianoIzqB \pianoIzqApp \pianoIzqCoda }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\pp | s2. |                                                       % c. 1–2   Intro
  s2.\p | s2.*3 | s2.\< | s2.\mp | s2.\> | s2.\p |                     % c. 3–10  a
  s2.\mp | s2.*3 | s2.\< | s2. | s2.\mf | s2.\> | s2.\p |              % c. 11–19 a'
  s2.\mf\< | s2. | s2.\f | s2.\> | s2.\mp\< | s2. |                    % c. 20–25 b
  s2.\f | s2. | s2.\f\< | s2. | s2.\ff | s2.\> |                       % c. 26–31
  s2.\p | s2.*3 | s2.\< | s2. | s2.\mf | s2.\p | s2. | s2.\mp |        % c. 32–41 a''
  s2.\p | s2. | s2.\> | s2. | s2.\pp | s2. | s2. |                     % c. 42–48 Coda
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn |                                       % c. 1–2
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 3–5
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 6–8
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 9–10
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 11–13
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 14–16
  s2.\sustainOff\sustainOn | s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 17–18
  s2.\sustainOff\sustainOn |                                                       % c. 19
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 20–22
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 23–25
  s2.\sustainOff\sustainOn | s4.\sustainOff\sustainOn s4.\sustainOff |            % c. 26–27
  s2.\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |           % c. 28–30
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |                              % c. 31
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 32–34
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 35–37
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 38–39
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 40–41
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 42–44
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 45–46
  s2.\sustainOff\sustainOn | s4.\sustainOff\sustainOn s4 s8\sustainOff |          % c. 47–48
}

% ============================================================================
% ENSAMBLAJE
% ============================================================================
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
