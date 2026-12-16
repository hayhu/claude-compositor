\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Romanza «El eco que responde distinto», para violonchelo y piano (examen, lento-chelo, m28)
% Plan: plan.toml · Particella elegida: particella-a.ly
% Secciones: Intro 1 · A 2–17 · B 18–25 · RT 26–28 · A′ 29–38 (clímax c. 35) · Coda 39–43
% ============================================================================

\header {
  title = "Romanza"
  subtitle = "«El eco que responde distinto»"
  instrument = "para violonchelo y piano"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

% --- Marcas comunes ------------------------------------------------------------
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2.*1 |                                             % c. 1    Intro
  \mark \default
  s2.*16 |                                            % c. 2    A (c. 2–17)
  \bar "||"
  \mark \default
  s2.*8 |                                             % c. 18   B (c. 18–25)
  s2.*2 |                                             % c. 26   RT (c. 26–28)
  s4.^\markup \italic "poco rit." \tempoOculto 68 s8 \tempoOculto 62 s4 |  % c. 28
  \bar "||"
  \mark \default
  \tempoOculto 75 s2.^\markup \italic "a tempo" |      % c. 29   A′ (c. 29–38)
  s2.*5 |                                             % c. 30
  \tempoOculto 70 s2. |                               % c. 35   clímax (allargando)
  \tempoOculto 72 s2. |                               % c. 36
  s4. \tempoOculto 66 s4. |                           % c. 37
  \tempoOculto 75 s2. |                               % c. 38
  \mark \default
  s2.*3 |                                             % c. 39   Coda (c. 39–43)
  s4.^\markup \italic "rit." \tempoOculto 66 s8 \tempoOculto 58 s4 |  % c. 42
  \tempoOculto 50 s2.\fermata |                       % c. 43
  \bar "|."
}

% --- Violonchelo ----------------------------------------------------------------
celloIntro = \fixed c {
  R2. |                                % c. 1
}

celloA = \fixed c {
  a4\p^\markup \italic "dolce" ( a8 a4 f'8 |      % c. 2
  e'4. d'4.) |                         % c. 3
  bes4( bes8 bes4 g'8 |                % c. 4
  f'4. e'4.) |                         % c. 5
  a4\<( a8 a4 a'8 |                    % c. 6
  gis'8\mf a'4 bes'4 a'8 |             % c. 7
  g'4.\> f'8 e'4 |                      % c. 8
  cis'4.\p e'4.) |                    % c. 9
  a4\mp( a8 a4 f'8 |                   % c. 10
  e'4. d'4.) |                         % c. 11
  bes4( bes8 bes4 g'8 |                % c. 12
  f'4. e'4.) |                         % c. 13
  a4\<( a8 a4 a'8 |                    % c. 14
  gis'8\mf a'4 bes'4 a'8 |             % c. 15
  g'4.\> e'4. |                     % c. 16
  f'2.\p) |                            % c. 17
}

celloB = \fixed c {
  a4.(\mp bes8 a g) |                             % c. 18
  c'4( c'8 c'4 a'8) |                  % c. 19
  f'4.(\< e'8 d' e') |                             % c. 20
  d'4.( e'4.\mf) |                     % c. 21
  f'4.(\mp e'4 f'8) |                   % c. 22
  f'4(\< f'8 f'4 d'8) |               % c. 23
  d'4.\mf( bes4.\>) |                   % c. 24
  a2.\p |                              % c. 25
}

celloRT = \fixed c {
  a8\p\<( a a a4 f'8 |                  % c. 26
  b8 b b b4 gis'8\mf) |                 % c. 27
  a'4.\>( e'4.) |                    % c. 28
}

celloAp = \fixed c {
  a4\mf( a8 a4 f'8 |                   % c. 29
  e'4. d'4.) |                         % c. 30
  bes4( bes8 bes4 g'8 |                % c. 31
  f'4. e'4.) |                         % c. 32
  a4\<( a8 a4 a'8 |                    % c. 33
  \clef tenor
  gis'8 a'4 bes'4 c''8 |               % c. 34
  cis''8\ff d''4~ d''4.) |              % c. 35
  d''4.\>( cis''4.) |                   % c. 36
  a'4.( f'4 e'8) |                      % c. 37
  \clef bass
  d'2.\p |                             % c. 38
}

