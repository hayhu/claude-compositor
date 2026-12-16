\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% «Mar en calma», romanza para violín y piano (examen fijo, encargo lento-violin, m31)
% m31 = m29 con la norma del maestro en lo lento: en a′ y a″ la cabeza vuelve literal y la continuación
% se recompone; el piano conserva la figura de a (docs/investigacion/repeticion-frente-a-maestros.md)
% Plan: plan.toml · Forma a (1–8) a′ (9–16) b (17–24) a″ (25–34)
% ============================================================================

\header {
  title = "Mar en calma"
  subtitle = "romanza para violín y piano"
  composer = "Claude (m31)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key es \major
  \time 4/4
}

marcas = {
  \tempo "Andante cantabile" 4 = 66
  \mark \default
  s1*8 |                                % c. 1   a (c. 1–8)
  \mark \default
  s1*8 |                                % c. 9   a′ (c. 9–16)
  \mark \default
  s1^\markup \italic "poco agitato" s1*6 |   % c. 17  b (c. 17–24)
  s2^\markup \italic "poco rit." \tempoOculto 62 s4 \tempoOculto 58 s4 |  % c. 24
  \mark \default
  \tempoOculto 66 s1^\markup \italic "a tempo" s1*6 |   % c. 25  a″ (c. 25–34)
  s1 |                                  % c. 32
  s2^\markup \italic "rit." \tempoOculto 60 s4 \tempoOculto 56 s4 |   % c. 33
  \tempoOculto 50 s1 |                  % c. 34
  \bar "|."
}

% --- Violín ---
violinA = \fixed c' {
  g2~\p_\markup \italic "dolce"( g8 aes8 bes8 c'8~ |                  % c. 1
  c'4 bes4 aes4 f4) |                                                 % c. 2
  aes2~( aes8 bes8 c'8 d'8~ |                                         % c. 3
  d'4 c'4 bes2) |                                                     % c. 4
  c'4(\< bes4 d'4 f'4~ |                                              % c. 5
  f'4\mp es'8 d'8 es'8 g'8 f'4~\> |                                   % c. 6
  f'8 es'4 d'8 c'8 bes8 aes4\! |                                      % c. 7
  g2.)\p r4 |                                                         % c. 8
}
violinAp = \fixed c' {
  g2~\p( g8 aes8 bes8 c'8~ |                                          % c. 9   cabeza literal (= c. 1)
  c'4 bes4 aes4 f4) |                                                 % c. 10  (= c. 2)
  d'2~\<( d'8 es'8 f'8 aes'8 |                                        % c. 11  la célula, una 5.ª arriba
  g'4. f'8 es'4 c'4) |                                                 % c. 12
  aes'4.\mp( g'8 f'4 c'4) |                                            % c. 13  eco: c. 12 un grado arriba (cima La♭5)
  f'4.\>( es'8 c'4 a4) |                                               % c. 14  eco: otra vez, abajo
  bes8\p( es'4 d'8 c'8 bes8 aes'4 |                                   % c. 15  la cadencia de c. 7, con salto de 7.ª
  g'2.) r4 |                                                          % c. 16  llegada arriba: Sol5 (CAI)
}
violinB = \fixed c' {
  R1 |                                                                % c. 17
  r2 r8 g8\mp( aes8 bes8 |                                            % c. 18
  c'2~\< c'8 d'8 es'8 f'8~ |                                          % c. 19
  f'2\f ges'4 a'4 |                                                   % c. 20
  bes'2\ff c''4 bes'8 aes'8~ |                                        % c. 21
  aes'4\> g'4 f'2 |                                                   % c. 22
  g'4 f'4 es'2 |                                                      % c. 23
  f'4 es'4 c'4 bes8 aes8)\p |                                         % c. 24
}
violinApp = \fixed c' {
  g2~\p( g8 aes8 bes8 c'8~ |                                          % c. 25  cabeza literal (= c. 1–4)
  c'4 bes4 aes4 f4) |                                                 % c. 26
  aes2~( aes8 bes8 c'8 d'8~ |                                         % c. 27
  d'4 c'4 bes2) |                                                     % c. 28
  bes'2~\<( bes'8 aes'8 f'8 d'8 |                                     % c. 29  salto de 8.ª: Si♭5, y la célula baja
  es'2~\mp es'8 d'8 bes8 g8 |                                         % c. 30  eco, más abajo
  c'2~\> c'8 bes8 aes8 g8~\p |                                        % c. 31  eco: la 7.ª resuelve en Sol4
  g2~ g8 aes8 bes8 ces'8~ |                                           % c. 32  cadencia evitada (I6) y «one more time»
  ces'4\> bes4 aes4 f4 |                                              % c. 33
  es1)\pp |                                                           % c. 34
}

