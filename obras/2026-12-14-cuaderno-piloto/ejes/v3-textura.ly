\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Experimento de los ejes de riqueza: v3, eje TEXTURA.
% La melodía y la armonía son las de c10 (I | V6 | vi | V | I | V43/IV IV | ii65 V7 | I), con
% los mismos bajos; lo que cambia es el piano, que deja de acompañar con una fórmula:
%   c. 1–3  contracanto en la voz interior (m.d.), una escala que baja Mi♭–Re–Do–Si♭–La♭–Sol
%           mientras el violín repite notas, y que se mueve cuando el violín sostiene;
%           la m.i., bajo y una nota del acorde en blancas
%   c. 4    diálogo: mientras el violín sostiene el Fa, el piano imita la célula (desplazada al
%           2.º pulso) y la acaba en el c. 5
%   c. 5–7  el acompañamiento cambia de figura: acordes quebrados en corcheas
%   c. 6    el piano anticipa la célula bajo el Do6 del violín (la cima) y la cierra en el c. 7
%   c. 8    el piano responde a la cadencia con la célula, con el salto invertido (cae)
% Plan: plan-v3.toml. Informe: docs/investigacion/ejes-de-riqueza.md.
% ============================================================================

\header {
  title = "Ejes de riqueza: v3"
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
  ees'2( d'4 c'4) |               % c. 1   I: contracanto que baja por grados
  bes2( aes4 g4) |                % c. 2   V6: se mueve cuando el violín sostiene el Re
  g2( c'4 d'4) |                  % c. 3   vi
  r4 bes4 bes8 bes bes4 |         % c. 4   V: el piano imita la célula (diálogo)…
}

pianoDerCons = \fixed c' {
  g8( bes, ees g bes g ees bes,) |   % c. 5   I: …y la cierra; la figura cambia a corcheas
  bes,8( des ees g) <c aes>4 aes8 aes |  % c. 6   V43/IV IV: la célula, bajo el Do6
  f4 c'8( ees') d'8( bes f aes) | % c. 7   ii65 V7
  g4 g8 g g4( ees4) |             % c. 8   I: respuesta con la célula, el salto invertido
}

pianoDer = { \clef treble \global \pianoDerAnt \pianoDerCons }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAnt = \fixed c {
  <ees, bes,>2 <bes, g>2 |        % c. 1
  <d, bes,>2 <bes, f>2 |          % c. 2
  c,2 g,2 |                       % c. 3
  <bes,, f,>2 <d, bes,>2 |        % c. 4
}

pianoIzqCons = \fixed c {
  ees,2 bes,2 |                   % c. 5
  bes,,2 aes,,2 |                 % c. 6
  aes,,2 bes,,2 |                 % c. 7
  <ees, bes,>1 |                  % c. 8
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
