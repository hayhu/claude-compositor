\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Allegro brillante en la mayor · violín y piano
% Plan: plan.toml (método 2). Estribillo 16 – copla 10 (mi mayor) – retransición 6 –
% estribillo 8 – coda 8 = 48 c. Clímax en el c. 45, tras el silencio general del c. 44.
% ============================================================================

\header {
  title = "Allegro brillante"
  subtitle = "para violín y piano"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Allegro brillante" 4 = 132
  \mark \default
  s2*8 |                          % c. 1   A1 (c. 1–8)
  \mark \default
  s2*8 |                          % c. 9   A2 (c. 9–16)
  \bar "||" \mark \default
  s2*10 |                         % c. 17  B (c. 17–26)
  \bar "||" \mark \default
  s2*6 |                          % c. 27  RT (c. 27–32)
  \bar "||" \mark \default
  s2*8 |                          % c. 33  A3 (c. 33–40)
  \mark \default
  s2*3 |                          % c. 41  Coda (c. 41–48)
  s4 \tempoOculto 40 s4 |         % c. 44  calderón
  \tempoOculto 132 s2*3 |         % c. 45
  \tempoOculto 120 s2 |           % c. 48
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinAuno = \fixed c' {
  a16-.\p a-. a8-. a'8-> gis'16( fis') |      % c. 1
  e'8-. cis'-. d'16( cis' b a) |              % c. 2
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |  % c. 3
  d'8-. b-. cis'16( b a gis) |                % c. 4
  fis16-. fis-. fis8-. fis'8-> e'16( d') |    % c. 5
  cis'8-. a-. b16( a g fis) |                 % c. 6
  e16(\< fis gis a) b( cis' d' e') |          % c. 7
  fis'16( e' d' cis') b4\! |                  % c. 8
}

violinAdos = \fixed c' {
  a16-.\p e'-. cis'-. e'-. a-. e'-. cis'-. e'-. |   % c. 9
  cis'16-. e'-. a-. e'-. b-. fis'-. d'-. fis'-. |   % c. 10
  b16-. e'-. b-. e'-. b-. e'-. b-. e'-. |           % c. 11
  b16-. e'-. d'-. e'-. cis'-. e'-. a-. e'-. |       % c. 12
  a16-. d'-. fis-. d'-. a-. fis-. c'-. b-. |        % c. 13
  cis'16-.\< a-. e'-. a-. b-. d'-. e'-. d'-. |      % c. 14
  b16-. d'-. gis-. d'-. b-. d'-. gis-. d'-.\! |     % c. 15
  cis'16-.\f e'-. a'-. e'-. a'8-. r8 |              % c. 16
}

violinB = \fixed c' {
  \key e \major
  b2~\mp^\markup \italic "dolce" |            % c. 17
  b8( cis' dis' e') |                         % c. 18
  fis'2~ |                                    % c. 19
  fis'8( e' dis' cis') |                      % c. 20
  b4( gis8) r8 |                              % c. 21
  b2~\p |                                     % c. 22
  b8( cis' dis' e') |                         % c. 23
  g'2~\< |                                    % c. 24
  g'8( fis' e' dis') |                        % c. 25
  e'4\mf r4 |                                 % c. 26
}

violinRT = \fixed c' {
  \key a \major
  b16-.\mp b-. b8-. b'8-> a'16( g') |         % c. 27
  fis'8-. e'-. fis'16( e' d' b) |             % c. 28
  b16-. b-. b8-. b'8-> a'16( gis') |          % c. 29
  fis'8-. e'-. d'16( cis' b a) |              % c. 30
  e16-.\< e-. e8-. e16-. e-. e8-. |           % c. 31
  e16-. e-. e8-.\! r4 |                       % c. 32
}

