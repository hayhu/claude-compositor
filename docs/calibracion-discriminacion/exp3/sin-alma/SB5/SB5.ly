\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB5 · piano solo · La mayor · 3/4 · negra = 66 · 27 compases
% A (c. 1–10) – B (c. 11–21) – A' abreviada (c. 22–27)
% ============================================================================

\header {
  title = "SB5"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras ------------------------------------
marcas = {
  \time 3/4
  \tempo "Moderato semplice" 4 = 66
  \mark \default
  s2.*10 |                        % c. 1   A (c. 1–10)
  \bar "||"
  \mark \default
  s2.*11 |                        % c. 11  B (c. 11–21)
  \bar "||"
  \mark \default
  s2.*6 |                         % c. 22  A' (c. 22–27)
  \bar "|."
}

% --- Mano derecha ---------------------------------------------------------------
% A1: antecedente (c. 1–4), SC en V7
pianoDerAuno = \fixed c' {
  << { cis'4.(^\markup \italic "dolce cantabile" b8 e'4) } \\ { r4 e2 } >> |       % c. 1
  << { fis'8.( e'16 d'4 cis'4) } \\ { gis8 cis'8 b4 a4 } >> |                       % c. 2
  << { e'4.( cis'8 d'4) } \\ { r4 fis2 } >> |                                       % c. 3
  << { d'4( cis'8. b16 ais8 b8) } \\ { r4 dis4 e4 } >> |                            % c. 4
}

% A2: consecuente, primera mitad (c. 5–6)
pianoDerAdos = \fixed c' {
  << { cis'4.( b16 cis'16 e'4) } \\ { r4 e2 } >> |                                  % c. 5
  << { fis'8.( e'16 d'8. e'16 cis'4) } \\ { gis8 cis'8 b4 a4 } >> |                 % c. 6
}

% A3: desvío a mi mayor y CAP (c. 7–10)
pianoDerAtres = \fixed c' {
  << { cis'4.( b8 dis'4) } \\ { r4 gis4 a4 } >> |                                   % c. 7
  << { e'4.( dis'8 fis'4) } \\ { gis2 a4 } >> |                                     % c. 8
  << { gis'4.(^\markup \italic "espress." e'8 dis'8 e'8) } \\ { gis4 r2 } >> |      % c. 9
  <a cis' dis'~ fis'~>4( <b dis' fis'>4 <b e'>4) |                                  % c. 10
}

% B1: pedal de mi, pregunta y respuesta, dos veces (c. 11–14)
pianoDerBuno = \fixed c' {
  << { b4.(^\markup \italic "tranquillo" a8 gis4) } \\ { e4 <dis fis>4 e4 } >> |   % c. 11
  <fis cis'>8( <e bis> <fis cis'> <e bis> <e b>4) |                                 % c. 12
  << { b4.( a8 gis8. b16) } \\ { e4 <dis fis>4 e4 } >> |                            % c. 13
  <fis cis'>8( <e bis> <fis cis'> <e bis> <e b>4) |                                 % c. 14
}

% B2: secuencia por terceras mayores y clímax en do (c. 15–19)
pianoDerBdos = \fixed c' {
  <bes fes'>8( <aes ees'> <bes fes'> <aes ees'> <aes ees'>4) |                      % c. 15
  <d' aes'>8( <c' g'> <d' aes'> <c' g'> <ees' fis'> <e' g'>) |                      % c. 16
  << { d''4->( aes'8 g'8 fis'8-> g'8) } \\ { <f' aes'>8 e' <d' f'> <c' e'> <c' ees'> e' } >> |   % c. 17
  << { d''4->( f'8 e'8 fis'8-> g'8) } \\ { <f' aes'>8 e' <aes d'> <g c'> <c' ees'> e' } >> |    % c. 18
  <c' f' aes'>8( <c' e' g'> <cis' g' bes'> <d' fis' a'> <b f' aes'> <c' e' g'>) |   % c. 19
}

