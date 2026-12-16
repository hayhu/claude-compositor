% Generado por herramientas/cuaderno.py: el candidato c08 (adornado: notas de adorno, trino, grupetos),
% c. 29–32 de bocetos.ly. No lo edites: edita bocetos.ly y vuelve a medir.
% Los comentarios «% c. N» son los de bocetos.ly; el candidato empieza en el c. 1.
\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Bocetos de F5: 10 candidatos del tema del lassú (violonchelo, cuerda Sol), 4 c. de 4/4 cada uno,
% sobre la armonía del plan (sección La, c. 3–6): i | i V7 | VI6 iv64 | VII i (el armónico del c. 6
% se añade en la partitura; aquí todos acaban en el Sol al aire, para comparar la cadencia).
% Medir:  python -m herramientas.cuaderno elegir obras/2026-12-14-csardas/bocetos.ly \
%           --plan obras/2026-12-14-csardas/plan.toml --candidatos obras/2026-12-14-csardas/candidatos.toml
% ============================================================================

\header {
  title = "Bocetos: Csárdás"
  subtitle = "tema del lassú: 10 candidatos"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 4/4
}

marcas = {
  \tempo "Lento, rubato" 4 = 58
  \mark \default
  s1*4 |                         % c. 1   c01 lombardo + notas largas + giro; X' a la 4.ª
  \mark \default
  s1*4 |                         % c. 5   c02 puntillo kuruc, sin lombardo
  \mark \default
  s1*4 |                         % c. 9   c03 parlando: notas repetidas
  \mark \default
  s1*4 |                         % c. 13   c04 saltos románticos
  \mark \default
  s1*4 |                         % c. 17   c05 arpegio (control)
  \mark \default
  s1*4 |                         % c. 21   c06 lamento que baja, sin la célula
  \mark \default
  s1*4 |                         % c. 25   c07 tresillos fluidos
  \mark \default
  s1*4 |                         % c. 29   c08 adornado: notas de adorno, trino, grupetos
  \mark \default
  s1*4 |                         % c. 33   c09 a contratiempo
  \mark \default
  s1*4 |                         % c. 37   c10 de la cuerda Do a la Sol (X' grave)
  \bar "|."
}

celloCand = \fixed c {
  % --- c01
  bes,16(\p cis8.)-> d4--~ d16( es d c) bes,8.( a,16) |           % c. 1
  g,2-- r4 r8 d8( |                                               % c. 2
  es16 fis8.)-> g4--~ g8.( f32 es) d8.( c16) |                    % c. 3
  bes,8.( a,16) g,4~ g,2 |                                        % c. 4
  % --- c02
  bes,8.(\p cis16) d4-- c8.( bes,16) a,8.( bes,16) |              % c. 5
  g,4.( a,16 bes,) c4 r8 d8 |                                     % c. 6
  es8.( fis16)-> g4-- f8.( es16) d8.( c16) |                      % c. 7
  bes,8.( a,16) g,4~ g,2 |                                        % c. 8
  % --- c03
  d8--\p d-- d16( cis d8)~ d4 bes,16( cis8.) |                    % c. 9
  d4--( c8 bes,) a,4 r8 d8 |                                      % c. 10
  g8-- g-- g16( fis g8)~ g4 es16( fis8.) |                        % c. 11
  g8.( f16) es8( d) bes,8.( a,16) g,4 |                           % c. 12
  % --- c04
  g,8.(\p es16) d4-- cis16( d es d) bes,4 |                       % c. 13
  d4--( bes,8 g,) r4 r8 d8 |                                      % c. 14
  c'8.( es16) d4-- g16( f es f) es4 |                             % c. 15
  bes,8.( a,16) g,4~ g,2 |                                        % c. 16
  % --- c05
  g,8(\p bes, d g) d( bes, g, bes,) |                             % c. 17
  d8( g bes g) r4 r8 d8 |                                         % c. 18
  es8( g bes g) es( c g, c) |                                     % c. 19
  bes,8.( a,16) g,4~ g,2 |                                        % c. 20
  % --- c06
  d'4--(\p c'8 bes) a8.( bes16 a8 g) |                            % c. 21
  fis8.( g16) g4 r4 r8 d8 |                                       % c. 22
  es4--( d8 c) c8.( es16 d8 c) |                                  % c. 23
  bes,8.( a,16) g,4~ g,2 |                                        % c. 24
  % --- c07
  \tuplet 3/2 { bes,8(\p cis d } d4--) \tuplet 3/2 { c8( bes, a, } \tuplet 3/2 { bes, a, g,) } |% c. 25
  g,2-- r4 r8 d8 |                                                % c. 26
  \tuplet 3/2 { es8( fis g } g4--) \tuplet 3/2 { g8( f es } \tuplet 3/2 { d c d) } |% c. 27
  bes,8.( a,16) g,4~ g,2 |                                        % c. 28
  % --- c08
  \grace a,16 bes,16(\p cis8.) d4\trill c8.\turn( bes,16) a,8.( bes,16) |% c. 29
  \grace { a,16 bes, } g,2-- r4 r8 d8 |                           % c. 30
  \grace d16 es16( fis8.) g4\prall f8.\turn( es16) d8.( c16) |    % c. 31
  bes,8.( a,16) g,4~ g,2 |                                        % c. 32
  % --- c09
  r8 bes,16(\p cis d4--)~ d8 c( bes, a,) |                        % c. 33
  g,4.--( a,8) bes,4 r8 d8 |                                      % c. 34
  r8 es16( fis g4--)~ g8 f( es d) |                               % c. 35
  bes,8.( a,16) g,4~ g,2 |                                        % c. 36
  % --- c10
  g,4--(\p bes,16 cis8.) d4 c8( bes,) |                           % c. 37
  a,8.( g,16) g,4 r4 r8 d,8 |                                     % c. 38
  es,16( fis,8.) g,4-- bes,8.( c16) d8.( c16) |                   % c. 39
  bes,8.( a,16) g,4~ g,2 |                                        % c. 40
}

