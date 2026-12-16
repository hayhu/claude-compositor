\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% BOCETOS (F5) · Intermezzo «Primera luz»
% Tres candidatos para el antecedente de A (8 compases cada uno), sobre la misma
% armonía del plan (c. 3–10 de la obra):
%   i | v6 | iv6 | V | VI | iv | iio6 | Cad64 → V
% Marca A = candidato 1 (suspiros que suben), B = candidato 2 (salto de 6.ª),
% C = candidato 3 (síncopa larga y giro en corcheas).
% El piano evita en cada compás la nota de resolución de la apoyatura del violonchelo.
% ============================================================================

\header {
  title = "Bocetos: Intermezzo «Primera luz»"
  subtitle = "Candidatos para el tema de A"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key b \minor
  \time 3/4
}

% --- Marcas comunes ------------------------------------------------------------
marcas = {
  \tempo "Andante con moto" 4 = 76
  \mark \default
  s2.*8 |                         % c. 1   candidato 1 (c. 1–8)
  \mark \default
  s2.*8 |                         % c. 9   candidato 2 (c. 9–16)
  \mark \default
  s2.*7 |                         % c. 17  candidato 3 (c. 17–24)
  s2^\markup \italic "rit." \tempoOculto 66 s4 \tempoOculto 58 |   % c. 24
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
celloUno = \fixed c {
  r4 fis4\p(^\markup \italic "dolce" \< b4 |      % c. 1
  d'2\! cis'4) |                  % c. 2
  r4 b4( \< e'4 |                 % c. 3
  g'2\! fis'4) |                  % c. 4
  e'4( \< fis'4 g'4 |             % c. 5
  a'2\mp\> g'4) |                 % c. 6
  fis'4( e'4 cis'4 |              % c. 7
  d'2\p cis'4) |                  % c. 8
}

celloDos = \fixed c {
  fis2\p(^\markup \italic "dolce" d'4 |           % c. 9
  cis'4. b8 a4) |                 % c. 10
  g2( \< e'4 |                    % c. 11
  d'4.\! cis'8 ais4) |            % c. 12
  b4( \< d'4 g'4 |                % c. 13
  a'2\mp\> g'4) |                 % c. 14
  e'4( d'4 cis'4 |                % c. 15
  b2\p ais4) |                    % c. 16
}

celloTres = \fixed c {
  r4 b2~\p(^\markup \italic "dolce" |             % c. 17
  b8 a8 b8 \< cis'8 d'4 |         % c. 18
  e'4.\! d'8 b4) |                % c. 19
  cis'2. |                        % c. 20
  r4 d'2~( |                      % c. 21
  d'8 cis'8 d'8 \< e'8 g'4 |      % c. 22
  fis'4.\mp\> e'8 cis'4) |        % c. 23
  d'2\p( cis'4) |                 % c. 24
}

cello = { \clef tenor \global \celloUno \celloDos \celloTres }

% --- Piano: mano derecha (acorde en los tiempos 2 y 3) -------------------------
pianoDerUno = \fixed c' {
  r4 <d' fis'>4 q |               % c. 1   i
  r4 <a fis'>4 q |                % c. 2   v6   (sin Do♯: el vc apoya Re→Do♯)
  r4 <b e'>4 q |                  % c. 3   iv6
  r4 <ais e'>4 q |                % c. 4   V7   (sin Fa♯: el vc apoya Sol→Fa♯)
  r4 <b d'>4 q |                  % c. 5   VI
  r4 <b e'>4 q |                  % c. 6   iv   (sin Sol: el vc apoya La→Sol)
  r4 <cis' g'>4 q |               % c. 7   iio6
  r4 <d' fis'>4 <ais cis'>4 |     % c. 8   Cad64 → V
}

pianoDerDos = \fixed c' {
  r4 <d' fis'>4 q |               % c. 9   i
  r4 <a fis'>4 q |                % c. 10  v6
  r4 <b e'>4 q |                  % c. 11  iv6
  r4 <ais e'>4 q |                % c. 12  V7   (sin Do♯: el vc apoya Re→Do♯)
  r4 <b d'>4 q |                  % c. 13  VI
  r4 <b e'>4 q |                  % c. 14  iv   (sin Sol: el vc apoya La→Sol)
  r4 <cis' g'>4 q |               % c. 15  iio6
  r4 <d' fis'>4 <ais cis'>4 |     % c. 16  Cad64 → V
}

pianoDerTres = \fixed c' {
  r4 <d' fis'>4 q |               % c. 17  i
  r4 <cis' fis'>4 q |             % c. 18  v6   (sin La en el 1.er tiempo: retardo Si→La)
  r4 <b e'>4 q |                  % c. 19  iv6
  r4 <ais e'>4 q |                % c. 20  V7
  r4 <b d'>4 q |                  % c. 21  VI
  r4 <b e'>4 q |                  % c. 22  iv
  r4 <cis' g'>4 q |               % c. 23  iio6 (sin Mi: el vc apoya Fa♯→Mi)
  r4 <d' fis'>4 <ais cis'>4 |     % c. 24  Cad64 → V
}

pianoDer = { \clef treble \global \pianoDerUno \pianoDerDos \pianoDerTres }

% --- Piano: mano izquierda (bajo en el 1.er tiempo) ---------------------------
pianoIzqUno = \fixed c {
  <b,, fis,>2. |                  % c. 1
  <a,, fis,>2. |                  % c. 2
  <g,, e,>2. |                    % c. 3
  <fis,, cis,>2. |                % c. 4
  <g,, b,,>2. |                   % c. 5
  <e,, b,,>2. |                   % c. 6
  <e,, cis,>2. |                  % c. 7
  <fis,, fis,>2. |                % c. 8
}

pianoIzqDos = \fixed c {
  <b,, fis,>2. |                  % c. 9
  <a,, fis,>2. |                  % c. 10
  <g,, e,>2. |                    % c. 11
  <fis,, cis,>2. |                % c. 12
  <g,, b,,>2. |                   % c. 13
  <e,, b,,>2. |                   % c. 14
  <e,, cis,>2. |                  % c. 15
  <fis,, fis,>2. |                % c. 16
}

pianoIzqTres = \fixed c {
  <b,, fis,>2. |                  % c. 17
  <a,, fis,>2. |                  % c. 18
  <g,, e,>2. |                    % c. 19
  <fis,, cis,>2. |                % c. 20
  <g,, b,,>2. |                   % c. 21
  <e,, b,,>2. |                   % c. 22
  <e,, cis,>2. |                  % c. 23
  <fis,, fis,>2. |                % c. 24
}

pianoIzq = { \clef bass \global \pianoIzqUno \pianoIzqDos \pianoIzqTres }

% --- Piano: dinámicas ----------------------------------------------------------
pianoDin = {
  s2.\pp | s2.*7 |                % c. 1–8
  s2.\pp | s2.*7 |                % c. 9–16
  s2.\pp | s2.*7 |                % c. 17–24
}

% --- Piano: pedal (cambio con cada armonía) -----------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 1–4
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                   % c. 5–7
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |                                                  % c. 8
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 9–12
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                   % c. 13–15
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |                                                  % c. 16
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 17–20
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                   % c. 21–23
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn\sustainOff |                                       % c. 24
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