% --- Piano: mano derecha ---
pianoDerA = \fixed c' {
  << { es4 d4 es2 } \\ { bes,2 g,2 } >> |                             % c. 1
  << { aes,2 c2 } \\ { es,2 f,2 } >> |                                % c. 2
  << { d4 es4 f2 } \\ { bes,1 } >> |                                  % c. 3
  << { f2 g2 } \\ { bes,1 } >> |                                      % c. 4
  << { es2 f2 } \\ { g,2 bes,2 } >> |                                 % c. 5
  c4 ces4 bes,2 |                                                     % c. 6
  << { c2 d2 } \\ { aes,2 f,2 } >> |                                  % c. 7
  es4 d4 c2 |                                                         % c. 8
}
pianoDerAp = \fixed c' {
  << { es4 d4 es2 } \\ { bes,2 g,2 } >> |                             % c. 9   = c. 1
  << { aes,2 c2 } \\ { es,2 f,2 } >> |                                % c. 10  = c. 2
  << { f4 es4 f2 } \\ { bes,1 } >> |                                  % c. 11  figura de c. 3
  << { es1 } \\ { bes,2 g,2 } >> |                                  % c. 12  figura de c. 4
  << { es2 f2 } \\ { c2 aes,2 } >> |                                  % c. 13  figura de c. 5
  a,4 c4 es2 |                                                        % c. 14  figura de c. 6
  << { es2 d2 } \\ { g,2 f,2 } >> |                                   % c. 15  figura de c. 7
  es4 d4 es2 |                                                        % c. 16  figura de c. 8
}
pianoDerB = \fixed c' {
  << { g2~ g8 aes8 b8 c'8~ } \\ { es16 c g, c es c g, c f d f d f d f d } >> |% c. 17
  << { c'4 bes8 aes8 g8 r8 r4 } \\ { es16 c es c es c es c es c g, c es c g, c } >> |% c. 18
  <aes, c es>4 q q q |                                                % c. 19
  <es f aes>4 q <es ges>4 q |                                         % c. 20
  <es g bes es'>8 q q q <d f bes d'> q q q |                          % c. 21
  bes,8 d f d aes, d f d |                                            % c. 22
  es8 g es bes, es g es bes, |                                        % c. 23
  aes,8 d f d aes, d f d |                                            % c. 24
}
pianoDerApp = \fixed c' {
  << { es4 d4 es2 } \\ { bes,2 g,2 } >> |                             % c. 25  = c. 1–4
  << { aes,2 c2 } \\ { es,2 f,2 } >> |                                % c. 26
  << { d4 es4 f2 } \\ { bes,1 } >> |                                  % c. 27
  << { f2 g2 } \\ { bes,1 } >> |                                      % c. 28
  << { es2 f2 } \\ { g,2 bes,2 } >> |                                 % c. 29  = c. 5
  c4 ces4 bes,2 |                                                     % c. 30  = c. 6 (iv: el Do♭)
  << { es2 d2 } \\ { aes,2 f,2 } >> |                                 % c. 31  figura de c. 7
  << { es2. es4 } \\ { bes,2 g,4 aes,4 } >> |                          % c. 32
  << { <es f>2 d2 } \\ { aes,2 f,2 } >> |                             % c. 33
  << { <bes, es>1 } \\ { g,1 } >> |                                   % c. 34
}

