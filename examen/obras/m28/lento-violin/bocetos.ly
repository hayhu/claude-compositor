\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% BOCETOS de «Tras la tormenta» (F5): tres candidatos de tema, cada uno como dúo
% (violín y bajo) con el acompañamiento mínimo (acordes de la m.d.), y la prueba
% de potencial de cada uno (tema.potencial).
%   Candidato A  c. 1–16   «la nota que se queda» (bordadura inferior; salto a contratiempo)
%   Candidato B  c. 17–32  «nota repetida y salto de 6.ª a contratiempo»
%   Candidato C  c. 33–48  «gira en torno a Si♭4 con un grupeto; abre en el 2.º miembro»
%   Potencial    c. 49–54 (A), 55–60 (B), 61–66 (C): fragmentación (2), secuencia (2), modo menor (2)
% ============================================================================

\header {
  title = "Bocetos (candidatos de tema)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

marcas = {
  \tempo "Andante cantabile" 4 = 66
  s1*16 |                         % c. 1   candidato A
  \bar "||"
  s1*16 |                         % c. 17  candidato B
  \bar "||"
  s1*16 |                         % c. 33  candidato C
  \bar "||"
  s1*18 |                         % c. 49  potencial
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinA = \fixed c' {
  g'2.\p( f'8 g'8 |               % c. 1
  f'4. bes8 ees'2) |              % c. 2
  aes'2.( g'8 aes'8 |             % c. 3
  f'4. c'8 d'2) |                 % c. 4
  ees'4.( f'8 g'4. aes'8 |        % c. 5
  aes'2. g'8 f'8 |                % c. 6
  ees'2 d'4. c'8 |                % c. 7
  d'2.) r4 |                      % c. 8
  g'2.( f'8 g'8 |                 % c. 9
  f'4. bes8 ees'2) |              % c. 10
  aes'2.( g'8 aes'8 |             % c. 11
  f'4. c'8 d'2) |                 % c. 12
  ees'4.( f'8 g'4. aes'8 |        % c. 13
  g'2 f'4 ees'4 |                 % c. 14
  d'4. bes8 ees'2 |               % c. 15
  c'4 a4 bes2) |                  % c. 16
}

violinB = \fixed c' {
  bes4.\p bes8 bes4( g'4 |        % c. 17
  f'4. ees'8 ees'2) |             % c. 18
  c'4. c'8 c'4( aes'4 |           % c. 19
  g'4. f'8 f'2) |                 % c. 20
  ees'4. ees'8 g'4( aes'4 |       % c. 21
  aes'2. g'8 f'8 |                % c. 22
  ees'2 d'4. c'8 |                % c. 23
  d'2.) r4 |                      % c. 24
  bes4. bes8 bes4( g'4 |          % c. 25
  f'4. ees'8 ees'2) |             % c. 26
  c'4. c'8 c'4( aes'4 |           % c. 27
  g'4. f'8 f'2) |                 % c. 28
  ees'4. ees'8 g'4( aes'4 |       % c. 29
  g'2 f'4 ees'4 |                 % c. 30
  d'4. bes8 ees'2 |               % c. 31
  c'4 a4 bes2) |                  % c. 32
}

violinC = \fixed c' {
  bes2\p( \tuplet 3/2 { c'8 bes aes } bes4 |   % c. 33
  ees'2. d'4) |                   % c. 34
  c'2( \tuplet 3/2 { d'8 c' bes } c'4 |        % c. 35
  f'2. ees'4) |                   % c. 36
  d'4.( ees'8 f'4. g'8 |          % c. 37
  aes'2. g'8 f'8 |                % c. 38
  ees'2 d'4. c'8 |                % c. 39
  d'2.) r4 |                      % c. 40
  bes2( \tuplet 3/2 { c'8 bes aes } bes4 |     % c. 41
  ees'2. d'4) |                   % c. 42
  c'2( \tuplet 3/2 { d'8 c' bes } c'4 |        % c. 43
  f'2. ees'4) |                   % c. 44
  d'4.( ees'8 f'4. g'8 |          % c. 45
  g'2 f'4 ees'4 |                 % c. 46
  d'4. bes8 ees'2 |               % c. 47
  c'4 a4 bes2) |                  % c. 48
}

