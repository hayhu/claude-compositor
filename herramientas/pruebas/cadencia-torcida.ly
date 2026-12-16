\version "2.24.4"
\include "compositor.ly"

% Prueba de cad.neo-torcida (16-12-2026): la 7.ª del bII7 sube por semitono a la tónica.
% c. 3–4: la 7.ª (Re bemol) en el violín (voz externa, analisis_musical);
% c. 7–8: en la voz interior de la m.d. (analisis_oficio).
% Con estilo neoclásico (cadencia-torcida.toml) no hay [séptima]; con el romántico
% (cadencia-torcida-romantico.toml), sí, en los dos sitios.

global = {
  \key d \major
  \time 4/4
}

marcas = {
  \tempo "Allegretto" 4 = 100
  s1*8
  \bar "|."
}

violin = \fixed c' { \global
  a'2\mf fis'2 |                  % c. 1
  e'2 cis'2 |                     % c. 2
  des'1 |                         % c. 3
  d'1 |                           % c. 4
  a'1 |                           % c. 5
  e'1 |                           % c. 6
  g'1 |                           % c. 7
  a'1 |                           % c. 8
}

pianoDer = \fixed c' { \clef treble \global
  <d fis>1 |                      % c. 1
  <e a>1 |                        % c. 2
  <g bes>1 |                      % c. 3
  <d fis>1 |                      % c. 4
  <d fis>1 |                      % c. 5
  <cis a>1 |                      % c. 6
  <g des'>1 |                     % c. 7
  <fis d'>1 |                     % c. 8
}

pianoIzq = \fixed c { \clef bass \global
  d1 |                            % c. 1
  a,1 |                           % c. 2
  es,1 |                          % c. 3
  d,1 |                           % c. 4
  d1 |                            % c. 5
  a,1 |                           % c. 6
  es,1 |                          % c. 7
  d,1 |                           % c. 8
}

pianoDin = { s1\mf | s1*7 }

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
