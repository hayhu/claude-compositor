\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB1 · piano solo · la menor, 2/4, negra = 40
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB1/plan.toml
% Forma: a (c. 0–4) – a' (c. 5–8) | b (c. 9–12) – a (c. 13–16) – a' (c. 17–20)
% ============================================================================

\header {
  title = "SB1"
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 2/4
  \partial 8
}

% --- Marcas comunes: tempo, ensayo, barras -------------------------------------
marcas = {
  \time 2/4 \partial 8
  \tempo "Lento" 4 = 40
  s8 |                            % c. 0   anacrusa
  s2*4 |                          % c. 1   a (c. 1–4)
  s2*4 |                          % c. 5   a' (c. 5–8)
  \mark \default
  s2 |                            % c. 9   b (c. 9–12)
  s4 s4^\markup \italic "poco rit." |   % c. 10
  s2^\markup \italic "meno mosso" |     % c. 11
  s4. s8^\markup \italic "a tempo" |    % c. 12
  \mark \default
  s2*4 |                          % c. 13  a (c. 13–16)
  s2*4                            % c. 17  a' (c. 17–20)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerA = \fixed c' {
  a8 | <a f'>16( <c' e'> <b d'>8-_ <a c'>4) |       % c. 1 (y la anacrusa, c. 0)
  <e a>8-_( <g b>16 <b d'> <c' e'>4) |              % c. 2
  <e' g'>4( <b f'>8 <b e'>16 <a d'>) |          % c. 3
  c'8( b4) a8 |                                     % c. 4
}

pianoDerAprima = \fixed c' {
  <a f'>16( <c' e'> <b d'>8-_ <a c'>4) |            % c. 5
  <e a>8-_( <g b>16 <b d'> <c' e'>8. f'16) |         % c. 6
  <e' g'>4( <b f'>8 <b e'>16 <a d'>) |          % c. 7
  <gis b>8( <gis c'>16 <gis b> a8) <e gis>8-_ |     % c. 8
}

pianoDerB = \fixed c' {
  << { b8.( c'16 d'8 e'8) } \\ { e8-_( e-_ <e gis>-_ <f gis>-_) } >> |   % c. 9
  << { e'16( d' c'8 b4) } \\ { <e a>8-_( e-_ e-_ <e gis>-_) } >> |             % c. 10
  << { b8.( c'16 f'4--) } \\ { e8-_( e-_ gis-_ <f a>-_) } >> |        % c. 11
  <gis e'>4. a8 |                                                        % c. 12
}

pianoDerAvuelta = \fixed c' {
  <a f'>16( <c' e'> <b d'>8-_ <a c'>4) |            % c. 13
  <e a>8-_( <g b>16 <b d'> <c' e'>4) |              % c. 14
  <e' g'>4( <b f'>8 <b e'>16 <a d'>) |          % c. 15
  c'8( b4) a8 |                                     % c. 16
}

pianoDerAvueltaPrima = \fixed c' {
  <a f'>16( <c' e'> <b d'>8-_ <a c'>4) |            % c. 17
  <e a>8-_( <g b>16 <b d'> <c' e'>8. f'16) |         % c. 18
  <e' g'>4( <b f'>8 <b e'>16 <a d'>) |          % c. 19
  <gis b>8( <gis c'>16 <gis b> <e a>4) |            % c. 20
}

pianoDer = {
  \clef treble \global
  \pianoDerA \pianoDerAprima \pianoDerB \pianoDerAvuelta \pianoDerAvueltaPrima
}

% --- Mano izquierda -------------------------------------------------------------
pianoIzqA = \fixed c {
  r8 | <a c'>8-_( <e gis>-_ <a e'>-_) r8 |          % c. 1 (y la anacrusa, c. 0)
  <a c'>8-_( g-_ <c' g'>-_) r8 |                    % c. 2
  << { e'8( g'~ g' f') } \\ { c'4 d' } >> |         % c. 3
  <e gis>2 |                                        % c. 4
}

pianoIzqAprima = \fixed c {
  <a c'>8-_( <e gis>-_ <a e'>-_) r8 |               % c. 5
  <a c'>8-_( g-_ <c' g'>-_) r8 |                    % c. 6
  << { e'8( g'~ g' f') } \\ { c'4 d' } >> |         % c. 7
  <e e'>8( <e e'>16 <e d'> <a c'>8) e16( fis) |     % c. 8
}

pianoIzqB = \fixed c {
  <gis b>8-_( a-_ b-_ d'-_) |                       % c. 9
  c'8-_( a-_ gis-_) e16( fis) |                     % c. 10
  <gis b>8-_( a-_ <b d'>-_) c'16( d') |             % c. 11
  e'4 e'16( d' c' b) |                              % c. 12
}

pianoIzqAvuelta = \fixed c {
  a8-_( <e gis>-_ <a e'>-_) r8 |                    % c. 13
  <a c'>8-_( g-_ <c' g'>-_) r8 |                    % c. 14
  << { e'8( g'~ g' f') } \\ { c'4 d' } >> |         % c. 15
  <e gis>2 |                                        % c. 16
}

pianoIzqAvueltaPrima = \fixed c {
  <a c'>8-_( <e gis>-_ <a e'>-_) r8 |               % c. 17
  <a c'>8-_( g-_ <c' g'>-_) r8 |                    % c. 18
  << { e'8( g'~ g' f') } \\ { c'4 d' } >> |         % c. 19
  <e e'>8( <e e'>16 <e d'> <a c'>4) |               % c. 20
}

pianoIzq = {
  \clef bass \global
  \pianoIzqA \pianoIzqAprima \pianoIzqB \pianoIzqAvuelta \pianoIzqAvueltaPrima
}

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s8\p |                          % c. 0
  s2 |                            % c. 1
  s4 s4\< |                       % c. 2
  s4\! s4\> |                     % c. 3
  s2\! |                          % c. 4
  s2 |                            % c. 5
  s4 s4\< |                       % c. 6
  s4\! s4\> |                     % c. 7
  s4. s8\p |                      % c. 8
  s2 |                            % c. 9
  s2 |                            % c. 10
  s4.\< s8\mp |                   % c. 11
  s4.\> s8\p |                    % c. 12
  s2 |                            % c. 13
  s4 s4\< |                       % c. 14
  s4\! s4\> |                     % c. 15
  s2\! |                          % c. 16
  s2 |                            % c. 17
  s4 s4\< |                       % c. 18
  s4\! s4\> |                     % c. 19
  s4 s4\pp                        % c. 20
}

% --- Pedal (debajo de la mano izquierda): coral casi seco; solo en las notas tenidas
pianoPedal = {
  s8 |                            % c. 0
  s2*3 |                          % c. 1–3
  s4.\sustainOn s8\sustainOff |   % c. 4
  s2*7 |                          % c. 5–11
  s4\sustainOn s4\sustainOff |    % c. 12
  s2*3 |                          % c. 13–15
  s4.\sustainOn s8\sustainOff |   % c. 16
  s2*3 |                          % c. 17–19
  s4 s4\sustainOn                 % c. 20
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
