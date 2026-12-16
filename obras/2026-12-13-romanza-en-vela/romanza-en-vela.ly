\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza «En vela» · violín y piano
% Plan: plan.toml (50 compases, la menor, binaria redondeada A A2 · B pedal A' + coda)
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Romanza «En vela»"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

#(set-global-staff-size 18)
\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, agógica (una línea por sección) -----------
marcas = {
  \tempo "Andante" 4 = 72
  s2.*2 |                                                    % c. 1   Intro
  \mark \default
  s2.*8 |                                                    % c. 3   A
  \mark \default
  s2.*7 |                                                    % c. 11  A2
  \tempoOculto 66 s2.^\markup \italic "poco rit." \bar "||" |   % c. 18
  \mark \default \tempoOculto 76
  s2.^\markup \italic "poco agitato" |                       % c. 19  B
  s2.*6 |                                                    % c. 20
  \tempoOculto 66 s2. \bar "||" |                            % c. 26
  \mark \default \tempoOculto 72
  s2.^\markup \italic "a tempo" |                            % c. 27  pedal
  s2.*2 |                                                    % c. 28
  \tempoOculto 76 s2.^\markup \italic "stringendo" |         % c. 30
  \tempoOculto 74 s2. |                                      % c. 31
  \tempoOculto 60 s2.^\markup \italic "allargando" |         % c. 32  clímax
  \tempoOculto 66 s2. |                                      % c. 33
  \tempoOculto 58 s2.^\markup \italic "rit." \bar "||" |     % c. 34
  \mark \default \tempoOculto 72
  s2.^\markup \italic "a tempo, sul G" |                     % c. 35  A'
  s2.*6 |                                                    % c. 36
  \tempoOculto 64 s2. \bar "||" |                            % c. 42
  \mark \default \tempoOculto 68
  s2.^\markup \italic "più lento" |                          % c. 43  Coda
  s2.*5 |                                                    % c. 44
  \tempoOculto 58 s2.^\markup \italic "rit." |               % c. 49
  \tempoOculto 46 s2. \bar "|." |                            % c. 50
}

% ============================================================================
% VIOLÍN
% ============================================================================
violinIntro = {
  R2.*2 |                                     % c. 1
}

violinA = \fixed c' {
  e'4\p^\markup \italic "espressivo" f'8( e'8 dis'8 e'8) |   % c. 3
  f'2( a'4) |                                 % c. 4
  d'4 e'8( d'8 cis'8 d'8) |                   % c. 5
  b2( e'4) |                                  % c. 6
  e'4\< f'8( e'8 dis'8 e'8) |                 % c. 7
  c''2\mp( a'4) |                             % c. 8
  f'4\>( d'4 b4) |                            % c. 9
  c'2.\p |                                    % c. 10
}

violinAdos = \fixed c' {
  c2\mp( b,4) |                               % c. 11
  a,2( d4) |                                  % c. 12
  d4 e8( d8 cis8 d8) |                        % c. 13
  c2( e4) |                                   % c. 14
  f2( e4) |                                   % c. 15
  d4 e8( d8 cis8 d8) |                        % c. 16
  g,2( d4) |                                  % c. 17
  c2. |                                       % c. 18
}

violinB = \fixed c' {
  r8 a'8\mp\<( g'4 e'4) |                     % c. 19
  f'8( e'8 d'8 e'8 f'8 a'8) |                 % c. 20
  r8 g'8( f'4 d'4) |                          % c. 21
  e'8( d'8 c'8 d'8 e'8 g'8) |                 % c. 22
  c''2->\f( bes'4) |                          % c. 23
  a'4( c''4 d''4) |                           % c. 24
  c''4\>( dis'2) |                            % c. 25
  e'2.\p |                                    % c. 26
}

violinPedal = \fixed c' {
  e'4\p\< f'8( e'8 dis'8 e'8) |               % c. 27
  a'4 b'8( a'8 gis'8 a'8) |                   % c. 28
  b'2( c''4~ |                                % c. 29
  c''4 dis''2) |                              % c. 30
  e''16( c''16 a'16 c''16 e''16 d''16 c''16 b'16 e''4) |   % c. 31
  f''2\ff--( e''4) |                          % c. 32
  e''4( dis''8 e''8 b'8) d''8~ |              % c. 33
  d''4\>( b'8 gis'8 e'8 b8) |                 % c. 34
}

violinAprima = \fixed c' {
  e4\mf f8( e8 dis8 e8) |                     % c. 35
  f2( a4) |                                   % c. 36
  bes4 c'8( bes8 a8 bes8) |                   % c. 37
  gis2( e4) |                                 % c. 38
  c'2( a4) |                                  % c. 39
  d'4\>( a4 f4) |                             % c. 40
  d'4( b4 gis4) |                             % c. 41
  a2.\p |                                     % c. 42
}

violinCoda = \fixed c' {
  r4 e'4\p f'8( e'8) |                        % c. 43
  r4 d'4 e'8( d'8) |                          % c. 44
  r4 c'4 d'8( c'8) |                          % c. 45
  r4 cis'4\> d'8( cis'8) |                    % c. 46
  d'2. |                                      % c. 47
  r4 gis4\pp a8( gis8) |                      % c. 48
  a2. |                                       % c. 49
  e'4( f'4 e'4\fermata) |                     % c. 50
}

violin = { \global \violinIntro \violinA \violinAdos \violinB \violinPedal \violinAprima \violinCoda }

% ============================================================================
% PIANO: MANO DERECHA
% ============================================================================
pianoDerIntro = \fixed c' {
  a,8( c8 e8 f8 e8 c8) |                      % c. 1
  gis,8( b,8 e8 b,8 gis,8 b,8) |              % c. 2
}

pianoDerA = \fixed c' {
  a,8( c8 e8 c8 a,8 c8) |                     % c. 3
  a,8( d8 f8 d8 a,8 d8) |                     % c. 4
  b,8( d8 f8 a8 f8 d8) |                      % c. 5
  gis,8( b,8 e8 b,8 gis,8 b,8) |              % c. 6
  a,8( c8 e8 c8 a,8 c8) |                     % c. 7
  a,8( c8 f8 c8 f8 c8) |                      % c. 8
  b,8( d8 f8 b,8) d8( gis,8) |                % c. 9
  a,8( c8 e8 c8 a,8 c8) |                     % c. 10
}

pianoDerAdos = \fixed c' {
  e'4 f'8( e'8 dis'8 e'8) |                   % c. 11
  f'2( a'4) |                                 % c. 12
  f'4( d'4 b4) |                              % c. 13
  c'4 d'8( c'8 b8 c'8) |                      % c. 14
  a'4( f'4 c''4) |                            % c. 15
  d''2( g'4) |                                % c. 16
  f'4( d'4 c'8 b8) |                          % c. 17
  c'2. |                                      % c. 18
}

pianoDerB = \fixed c' {
  r8 <e g a>4 q4 q8 |                         % c. 19
  r8 <f a d'>4 q4 q8 |                        % c. 20
  r8 <d f g>4 q4 q8 |                         % c. 21
  r8 <c e g>4 q4 q8 |                         % c. 22
  <bes c' g'>2. |                             % c. 23
  r8 <c f a>4 q4 q8 |                         % c. 24
  r8 <a c'>4 q4 q8 |                          % c. 25
  r8 <a c'>4 q8 <gis b>4 |                    % c. 26
}