violinAtres = \fixed c' {
  a16-.\p a-. a8-. a'8-> gis'16( fis') |      % c. 33
  e'8-. cis'-. d'16( cis' b a) |              % c. 34
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |  % c. 35
  d'8-. b-. cis'16( b a gis) |                % c. 36
  fis16-. fis-. fis8-. fis'8-> e'16( d') |    % c. 37
  cis'8-. a-. b16( a g fis) |                 % c. 38
  e16(\< fis gis a) b( cis' d' e') |          % c. 39
  fis'16( e' d' cis') b4\! |                  % c. 40
}

violinCoda = \fixed c' {
  a16-.\mf a-. a8-. a'8-> gis'16( fis') |     % c. 41
  e'8-. cis'-. d'16(\< cis' b a) |            % c. 42
  cis'8-. a-. b16( a g fis) |                 % c. 43
  g'8->\f r8 r4\fermata |                     % c. 44
  fis'16-.\ff fis'-. fis'8-. fis''4-> |       % c. 45
  e''16( d'' cis'' b') a'8-. fis'-. |         % c. 46
  e''16( cis'' a' cis'') d''( b' gis' b') |   % c. 47
  a'4-> r4 |                                  % c. 48
}

violin = { \global \violinAuno \violinAdos \violinB \violinRT \violinAtres \violinCoda }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerAuno = \fixed c' {
  e8( d cis4) |                   % c. 1
  cis8( d4 e8) |                  % c. 2
  e8( fis e4) |                   % c. 3
  e8( d cis4) |                   % c. 4
  a,8( b, a,4) |                  % c. 5
  e8( fis e4) |                   % c. 6
  d8( cis b,4) |                  % c. 7
  b,8( cis d4) |                  % c. 8
}

pianoDerAdos = \fixed c'' {
  a16-. a-. a8-. a'8-> gis'16( fis') |        % c. 9
  e'8-. cis'-. d'16( cis' b a) |              % c. 10
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |  % c. 11
  d'8-. b-. cis'16( b a gis) |                % c. 12
  fis16-. fis-. fis8-. fis'8-> a'16( fis') |  % c. 13
  e'8-. cis'-. b'16( a' gis' fis') |          % c. 14
  e'16( d' cis' b) a8-. gis-. |               % c. 15
  a4 r4 |                                     % c. 16
}

pianoDerB = \fixed c' {
  \key e \major
  r8 e( fis gis) |                % c. 17
  e2 |                            % c. 18
  r8 a( b cis') |                 % c. 19
  a2 |                            % c. 20
  gis4( e8) r8 |                  % c. 21
  r8 e( fis gis) |                % c. 22
  e2 |                            % c. 23
  r8 b( c' d') |                  % c. 24
  a2 |                            % c. 25
  gis4 r4 |                       % c. 26
}

pianoDerRT = \fixed c' {
  \key a \major
  g8( a g fis) |                  % c. 27
  g4( fis4) |                     % c. 28
  gis8( a gis4) |                 % c. 29
  gis4( a8 gis) |                 % c. 30
  <b d'>2 |                       % c. 31
  <b d'>8-. r8 r4 |               % c. 32
}

pianoDerAtres = \fixed c' {
  e8( d cis4) |                   % c. 33
  cis8( d4 e8) |                  % c. 34
  e8( fis e4) |                   % c. 35
  e8( d cis4) |                   % c. 36
  a,8( b, a,4) |                  % c. 37
  e8( fis e4) |                   % c. 38
  d8( cis b,4) |                  % c. 39
  b,8( cis d4) |                  % c. 40
}

pianoDerCoda = \fixed c' {
  e8( d cis4) |                   % c. 41
  cis8( d4 e8) |                  % c. 42
  e8( fis e4) |                   % c. 43
  <e a cis'>8-> r8 r4\fermata |   % c. 44
  r4 fis16-. fis-. fis8-. |       % c. 45
  fis'8-> e'16( d') cis'8-. b-. | % c. 46
  <a e'>8-. q-. <b d'>-. q-. |    % c. 47
  <e a cis'>4-> r4 |              % c. 48
}