celloCoda = \fixed c {
  a4.\p~( a4 f'8 |                      % c. 39
  e'4. d'4.) |                         % c. 40
  d'4.( a4 d'8) |                       % c. 41
  g'4.(\> fis'8 f' e') |                % c. 42
  d'2.\pp |                            % c. 43
}

cello = { \clef bass \global \celloIntro \celloA \celloB \celloRT \celloAp \celloCoda }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerIntro = \fixed c' {
  a2. |                                % c. 1
}

pianoDerA = \fixed c' {
  f'4.( e'4 d'8) |                      % c. 2
  a'4( a'8 bes'4 d'8) |                 % c. 3
  d'4.( c'4 bes8) |                     % c. 4
  a4( a8 a4 e'8) |                      % c. 5
  f'4.( e'4 d'8) |                      % c. 6
  d'4.( g'4 f'8) |                      % c. 7
  d'4( c'8 cis'4.) |                    % c. 8
  e'4( f'8 e'4 a8) |                    % c. 9
  <d' f'>4.( <a d'>4 <f a>8) |          % c. 10
  <e' a'>4( <e' g'>8 <f' a'>4 <d' bes'>8) |% c. 11
  <bes d'>4.( <g bes>4 <bes d'>8) |     % c. 12
  a4.( <cis' g'>4 <cis' e'>8) |         % c. 13
  <f' a'>4.( <d' f'>4 <a d'>8) |        % c. 14
  <d' f'>4.( <d' g'>4 <d' f'>8) |       % c. 15
  <bes d'>4( <bes c'>8 <a cis'>4 <a e'>8) |% c. 16
  a4( bes8 a4 c'8) |                    % c. 17
}

pianoDerB = \fixed c' {
  a'4(^\markup \italic "cantando" a'8 a'4 c'8 |% c. 18
  <c' a'>4. <c' g'>4 <c' a'>8) |        % c. 19
  cis''8( d''4 c''4 a'8 |               % c. 20
  <d' bes'>4. a'8 g'4) |           % c. 21
  a'4.( bes'8 a' c' |                   % c. 22
  c''8 d''4 c''4 bes'8 |                % c. 23
  <d' a'>4 <d' bes'>8 <e' g'>4. |                     % c. 24
  <a f'>4. <f c'>4.) |                  % c. 25
}

pianoDerRT = \fixed c' {
  a4( gis8 a4 bes8 |                    % c. 26
  b4. a4 b8 |                           % c. 27
  cis'4 b8 cis'4.) |                    % c. 28
}

pianoDerAp = \fixed c' {
  <a d'>4. d'4( d'8 |                   % c. 29
  e'4 g'8 a'4 f'8) |                    % c. 30
  g'4.( e'4 d'8) |                      % c. 31
  d'4.( cis'4 e'8) |                    % c. 32
  <a d'>4. f'4( f'8 |                   % c. 33
  <d' f'>4. <d' bes'>4.) |                % c. 34
  <bes f' gis'>2. |                     % c. 35
  <f' a'>4.( <e' a'>4.) |               % c. 36
  <e' g'>4.( <cis' g'>4.) |             % c. 37
  <d' f'>2. |                           % c. 38
}

pianoDerCoda = \fixed c' {
  f'4.( e'4 d'8) |                      % c. 39
  g'4.( bes'4 a'8) |                    % c. 40
  a4( a8 a4 fis'8) |                    % c. 41
  <bes g'>4.( <bes d'>4.) |               % c. 42
  <a d' f'>2. |                         % c. 43
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerB \pianoDerRT \pianoDerAp \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqIntro = \fixed c {
  d,8 a, f d, a, f |                    % c. 1
}

pianoIzqA = \fixed c {
  d,8 a, f d, a, f |                    % c. 2
  c,8 a, e bes,, f, d |                 % c. 3
  g,,8 d, bes, g,, d, bes, |            % c. 4
  a,,8 a, a a,, g, cis |                % c. 5
  d,8 a, f d, a, f |                    % c. 6
  f,8 a, d f, a, d |                    % c. 7
  bes,,8 g, d a,, e, a, |               % c. 8
  a,,8 e, a, a,, e, a, |                % c. 9
  d,8 a, f d, a, f |                    % c. 10
  c,8 a, e bes,, f, d |                 % c. 11
  g,,8 d, bes, g,, d, bes, |            % c. 12
  a,,8 a, a a,, e, a, |                 % c. 13
  f,8 a, d f, a, d |                    % c. 14
  d,8 a, f d, a, f |                    % c. 15
  bes,,8 d g a,, e, a, |                % c. 16
  d,8 a, f d, a, f |                    % c. 17
}

