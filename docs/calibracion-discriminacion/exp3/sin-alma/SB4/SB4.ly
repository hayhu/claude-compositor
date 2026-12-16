\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB4 · violín y piano (bajo continuo realizado)
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB4/plan.toml
% ============================================================================

\header {
  title = "SB4"
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 3/2
}

% --- Marcas comunes: tempo, ensayo, barras -----------------------------------
marcas = {
  \time 3/2
  \tempo "Largo" 4 = 54
  \mark \default
  s1.*4 |                         % c. 1   A1 (c. 1–4)
  \mark \default
  s1.*4 |                         % c. 5   A2 (c. 5–8)
  \bar "||"
  \mark \default
  s1.*2 |                         % c. 9   B1 (c. 9–10)
  \mark \default
  s1.*2 |                         % c. 11  B2 (c. 11–12)
  \mark \default
  s1.*2 |                         % c. 13  B3 (c. 13–14)
  \mark \default
  s1.*2 |                         % c. 15  B4 (c. 15–16)
  \mark \default
  s1.*3 |                         % c. 17  C1 (c. 17–19)
  \mark \default
  s1.*3 |                         % c. 20  C2 (c. 20–22)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinAuno = \fixed c' {
  d'2.\f( cis'4) d'4( bes'4) |                % c. 1
  f'4( e'4) a'4.( g'8) bes'4( a'4) |                 % c. 2
  g'4( f'4) e'4.( g'8) a'8( g'8 e'4) |      % c. 3
  f'2.\>( e'4) r4 a'4\mp |                    % c. 4
}

violinAdos = \fixed c' {
  c''4\f( ees''4.\> d''8) bes'4( a'4 c''4\mf) |   % c. 5
  bes'8( a'8 g'4) d''2\<( cis''2\f) |         % c. 6
  d''4.\p( c''8) bes'4( g'4) e'4\>( d'4) |    % c. 7
  cis'2\pp( e'1) |                                 % c. 8
}

violinBuno = \fixed c' {
  a2.\p( gis4\<) a4.( f'8) |                  % c. 9
  g'4.( f'8) e'4( cis'4) d'2\mf |             % c. 10
}

violinBdos = \fixed c' {
  e'4\mf( g'4) a'4.( c''8) bes'4( a'4) | % c. 11
  g'2.( f'8 e'8) ees'2\p |                    % c. 12
}

violinBtres = \fixed c' {
  d'4\mf( fis'8 g'8) d''4.\<( bes'8) a'4\>( c''4\!) |   % c. 13
  bes'4\<( a'4) g'4.\>( d'8\!) bes'8( g'8) e'4 |          % c. 14
}

violinBcuatro = \fixed c' {
  c'4\mp( e'8 f'8) c''4.\<( a'8) g'4\>( bes'4\!) |      % c. 15
  a'4( g'4) f'4.( c'8) f'8\<( a'8 c''8 d''8) |          % c. 16
}

violinCuno = \fixed c' {
  ees''2\f( d''4 c''4 d''4 cis''4) |       % c. 17
  d''4( a'8 bes'8) a'4( g'4) a'4( c''4) |     % c. 18
  bes'2( a'4) g'4\<( f'4 d''4) |              % c. 19
}

violinCdos = \fixed c' {
  cis''2.\f( a'4) bes'2 |                     % c. 20
  a'4^\markup \italic "poco rit."( f'4) <d a e'>2\>~ e'2 |   % c. 21
  d'1.\mf\fermata |                           % c. 22
}

violin = { \global \violinAuno \violinAdos \violinBuno \violinBdos
           \violinBtres \violinBcuatro \violinCuno \violinCdos }

% --- Piano: mano derecha (dos voces) ------------------------------------------
mdArribaAuno = \fixed c' {
  a2. a2 d'4 |                                % c. 1
  cis'2 d'1 |                         % c. 2
  cis'4 d'4 bes2 a2 |                         % c. 3
  g4 a4 f4 a4 c'4 ees'4~ |                     % c. 4
}
mdAbajoAuno = \fixed c' {
  f2. g4 f4 e4 |                              % c. 1
  a2 a4 bes4 f2 |                               % c. 2
  a4 bes4 g2 e2 |                               % c. 3
  e4 f4 d4 f4 fis4 <fis c'~>4 |                     % c. 4
}

mdArribaAdos = \fixed c' {
  ees'2 c'4 d'2. |                          % c. 5
  d'2. bes4 g2 |                              % c. 6
  f2. e2. |                                   % c. 7
  e1. |                                       % c. 8
}
mdAbajoAdos = \fixed c' {
  <g c'>4 <g bes>4 a4 bes4 fis4 a4 |          % c. 5
  g4 bes4 g2 e2 |                                  % c. 6
  d1 b,2 |                                    % c. 7
  a,1. |                                      % c. 8
}

mdArribaBuno = \fixed c' {
  e1 g4 f4 |                                  % c. 9
  a1 f2 |                                  % c. 10
}
mdAbajoBuno = \fixed c' {
  cis2. b,4 a,4 a,4 |                         % c. 9
  cis2 g4 f8( e8) d2 |                        % c. 10
}

mdArribaBdos = \fixed c' {
  bes2 a2 e4 f4 |                             % c. 11
  e2. f4 a4 g4 |                                 % c. 12
}
mdAbajoBdos = \fixed c' {
  c1. |                                       % c. 11
  c1.~ |                                      % c. 12
}

mdArribaBtres = \fixed c' {
  fis4 a4 g2 a4 a4 |                            % c. 13
  d'4 c'4 bes2 r4 c'4 |                       % c. 14
}
mdAbajoBtres = \fixed c' {
  c4 d4 d2 d4 fis4 |                          % c. 13
  g4 fis4 g2 r4 g4 |                          % c. 14
}

