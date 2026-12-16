\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% «Mar en calma», romanza para violín y piano (examen fijo, encargo lento-violin, m31b)
% m31b = la melodía de m31 (en a′ y a″ la cabeza vuelve literal y la continuación se recompone) con el piano
% de m29 (tresillos y contracanto en a′; dúo tenor–bajo y halo en a″): separa las dos mitades de m31
% Plan: plan.toml · Forma a (1–8) a′ (9–16) b (17–24) a″ (25–34)
% ============================================================================

\header {
  title = "Mar en calma"
  subtitle = "romanza para violín y piano"
  composer = "Claude (m31b)"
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
  bes,4. c8 d8 es4. |                                                 % c. 9   = m29 c. 9
  aes,2 c4. es8 |                                                     % c. 10  = m29 c. 10
  f4. es8 f4 bes,4 |                                                  % c. 11  = m29 c. 11
  bes,4. c4 es4. |                                                    % c. 12  contracanto de m29 c. 9 (I vi)
  aes,2 c4. es8 |                                                     % c. 13  = m29 c. 10 (IV ii6)
  <c f>2 <c es>2 |                                                    % c. 14  díadas, como m29 c. 13 (V7/V)
  es4. f8 d2 |                                                        % c. 15  ritmo de m29 c. 15 (6/4, V7)
  es4 d4 es2 |                                                        % c. 16  = m29 c. 16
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
  << { <bes, es>1 } \\ { g,4 f,4 g,4 aes,4 } >> |                     % c. 25  = m29 c. 25–30
  << { es1 } \\ { aes,2 c4 bes,4 } >> |                               % c. 26
  << { d2. f4 } \\ { bes,4 c4 bes,4 aes,4 } >> |                      % c. 27
  << { f2 <es g>2 } \\ { aes,2 g,2 } >> |                             % c. 28
  << { <es g>2 f2 } \\ { g,4 aes,4 bes,2 } >> |                       % c. 29  m29 sin el La♭3 del t. 4 (la 7.ª la canta el violín)
  << { c2 es2 } \\ { aes,2 g,2 } >> |                                 % c. 30
  << { f2 <d f>2 } \\ { c2 bes,2 } >> |                               % c. 31  m29 sin el Do♭4 (chocaba con el Do5 del violín)
  << { es2. es4 } \\ { bes,2. aes,4 } >> |                            % c. 32  m29 sin el Do♭4 del t. 4 (apoyatura)
  << { <es f>2 d2 } \\ { aes,2 f,2 } >> |                             % c. 33  = m29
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
  << { \tuplet 3/2 { r8 bes, es } \tuplet 3/2 { g es bes, } \tuplet 3/2 { r8 g, c } \tuplet 3/2 { g c g, } } \\ { es,4 s4 c,4 s4 } >> |% c. 9   = m29 c. 9, con Sol3 por Mi♭3 en el t. 3 (5.as con el violín)
  << { \tuplet 3/2 { r8 es, aes, } \tuplet 3/2 { c aes, es, } \tuplet 3/2 { r8 f, aes, } \tuplet 3/2 { c aes, f, } } \\ { aes,,4 s4 aes,,4 s4 } >> |% c. 10  = m29 c. 10
  << { \tuplet 3/2 { r8 f, bes, } \tuplet 3/2 { d bes, f, } \tuplet 3/2 { r8 f, bes, } \tuplet 3/2 { f bes, f, } } \\ { bes,,4 s4 bes,,4 s4 } >> |% c. 11  = m29 c. 11
  << { \tuplet 3/2 { r8 bes, es } \tuplet 3/2 { g es bes, } \tuplet 3/2 { r8 g, c } \tuplet 3/2 { es c g, } } \\ { es,4 s4 c,4 s4 } >> |% c. 12  = m29 c. 9 (I vi)
  << { \tuplet 3/2 { r8 es, aes, } \tuplet 3/2 { c aes, es, } \tuplet 3/2 { r8 f, aes, } \tuplet 3/2 { c aes, f, } } \\ { aes,,4 s4 aes,,4 s4 } >> |% c. 13  = m29 c. 10 (IV ii6)
  << { \tuplet 3/2 { r8 c f } \tuplet 3/2 { a f c } \tuplet 3/2 { r8 c f } \tuplet 3/2 { a f c } } \\ { f,4 s4 f,4 s4 } >> |% c. 14  tresillos de m29 sobre Fa (V7/V)
  << { \tuplet 3/2 { r8 es, g, } \tuplet 3/2 { bes, g, es, } \tuplet 3/2 { r8 f, bes, } \tuplet 3/2 { d bes, f, } } \\ { bes,,4 s4 bes,,4 s4 } >> |% c. 15  tresillos de m29 (6/4, V7)
  << { \tuplet 3/2 { r8 bes, es } \tuplet 3/2 { g es bes, } \tuplet 3/2 { r8 bes, es } \tuplet 3/2 { g es bes, } } \\ { es,4 s4 es,4 s4 } >> |% c. 16  = m29 c. 16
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
  <es, bes,>1 |                                                       % c. 25  = m29 c. 25–34
  <f, aes,>2 <aes, f>2 |                                              % c. 26
  <bes, f>1 |                                                         % c. 27
  d2 es2 |                                                            % c. 28
  es2 d2 |                                                            % c. 29
  c2 bes,2 |                                                          % c. 30
  <aes, f>2 <bes, f>2 |                                               % c. 31
  <g, es>2. <aes, es>4 |                                              % c. 32
  <aes, f>2 bes,2 |                                                   % c. 33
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
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 9–12
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |    % c. 13–16
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 17–20
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 21–24
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |    % c. 25–28
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2.\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 29–32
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
