\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Arioso en re · violonchelo y piano (H8: composición desde modelo) — versión 2
% Recompuesta desde el bajo tras la ronda 1 de crítica y del falsificador (critica-1.md):
% un bajo con vida propia (camina, pedales, bassetto, silencios) y una voz que se retrasa
% sobre él (retardos 7–6, apoyaturas en el tiempo). La versión 1: arioso-en-re-v1.ly.
% Texto escondido (no se canta): [texto] de plan.toml.
% ============================================================================

\header {
  title = "Arioso en re"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
}

% --- Marcas: tempo y agógica (medida en la grabación del Arioso: cadencias al ~86 %) ---
marcas = {
  \tempo "Adagio" 4 = 32
  s1 | s1 |                                                     % c. 1–2
  s2 \tempoOculto 29 s2 |                                       % c. 3
  \tempoOculto 32 s1 |                                          % c. 4
  s4 \tempoOculto 28 s2 \tempoOculto 32 s4 |                    % c. 5   cadencia en la (bassetto)
  s1 |                                                          % c. 6
  s2 \tempoOculto 28 s2 |                                       % c. 7
  \tempoOculto 32 s2 \tempoOculto 30 s2 |                       % c. 8
  s1 | s1 |                                                     % c. 9–10  declamado
  s2 \tempoOculto 27 s2 |                                       % c. 11
  \tempoOculto 32 s1 |                                          % c. 12
  s1 |                                                          % c. 13
  s2 \tempoOculto 26 s4 \tempoOculto 20 s4 |                    % c. 14  calderón
  \tempoOculto 32 s1 |                                          % c. 15  vuelta
  s1 |                                                          % c. 16
  s2 \tempoOculto 29 s2 |                                       % c. 17
  \tempoOculto 31 s1 |                                          % c. 18  cadencia rota
  s2 \tempoOculto 28 s4 \tempoOculto 25 s4 |                    % c. 19
  \tempoOculto 26 s2 \tempoOculto 23 s2 |                       % c. 20
  \tempoOculto 19 s1 |                                          % c. 21
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
% A (c. 1–8): «Cae la tarde, y en tu mano / duerme el mundo sin temor. /
%              Todo vuelve a su reposo, / todo encuentra su canción.»
celloA = \fixed c' {
  r2 a2~\mf\< |                                                    % c. 1   messa di voce sobre el pedal
  a4.\>( g4 fis4 e8~)\! |                                          % c. 2   retardos 7–6 sobre el bajo que baja
  e8( d) b16( a g fis) g( fis e fis) e8.\trill( d16) |             % c. 3
  d8 r8 r16 d'( cis' b) d'8( b16 cis') d'8( cis'16 e') |               % c. 4   contra el bajo que sube
  b16( d' fis a~) a8.\trill( gis16) a8 r8 r16 a( cis' b) |          % c. 5   bassetto: el teclado calla
  e4.(\p d4 cis4 b,8~) |                                        % c. 6   la cadena de retardos, en la dominante (bassetto)
  b,8( a,) fis16( a fis d) d8( b,16 cis) b,4\trill |              % c. 7   trino cadencial
  a,4 r4 r4 r8 cis'8 |                                            % c. 8
}

% B (c. 9–14): «Pero el alma, aún desvelada, / busca lejos tu fulgor; /
%               ve la noche, teme el frío, / y te llama, mi Señor.»
celloB = \fixed c' {
  b8\mf^\markup \italic "declamato" fis8 fis8.( g16) b4( ais8 b) |  % c. 9   accompagnato
  d'8 d' e'8.(\< d'16) c'4~ c'16( e' g' e')\! |                    % c. 10  napolitana
  g'4~\f g'8( fis'16 d') e'8.( d'16) cis'8.\trill( b32 cis') |      % c. 11  cima: apoyatura sol5 sobre el 6/4
  b8\mp r8 cis'16( d' e' d') b8( d') g16( fis e g) |                % c. 12
  e4~\p e16( d e a) fis8( d') g( e) |           % c. 13  pedal de la
  g8( fis) e( d) cis4\fermata r4 |                          % c. 14
}

% A' (c. 15–21): «Cae la tarde, y en tu mano / duerme el mundo… y duermo yo.»
celloC = \fixed c' {
  a1~\mf\< |                                                       % c. 15
  a4.\>( g4\prall fis4\prall e8~)\! |                              % c. 16  retardos con mordente
  e8( d) b16( a g fis) g( fis e fis) e8.\trill( d16) |              % c. 17
  d8\p( fis) c'8( b) a16( fis d fis) g8( b) |                       % c. 18  cadencia rota; IV con 7.ª rebajada
  b16( a g b) d'8( f'16 d') d8( fis) e8.\trill( d16) |          % c. 19
  d4 r8 \clef bass fis,16( g,) b,8( a,) fis,( e,) |         % c. 20
  d,1\pp\fermata |                                                 % c. 21
}

