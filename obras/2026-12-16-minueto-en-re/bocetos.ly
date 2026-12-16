\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PLANTILLA · cuarteto de cuerda (violín I, violín II, viola, violonchelo)
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Las notas de las secciones A y B son de EJEMPLO: sustitúyelas.
% ============================================================================

\header {
  title = "Bocetos: Minueto en re"
  subtitle = "para cuarteto de cuerda"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Andante" 4 = 72
  \mark \default
  s1*2 |                          % c. 1   A (c. 1–2)
  \mark \default
  s1*2 |                          % c. 3   B (c. 3–4)
  \bar "|."
}

% --- Violín I -----------------------------------------------------------------
violinUnoA = \fixed c' {
  fis'2\p( e'4 d') |              % c. 1
  cis'2( d') |                    % c. 2
}
violinUnoB = \fixed c' {
  b2\mf( e'4 g') |                % c. 3
  fis'1 |                         % c. 4
}
violinUno = { \global \violinUnoA \violinUnoB }

% --- Violín II ----------------------------------------------------------------
violinDosA = \fixed c' {
  a2\p( g4 fis) |                 % c. 1
  e2( fis) |                      % c. 2
}
violinDosB = \fixed c' {
  g2\mf( b4 cis') |               % c. 3
  d'1 |                           % c. 4
}
violinDos = { \global \violinDosA \violinDosB }

% --- Viola --------------------------------------------------------------------
violaA = \fixed c' {
  d2\p( b,4 a,) |                 % c. 1
  a,2( a,) |                      % c. 2
}
violaB = \fixed c' {
  d2\mf( g4 e) |                  % c. 3
  fis1 |                          % c. 4
}
viola = { \clef alto \global \violaA \violaB }

% --- Violonchelo --------------------------------------------------------------
celloA = \fixed c {
  d2\p( e4 fis) |                 % c. 1
  a,2( d) |                       % c. 2
}
celloB = \fixed c {
  g,2\mf( e4 a,) |                % c. 3
  d1 |                            % c. 4
}
cello = { \clef bass \global \celloA \celloB }

% --- Ensamblaje -----------------------------------------------------------------
partitura = \new StaffGroup = "cuarteto" <<
  \new Staff = "violin1" \with {
    instrumentName = "Violín I" shortInstrumentName = "Vl. I" midiInstrument = "violin"
  } << \marcas \violinUno >>
  \new Staff = "violin2" \with {
    instrumentName = "Violín II" shortInstrumentName = "Vl. II" midiInstrument = "violin"
  } \violinDos
  \new Staff = "viola" \with {
    instrumentName = "Viola" shortInstrumentName = "Vla." midiInstrument = "viola"
  } \viola
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo" shortInstrumentName = "Vc." midiInstrument = "cello"
  } \cello
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
