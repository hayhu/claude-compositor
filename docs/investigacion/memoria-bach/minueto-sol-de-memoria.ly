\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Minueto en sol, BWV Anh. 114 (Cuaderno de Anna Magdalena Bach, 1725),
% hoy atribuido a Christian Petzold. Obra de dominio público.
% ESCRITO DE MEMORIA por Claude (16-12-2026), sin mirar ninguna partitura,
% para medir hasta dónde llega la memoria. Primera parte (c. 1–16), sin repetición.
% No es obra nuestra ni material de la skill: no se usa en references/, ADN,
% anclas, examen ni jueces.
% ============================================================================

\header {
  title = "Minueto en sol"
  subtitle = "BWV Anh. 114 · primera parte, escrita de memoria"
  composer = "Cuaderno de Anna Magdalena Bach (C. Petzold)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 3/4
}

marcas = {
  \tempo "Tempo di minuetto" 4 = 104
  s2.*16 |                        % c. 1–16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  d'4 g8 a b c' |                 % c. 1
  d'4 g g |                       % c. 2
  e'4 c'8 d' e' fis' |            % c. 3
  g'4 g g |                       % c. 4
  c'4 d'8 c' b a |                % c. 5
  b4 c'8 b a g |                  % c. 6
  fis4 g8 a b g |                 % c. 7
  a2. |                           % c. 8
  d'4 g8 a b c' |                 % c. 9
  d'4 g g |                       % c. 10
  e'4 c'8 d' e' fis' |            % c. 11
  g'4 g g |                       % c. 12
  c'4 d'8 c' b a |                % c. 13
  b4 c'8 b a g |                  % c. 14
  a4 b8 a g fis |                 % c. 15
  g2. |                           % c. 16
}

pianoIzq = \fixed c {
  \clef bass \global
  <g b d'>2 a4 |                  % c. 1
  b2. |                           % c. 2
  c'2. |                          % c. 3
  b2. |                           % c. 4
  a2. |                           % c. 5
  g2. |                           % c. 6
  d'4 b g |                       % c. 7
  d'4 d c' |                      % c. 8
  b2 a4 |                         % c. 9
  g4 b g |                        % c. 10
  c'2. |                          % c. 11
  b4 c'8 b a g |                  % c. 12
  a2 fis4 |                       % c. 13
  g2 b4 |                         % c. 14
  c'4 d' d |                      % c. 15
  g2 g,4 |                        % c. 16
}

pianoDin = {
  s2.\mf | s2.*15 |               % c. 1–16
}

pianoPedal = {
  s2.*16 |                        % c. 1–16 (sin pedal: estilo barroco)
}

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
