\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB6 · piano solo · mi menor · 4/4 · negra = 66 · 22 compases
% Plan: plan.toml (misma carpeta).
% ============================================================================

\header {
  title = "SB6"
}

\paper { #(set-paper-size "a4") }

global = {
  \key e \minor
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras ------------------------------------
marcas = {
  \tempo "Andante tranquillo" 4 = 66
  s1 |                            % c. 1    Intro (c. 1)
  \mark \default
  s1*4 |                          % c. 2    a (c. 2–5)
  \mark \default
  s1*4 |                          % c. 6    b (c. 6–9)
  \mark \default
  s1*4 |                          % c. 10   a2 (c. 10–13)
  \mark \default
  s1*4 |                          % c. 14   c (c. 14–17)
  \mark \default
  s1*5 |                          % c. 18   d (c. 18–22)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerIntro = \fixed c' {
  R1 |                                                    % c. 1
}

pianoDerA = \fixed c' {
  b4.(^\markup \italic "dolce cantabile" c'8 e'4. fis'8 |  % c. 2
  g'4 fis'8 dis' e'4.) b8( |                              % c. 3
  fis'4 a'2 g'4) |                                        % c. 4
  <dis' fis'>4( <cis' e'>4 <b dis'>4) r4 |                % c. 5
}

pianoDerB = \fixed c' {
  d'4.( b8 cis'4 d'8 e' |                                 % c. 6
  <fis d'>4. <a fis'>8 <b gis'>4. <gis d'>8 |             % c. 7
  <fis cis'>4. e'8 fis'4 e'4) |                           % c. 8
  dis'4.( e'8 fis'4 e'4) |                                % c. 9
}

pianoDerAdos = \fixed c' {
  <b, b>4.( <c c'>8 <e e'>4. <fis fis'>8 |                % c. 10
  <g g'>4 <fis fis'>8 <a a'> <g g'>4.) <b b'>8( |         % c. 11
  <c' c''>4. <b b'>8 <a a'>4. <g g'>8) |                  % c. 12
  <dis' fis'>4( <cis' e'>4 <b dis'>4) r4 |                % c. 13
}

pianoDerC = \fixed c' {
  g'4.( f'8 e'4. c'8) |                                   % c. 14
  <b d'>4( <d' f'>4 <c' e'>2) |                           % c. 15
  e'8( f' g'4 <a f'>4. <g e'>8) |                         % c. 16
  fis'8( g' a'4 g'4 fis'8 g') |                           % c. 17
}

pianoDerD = \fixed c' {
  <d' fis' b'>4.-> <d' fis' b'>8 <cis' fis' ais'>4.-> <cis' fis' ais'>8 | % c. 18
  <dis' fis' b'>4.( <dis' fis' a'>8 <e' g'>4-> <b e'>4) | % c. 19
  fis'4.( e'8 d'4. cis'8 |                                % c. 20
  cis'4. e'8 d'4 cis'8 ais) |                             % c. 21
  <dis b>2 r2 |                                           % c. 22
}

pianoDer = {
  \clef treble \global
  \pianoDerIntro \pianoDerA \pianoDerB \pianoDerAdos \pianoDerC \pianoDerD
}

% --- Mano izquierda: tresillos de corchea, un acorde por medio compás ---------
pianoIzqIntro = \fixed c {
  \tuplet 3/2 4 { e,8 b, g b c' b e, b, g b c' b } |              % c. 1
}

pianoIzqA = \fixed c {
  \tuplet 3/2 4 { e,8 b, g b c' b e, b, g b c' b } |              % c. 2
  \tuplet 3/2 4 { fis,8 b, a b a b g, e g b c' b } |              % c. 3
  \tuplet 3/2 4 { dis,8 b, fis b fis' b e, b, e b c' b } |        % c. 4
  \tuplet 3/2 4 { b,,8 c, b,, ais,, e g b,, b, fis b, dis fis } | % c. 5
}

pianoIzqB = \fixed c {
  \tuplet 3/2 4 { g,8 d b d' e' d' fis, cis e ais b ais } |       % c. 6
  \tuplet 3/2 4 { b,,8 fis, d fis b d' eis, d' b gis b, gis, } |  % c. 7
  \tuplet 3/2 4 { fis,8 cis ais cis' fis' cis' fis, cis' ais fis cis ais, } | % c. 8
  \tuplet 3/2 4 { b,,8 fis, b, b,, fis a b,, dis g b,, dis fis } | % c. 9
}

pianoIzqAdos = \fixed c {
  \tuplet 3/2 4 { e,8 b, e g a g e, b, e g a g } |                % c. 10
  \tuplet 3/2 4 { fis,8 b, dis a b a g, e g b c' b } |            % c. 11
  \tuplet 3/2 4 { dis,8 a, fis a fis' a e, b, e b c' b } |        % c. 12
  \tuplet 3/2 4 { b,,8 c, b,, ais,, cis g b,, b, fis b, dis fis } | % c. 13
}

pianoIzqC = \fixed c {
  \tuplet 3/2 4 { b,,8 g, d g d' g c, e' c' g e c } |             % c. 14
  \tuplet 3/2 4 { g,,8 d, g, f g d' c, c' g e c g, } |            % c. 15
  \tuplet 3/2 4 { cis,8 a, e g a e' d, f' d' a f d } |            % c. 16
  \tuplet 3/2 4 { dis,8 b, fis a b fis' e, g' e' b g e } |        % c. 17
}

pianoIzqD = \fixed c {
  \tuplet 3/2 4 { fis,,8 fis, b, d fis b fis,, fis, cis fis cis' fis' } | % c. 18
  \tuplet 3/2 4 { b,,8 fis, b, fis b fis e, b, g b c' b } |       % c. 19
  \tuplet 3/2 4 { fis,,8 cis, ais, e fis e fis,, fis, b, d e d } | % c. 20
  \tuplet 3/2 4 { fis,,8 cis, ais, e dis e fis, ais, e fis eis fis } | % c. 21
  \tuplet 3/2 4 { b,,8 fis, dis fis gis fis b,, fis, dis } <b, dis fis>4\fermata | % c. 22
}

pianoIzq = {
  \clef bass \global
  \pianoIzqIntro \pianoIzqA \pianoIzqB \pianoIzqAdos \pianoIzqC \pianoIzqD
}

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s1\p |                          % c. 1
  s1 | s1 | s1 |                  % c. 2–4
  s4\< s4\> s4 s4\! |             % c. 5
  s1\p | s1 | s1 |                % c. 6–8
  s1\< |                          % c. 9
  s1\mf |                         % c. 10
  s1\< |                          % c. 11
  s2\! s2 |                       % c. 12
  s1\> |                          % c. 13
  s1\p\< |                        % c. 14
  s2\> s2\! |                     % c. 15
  s1\mp\< |                       % c. 16
  s1 |                            % c. 17
  s1\f |                          % c. 18
  s2\< s2\! |                     % c. 19
  s1\> |                          % c. 20
  s1 |                            % c. 21
  s1\pp |                         % c. 22
}

% --- Pedal (debajo de la mano izquierda): se cambia con cada acorde ------------
pianoPedal = {
  s2\sustainOn s2\sustainOff\sustainOn |                          % c. 1
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 2
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 3
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 4
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 5
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 6
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 7
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 8
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn | % c. 9
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 10
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 11
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 12
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2\sustainOff\sustainOn | % c. 13
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 14
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 15
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 16
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 17
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 18
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 19
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 20
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |               % c. 21
  s2\sustainOff\sustainOn s4. s8\sustainOff |                     % c. 22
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
