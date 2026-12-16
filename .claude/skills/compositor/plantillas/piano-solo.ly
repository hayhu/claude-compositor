\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PLANTILLA · piano solo
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Las notas de las secciones A y B son de EJEMPLO: sustitúyelas.
% ============================================================================

\header {
  title = "Título"
  subtitle = "para piano"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Andante" 4 = 92
  \mark \default
  s2.*2 |                         % c. 1   A (c. 1–2)
  \mark \default
  s2.*2 |                         % c. 3   B (c. 3–4)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerA = \fixed c' {
  d'4( b g |                      % c. 1
  a2 b4) |                        % c. 2
}

pianoDerB = \fixed c' {
  c'4( e' d' |                    % c. 3
  b2.) |                          % c. 4
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB }

% --- Mano izquierda (ejemplo con dos voces: bajo + acordes) -------------------
pianoIzqA = \fixed c {
  g,4 <b d'> <b d'> |             % c. 1
  d4 <fis c'> <fis c'> |          % c. 2
}

pianoIzqB = \fixed c {
  c4 <e g> <e g> |                % c. 3
  g,4 <b d'> <b d'> |             % c. 4
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s2.\p | s2. |                   % c. 1–2
  s2.\< | s2.\mf |                % c. 3–4
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn |       % c. 1–2
  s2.\sustainOff\sustainOn | s2.\sustainOff |      % c. 3–4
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

% En el audio, las dinámicas y el pedal se aplican a las dos manos.
audio = <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
