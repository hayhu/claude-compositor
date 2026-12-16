\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SA2 · violonchelo y piano
% Plan: docs/calibracion-discriminacion/sin-alma/SA2/plan.toml
% Célula: anacrusa de corchea + salto de 6.ª ascendente a una nota larga que
% flota sobre el cambio de acorde, y dos corcheas que bajan por grados.
% ============================================================================

\header {
  title = "SA2"
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
}

% --- Marcas comunes -----------------------------------------------------------
marcas = {
  \tempo "Andantino" 4. = 50
  s2. |                           % c. 1   Intro
  s2.*8 |                         % c. 2   A1–A2 (c. 2–9)
  \mark \default
  s2.*8 |                         % c. 10  A3–A4 (c. 10–17)
  \bar "||"
  \mark \default
  s2.*8 |                         % c. 18  B1–B2 (c. 18–25)
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
celloIntro = \fixed c {
  \clef tenor
  r4. r4 d'8\p^\markup \italic "dolce" |            % c. 1
}

celloAa = \fixed c {
  bes'4.~( bes'8 a' g') |         % c. 2
  d'8(\< e' g' bes'4\> a'8) |     % c. 3
  bes'4(\p a'16 g' f'4 e'8) |     % c. 4
  fis'4.~ fis'4 d'8 |             % c. 5
}

celloAb = \fixed c {
  bes'4.~( bes'8 a' bes') |       % c. 6
  aes'4(\< f'8 g'4 b'8) |         % c. 7
  c''4.~( c''16\> d'' c''8 a') |   % c. 8
  g'4.~\p g'4 r8 |                % c. 9
}

celloAc = \fixed c {
  \clef bass
  \pizz g,8\p^"pizz." r4 f,8 r4 |                    % c. 10
  e,8 r4 f,8 r8 \clef tenor \arco "cello" f'8^"arco" | % c. 11
  d''4( bes' g') |                % c. 12
  a'4.~ a'4 d'8 |                 % c. 13
}

celloAd = \fixed c {
  bes'4.~( bes'16 a' g' a' bes'8) | % c. 14
  c''8( bes' aes' g'4\> f'8) |    % c. 15
  e'4(\pp ees'8 d'4 c'8) |        % c. 16
  bes4.( b4) b'8\< |              % c. 17
}

celloBa = \fixed c {
  d''4.\mf( c''8 bes' d'') |          % c. 18
  ees''4.( d''4.) |               % c. 19
  d''4( a'8 g'4 c''8) |           % c. 20
  a'4( fis'8 g'4) \clef bass b8\pp |                   % c. 21
}

celloBb = \fixed c {
  d'4.( c'8 bes d') |                % c. 22
  ees'4.( d'4.) |                 % c. 23
  d'4( a8 g4 c'8) |               % c. 24
  a4( fis8 g4) r8 |               % c. 25
}

cello = { \clef bass \global \celloIntro \celloAa \celloAb \celloAc \celloAd \celloBa \celloBb }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerIntro = \fixed c' {
  r8. bes,16 d g r8. bes,16 d bes, |                % c. 1
}

pianoDerAa = \fixed c' {
  r8. bes,16 d bes, r8. bes,16 d bes, |             % c. 2
  r8. bes,16 d bes, r8. d16 f d |                   % c. 3
  r8 <f, bes, d>-. <e, g, c>-. r8 <f, bes, d>-. <e, g, c>-. | % c. 4
  r8. a,16 d a~ a4. |                            % c. 5
}

pianoDerAb = \fixed c' {
  r8. d16 g d r8. bes,16 d bes, |                   % c. 6
  <aes, c>4. <g, d>4. |                             % c. 7
  <bes, e g>4 <bes, ees g>8 <a, d g>4 <a, d fis>8 | % c. 8
  g8. bes,16 d bes, r4 d'8 |                        % c. 9
}

pianoDerAc = \fixed c' {
  bes'4.--~ bes'8 a'( g') |                         % c. 10
  d'8( e' g' <bes bes'>4 <a a'>8) |                 % c. 11
  r8 <f, bes, d>-. <e, g, c>-. r8 <f, bes, d>-. <e, g, c>-. | % c. 12
  r2. |                                             % c. 13
}

pianoDerAd = \fixed c' {
  r8 bes,16 d g d r8 g,16 bes, d bes, |             % c. 14
  r8 c16 f c f r8 b,16 d g d |                      % c. 15
  bes'4( c''8 a'4.) |                                % c. 16
  g'2. |                                            % c. 17
}

