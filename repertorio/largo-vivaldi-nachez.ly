\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% A. Vivaldi, Concierto para violín en la menor, RV 356 (op. 3, n.º 6), II. Largo
% Arreglo para violín y piano de Tivadar Nachéz (Schott), reedición con números de
% compás. IMSLP #177823, dominio público.
% Fuente: repertorio/fuentes/vivaldi-rv356/rv356-nachez-piano.pdf, p. 8 del PDF
% (p. 8 impresa en la edición), 14 compases.
%
% Transcripción para H7 (obra de referencia en la escucha a ciegas).
% - La edición numera el Largo desde 1 (c. 1–14): los números de compás coinciden.
% - No hay repeticiones.
% - Tempo: la edición solo dice «Largo», sin metrónomo. Se usa negra = 40 (editorial,
%   oculto en la partitura); «poco animando» (c. 9) → 42–44; «rit. molto» (c. 13–14) y
%   calderón final realizados con \tempoOculto.
% - c. 1, 3.er tiempo del violín: la fuente imprime e''8 a'16 (barrado de corchea y
%   semicorchea) sin puntillo; se transcribe e''8. a'16, que es lo único que completa
%   el compás (mismo giro que en c. 6, 12 y 14, allí con puntillo).
% - c. 6, m. d.: la cabeza re4 es común al acorde (plica arriba) y a la voz inferior
%   re8–la8 (plica abajo); se escribe una sola vez, en la voz inferior.
% - Sin pedal: la edición no lo indica.
% Las notas, ligaduras, dinámicas, articulaciones y ornamentos son los de la fuente.
% ============================================================================

\header {
  title = "Largo"
  subtitle = "del Concierto para violín en la menor, RV 356 (op. 3, n.º 6)"
  composer = "A. Vivaldi"
  arranger = "arr. T. Nachéz"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 4/4
}