% --- Piano: mano izquierda ---
pianoIzqA = \fixed c {
  << { r8 bes,8 es8 g8 r8 g,8 c8 es8 } \\ { es,4. s8 c,4. s8 } >> |   % c. 1
  << { r8 es,8 aes,8 c8 r8 f,8 aes,8 c8 } \\ { aes,,4. s8 aes,,4. s8 } >> |% c. 2
  << { r8 f,8 bes,8 f8 r8 f,8 bes,8 f8 } \\ { bes,,4. s8 bes,,4. s8 } >> |% c. 3
  << { r8 aes,8 bes,8 f8 r8 bes,8 es8 g8 } \\ { d,4. s8 es,4. s8 } >> |% c. 4
  << { r8 g,8 c8 es8 r8 f,8 bes,8 f8 } \\ { c,4. s8 bes,,4. s8 } >> | % c. 5
  << { r8 es,8 aes,8 es8 r8 es,8 g,8 bes,8 } \\ { aes,,4. s8 g,,4. s8 } >> |% c. 6
  << { r8 f,8 aes,8 es8 r8 f,8 bes,8 bes8 } \\ { aes,,4. s8 bes,,4. s8 } >> |% c. 7
  << { r8 g,8 c8 es8 r8 g,8 c8 g,8 } \\ { c,4. s8 c,4. s8 } >> |      % c. 8
}
pianoIzqAp = \fixed c {
  << { r8 bes,8 es8 g8 r8 g,8 c8 es8 } \\ { es,4. s8 c,4. s8 } >> |   % c. 9   = c. 1
  << { r8 es,8 aes,8 c8 r8 f,8 aes,8 c8 } \\ { aes,,4. s8 aes,,4. s8 } >> |% c. 10  = c. 2
  << { r8 f,8 bes,8 f8 r8 f,8 bes,8 f8 } \\ { bes,,4. s8 bes,,4. s8 } >> |% c. 11  = c. 3
  << { r8 bes,8 es8 g8 r8 g,8 c8 es8 } \\ { es,4. s8 c,4. s8 } >> |   % c. 12  bajo de c. 1
  << { r8 es,8 aes,8 c8 r8 f,8 aes,8 c8 } \\ { aes,,4. s8 aes,,4. s8 } >> |% c. 13  bajo de c. 2
  << { r8 c8 f8 a8 r8 c8 f8 c8 } \\ { f,4. s8 f,4. s8 } >> |          % c. 14  V7/V
  << { r8 es,8 g,8 es8 r8 f,8 bes,8 bes8 } \\ { bes,,4. s8 bes,,4. s8 } >> |% c. 15  6/4 cadencial, V7
  << { r8 bes,8 es8 g8 r8 bes,8 es8 g8 } \\ { es,4. s8 es,4. s8 } >> | % c. 16
}
pianoIzqB = \fixed c {
  <es, es>2 <d, d>2 |                                                 % c. 17
  <c, c>1 |                                                           % c. 18
  <c, c>1 |                                                           % c. 19
  <ces, ces>1 |                                                       % c. 20
  <bes,, bes,>1 |                                                     % c. 21
  <bes,, bes,>1 |                                                     % c. 22
  <bes,, bes,>1 |                                                     % c. 23
  <bes,, bes,>1 |                                                     % c. 24
}
pianoIzqApp = \fixed c {
  << { r8 bes,8 es8 g8 r8 g,8 c8 es8 } \\ { es,4. s8 c,4. s8 } >> |   % c. 25  = c. 1–7
  << { r8 es,8 aes,8 c8 r8 f,8 aes,8 c8 } \\ { aes,,4. s8 aes,,4. s8 } >> |% c. 26
  << { r8 f,8 bes,8 f8 r8 f,8 bes,8 f8 } \\ { bes,,4. s8 bes,,4. s8 } >> |% c. 27
  << { r8 aes,8 bes,8 f8 r8 bes,8 es8 g8 } \\ { d,4. s8 es,4. s8 } >> |% c. 28
  << { r8 g,8 c8 es8 r8 f,8 bes,8 f8 } \\ { c,4. s8 bes,,4. s8 } >> | % c. 29
  << { r8 es,8 aes,8 es8 r8 es,8 g,8 bes,8 } \\ { aes,,4. s8 g,,4. s8 } >> |% c. 30
  << { r8 f,8 aes,8 c8 r8 f,8 bes,8 bes8 } \\ { aes,,4. s8 bes,,4. s8 } >> |% c. 31
  << { r8 es,8 g,8 bes,8 r8 es,8 aes,8 es8 } \\ { g,,4. s8 g,,4 aes,,8 s8 } >> | % c. 32  I6 y iv en el t. 4
  << { r8 f,8 aes,8 f8 r8 f,8 bes,8 bes8 } \\ { aes,,4. s8 bes,,4. s8 } >> |% c. 33
  <es, bes,>1 |                                                       % c. 34
}

% --- Piano: dinámicas y pedal ---
pianoDin = {
  s1\p | s1 | s1 | s1 |    % c. 1–4
  s1\< | s2\mp s2\> | s1 | s1\p |    % c. 5–8
  s1\p | s1 | s1\< | s1 |    % c. 9–12
  s1\mp | s1\> | s1\p | s1 |    % c. 13–16
  s1\mp | s1 | s1\< | s1\f |    % c. 17–20
  s1\ff | s1\> | s1 | s1\p |    % c. 21–24
  s1\p | s1 | s1 | s1 |    % c. 25–28
  s1\< | s1\mp | s1\> | s1\p |    % c. 29–32
  s1\> | s1\pp |    % c. 33–34
}
pianoPedal = {
  s2\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 1–4
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |    % c. 5–8
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 9–12
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |    % c. 13–16
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 17–20
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 21–24
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 25–28
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2.\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 29–32
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2.\sustainOff\sustainOn s4\sustainOff |    % c. 33–34
}

violin = { \global \violinA \violinAp \violinB \violinApp }
pianoDer = { \clef treble \global \pianoDerA \pianoDerAp \pianoDerB \pianoDerApp }
pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAp \pianoIzqB \pianoIzqApp }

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
