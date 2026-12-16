\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB9 · piano solo · sol menor, 6/8, negra con puntillo = 54
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB9/plan.toml
% Intro (c. 1–6) · A1 (c. 7–11) · A2 (c. 12–14) · A3 (c. 15–17, re menor)
% ============================================================================

\header {
  title = "SB9"
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
}

% --- Marcas comunes ------------------------------------------------------------
marcas = {
  \tempo "Andante sostenuto" 4. = 54
  \mark \default
  s2.*6 |                         % c. 1   Intro (c. 1–6)
  \mark \default
  s2.*5 |                         % c. 7   A1 (c. 7–11)
  \mark \default
  s2.*3 |                         % c. 12  A2 (c. 12–14)
  \mark \default
  s2.*3 |                         % c. 15  A3 (c. 15–17)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerIntro = \fixed c' {
  R2. |                                           % c. 1
  R2. |                                           % c. 2
  d'4.( bes4 a8 |                                 % c. 3
  bes4 c'8 ees'4. |                                     % c. 4
  d'4. bes4.) |                                   % c. 5
  R2. |                                           % c. 6
}

pianoDerAuno = \fixed c' {
  r4. r4 fis8(^\markup \italic "cantabile" |      % c. 7
  <c' ees'>4 <a d'>8 <a c'>4.) |                % c. 8
  <g bes>4.( <bes d'>8 <a c'> <g bes> |                 % c. 9
  <ees c'>4 <g ees'>8 <f d'>4 <ees c'>8 |         % c. 10
  <g bes>4. g4) fis8 |                            % c. 11
}

pianoDerAdos = \fixed c' {
  <c' ees'>4( <a d'>8 <a c'>4.) |               % c. 12
  <g bes>4.( <bes d'>4 <a c'>8 |                  % c. 13
  d'8 cis' d' e'4 f'8) |                          % c. 14
}

pianoDerAtres = \fixed c' {
  g'4.( f'4 e'8 |                                 % c. 15
  <bes d'>4. <a d' f'>8 <g e'>4 |                 % c. 16
  <f d'>4.) r4. |                                 % c. 17
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAuno \pianoDerAdos \pianoDerAtres }

% --- Mano izquierda: balanceo (bajo tenido + díada + nota interior) -----------
pianoIzqIntro = \fixed c {
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { g,4. g,4. } >> |             % c. 1
  << { s8 <bes d'>( g) s8 <c' ees'>( a) } \\ { g,4. g,4. } >> |            % c. 2
  << { s8 <bes d'>( g) s8 <c' f'>( c) } \\ { <g,, g,>4. <f,, f,>4. } >> |   % c. 3
  << { s8 <bes d'>( f) s8 <c' ees'>( g) } \\ { <bes,, bes,>4. <c, c>4. } >> | % c. 4
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { d,4. d,4. } >> |             % c. 5
  << { s8 <a c'>( d) s8 <a c'>( d) } \\ { d,4. d,4. } >> |                 % c. 6
}

pianoIzqAuno = \fixed c {
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { g,4. g,4. } >> |             % c. 7
  << { s8 <a c'>( d) s8 <fis c'>( a) } \\ { g,4. g,4. } >> |             % c. 8
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { g,4. g,4. } >> |             % c. 9
  << { s8 <g c'>( ees) s8 <g c'>( ees) } \\ { g,4. g,4. } >> |             % c. 10
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { g,4. g,4. } >> |             % c. 11
}

pianoIzqAdos = \fixed c {
  << { s8 <a c'>( d) s8 <fis c'>( a) } \\ { g,4. g,4. } >> |             % c. 12
  << { s8 <bes d'>( g) s8 <bes d'>( g) } \\ { g,4. g,4. } >> |             % c. 13
  << { s8 <bes d'>( g) s8 <cis' e'>( bes) } \\ { g,4. g,4. } >> |          % c. 14
}

pianoIzqAtres = \fixed c {
  << { s8 <a d'>( f) s8 <a d'>( f) } \\ { <f,, f,>4. f,4. } >> |           % c. 15
  << { s8 <bes d'>( g) s8 cis'4 } \\ { g,4. a,4. } >> |                 % c. 16
  << { s8 <a d'>( f) s4. } \\ { d,2. } >> |                                % c. 17
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAuno \pianoIzqAdos \pianoIzqAtres }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s2.\p | s2. |                                   % c. 1–2
  s4.\< s4\sfz\> s8 | s2.\p | s2. | s2. |         % c. 3–6
  s2.\p | s2. | s2. | s2. | s2. |                 % c. 7–11
  s2.\p | s2. | s2.\< |                           % c. 12–14
  s4.\sfz\> s4. | s4.\mf s4.\p_\markup \italic "subito" | s2. |   % c. 15–17
}

% --- Pedal (cambio en cada armonía) -------------------------------------------
pianoPedal = {
  s2.\sustainOn |                                                  % c. 1
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |              % c. 2
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |              % c. 3
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |              % c. 4
  s2.\sustainOff\sustainOn |                                       % c. 5
  s2.\sustainOff\sustainOn |                                       % c. 6
  s2.\sustainOff\sustainOn |                                       % c. 7
  s2.\sustainOff\sustainOn |                                       % c. 8
  s2.\sustainOff\sustainOn |                                       % c. 9
  s2.\sustainOff\sustainOn |                                       % c. 10
  s2.\sustainOff\sustainOn |                                       % c. 11
  s2.\sustainOff\sustainOn |                                       % c. 12
  s2.\sustainOff\sustainOn |                                       % c. 13
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |              % c. 14
  s2.\sustainOff\sustainOn |                                       % c. 15
  s4.\sustainOff\sustainOn s8\sustainOff\sustainOn s4\sustainOff\sustainOn | % c. 16
  s4.\sustainOff\sustainOn s4 s8\sustainOff |                      % c. 17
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