pianoDerBa = \fixed c' {
  <b g'>4.-- <ees' g'>4.-- |                         % c. 18
  <a c' f'>4.-- <bes f'>4.-- |                      % c. 19
  <bes g'>4.~ <bes g'>4. |                          % c. 20
  c4( a,8 bes,4.) |                                 % c. 21
}

pianoDerBb = \fixed c' {
  <b g'>4. <ees' g'>4. |                             % c. 22
  <a f'>4. <bes f'>4. |                             % c. 23
  <bes g'>4.~ <bes g'>4. |                          % c. 24
  c'4( a8 bes4) r8 |                                % c. 25
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAa \pianoDerAb \pianoDerAc \pianoDerAd \pianoDerBa \pianoDerBb }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqIntro = \fixed c {
  g,16 d g r8. g,16 d g r8. |                       % c. 1
}

pianoIzqAa = \fixed c {
  g,16 d g r8. f,16 d g r8. |                       % c. 2
  e,16 d g r8. f,16 d f r8. |                       % c. 3
  <bes,, bes,>2. |                                  % c. 4
  d,16 a, d r8. r4. |                               % c. 5
}

pianoIzqAb = \fixed c {
  g,16 d g r8. f,16 d g r8. |                       % c. 6
  ees,16 c f aes c' aes d,16 g, d f g f |           % c. 7
  c,4 g,8 d,4 a,8 |                                 % c. 8
  g,16 d g r8. g,16 d g bes d' bes |                % c. 9
}

pianoIzqAc = \fixed c {
  r16 d g bes d' bes r16 d g bes d' bes |           % c. 10
  r16 d g bes d' bes r16 d f d' f d |               % c. 11
  <bes,, bes,>2. |                                  % c. 12
  d,16 a, d fis a d'~ d'4. |                        % c. 13
}

pianoIzqAd = \fixed c {
  g,16 d r4 f,16 d r4 |                             % c. 14
  ees,16 c r4 d,16 g, r4 |                          % c. 15
  c,4 <g, bes,>8 d,8 <a, g> <a, fis> |              % c. 16
  g,16 d bes, d g d g,16 d b, d g d |               % c. 17
}

pianoIzqBa = \fixed c {
  e,4. ees,4. |                                     % c. 18
  <f,, f,>4. <bes,, bes,>4. |                           % c. 19
  e,4. ees,4. |                                     % c. 20
  d,4. <g,, g,>4. |                            % c. 21
}

pianoIzqBb = \fixed c {
  e,4. ees,4. |                                     % c. 22
  f,4. bes,,4. |                                    % c. 23
  e,4. ees,4. |                                     % c. 24
  d,4. <g,, g,>4 r8 |                          % c. 25
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAa \pianoIzqAb \pianoIzqAc \pianoIzqAd \pianoIzqBa \pianoIzqBb }

% --- Piano: dinámicas ---------------------------------------------------------
pianoDin = {
  s2.\p |                         % c. 1
  s2. | s2. | s2. | s2. |         % c. 2–5
  s2. | s4.\< s4. | s4. s4.\> | s2.\p |             % c. 6–9
  s2. | s2. | s2. | s2. |         % c. 10–13
  s2. | s4. s4.\> | s2.\pp | s4. s4.\< |            % c. 14–17
  s2.\mf | s2. | s2. | s2. |      % c. 18–21
  s2.\pp | s2. | s2. | s2. |      % c. 22–25
}

% --- Piano: pedal -------------------------------------------------------------
pianoPedal = {
  s2.\sustainOn |                                                   % c. 1
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 2
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 3
  s2.\sustainOff |                                                  % c. 4
  s2.\sustainOn |                                                   % c. 5
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 6
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 7
  s2.\sustainOff |                                                  % c. 8
  s4.\sustainOn s4.\sustainOff\sustainOn |                          % c. 9
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 10
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 11
  s2.\sustainOff |                                                  % c. 12
  s2.\sustainOn |                                                   % c. 13
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 14
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 15
  s2.\sustainOff |                                                  % c. 16
  s4.\sustainOn s4.\sustainOff\sustainOn |                          % c. 17
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 18
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 19
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 20
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 21
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 22
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 23
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |               % c. 24
  s4.\sustainOff\sustainOn s4 s8\sustainOff |                       % c. 25
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
