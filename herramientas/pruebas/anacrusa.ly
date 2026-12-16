\version "2.24.4"
\include "compositor.ly"

% Prueba de la anacrusa (16-12-2026): con \partial, la anacrusa es el c. 0, como en plan.toml.
% El plan (anacrusa.toml) pide V en el c. 0 e I en el c. 1: si el analizador junta la anacrusa
% con el c. 1, el bajo Sol del c. 0 cae bajo el I del plan y salta [armonía].
% La m.i. escribe la anacrusa en la línea del c. 1 (como las partituras de antes del arreglo).

global = {
  \key c \major
  \time 4/4
  \partial 4
}

marcas = {
  \tempo "Allegretto" 4 = 100
  s4 |                            % c. 0
  s1*3 |                          % c. 1
  s2.                             % c. 4
  \bar "|."
}

violin = \fixed c' { \global
  b4\mf |                         % c. 0
  c'2 e'2 |                       % c. 1
  a2 c'2 |                        % c. 2
  b2 d'2 |                        % c. 3
  c'2.                            % c. 4
}

pianoDer = \fixed c' { \clef treble \global
  <d g>4 |                        % c. 0
  <c e>1 |                        % c. 1
  <c f>1 |                        % c. 2
  <d f>1 |                        % c. 3
  <c e>2.                         % c. 4
}

pianoIzq = \fixed c { \clef bass \global
  g,4 | c1 |                      % c. 1
  f,1 |                           % c. 2
  g,1 |                           % c. 3
  c2.                             % c. 4
}

pianoDin = { s4\mf | s1*3 | s2. }

partitura = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>

\score { \partitura \layout { } }
\score { \partitura \midi { } }
