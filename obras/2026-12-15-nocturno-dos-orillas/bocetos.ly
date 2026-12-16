\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PLANTILLA · violonchelo y piano
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Las notas de las secciones A y B son de EJEMPLO: sustitúyelas.
% ============================================================================

\header {
  title = "Bocetos: Nocturno de las dos orillas"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Adagio" 4 = 60
  \mark \default
  s1*2 |                          % c. 1   A (c. 1–2)
  \mark \default
  s1*2 |                          % c. 3   B (c. 3–4)
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
celloA = \fixed c {
  d2\p( f4 a) |                   % c. 1
  d4. c8 bes,2 |                  % c. 2
}

celloB = \fixed c {
  a,4\mf( bes, c d) |             % c. 3
  d1 |                            % c. 4
}

cello = { \clef bass \global \celloA \celloB }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerA = \fixed c' {
  r4 <d f a>2 <d f a>4 |          % c. 1
  r4 <d g bes>2 <d f bes>4 |      % c. 2
}

pianoDerB = \fixed c' {
  r4 <cis e a>2 <e g a>4 |        % c. 3
  <d f a>1 |                      % c. 4
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqA = \fixed c {
  d,2 a, |                        % c. 1
  g,,2 d, |                       % c. 2
}

pianoIzqB = \fixed c {
  a,,2 a, |                       % c. 3
  d,1 |                           % c. 4
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\pp | s1 |                    % c. 1–2
  s1\p | s1 |                     % c. 3–4
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s1\sustainOn | s1\sustainOff\sustainOn |       % c. 1–2
  s1\sustainOff\sustainOn | s1\sustainOff |      % c. 3–4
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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
