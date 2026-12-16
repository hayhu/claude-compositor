\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB10 · piano solo · fa sostenido menor · 3/4 · negra = 132
% Plan: plan.toml (misma carpeta). Período de 16 compases + anacrusa:
%   a (c. 0–4) · b (c. 5–8, secuencia de dominantes) · a' (c. 9–12) · c (c. 13–16)
% LilyPond numera la anacrusa dentro del c. 1: su línea lleva «c. 1 (anacrusa)».
% ============================================================================

\header {
  title = "SB10"
}

\paper { #(set-paper-size "a4") }

global = {
  \key fis \minor
  \time 3/4
  \partial 4
}

% --- Marcas comunes -------------------------------------------------------------
marcas = {
  \time 3/4
  \partial 4
  \tempo "Moderato malinconico" 4 = 132
  \mark \default
  s4 |                                        % anacrusa   a (c. 0–4)
  s2.*4 |                                     % c. 1
  \mark \default
  s2.^\markup \italic "rubato" |              % c. 5   b (c. 5–8)
  s2.*3 |                                     % c. 6
  \mark \default
  s2.*4 |                                     % c. 9   a' (c. 9–12)
  \mark \default
  s2.^\markup \italic "poco riten." |         % c. 13  c (c. 13–16)
  s2.^\markup \italic "a tempo" |             % c. 14
  s2.^\markup \italic "riten." |              % c. 15
  s2. |                                       % c. 16
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerA = \fixed c' {
  fis8( a8 |                                                      % c. 1 (anacrusa)
  fis4-- eis8 gis8 cis'4) |                                       % c. 1
  << { d'4--( cis'8 a8 b8. a16) } \\ { s2 fis4~ } >> |            % c. 2
  << { a8--( gis8 b8 cis'8 b4) } \\ { fis4 e4 d4~ } >> |          % c. 3
  << { a4.( b8 cis'4) } \\ { d4 cis2 } >> |                       % c. 4
}

pianoDerB = \fixed c' {
  <bis e'>4.--( <bis dis'>8 b4~ |                                 % c. 5
  b8 ais8~ ais8 cis'8 fis8 a8~ |                                  % c. 6
  a8 gis8~ gis8 b8 \tuplet 3/2 { e8 fis8 g8~ } |                  % c. 7
  g8 fis8~ fis8 d'8 b8 fis8~) |                                   % c. 8
}

pianoDerAdos = \fixed c' {
  fis4( eis8 gis8 cis'4) |                                        % c. 9
  << { d'4--( cis'16 b16 a8 b8. a16) } \\ { s2 fis4~ } >> |       % c. 10
  << { a8--( gis8 b8 cis'8 b4) } \\ { fis4 e4 d4~ } >> |          % c. 11
  << { a4.( b8 cis'4) } \\ { d4 cis4 e4 } >> |                    % c. 12
}

pianoDerC = \fixed c' {
  << { g'8.--( f'16 d'8 f'8 e'4) } \\ { a4 b4 cis'4 } >> |        % c. 13
  << { g'8.--( f'16 d'8 f'8 e'8 cis'8) } \\ { a4 b4 a4 } >> |     % c. 14
  << { cis'4--( b8 gis8 cis'4) } \\ { fis4~ fis8 eis8~ eis4 } >> | % c. 15
  << { \tuplet 3/2 { b8( a8 gis8 } fis2) } \\ { fis4 s2 } >>      % c. 16
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerAdos \pianoDerC }

% --- Mano izquierda ------------------------------------------------------------
pianoIzqA = \fixed c {
  r4 |                                                            % anacrusa
  cis,4 <cis gis b>8-. r8 q4-- |                                  % c. 1
  fis,4 <cis fis a>8-. r8 q4-- |                                  % c. 2
  e,4 <e gis b>8-. r8 q4-- |                                      % c. 3
  a,4 <cis e a>2-- |                                              % c. 4
}

pianoIzqB = \fixed c {
  <dis' fis'>2( <cis' eis'>4 |                                    % c. 5
  <cis' e'>2 <c' dis'>4 |                                         % c. 6
  <b d'>2 <bes cis'>4 |                                           % c. 7
  <a c'>2 <gis b>4) |                                             % c. 8
}

pianoIzqAdos = \fixed c {
  <cis, cis>4 <cis gis b>8-. r8 q4-- |                            % c. 9
  fis,4 <cis fis a>8-. r8 q4-- |                                  % c. 10
  e,4 <e gis b>8-. r8 q4-- |                                      % c. 11
  a,4 a2~ |                                                       % c. 12
}

pianoIzqC = \fixed c {
  <d a>4 q4 <a, a>4 |                                             % c. 13
  <d, a,>4 q4 <a, e>4 |                                           % c. 14
  <a, a>4 <gis, gis>2 |                                           % c. 15
  \tuplet 3/2 { d8( cis8 b,8 } <a, fis>2) |                       % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqAdos \pianoIzqC }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s4\p |                                      % anacrusa
  s2. |                                       % c. 1
  s2.\< | s2. | s2. |                         % c. 2–4
  s2.\f\> | s2. | s2. | s2. |                 % c. 5–8
  s2.\p | s2.\< | s2. |                       % c. 9–11
  s4\mp\< s4 s4\> |                           % c. 12
  s2.\p |                                     % c. 13
  s4\< s4 s4\> |                              % c. 14
  s2.\! |                                     % c. 15
  s4 s2\pp |                                  % c. 16
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pianoPedal = {
  s4 |                                                            % anacrusa
  s4\sustainOn s4\sustainOff s4 |                                 % c. 1
  s4\sustainOn s4\sustainOff s4 |                                 % c. 2
  s4\sustainOn s4\sustainOff s4 |                                 % c. 3
  s4\sustainOn s4\sustainOff s4 |                                 % c. 4
  s2. | s2. | s2. | s2. |                                         % c. 5–8
  s4\sustainOn s4\sustainOff s4 |                                 % c. 9
  s4\sustainOn s4\sustainOff s4 |                                 % c. 10
  s4\sustainOn s4\sustainOff s4 |                                 % c. 11
  s4\sustainOn s4\sustainOff s4 |                                 % c. 12
  s4\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn |  % c. 13
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn | % c. 14
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn | % c. 15
  s4\sustainOff s4\sustainOn s8 s8\sustainOff                     % c. 16
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = \new PianoStaff = "piano" \with {
  instrumentName = "Piano"
} <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer >>
  \new Dynamics = "piano-din" \pianoDin
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  \new Dynamics = "piano-pedal" \pianoPedal
>>

audio = <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