mdArribaBcuatro = \fixed c' {
  bes4 c'4 a2 c'4 g4 |                         % c. 15
  a4 bes4 a2 r4 ees'4~ |                      % c. 16
}
mdAbajoBcuatro = \fixed c' {
  e4 g4 f2 g4 e4 |                            % c. 15
  f4 e4 f2 r4 a4 |                            % c. 16
}

mdArribaCuno = \fixed c' {
  ees'4 c'4 bes4 c'4 bes2 |                        % c. 17
  a4 g4 f4 g4 f4 a4 |                         % c. 18
  bes4 g4 a2. bes4 |                          % c. 19
}
mdAbajoCuno = \fixed c' {
  bes4 fis4 g4 fis4 g2 |                      % c. 17
  f4 e4 d4 cis4 d2 |                          % c. 18
  d4 cis4 d4 e4 d4 e4 |                       % c. 19
}

mdArribaCdos = \fixed c' {
  g2. g2 a8( g8) |                            % c. 20
  f4 d4~ d2 cis2 |                               % c. 21
  <a, d>1. |                                  % c. 22
}
mdAbajoCdos = \fixed c' {
  e2. e2 f8( e8) |                            % c. 20
  d4 b,4 a,2 g,2 |                    % c. 21
  f,1. |                                  % c. 22
}

pianoDer = { \clef treble \global
  <<
    \new Voice = "md-arriba" { \voiceOne
      \mdArribaAuno \mdArribaAdos \mdArribaBuno \mdArribaBdos
      \mdArribaBtres \mdArribaBcuatro \mdArribaCuno \mdArribaCdos }
    \new Voice = "md-abajo" { \voiceTwo
      \mdAbajoAuno \mdAbajoAdos \mdAbajoBuno \mdAbajoBdos
      \mdAbajoBtres \mdAbajoBcuatro \mdAbajoCuno \mdAbajoCdos }
  >>
}

% --- Piano: mano izquierda (bajo continuo) ------------------------------------
pianoIzqAuno = \fixed c {
  d2. e4 f4 g4 |                              % c. 1
  a4 g4 f4 e4 f4 d4 |                         % c. 2
  e4 d4 cis2. cis4 |                          % c. 3
  d1. |                                       % c. 4
}

pianoIzqAdos = \fixed c {
  a4 g4 fis4 g8 a8 d4 e8 fis8 |               % c. 5
  g4 d4 bes,4 g,4 r4 a,4 |                    % c. 6
  bes,4 a,4 g,2 gis,2 |                       % c. 7
  a,4 e4 cis4 a,4 a4 a,4 |                    % c. 8
}

pianoIzqBuno = \fixed c {
  a,2. b,4 cis4 d4 |                          % c. 9
  e4 d4 cis4 a,4 d2 |                         % c. 10
}

pianoIzqBdos = \fixed c {
  g4 e4 f4 a4 g4 f4 |                         % c. 11
  c2 c,2 c2 |                                 % c. 12
}

pianoIzqBtres = \fixed c {
  d4 c4 bes,4 g,4 fis4 d4 |                   % c. 13
  g,4 a,4 bes,4 g,4 r4 bes,4 |                % c. 14
}

pianoIzqBcuatro = \fixed c {
  c4 bes,4 a,4 f,4 e4 c4 |                    % c. 15
  f,4 g,4 a,4 f,4 r4 f4 |                     % c. 16
}

pianoIzqCuno = \fixed c {
  g4 a4 bes4 a4 g4 e4 |                       % c. 17
  f4 cis4 d4 e4 f4 fis4 |                     % c. 18
  g4 e4 f4 cis4 d4 g4 |                       % c. 19
}

pianoIzqCdos = \fixed c {
  a2. cis2. |                                 % c. 20
  d4 gis,4 a,1 |                              % c. 21
  <d, d>1.\fermata |                          % c. 22
}

pianoIzq = { \clef bass \global \pianoIzqAuno \pianoIzqAdos \pianoIzqBuno
             \pianoIzqBdos \pianoIzqBtres \pianoIzqBcuatro \pianoIzqCuno \pianoIzqCdos }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1.\f | s1. | s1. |                         % c. 1–3
  s2.\> s2.\mp |                              % c. 4
  s4\f s2\> s2.\mf |                          % c. 5
  s2\< s2 s2\f |                              % c. 6
  s4\p s2 s2\> s4 |                           % c. 7
  s1.\pp |                                    % c. 8
  s2.\p s2.\< |                               % c. 9
  s1 s2\mf |                                  % c. 10
  s1.\mf |                                    % c. 11
  s1 s2\p |                                   % c. 12
  s4\mf s2\< s4\> s2\! |                      % c. 13
  s4\< s4 s4\> s4\! s2 |                      % c. 14
  s4\mp s2\< s4\> s2\! |                      % c. 15
  s1 s4 s4\< |                                % c. 16
  s1.\f | s1. |                               % c. 17–18
  s2. s2.\< |                                 % c. 19
  s1.\f |                                     % c. 20
  s2 s2\> s2 |                                % c. 21
  s1.\mf |                                    % c. 22
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s1.*7 |                                     % c. 1–7
  s1.\sustainOn |                             % c. 8
  s1.\sustainOff | s1. | s1. |                % c. 9–11
  s1\sustainOn s2\sustainOff\sustainOn |      % c. 12
  s1.\sustainOff |                            % c. 13
  s1.*8 |                                     % c. 14–21
  s1.\sustainOn |                             % c. 22
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