pianoDerPedal = \fixed c' {
  <gis, b, e>8 q q q q q |                    % c. 27
  <a, c e>8 q q q q q |                       % c. 28
  <b, d gis>2 <c fis a>4~ |                   % c. 29
  <c fis a>4 q2 |                             % c. 30
  <c e a>8 q q q q q |                        % c. 31
  <gis b d'>8 q q q q q |                     % c. 32
  <d' gis' b'>8 q q q q q |                   % c. 33
  <gis b d'>2. |                              % c. 34
}

pianoDerAprima = \fixed c' {
  c'8( a8 e'8 a'8 e'8 c'8) |                  % c. 35
  d'8( f'8 a'8 f'8 d'8 f'8) |                 % c. 36
  f'8( d'8 bes'8 d'8 f'8 d'8) |               % c. 37
  b8( d'8 e'8 d'8 b8 c'8) |                   % c. 38
  a8( f'8 a'8 f'8 c'8 f'8) |                  % c. 39
  a8( f'8 a'8 f'8 d'8 f'8) |                  % c. 40
  b8( e'8 b'8 e'8 b8 e'8) |                   % c. 41
  c'8( e'8 a'8 e'8 c'8 e'8) |                 % c. 42
}

pianoDerCoda = \fixed c' {
  a,4( c4 e4) |                               % c. 43
  a,4( d4 f4) |                               % c. 44
  a,4( c4 e4) |                               % c. 45
  a,4( g4 e4) |                               % c. 46
  a,4( d4 f4) |                               % c. 47
  b,4( d4 e4) |                               % c. 48
  c4( e4 a4) |                                % c. 49
  <a, c e>2.\fermata |                        % c. 50
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerAdos \pianoDerB \pianoDerPedal \pianoDerAprima \pianoDerCoda }

