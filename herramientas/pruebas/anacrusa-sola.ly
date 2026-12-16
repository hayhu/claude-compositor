\version "2.24.4"
\include "compositor.ly"

% Prueba de la anacrusa melódica (16-12-2026, tarantela de m29): en 6/8 (pulso ♩.), una anacrusa de
% negra que toca solo el violín. El plan (anacrusa-sola.toml) pide V en el c. 0: sin acorde que juzgar,
% no se avisa de que falte la 3.ª ni la sensible, y el pulso de la anacrusa no invade el c. 1.

global = {
  \key g \minor
  \time 6/8
  \partial 4
}

marcas = {
  \tempo "Presto" 4. = 112
  s4 |                            % c. 0
  s2.*3 |                         % c. 1
  s2                              % c. 4
  \bar "|."
}

violin = \fixed c' { \global
  a8\mf d'8 |                     % c. 0
  g'4. d'4. |                     % c. 1
  es'4. g'4. |                    % c. 2
  fis'4. a'4. |                   % c. 3
  g'2                             % c. 4
}

pianoDer = \fixed c' { \clef treble \global
  r4 |                            % c. 0
  <bes d'>4. <bes d'>4. |         % c. 1
  <g c'>4. <g c'>4. |             % c. 2
  <a c'>4. <a c'>4. |             % c. 3
  <bes d'>2                       % c. 4
}

pianoIzq = \fixed c { \clef bass \global
  r4 |                            % c. 0
  g,4. g,4. |                     % c. 1
  c4. c4. |                       % c. 2
  d4. d4. |                       % c. 3
  g,2                             % c. 4
}

pianoDin = { s4 | s2.\mf | s2.*2 | s2 }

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