pianoDer = { \clef treble \global \pianoDerAuno \pianoDerAdos \pianoDerB \pianoDerRT \pianoDerAtres \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAuno = \fixed c {
  a,4 cis4 |                      % c. 1
  cis4 b,4 |                      % c. 2
  e4 e4 |                         % c. 3
  gis,4 a,4 |                     % c. 4
  d2 |                            % c. 5
  a,4 cis4 |                      % c. 6
  d4 gis,4 |                      % c. 7
  e,8 r8 gis,8 r8 |               % c. 8
}

pianoIzqAdos = \fixed c {
  a,4 cis4 |                      % c. 9
  cis4 b,4 |                      % c. 10
  e4 e4 |                         % c. 11
  gis,4 a,4 |                     % c. 12
  d4 dis4 |                       % c. 13
  e4 e4 |                         % c. 14
  e4 e,4 |                        % c. 15
  a,4 r4 |                        % c. 16
}

pianoIzqB = \fixed c {
  \key e \major
  e2 |                            % c. 17
  gis,2 |                         % c. 18
  a,2 |                           % c. 19
  b,2 |                           % c. 20
  e,4 r4 |                        % c. 21
  e2 |                            % c. 22
  gis,2 |                         % c. 23
  g,2 |                           % c. 24
  b,2 |                           % c. 25
  e,4 r4 |                        % c. 26
}

pianoIzqRT = \fixed c {
  \key a \major
  e,8-. e-. e,-. e-. |            % c. 27
  e,8-. e-. e,-. e-. |            % c. 28
  e,8-. e-. e,-. e-. |            % c. 29
  e,8-. e-. e,-. e-. |            % c. 30
  gis,2 |                         % c. 31
  gis,4 r4 |                      % c. 32
}

pianoIzqAtres = \fixed c {
  a,8-. a-. cis-. cis'-. |        % c. 33
  cis8-. cis'-. b,-. b-. |        % c. 34
  e,8-. e-. e,-. e-. |            % c. 35
  gis,8-. gis-. a,-. a-. |        % c. 36
  d,8-. d-. d,-. d-. |            % c. 37
  cis8-. cis'-. cis-. cis'-. |    % c. 38
  d8-. fis-. gis,-. gis-. |       % c. 39
  e,8-. e-. gis,4 |               % c. 40
}

pianoIzqCoda = \fixed c {
  a,8-. a-. cis-. cis'-. |        % c. 41
  cis8-. cis'-. b,-. b-. |        % c. 42
  a,8-. a-. cis-. cis'-. |        % c. 43
  a,8-> r8 r4\fermata |           % c. 44
  d,8-. d-. d,-. d-. |            % c. 45
  a,8-. a-. d-. d'-. |            % c. 46
  e8-. e'-. e,-. e-. |            % c. 47
  a,4-> r4 |                      % c. 48
}

pianoIzq = { \clef bass \global \pianoIzqAuno \pianoIzqAdos \pianoIzqB \pianoIzqRT \pianoIzqAtres \pianoIzqCoda }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2\p | s2*7 |                   % c. 1–8
  s2\mf | s2*4 | s2\< | s2 | s2\f |   % c. 9–16
  s2\mp | s2*4 | s2\p | s2 | s2\< | s2 | s2\mf |   % c. 17–26
  s2\mp | s2*3 | s2\< | s2\! |    % c. 27–32
  s2\p | s2*7 |                   % c. 33–40
  s2\mf | s2\< | s2 | s2\f |      % c. 41–44
  s2\ff | s2*3 |                  % c. 45–48
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2*16 |                                         % c. 1–16 (sin pedal: spiccato)
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 17–20
  s4\sustainOff\sustainOn s4\sustainOff |         % c. 21
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 22–25
  s4\sustainOff\sustainOn s4\sustainOff |         % c. 26
  s2*17 |                                         % c. 27–43
  s4\sustainOn s4\sustainOff |                    % c. 44
  s2*3 |                                          % c. 45–47
  s4\sustainOn s4\sustainOff |                    % c. 48
}

% --- Ensamblaje -----------------------------------------------------------------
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