pianoIzqB = \fixed c {
  f,8 <c f>4 f,8 <c f>4 |               % c. 18
  a,8 <c f>4 a,8 <c f>4 |               % c. 19
  d,8 <a, f>4 d,8 <a, f>4 |             % c. 20
  bes,,8 <f, d>4 c,8 <g, bes,>4 |       % c. 21
  a,8 <c f>4 a,8 <c f>4 |               % c. 22
  bes,,8 <f, d>4 bes,,8 <f, d>4 |       % c. 23
  bes,,8 <f, d>4 c,8 <g, c>4 |          % c. 24
  <f, c f>2. |                          % c. 25
}

pianoIzqRT = \fixed c {
  a,,8 a, d f d a, |                    % c. 26
  a,,8 d f a,, d f |                    % c. 27
  a,,8 e, g a,, e, g |                  % c. 28
}

pianoIzqAp = \fixed c {
  <d, d>8 a, f <d, d> a, f |            % c. 29
  <g, g>8 bes, e <f, f> a, d |          % c. 30
  <e, e>8 g, bes, <e, e> d bes, |       % c. 31
  <a, a>8 e g <g, g> e a, |             % c. 32
  <f, f>8 a, d <f, f> a, d |            % c. 33
  <d, d>8 a, f <bes,, bes,> d g |       % c. 34
  <bes,, bes,>8 f d <bes,, bes,> f d |  % c. 35
  <a,, a,>8 d f a, e a |                % c. 36
  <a,, a,>8 e a <a,, a,> e a |          % c. 37
  d,8 a, f d, a, f |                    % c. 38
}

pianoIzqCoda = \fixed c {
  d,8 a, f d, a, f |                    % c. 39
  d,8 bes, g d, bes, g |                % c. 40
  d,8 c fis d, c fis |                  % c. 41
  d,8 bes, g d, bes, g |                % c. 42
  <d, a, d>2. |                         % c. 43
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqB \pianoIzqRT \pianoIzqAp \pianoIzqCoda }

% --- Piano: dinámicas ---------------------------------------------------------
pianoDin = {
  s2.\pp |                             % c. 1
  s2.\p | s2.*3 |                      % c. 2–5
  s2.\< | s2.\mp | s2.\> | s2.\p |     % c. 6–9
  s2.*4 |                              % c. 10–13
  s2.\< | s2.\mp | s2.\> | s2.\p |     % c. 14–17
  s2.\mp | s2. | s2.\< | s2.\mf |      % c. 18–21
  s2.\mp | s2.\< | s2.\mf\> | s2.\p |  % c. 22–25
  s2.\p\< | s2. | s2.\mp\> |           % c. 26–28
  s2.\mp | s2.*3 |                     % c. 29–32
  s2.\< | s2.\f | s2.\ff | s2.\> | s2.\mp\> | s2.\p |  % c. 33–38
  s2.\p | s2. | s2. | s2.\> | s2.\pp | % c. 39–43
}

% --- Piano: pedal -------------------------------------------------------------
pianoPedal = {
  s2.\sustainOn |                                        % c. 1
  s2.\sustainOff\sustainOn |                             % c. 2
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 3
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 4–5
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 6–7
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 8
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 9–10
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 11
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 12–13
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 14–15
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 16
  s2.\sustainOff\sustainOn |                             % c. 17
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 18–19
  s2.\sustainOff\sustainOn |                             % c. 20
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 21
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 22–23
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 24
  s2.\sustainOff\sustainOn |                             % c. 25
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 26–27
  s2.\sustainOff\sustainOn |                             % c. 28
  s4.\sustainOff\sustainOn s4.\sustainOff |              % c. 29
  s4.\sustainOn s4.\sustainOff\sustainOn |               % c. 30
  s4.\sustainOff\sustainOn s4.\sustainOff |              % c. 31
  s4.\sustainOn s4.\sustainOff |                         % c. 32
  s2.\sustainOn | s2.\sustainOff\sustainOn |             % c. 33–34
  s2.\sustainOff\sustainOn |                             % c. 35
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |    % c. 36
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 37–38
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 39–40
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |  % c. 41–42
  s2.\sustainOff\sustainOn |                             % c. 43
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
