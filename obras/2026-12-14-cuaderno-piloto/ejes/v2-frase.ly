\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Experimento de los ejes de riqueza: v2, eje FRASE.
% La armonía es tan sencilla como la de c10 (diatónica, la misma fórmula de piano), pero la
% sintaxis deja de ser 4 + 4: es una oración de 4 + 7 (11 compases).
%   c. 1–4   presentación: la idea básica de c10 y su repetición una 3.ª más abajo (sin cambios)
%   c. 5–7   continuación: la célula se fragmenta (medio compás, luego un pulso) y acelera
%            c. 5 la cabeza dos veces, subiendo una 3.ª; c. 6 la cima (Do6), con la 3.ª
%            invertida (cae); c. 7 la cabeza disminuida a parejas de corcheas
%   c. 8     cadencia evitada: en lugar de la tónica, I6 y la célula vuelve a empezar
%            («una vez más»)
%   c. 9–11  expansión cadencial: la célula, aumentada (blanca, negra, negra; el final del
%            c. 7 de c10 a doble valor), y cada acorde de la cadencia ocupa un compás
% Plan: plan-v2.toml. Informe: docs/investigacion/ejes-de-riqueza.md.
% ============================================================================

\header {
  title = "Ejes de riqueza: v2"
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
  s1*11 |                         % c. 1   presentación (c. 1–4) y continuación (c. 5–11)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinPres = \fixed c' {
  g'4\p g'8 g' g'4( bes') |       % c. 1   idea básica
  f'4 f'8 f' d'2 |                % c. 2
  ees'4 ees'8 ees' ees'4( g') |   % c. 3   repetición, una 3.ª más abajo
  f'2. r4 |                       % c. 4
}

violinCont = \fixed c' {
  g'4 g'8 g' bes'4\< bes'8 bes' | % c. 5   fragmentación: la cabeza, en medio compás
  c''4\mf c''8 c'' aes'4 aes'8 aes' |  % c. 6   la cima; la 3.ª, invertida
  g'8\> g' bes' bes' aes' aes' f' f' |  % c. 7   la cabeza disminuida: acelera
  g'4\p g'8 g' g'4( bes') |       % c. 8   cadencia evitada (I6): una vez más
}

violinCad = \fixed c' {
  aes'2\< aes'4 aes' |            % c. 9   la célula aumentada
  f'2(\mf\> d') |                 % c. 10
  ees'2.\p r4 |                   % c. 11
}

violin = { \global \violinPres \violinCont \violinCad }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerPres = \fixed c' {
  <bes, ees g>4 q q q |           % c. 1   I
  <bes, f bes>4 q q q |           % c. 2   V6 (sin doblar la sensible del bajo)
  <c ees g>4 q q q |              % c. 3   vi
  <d f bes>4 q q q |              % c. 4   V
}

pianoDerCont = \fixed c' {
  <bes, ees g>4 q q q |           % c. 5   I
  <aes, c ees>4 q q q |           % c. 6   IV
  <bes, ees g>4 q <bes, d f> <bes, d aes> |  % c. 7   Cad64 V7 (la 7.ª entra cuando el violín la deja)
  <bes, ees g>4 q q q |           % c. 8   I6 (cadencia evitada)
}

pianoDerCad = \fixed c' {
  <c ees f>4 q q q |              % c. 9   ii65
  <bes, d aes>4 q <bes, f aes> q |  % c. 10  V7
  <bes, ees g>2. r4 |             % c. 11  I
}

pianoDer = { \clef treble \global \pianoDerPres \pianoDerCont \pianoDerCad }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqPres = \fixed c {
  ees,2 bes,2 |                   % c. 1
  d,2 bes,2 |                     % c. 2
  c,2 g,2 |                       % c. 3
  bes,,2 f,2 |                    % c. 4
}

pianoIzqCont = \fixed c {
  ees,2 bes,2 |                   % c. 5
  aes,,2 ees,2 |                  % c. 6
  bes,,2 bes,,2 |                 % c. 7
  g,2 g,2 |                       % c. 8
}

pianoIzqCad = \fixed c {
  aes,,2 aes,,2 |                 % c. 9
  bes,,2 f,2 |                    % c. 10
  ees,2. r4 |                     % c. 11
}

pianoIzq = { \clef bass \global \pianoIzqPres \pianoIzqCont \pianoIzqCad }

% --- Piano: dinámicas ---------------------------------------------------------
pianoDin = {
  s1*11\pp |                      % c. 1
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