% --- Marcas comunes: tempo y agógica ------------------------------------------
marcas = {
  \set Score.tempoHideNote = ##t
  \tempo "Largo" 4 = 40
  s1*8 |                          % c. 1–8
  s2 \tempoOculto 42 s2 |         % c. 9   poco animando
  \tempoOculto 44 s1 |            % c. 10
  s1*2 |                          % c. 11–12
  s2. \tempoOculto 34 s4 |        % c. 13  rit. molto
  \tempoOculto 30 s4 \tempoOculto 26 s4 \tempoOculto 20 s2 |   % c. 14  calderón
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violin = \fixed c' {
  \global
  d'16\pp_\markup \italic "cantabile e molto sentito"( e' f' e') d'( f') e'-- d'-- e'8.-- a16-- r4 |   % c. 1
  e'16\<( d' e' f') e'( f' g' a')\! f'16--\> e'-- d'8--\! r16 f'16\p^\markup "sul E"( g' a') |      % c. 2
  bes'16--\<( a' g' f') bes'( a' g' f')\! e'\p\>( d') e'-- f'-- e'-- f'-- g'( e')\! |                % c. 3
  a'16--\mf\<( g' f' e') a'(^\markup "sul A" g' f' e')\! d'\p\>( cis') d'-- e'-- d'-- e'-- f'( d') | % c. 4
  g'16--\mf\<( f' e' d') g'( f' e' d')\! cis'16-- b-- a8-- r16 e'--\pp f'-- g'-- |                   % c. 5
  f'8-- e'16-> d'-> cis'8.\>( d'16)\! d'4 r16 d'--\pp e'-- f'-- |                                    % c. 6
  e'16.^\markup \italic "misterioso"\<( f'32) e'16.( f'32) e'16.( f'32) e'16.( f'32)\! e'8-- d'16-- c'-- b8.\trill\>( a16)\! |  % c. 7
  a4 r16 a--\p b-- cis'-- d'32-- cis'( d' e' d'-- cis' d' e') d'32-- cis'( d' e' c'-- b c' d') |    % c. 8
  b4\trill r16 b-- c'-- d'-- e'32--^\markup \italic "poco animando" d'( e' f' e'-- d' e' f') e'32-- d'( e' f' d'-- cis' d' e') |  % c. 9
  cis'4\trill\mf r16 cis'--\cresc( d'-- e'--) f'32--( e' f' g') f'--( e' f' g') f'--( e' f' g') e'--( d' e' f') |  % c. 10
  d'4\trill r16 d'--\f^\markup "sul A" e'-- f'-- g'32--( a' bes' a' g' f' e' d') g'32^\markup "sul E"( a' bes' a' g' f' e' d') |  % c. 11
  \tuplet 3/2 { cis'16( b a) } \tuplet 3/2 { f'16-> e'-> d'-> } cis'8.\<( d'16) d'4->\! r16 d'--\pp\<^\markup \italic "espress." f'-- d'-- |  % c. 12
  es'16.( f'32) es'16.( f'32) es'16.( f'32) es'16.( fis'32) g'4.->\f a'16\pp^\markup \italic "rit. molto" g' |  % c. 13
  f'8\> e'16--( d'--) cis'8.( d'16)\! d'2\fermata |                                                  % c. 14
}

% --- Piano: mano derecha ------------------------------------------------------
pianoDer = \fixed c' {
  \clef treble \global
  <a, d f>4-.( <d f a>-. <e a cis'>-. <a cis' e'>-.) |                    % c. 1
  <e a cis'>4-.( <g a cis' e'>-. <f a d'>-. <a d' f'>-.) |                % c. 2
  <bes, f bes>4-.( <f bes f'>-. <e bes e'>-. <bes, e bes>-.) |            % c. 3
  <a, e a>4-.( <e a e'>-. <d f d'>-. <a, f a>-.) |                        % c. 4
  <g, d g>4-.( <d g d'>-. <cis a cis'>-. <a, cis g a>-.) |                % c. 5
  << { <f a>4 } \\ { d8 a,8-- } >> r8 <a, cis e g>8 <a, d f>4-.( <d f a>-.) |   % c. 6
  <b, e b>4. <d e>8( <c e c'>8 <f b>16 a16 <b, e gis>8. a16) |           % c. 7
  << { <e a>2 } \\ { c4( cis4) } >> <a, d a>4.( <c d>8) |                 % c. 8
  <b, d>4( <b, d g>8 <d g b>8) <b, e b>4.( <d e>8) |                      % c. 9
  <cis e>4( <cis e a>8 <e a cis'>8) <c f c'>4.( <e f>8) |                 % c. 10
  <d f>4( <d f bes>8 <f bes d'>8) <d g d'>4.( <d e g>8) |                 % c. 11
  <cis e g>8 <d f>8 <cis e>8. <d f>16 <a, d f>4 <f a>4( |                 % c. 12
  <g bes>4. <a c' es'>8 <bes d'>8.-> <a c'>16 <g bes>8) <a, e a>8 |       % c. 13
  << { d8 e16 f e8. d16 } \\ { a,8 bes, s4 } >> <f, d>2\fermata |         % c. 14
}

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzq = \fixed c {
  \clef bass \global
  d2( a2) |                                                   % c. 1
  a2( d2) |                                                   % c. 2
  d2( cis2) |                                                 % c. 3
  c2( b,2) |                                                  % c. 4
  bes,2( a,4) a,4 |                                           % c. 5
  d4 r8 a,8 d2 |                                              % c. 6
  gis,4. gis,8 a,8[ d8] e8[ e,8] |                                % c. 7
  << { e2 } \\ { a,4.( g,8) } >> <f, f>4( <fis, fis>4)\( |   % c. 8
  <g, g>2\) <gis, gis>2( |                                    % c. 9
  <a, a>2) <a, a>2( |                                         % c. 10
  <bes, bes>2) <bes,, bes,>2 |                                % c. 11
  <a,, a,>8[ <d, d>8] <a, a>8[ <a,, a,>8] <d, d>4 r4 |            % c. 12
  r2 r4 r8 cis8 |                                             % c. 13
  d8 g,8 << { e8 a8 } \\ { a,4 } >> <d, a,>2_\fermata |       % c. 14
}

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\pp |                                 % c. 1
  s1 |                                    % c. 2
  s2\< s2\> |                             % c. 3
  s2\< s2\> |                             % c. 4
  s2\< s4\! s4\pp |                       % c. 5
  s4 s4\> s4\p s4 |                       % c. 6
  s1 |                                    % c. 7
  s2\> s2\p |                             % c. 8
  s1 |                                    % c. 9
  s4 s4\cresc s2 |                        % c. 10
  s4 s4\mf s2 |                           % c. 11
  s4 s4\< s4\! s4\pp\< |                  % c. 12
  s2 s4\> s8 s8\ppp_\markup \italic "colla parte" |   % c. 13
  s8 s8\> s4 s2\! |                       % c. 14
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

\score {
  \partitura
  \layout {
    \numerosDeCompas
    \context { \Score \override DynamicTextSpanner.style = #'none }
  }
}
\score { \articulate \audio \midi { } }