% B3: si mayor, acordes en apoyatura (c. 20–21)
pianoDerBtres = \fixed c' {
  <ais e' g'>8->( <b dis' fis'>) <ais cis' e'>8->( <b dis'>) <ais e' g'>8->( <b dis' fis'>) |   % c. 20
  <ais cis' e'>8->( <b dis'>) <e ais cis'>8->( <dis b>) <fis ais cis'>8->( <fis b>) |          % c. 21
}

% A4: vuelta del principio, abreviada (c. 22–27)
pianoDerAcuatro = \fixed c' {
  << { cis'4.( b8 e'4) } \\ { r4 e2 } >> |                                          % c. 22
  << { fis'8.( e'16 d'4 cis'4) } \\ { gis8 cis'8 b4 a4 } >> |                       % c. 23
  << { e'4.( cis'8 d'4) } \\ { r4 fis2 } >> |                                       % c. 24
  << { d'4( cis'8. b16 ais8 b8) } \\ { r4 dis4 e4 } >> |                            % c. 25
  << { cis'4.( b16 cis'16 e'4) } \\ { r4 e2 } >> |                                  % c. 26
  << { e'8.( fis'16 d'4 cis'4\fermata) } \\ { gis8 cis'8 b4 <e a>4 } >> |       % c. 27
}

pianoDer = {
  \clef treble \global
  \pianoDerAuno \pianoDerAdos \pianoDerAtres
  \pianoDerBuno \pianoDerBdos \pianoDerBtres
  \pianoDerAcuatro
}

% --- Mano izquierda ---------------------------------------------------------------
pianoIzqAuno = \fixed c {
  r4 <d gis>4 <cis a>4 |                                    % c. 1
  << { e2. } \\ { b,8 a, gis,4 a, } >> |                    % c. 2
  r4 <ais, cis fis>4 <b, d fis>4 |                          % c. 3
  r4 <b, fis a>4 <e gis d'>4 |                              % c. 4
}

pianoIzqAdos = \fixed c {
  r4 <d gis>4 <cis a>4 |                                    % c. 5
  << { e2. } \\ { b,8 a, gis,4 a, } >> |                    % c. 6
}

pianoIzqAtres = \fixed c {
  << { r4 e4 fis8( b8) } \\ { r4 b,4 b,4 } >> |             % c. 7
  << { e2 dis8( fis8) } \\ { b,2 b,4 } >> |                 % c. 8
  <b, e>4 r2 |                                              % c. 9
  << { fis8--( gis-- a4--~ a8 gis8) } \\ { a,4 b,4 e4 } >> |   % c. 10
}

pianoIzqBuno = \fixed c {
  << { r8 fis16( gis a8 c'8~ c'8 b8) } \\ { e,8 e8~ e2 } >> |   % c. 11
  << { e2 a8.( gis16) } \\ { a,8 gis, a, gis, e4 } >> |     % c. 12
  << { r8 fis16( gis a8 c'8~ c'8 b8) } \\ { e,8 e8~ e2 } >> |   % c. 13
  << { e2 a8.( gis16) } \\ { a,8 gis, a, gis, e4 } >> |     % c. 14
}

pianoIzqBdos = \fixed c {
  << { aes2 des'8.( c'16) } \\ { des8 c des c aes4 } >> |     % c. 15
  << { c'2. } \\ { f8 e f e aes c } >> |                    % c. 16
  << { c2. } \\ { f,8 g, f, g, aes, c, } >> |               % c. 17
  << { c2. } \\ { f,8 g, f, g, aes, c, } >> |               % c. 18
  <f, d>8 <c g> <a, a> <d a> <g, g> <c g> |                 % c. 19
}

pianoIzqBtres = \fixed c {
  <fis cis'>8 b, <g cis'> b, <fis cis'> b, |                % c. 20
  <g cis'>8 b, <g cis'> b, <e cis'> <dis fis> |             % c. 21
}

pianoIzqAcuatro = \fixed c {
  r4 <d gis>4 <cis a>4 |                                    % c. 22
  << { e2. } \\ { b,8 a, gis,4 a, } >> |                    % c. 23
  r4 <ais, cis fis>4 <b, d fis>4 |                          % c. 24
  r4 <b, fis a>4 <e gis d'>4 |                              % c. 25
  r4 <d gis>4 <cis a>4 |                                    % c. 26
  << { e2.\fermata } \\ { b,8 a, gis,4 a,4\fermata } >> |   % c. 27
}

pianoIzq = {
  \clef bass \global
  \pianoIzqAuno \pianoIzqAdos \pianoIzqAtres
  \pianoIzqBuno \pianoIzqBdos \pianoIzqBtres
  \pianoIzqAcuatro
}

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s2.\p\< | s2 s4\mp | s2. | s4 s2\> |                      % c. 1–4
  s2.\p\< | s2. |                                           % c. 5–6
  s2.\mf | s2. | s2.\> | s2. |                              % c. 7–10
  s2.\p | s2. | s2. | s2. |                                 % c. 11–14
  s2.\p\< | s2. | s2.\f | s2. | s4\mf s2 |                  % c. 15–19
  s2 s4\> | s2. |                                           % c. 20–21
  s2.\p\< | s2 s4\mp | s2. | s4 s2\> | s2\p s4\< | s4 s4\> s4\pp |   % c. 22–27
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pedalCorcheasA = { s8\sustainOff\sustainOn s8\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn }
pedalCorcheas = { s8\sustainOff\sustainOn s8\sustainOff\sustainOn s8\sustainOff\sustainOn s8\sustainOff\sustainOn s8\sustainOff\sustainOn s8\sustainOff\sustainOn }

pianoPedal = {
  \set Dynamics.pedalSustainStyle = #'mixed
  s4 s4\sustainOn s4\sustainOff\sustainOn |                         % c. 1
  \pedalCorcheasA |                                                % c. 2
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 3
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 4
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 5
  \pedalCorcheasA |                                                % c. 6
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 7
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn |                 % c. 8
  s4\sustainOff\sustainOn s4\sustainOff s4 |                        % c. 9
  s4\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 10
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn |   % c. 11
  s2\sustainOff s4\sustainOn |                                      % c. 12
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn |   % c. 13
  s2\sustainOff s4\sustainOn |                                      % c. 14
  s2\sustainOff s4\sustainOn |                                      % c. 15
  s2\sustainOff s8\sustainOn s8\sustainOff\sustainOn |              % c. 16
  \pedalCorcheas |                                                  % c. 17
  \pedalCorcheas |                                                  % c. 18
  \pedalCorcheas |                                                  % c. 19
  \pedalCorcheas |                                                  % c. 20
  \pedalCorcheas |                                                  % c. 21
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 22
  \pedalCorcheasA |                                                % c. 23
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 24
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 25
  s4\sustainOff s4\sustainOn s4\sustainOff\sustainOn |              % c. 26
  \pedalCorcheasA |                                                % c. 27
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