% Potencial: fragmentación (2 c.), secuencia de 2 eslabones (2 c.), modo menor (2 c.)
violinPot = \fixed c' {
  g'4( f'8 g'8 aes'4 g'8 aes'8 |  % c. 49  A: fragmentación (la cabeza en medios compases)
  bes'4 aes'8 bes'8 g'2) |        % c. 50
  g'2.( f'8 g'8 | aes'2. g'8 aes'8) |        % c. 51–52  A: secuencia (sobre I y sobre ii)
  g'2.( aes'8 g'8 | f'4. c''8 b'2) |         % c. 53–54  A: en do menor (bordadura superior, salto que sube)
  bes4( g'4 c'4 aes'4 |           % c. 55  B: fragmentación (la nota repetida desaparece)
  d'4 bes'4 g'2) |                % c. 56
  bes4. bes8 bes4( g'4 | c'4. c'8 c'4 aes'4) |   % c. 57–58  B: secuencia
  b4. b8 b4( aes'4 | g'4. f'8 f'2) |         % c. 59–60  B: en do menor
  \tuplet 3/2 { c'8( bes aes } bes4 \tuplet 3/2 { d'8 c' bes } c'4 |  % c. 61  C: fragmentación
  \tuplet 3/2 { ees'8 d' c' } d'4 ees'2) |   % c. 62
  bes2( \tuplet 3/2 { c'8 bes aes } bes4 | c'2 \tuplet 3/2 { d'8 c' bes } c'4) |  % c. 63–64  C: secuencia
  g2( \tuplet 3/2 { aes8 g f } g4 | c'2. b4) |   % c. 65–66  C: en do menor
}

violin = { \global \violinA \violinB \violinC \violinPot }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerA = \fixed c' {
  <g bes>2 <g c'>4 <g bes>4 |     % c. 1
  <f aes>2 <ees g>2 |             % c. 2
  <ees c'>4 <ees bes>4 <ees aes>2 |  % c. 3
  <ees aes c'>2 <d f bes>2 |      % c. 4
  <g bes>2 <g c'>2 |              % c. 5
  <c' ees'>2 <aes ees'>2 |        % c. 6
  <f aes>1 |                      % c. 7
  <d f aes>1 |                    % c. 8
  <g bes>2 <g c'>4 <g bes>4 |     % c. 9
  <f aes>2 <ees g>2 |             % c. 10
  <ees c'>4 <ees bes>4 <ees aes>2 |  % c. 11
  <ees aes c'>2 <d f bes>2 |      % c. 12
  <g bes>2 <g c'>2 |              % c. 13
  <f c'>1 |                       % c. 14
  <d f>2 <g c'>2 |                % c. 15
  <ees f>2 <d f bes>4 <d f>4 |    % c. 16
}

pianoDerB = \fixed c' {
  <ees g>2 <ees g>2 |             % c. 17
  <f aes>2 <ees g>2 |             % c. 18
  <ees aes>1 |                    % c. 19
  <ees aes c'>2 <d f bes>2 |      % c. 20
  <g bes>2 <g c'>2 |              % c. 21
  <c' ees'>2 <aes ees'>2 |        % c. 22
  <f aes>1 |                      % c. 23
  <d f aes>1 |                    % c. 24
  <ees g>2 <ees g>2 |             % c. 25
  <f aes>2 <ees g>2 |             % c. 26
  <ees aes>1 |                    % c. 27
  <ees aes c'>2 <d f bes>2 |      % c. 28
  <g bes>2 <g c'>2 |              % c. 29
  <f c'>1 |                       % c. 30
  <d f>2 <g c'>2 |                % c. 31
  <ees f>2 <d f bes>4 <d f>4 |    % c. 32
}

pianoDerC = \fixed c' {
  <ees g>1 |                      % c. 33
  <aes c'>2 <f aes>2 |            % c. 34
  <ees g>1 |                      % c. 35
  <ees aes c'>2 <d f bes>2 |      % c. 36
  <g bes>2 <g c'>2 |              % c. 37
  <c' ees'>2 <aes ees'>2 |        % c. 38
  <f aes>1 |                      % c. 39
  <d f aes>1 |                    % c. 40
  <ees g>1 |                      % c. 41
  <aes c'>2 <f aes>2 |            % c. 42
  <ees g>1 |                      % c. 43
  <ees aes c'>2 <d f bes>2 |      % c. 44
  <g bes>2 <g c'>2 |              % c. 45
  <f c'>1 |                       % c. 46
  <d f>2 <g c'>2 |                % c. 47
  <ees f>2 <d f bes>4 <d f>4 |    % c. 48
}

pianoDerPot = \fixed c' {
  R1*18 |                         % c. 49
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC \pianoDerPot }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqA = \fixed c {
  ees1 |                          % c. 1
  d2 ees2 |                       % c. 2
  aes,1 |                         % c. 3
  aes,2 bes,2 |                   % c. 4
  g,2 c2 |                        % c. 5
  aes,2 ces2 |                    % c. 6
  bes,1 |                         % c. 7
  bes,1 |                         % c. 8
  ees1 |                          % c. 9
  d2 ees2 |                       % c. 10
  aes,1 |                         % c. 11
  aes,2 bes,2 |                   % c. 12
  g,2 c2 |                        % c. 13
  a,1 |                           % c. 14
  bes,2 ees,2 |                   % c. 15
  f,2 bes,4 b,4 |                 % c. 16
}

pianoIzqB = \fixed c {
  ees1 |                          % c. 17
  d2 ees2 |                       % c. 18
  aes,1 |                         % c. 19
  aes,2 bes,2 |                   % c. 20
  g,2 c2 |                        % c. 21
  aes,2 ces2 |                    % c. 22
  bes,1 |                         % c. 23
  bes,1 |                         % c. 24
  ees1 |                          % c. 25
  d2 ees2 |                       % c. 26
  aes,1 |                         % c. 27
  aes,2 bes,2 |                   % c. 28
  g,2 c2 |                        % c. 29
  a,1 |                           % c. 30
  bes,2 ees,2 |                   % c. 31
  f,2 bes,4 b,4 |                 % c. 32
}

pianoIzqC = \fixed c {
  ees1 |                          % c. 33
  aes,2 bes,2 |                   % c. 34
  c1 |                            % c. 35
  aes,2 bes,2 |                   % c. 36
  g,2 c2 |                        % c. 37
  aes,2 ces2 |                    % c. 38
  bes,1 |                         % c. 39
  bes,1 |                         % c. 40
  ees1 |                          % c. 41
  aes,2 bes,2 |                   % c. 42
  c1 |                            % c. 43
  aes,2 bes,2 |                   % c. 44
  g,2 c2 |                        % c. 45
  a,1 |                           % c. 46
  bes,2 ees,2 |                   % c. 47
  f,2 bes,4 b,4 |                 % c. 48
}

pianoIzqPot = \fixed c {
  ees2 f2 | g2 ees2 |             % c. 49–50  A frag.
  ees1 | f1 |                     % c. 51–52  A sec. (I, ii)
  g,1 | g,2 g,2 |                 % c. 53–54  A menor (pedal de V)
  ees2 aes,2 | bes,2 ees2 |       % c. 55–56  B frag.
  ees1 | aes,1 |                  % c. 57–58  B sec.
  g,1 | g,1 |                     % c. 59–60  B menor
  ees2 aes,2 | g,2 c2 |           % c. 61–62  C frag.
  ees1 | c1 |                     % c. 63–64  C sec.
  c1 | aes,2 g,2 |                % c. 65–66  C menor
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC \pianoIzqPot }

pianoDin = {
  s1*16\p | s1*16\p | s1*16\p | s1*18 |      % c. 1–66
}

pianoPedal = {
  s1*66 |                         % c. 1–66
}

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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
