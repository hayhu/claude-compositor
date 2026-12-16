\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Experimento de los ejes de riqueza: v1, eje ARMONÍA.
% La melodía y la fórmula del piano (acordes en negras, bajo en blancas) son las de c10; solo
% cambian los acordes, a la manera romántica:
%   c. 2  V43/vi y V65/vi (dominante secundaria de vi; bajo cromático Re–Si♮–Do)
%   c. 3  vii/o7/V (semidisminuido de la dominante; bajo Do–La♮–Si♭)
%   c. 4  retardo 4–3 (Mi♭–Re) en la voz interior de la semicadencia
%   c. 5–7  voz interior cromática Mi♭–Re–Re♭–Do–Do♭–Si♭ (I, iii6, V43/IV, IV, ii/o65, V7)
%   c. 7  ii/o65 prestado del menor (Do♭: mixtura modal)
%   c. 8  retardo 4–3 (La♭–Sol) sobre la tónica final
% La melodía no cambia: todas sus notas caben en la nueva armonía.
% Plan: plan-v1.toml. Informe: docs/investigacion/ejes-de-riqueza.md.
% ============================================================================

\header {
  title = "Ejes de riqueza: v1"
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
  <bes, ees g>4 q q q |           % c. 1   I
  <b, d g>4 q <d f g> q |         % c. 2   V43/vi V65/vi: la 7.ª (Fa) pasa al piano y baja a Mi♭
  <c ees g>4 q <c ees> <c ees~> | % c. 3   vi vii/o7/V (la 7.ª, Sol, solo en el violín): el Mi♭ se liga…
  <ees f>4 <bes, d f> q q |       % c. 4   …y es el retardo 4–3 sobre V
}

pianoDerCons = \fixed c' {
  <bes, ees g>4 q <bes, d g> q |  % c. 5   I iii6: la voz interior baja Mi♭–Re…
  <bes, des ees g>4 q <c ees aes> q |  % c. 6   V43/IV IV: …Re♭–Do…
  <ces ees f>4 q <bes, d aes> <bes,~ f aes~> |  % c. 7   ii/o65 (mixtura) V7: …Do♭–Si♭
  <bes, ees aes>4 <bes, ees g>2 r4 |  % c. 8   retardo 4–3 (La♭–Sol) sobre I
}

pianoDer = { \clef treble \global \pianoDerAnt \pianoDerCons }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAnt = \fixed c {
  ees,2 bes,2 |                   % c. 1
  d,2 b,,2 |                      % c. 2
  c,2 a,,2 |                      % c. 3
  bes,,2 f,2 |                    % c. 4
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