% ============================================================================
% PIANO: MANO IZQUIERDA
% ============================================================================
pianoIzqIntro = \fixed c {
  a,2. |                                      % c. 1
  e,2. |                                      % c. 2
}

pianoIzqA = \fixed c {
  a,2. |                                      % c. 3
  f,2. |                                      % c. 4
  d,2. |                                      % c. 5
  e,2. |                                      % c. 6
  a,2. |                                      % c. 7
  f,2. |                                      % c. 8
  d,2 e,4 |                                   % c. 9
  a,2. |                                      % c. 10
}

pianoIzqAdos = \fixed c {
  a,8( e8 a8 e8 c8 e8) |                      % c. 11
  f,8( d8 f8 d8 f8 d8) |                      % c. 12
  g,8( d8 f8 d8 g8 d8) |                      % c. 13
  c,8( g,8 c8 g,8 e8 g,8) |                   % c. 14
  f,8( c8 f8 c8 a8 c8) |                      % c. 15
  b,8( d8 f8 d8 g8 d8) |                      % c. 16
  g,8( d8 f8 d8 g8 d8) |                      % c. 17
  c,8( g,8 c8 g,8 e8 g,8) |                   % c. 18
}

pianoIzqB = \fixed c {
  cis,4( e,4 a,4) |                           % c. 19
  d,4( a,4 d4) |                              % c. 20
  b,,4( d,4 g,4) |                            % c. 21
  c,4( g,4 c4) |                              % c. 22
  <e, e>2. |                                  % c. 23
  f,4( c4 f4) |                               % c. 24
  f,4( a,4 c4) |                              % c. 25
  e,2. |                                      % c. 26
}

pianoIzqPedal = \fixed c {
  <e,, e,>4 q q |                             % c. 27
  <e,, e,>4 q q |                             % c. 28
  <e,, e,>4 q q |                             % c. 29
  <e,, e,>4 q q |                             % c. 30
  <e,, e,>4 q q |                             % c. 31
  <e,, e,>8 <b, d>8 <e,, e,>8 <b, d>8 <e,, e,>8 <b, d>8 |   % c. 32
  <e,, e,>8 <b, d>8 <e,, e,>8 <b, d>8 <e,, e,>8 <b, d>8 |   % c. 33
  <e,, e,>2. |                                % c. 34
}

pianoIzqAprima = \fixed c {
  <a,, a,>2. |                                % c. 35
  <f,, f,>2. |                                % c. 36
  <d, d>2. |                                  % c. 37
  <e, e>2. |                                  % c. 38
  <f, f>2. |                                  % c. 39
  <f, f>2. |                                  % c. 40
  <e, e>2. |                                  % c. 41
  <a,, a,>2. |                                % c. 42
}

pianoIzqCoda = \fixed c {
  <a,, a,>2. |                                % c. 43
  <a,, a,>2. |                                % c. 44
  <a,, a,>2. |                                % c. 45
  <a,, a,>2. |                                % c. 46
  <a,, a,>2. |                                % c. 47
  <e,, e,>2. |                                % c. 48
  <a,, a,>2. |                                % c. 49
  <a,, a,>2.\fermata |                        % c. 50
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqAdos \pianoIzqB \pianoIzqPedal \pianoIzqAprima \pianoIzqCoda }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\pp | s2. |                                                       % c. 1–2   Intro
  s2.\p | s2.*3 | s2.\< | s2.\mp | s2.\> | s2.\p |                     % c. 3–10  A
  s2.\mp | s2.*2 | s2.\< | s2. | s2.\mf | s2.\> | s2.\mp |             % c. 11–18 A2
  s2.\mp\< | s2.*3 | s2.\f | s2. | s2.\> | s2.\p |                     % c. 19–26 B
  s2.\p\< | s2.*4 | s2.\ff | s2. | s2.\> |                             % c. 27–34 pedal
  s2.\mp | s2.*4 | s2.\> | s2. | s2.\p |                               % c. 35–42 A'
  s2.\p | s2.*2 | s2.\> | s2. | s2.\pp | s2. | s2. |                   % c. 43–50 Coda
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn |                                       % c. 1–2
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 3–5
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 6–8
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn | s2.\sustainOff\sustainOn |    % c. 9–10
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 11–13
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 14–16
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 17–18
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 19–21
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 22–24
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 25–26
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 27–29
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 30–32
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 33–34
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 35–37
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 38–40
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 41–42
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 43–45
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 46–48
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s8 s8\sustainOff |           % c. 49–50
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
