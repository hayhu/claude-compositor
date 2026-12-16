\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB2 · danza en 3/4 para piano (primera parte, 18 compases)
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB2/plan.toml
% ============================================================================

\header {
  title = "SB2"
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras ------------------------------------
marcas = {
  \tempo "Tempo di Minuetto" 4 = 120
  \mark \default
  s2.*4 |                         % c. 1   A1 (c. 1–4)
  \mark \default
  s2.*6 |                         % c. 5   A2 (c. 5–10)
  \mark \default
  s2.*4 |                         % c. 11  B1 (c. 11–14)
  \mark \default
  s2.*4 |                         % c. 15  B2 (c. 15–18)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerA = \fixed c' {
  a4-> a'8.( gis'16 e'4) |                        % c. 1
  cis'8.( b16 a4) r4 |                            % c. 2
  cis'8( e' a'4 fis'8 e') |                       % c. 3
  a'8.( fis'16 gis'4) e'8( dis') |                % c. 4
}

pianoDerAii = \fixed c' {
  e'8->( fis' gis' fis' e' d') |                      % c. 5
  gis4( d'8. cis'16 b4) |                         % c. 6
  a4( e'8. d'16 cis'4) |                          % c. 7
  b4->( fis'8 f' fis'4) |                         % c. 8
  fis'8( e' d' cis' b d') |                       % c. 9
  << { e'8.( d'16 b8 cis') } \\ { gis4.( a8) } >> r4 |   % c. 10
}

pianoDerB = \fixed c' {
  gis'2.-- |                                      % c. 11
  b'16( a' gis' fis' e' fis' dis' fis' e' cis' a' fis') |   % c. 12
  gis'2.-- |                                      % c. 13
  b'16( a' gis' fis' e' fis' dis' fis' e' cis' a' fis') |   % c. 14
}

pianoDerBii = \fixed c' {
  e'8( gis'16 b' e'' dis'' e'' b' a' b' cis'' dis'') |      % c. 15
  e''16( dis'' fis'' a'' b''4-> a''16 fis'' dis'' b') |   % c. 16
  << { a'8.( fis'16 gis'4 fis'8 dis') } \\ { cis'4( b a) } >> |  % c. 17
  <gis e'>4 r4 r4 |                               % c. 18
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerAii \pianoDerB \pianoDerBii }

% --- Mano izquierda -------------------------------------------------------------
pianoIzqA = \fixed c {
  <a,, a,>4-> <a, a>8.( <gis, gis>16 <e, e>4) |   % c. 1
  <cis, cis>8.( <b,, b,>16 <a,, a,>4) r4 |        % c. 2
  r2 <a cis'>4-. |                                % c. 3
  <b, dis>4-. <e b>4-. r4 |                       % c. 4
}

pianoIzqAii = \fixed c {
  R2. |                                           % c. 5
  e,8( d gis d gis d) |                           % c. 6
  e,8( cis a cis a cis) |                         % c. 7
  d,8( b, fis b, fis b,) |                        % c. 8
  d,4 <d b>4-. q-. |                              % c. 9
  <d, b,>4.( <a, e>8) r4 |                        % c. 10
}

pianoIzqB = \fixed c {
  e,8( b, e gis e b,) |                           % c. 11
  dis,8-. e,-. fis,-. b,,-. cis,-. dis,-. |       % c. 12
  e,8( b, e gis e b,) |                           % c. 13
  dis,8-. e,-. fis,-. b,,-. cis,-. dis,-. |       % c. 14
}

pianoIzqBii = \fixed c {
  <e, e>4-> r2 |                                  % c. 15
  R2. |                                           % c. 16
  << { a4( e fis) } \\ { a,4 b,2 } >> |       % c. 17
  <e, e>4 r4 r4 |                                 % c. 18
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAii \pianoIzqB \pianoIzqBii }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s2.\f | s2. |                   % c. 1–2
  s2.\p | s2. |                   % c. 3–4
  s2.\p | s2. | s2. |             % c. 5–7
  s2.\f |                         % c. 8
  s2.\p | s2. |                   % c. 9–10
  s2.\f | s2. | s2. | s2. |       % c. 11–14
  s2.\f | s2. |                   % c. 15–16
  s2.\p | s2. |                   % c. 17–18
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pianoPedal = {
  s2.*5 |                                                      % c. 1–5
  s2.\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |   % c. 6–8
  s2.\sustainOff | s2. |                                       % c. 9–10
  s2.\sustainOn | s2.\sustainOff | s2.\sustainOn | s2.\sustainOff |       % c. 11–14
  s2.*4 |                                                      % c. 15–18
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
