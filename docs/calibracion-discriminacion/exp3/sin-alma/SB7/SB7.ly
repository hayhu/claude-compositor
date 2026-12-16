\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB7 · piano solo
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB7/plan.toml
% Coral íntimo en la bemol mayor, 3/4, anacrusa de un tiempo; período de 16 compases.
% ============================================================================

\header {
  title = "SB7"
}

\paper { #(set-paper-size "a4") }

global = {
  \key aes \major
  \time 3/4
  \partial 4
}

% --- Marcas comunes: tempo y barra final ---------------------------------------
marcas = {
  \partial 4
  \tempo "Allegretto tranquillo" 4 = 92
  s4 |                            % anacrusa (c. 0)
  s2.*16 |                        % c. 1   período (c. 1–16)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
% A1 (anacrusa – c. 4, t. 2): melodía arriba y díada interior en negra + blanca.
pianoDerA = \fixed c' {
  ees4( |                         % anacrusa (c. 0)
  << { \voiceOne
    aes4. g8 ees4 |               % c. 1
    c'2 des'4 |                   % c. 2
    c'8 bes aes4 des'4 |          % c. 3
    c'2) }                        % c. 4
  \new Voice { \voiceTwo
    <aes, c>4 q2 |                % c. 1
    <ees g>4 q2 |                 % c. 2
    <c ees>4 q4 <ees bes>4 |      % c. 3
    <ees aes>4 q4 }               % c. 4
  >> \oneVoice
}

% A2 (c. 4, t. 3 – c. 8, t. 2): la melodía, doblada a la octava con una nota interior.
pianoDerB = \fixed c' {
  ees4( |                                                       % c. 4
  <aes, c aes>4. <g, ees g>8 <aes, c aes> <bes, ees bes> |      % c. 5
  <c g c'>2 <bes, g bes>4 |                                     % c. 6
  <c aes c'>8 <des aes des'> <ees aes ees'>4                    % c. 7
    << { \voiceOne des'4 } \new Voice { \voiceTwo <ees bes>4 } >> \oneVoice |   % c. 7
  <c aes c'>2)                                                  % c. 8
}

% A3 (c. 8, t. 3 – c. 12, t. 2): la frase 1, una octava más aguda.
pianoDerC = \fixed c' {
  ees'4( |                        % c. 8
  << { \voiceOne
    aes'4. g'8 ees'4 |            % c. 9
    c''2 des''4 |                 % c. 10
    c''8 bes' aes'4 des''4 |      % c. 11
    c''2) }                       % c. 12
  \new Voice { \voiceTwo
    <aes c'>4 q2 |                % c. 9
    <ees' g'>4 q2 |               % c. 10
    <c' ees'>4 q4 <ees' bes'>4 |  % c. 11
    <ees' aes'>4 q4 }             % c. 12
  >> \oneVoice
}

% A4 (c. 12, t. 3 – c. 16): subida al V43/vi (c. 14) y cadencia perfecta.
pianoDerD = \fixed c' {
  ees'4( |                        % c. 12
  << { \voiceOne
    aes'4. g'8 aes' bes' |        % c. 13
    g''4. f''8 e''4 |             % c. 14
    f''2 c''8 bes' |              % c. 15
    aes'2) r4 | }                 % c. 16
  \new Voice { \voiceTwo
    <c' ees'>4 q2 |               % c. 13
    <bes' e''>4 <g' bes'~>2 |     % c. 14
    <f' bes'>4 <f' aes'> <des' g'> |  % c. 15
    <c' ees'>2 s4 | }             % c. 16
  >> \oneVoice
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC \pianoDerD }

% --- Mano izquierda: bajo en blanca con puntillo y nota pedal interior ----------
pianoIzqA = \fixed c {
  ees4 |                                          % anacrusa (c. 0)
  << { ees4 ees2 } \\ { aes,2. } >> |             % c. 1
  << { ees4 ees2 } \\ { bes,2. } >> |             % c. 2
  << { ees4 ees2 } \\ { c2 g,4 } >> |             % c. 3
  << { ees4 ees2 } \\ { aes,2 s4 } >> |           % c. 4
}

pianoIzqB = \fixed c {
  << { ees4 ees2 } \\ { aes,2. } >> |             % c. 5
  << { ees4 ees2 } \\ { des2. } >> |              % c. 6
  << { ees4 ees2 } \\ { c2 g,4 } >> |             % c. 7
  << { ees4 ees2 } \\ { aes,2 s4 } >> |           % c. 8
}

pianoIzqC = \fixed c {
  << { ees4 ees2 } \\ { aes,2. } >> |             % c. 9
  << { ees4 ees2 } \\ { bes,2. } >> |             % c. 10
  << { ees4 ees2 } \\ { c2 g,4 } >> |             % c. 11
  << { ees4 ees2 } \\ { aes,2 s4 } >> |           % c. 12
}

pianoIzqD = \fixed c {
  << { ees4 ees2 } \\ { aes,2. } >> |             % c. 13
  << { c4 c2 } \\ { g,2. } >> |                   % c. 14
  << { c4 c4 s4 } \\ { f,2 <ees,, ees,>4 } >> |   % c. 15
  <aes,, aes,>2 r4 |                              % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC \pianoIzqD }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s4\pp_\markup \italic "sempre legato" |   % anacrusa (c. 0)
  s2.*6 |                                   % c. 1–6
  s2\< s4\> |                               % c. 7
  s2.\pp |                                  % c. 8
  s2.*4 |                                   % c. 9–12
  s4 s2\< |                                 % c. 13
  s4\p\> s2 |                               % c. 14
  s2.\pp |                                  % c. 15
  s2. |                                     % c. 16
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pianoPedal = {
  s4 |                                                  % anacrusa (c. 0)
  s2.\sustainOn |                                       % c. 1
  s2.\sustainOff\sustainOn |                            % c. 2
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 3
  s2.\sustainOff\sustainOn |                            % c. 4
  s2.\sustainOff\sustainOn |                            % c. 5
  s2.\sustainOff\sustainOn |                            % c. 6
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 7
  s2.\sustainOff\sustainOn |                            % c. 8
  s2.\sustainOff\sustainOn |                            % c. 9
  s2.\sustainOff\sustainOn |                            % c. 10
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 11
  s2.\sustainOff\sustainOn |                            % c. 12
  s2.\sustainOff\sustainOn |                            % c. 13
  s2.\sustainOff\sustainOn |                            % c. 14
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 15
  s2\sustainOff\sustainOn s4\sustainOff |               % c. 16
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = \new PianoStaff = "piano" \with {
  instrumentName = "Piano"
} <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer >>
  \new Dynamics = "piano-din" \pianoDin
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  \new Dynamics = "piano-pedal" \pianoPedal
>>

% En el audio, las dinámicas y el pedal se aplican a las dos manos.
audio = <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
