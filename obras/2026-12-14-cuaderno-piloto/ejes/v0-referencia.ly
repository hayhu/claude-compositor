\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Experimento de los ejes de riqueza: v0, la referencia.
% El candidato c10 de bocetos.ly (c. 73–80, «notas repetidas»), copiado tal cual: misma
% melodía, mismo piano (acordes en negras y bajo en blancas), mismo tempo y dinámica.
% Plan: plan-v0.toml. Informe: docs/investigacion/ejes-de-riqueza.md.
% ============================================================================

\header {
  title = "Ejes de riqueza: v0"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

% --- Marcas -------------------------------------------------------------------
marcas = {
  \tempo "Andante" 4 = 66
  s1*8 |                          % c. 1   antecedente (c. 1–4) y consecuente (c. 5–8)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinAnt = \fixed c' {
  g'4\p g'8 g' g'4( bes') |       % c. 1
  f'4 f'8 f' d'2 |                % c. 2
  ees'4 ees'8 ees' ees'4( g') |   % c. 3
  f'2. r4 |                       % c. 4
}

violinCons = \fixed c' {
  g'4 g'8 g' g'4( bes') |         % c. 5
  bes'4\< bes'8 bes' c''2\mf |    % c. 6
  aes'4 aes'8 aes' f'4(\> d') |   % c. 7
  ees'2.\p r4 |                   % c. 8
}

violin = { \global \violinAnt \violinCons }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerAnt = \fixed c' {
  <bes, ees g>4 q q q |           % c. 1
  <d f bes>4 q q q |              % c. 2
  <c ees g>4 q q q |              % c. 3
  <d f bes>4 q q q |              % c. 4
}

pianoDerCons = \fixed c' {
  <bes, ees g>4 q q q |           % c. 5
  <des ees g>4 q <c ees aes> q |  % c. 6
  <c f aes>4 q <d f aes> q |      % c. 7
  <bes, ees g>2. r4 |             % c. 8
}

pianoDer = { \clef treble \global \pianoDerAnt \pianoDerCons }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAnt = \fixed c {
  ees,2 bes,2 |                   % c. 1
  d,2 bes,2 |                     % c. 2
  c,2 g,2 |                       % c. 3
  bes,,2 d,2 |                    % c. 4
}

pianoIzqCons = \fixed c {
  ees,2 bes,2 |                   % c. 5
  bes,,2 aes,,2 |                 % c. 6
  aes,,2 bes,,2 |                 % c. 7
  ees,2. r4 |                     % c. 8
}

pianoIzq = { \clef bass \global \pianoIzqAnt \pianoIzqCons }

% --- Piano: dinámicas ---------------------------------------------------------
pianoDin = {
  s1*8\pp |                       % c. 1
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
  >>
>>

% En el audio, las dinámicas del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