cello = { \clef tenor \global \celloA \celloB \celloC }

% --- Piano: mano derecha (realización del continuo, siempre bajo el chelo) ----
pianoDerA = \fixed c' {
  <a, d fis>2 <a, d fis>2 |                                        % c. 1
  e4 d4 cis4 b,4 |                                                 % c. 2   10.as con el bajo
  a,4 <b, d g>4 <a, cis e>4 <g, a, cis>4 |                          % c. 3
  r8 <fis, a, d>8 r8 <b, d g>8 r8 <cis e a>8 r8 <e a>8 |            % c. 4
  r2 <cis e>4 r4 |                                                 % c. 5   bassetto
  r1 |                                                             % c. 6   bassetto: el teclado calla
  <cis e>4 <d fis a>4 <e, gis, b,>2 |                               % c. 7
  <a, cis>2 <ais, cis fis>2 |                                     % c. 8
}

pianoDerB = \fixed c' {
  <b, d fis>1 |                                                     % c. 9
  <d g b>2 <e g>2 |                                                 % c. 10
  <fis, b, d fis>2 <ais, cis fis>2 |                                % c. 11
  <b, d>4 <e a>4 <b, d>4 <b, e>4 |                             % c. 12
  <a, cis>2 <a, d>4 <a, cis>4 |                                     % c. 13
  <a, cis e>4 q4 <a, e g>4\fermata r4 |                      % c. 14
}

pianoDerC = \fixed c' {
  <a, d fis>2 <a, d fis>2 |                                        % c. 15
  e4 d4 cis4 b,4 |                                                 % c. 16
  a,4 <b, d g>4 <a, cis e>4 <g, a, cis>4 |                          % c. 17
  <fis, b, d>4 <fis a>4 <a, d>4 <d g>4 |                            % c. 18
  <b, d g>4 <b, d>4 <fis a>4 <a, cis g>4 |                         % c. 19
  <a, d fis>2 <b, d g>4 <a, d fis>4 |                              % c. 20
  <a, d fis>1\fermata |                                            % c. 21
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda (el bajo continuo) ----------------------------------
pianoIzqA = \fixed c {
  d8 d d d d d d d |                   % c. 1   pedal de tónica
  cis4 b, a, g, |                      % c. 2   baja por grados
  fis4 g a a, |                        % c. 3
  d8 e fis g gis a b cis' |            % c. 4   sube en corcheas
  d'4 e' a r4 |                        % c. 5   bassetto; el bajo calla
  gis4 fis e d |                       % c. 6   bassetto: baja por grados
  cis4 d e e, |                        % c. 7
  a,2 fis,2 |                          % c. 8
}

pianoIzqB = \fixed c {
  b,1 |                                % c. 9
  g,2 e,2 |                            % c. 10
  <fis,, fis,>2 fis,2 |                                             % c. 11
  b,4 a, g, e, |                       % c. 12
  a,8 a, a, a, a, a, a, a, |           % c. 13  pedal de dominante
  a,4 a, a,\fermata r4 |               % c. 14
}

pianoIzqC = \fixed c {
  d8 d d d d d d d |                   % c. 15
  cis4 b, a, g, |                      % c. 16
  fis4 g a a, |                        % c. 17
  b,4 d c b, |                         % c. 18
  g,4 gis, a, a, |                     % c. 19
  d,8 d, d, d, d, d, d, d, |           % c. 20  pedal final
  d,1\fermata |                        % c. 21
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas (en terrazas) --------------------------------------------
pianoDin = {
  s1\p | s1 | s1 | s1\mp | s1 |        % c. 1–5
  s1\p | s1 | s1 |                     % c. 6–8
  s1\mp | s2\mf s2\< | s1\f | s1\mp | s1\p |                        % c. 9–13
  s1\pp |                              % c. 14
  s1\p | s1 | s1 | s1 | s1 |           % c. 15–19
  s1 | s1\pp |                         % c. 20–21
}

% --- Piano: pedal ---------------------------------------------------------------
pianoPedal = {
  s1*21 |
}

% --- Ensamblaje -----------------------------------------------------------------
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