cello = { \clef bass \global \celloCand }

pianoDer = \fixed c' {
  <bes, d g>1\arpeggio |                      % c. 1
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 2
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 3
  <c f a>4 <bes, d g>4 r2 |                   % c. 4
  <bes, d g>1\arpeggio |                      % c. 5
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 6
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 7
  <c f a>4 <bes, d g>4 r2 |                   % c. 8
  <bes, d g>1\arpeggio |                      % c. 9
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 10
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 11
  <c f a>4 <bes, d g>4 r2 |                   % c. 12
  <bes, d g>1\arpeggio |                      % c. 13
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 14
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 15
  <c f a>4 <bes, d g>4 r2 |                   % c. 16
  <bes, d g>1\arpeggio |                      % c. 17
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 18
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 19
  <c f a>4 <bes, d g>4 r2 |                   % c. 20
  <bes, d g>1\arpeggio |                      % c. 21
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 22
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 23
  <c f a>4 <bes, d g>4 r2 |                   % c. 24
  <bes, d g>1\arpeggio |                      % c. 25
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 26
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 27
  <c f a>4 <bes, d g>4 r2 |                   % c. 28
  <bes, d g>1\arpeggio |                      % c. 29
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 30
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 31
  <c f a>4 <bes, d g>4 r2 |                   % c. 32
  <bes, d g>1\arpeggio |                      % c. 33
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 34
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 35
  <c f a>4 <bes, d g>4 r2 |                   % c. 36
  <bes, d g>1\arpeggio |                      % c. 37
  <bes, d g>2\arpeggio <a, c fis>2\arpeggio | % c. 38
  <bes, es g>2\arpeggio <c es g>2\arpeggio |  % c. 39
  <c f a>4 <bes, d g>4 r2 |                   % c. 40
}

