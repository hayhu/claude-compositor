\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PLANTILLA · violín y piano
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Las notas de las secciones A y B son de EJEMPLO: sustitúyelas.
% ============================================================================

\header {
  title = "Bocetos: Andante cantabile en mi bemol"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Moderato" 4 = 84
  \mark \default
  s2.*2 |                         % c. 1   A (c. 1–2)
  \mark \default
  s2.*2 |                         % c. 3   B (c. 3–4)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinA = \fixed c' {
  e'2\mp( c'4 |                   % c. 1
  b2 a4) |                        % c. 2
}

violinB = \fixed c' {
  gis4( a b |                     % c. 3
  a2.) |                          % c. 4
}

violin = { \global \violinA \violinB }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerA = \fixed c' {
  r4 <c e>2 |                     % c. 1
  r4 <d f>2 |                     % c. 2
}

pianoDerB = \fixed c' {
  r4 <b, e>2 |                    % c. 3
  <c e>2. |                       % c. 4
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqA = \fixed c {
  a,2. |                          % c. 1
  d2. |                           % c. 2
}

pianoIzqB = \fixed c {
  e2. |                           % c. 3
  a,2. |                          % c. 4
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\p | s2. |                   % c. 1–2
  s2. | s2. |                     % c. 3–4
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn |       % c. 1–2
  s2.\sustainOff\sustainOn | s2.\sustainOff |      % c. 3–4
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