pianoIzq = \fixed c {
  <g,, d,>1\arpeggio |                        % c. 1
  <g,, d,>2 <d, a,>2 |                        % c. 2
  <g,, g,>2 <g,, g,>2 |                       % c. 3
  f,,4 g,,4 <g,, d,>2 |                       % c. 4
  <g,, d,>1\arpeggio |                        % c. 5
  <g,, d,>2 <d, a,>2 |                        % c. 6
  <g,, g,>2 <g,, g,>2 |                       % c. 7
  f,,4 g,,4 <g,, d,>2 |                       % c. 8
  <g,, d,>1\arpeggio |                        % c. 9
  <g,, d,>2 <d, a,>2 |                        % c. 10
  <g,, g,>2 <g,, g,>2 |                       % c. 11
  f,,4 g,,4 <g,, d,>2 |                       % c. 12
  <g,, d,>1\arpeggio |                        % c. 13
  <g,, d,>2 <d, a,>2 |                        % c. 14
  <g,, g,>2 <g,, g,>2 |                       % c. 15
  f,,4 g,,4 <g,, d,>2 |                       % c. 16
  <g,, d,>1\arpeggio |                        % c. 17
  <g,, d,>2 <d, a,>2 |                        % c. 18
  <g,, g,>2 <g,, g,>2 |                       % c. 19
  f,,4 g,,4 <g,, d,>2 |                       % c. 20
  <g,, d,>1\arpeggio |                        % c. 21
  <g,, d,>2 <d, a,>2 |                        % c. 22
  <g,, g,>2 <g,, g,>2 |                       % c. 23
  f,,4 g,,4 <g,, d,>2 |                       % c. 24
  <g,, d,>1\arpeggio |                        % c. 25
  <g,, d,>2 <d, a,>2 |                        % c. 26
  <g,, g,>2 <g,, g,>2 |                       % c. 27
  f,,4 g,,4 <g,, d,>2 |                       % c. 28
  <g,, d,>1\arpeggio |                        % c. 29
  <g,, d,>2 <d, a,>2 |                        % c. 30
  <g,, g,>2 <g,, g,>2 |                       % c. 31
  f,,4 g,,4 <g,, d,>2 |                       % c. 32
  <g,, d,>1\arpeggio |                        % c. 33
  <g,, d,>2 <d, a,>2 |                        % c. 34
  <g,, g,>2 <g,, g,>2 |                       % c. 35
  f,,4 g,,4 <g,, d,>2 |                       % c. 36
  <g,, d,>1\arpeggio |                        % c. 37
  <g,, d,>2 <d, a,>2 |                        % c. 38
  <g,, g,>2 <g,, g,>2 |                       % c. 39
  f,,4 g,,4 <g,, d,>2 |                       % c. 40
}

pianoDin = {
  s1\pp | s1*3 |                  % c. 1–4
  s1\pp | s1*3 |                  % c. 5–8
  s1\pp | s1*3 |                  % c. 9–12
  s1\pp | s1*3 |                  % c. 13–16
  s1\pp | s1*3 |                  % c. 17–20
  s1\pp | s1*3 |                  % c. 21–24
  s1\pp | s1*3 |                  % c. 25–28
  s1\pp | s1*3 |                  % c. 29–32
  s1\pp | s1*3 |                  % c. 33–36
  s1\pp | s1*3 |                  % c. 37–40
}

pianoPedal = {
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 1–4
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 5–8
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 9–12
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 13–16
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 17–20
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 21–24
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 25–28
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 29–32
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 33–36
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff |   % c. 37–40
}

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
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } { \clef treble \global \pianoDer }
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } { \clef bass \global \pianoIzq }
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << { \global \pianoDer } \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << { \global \pianoIzq } \pianoDin \pianoPedal >>
>>
% --- recorte del cuaderno: c08 = c. 29–32 de bocetos.ly
\include "recortar.ly"
\header { piece = "Candidato c08 (c. 29–32 de bocetos.ly)" }
partitura = \recortarCompases #(ly:make-moment 28) #(ly:make-moment 32) \partitura
audio = \recortarCompases #(ly:make-moment 28) #(ly:make-moment 32) \audio


\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
