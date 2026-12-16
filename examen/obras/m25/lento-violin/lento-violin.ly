\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Examen fijo · lento-violin · método m25
% Romanza en mi bemol para violín y piano (4/4, negra = 66)
% ============================================================================

\header {
  title = "Romanza en mi bemol"
  subtitle = "para violín y piano"
  composer = "Compositor (examen m25)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

% --- Marcas comunes ------------------------------------------------------------
marcas = {
  \tempo "Andante cantabile" 4 = 66
  \mark \default
  s1*7 |                                    % c. 1   a (c. 1–8)
  s2 \tempoOculto 62 s2^\markup \italic "poco rit." |   % c. 8
  \mark \default
  \tempoOculto 66
  s1*7 |                                    % c. 9   a′ (c. 9–16)
  s2^\markup \italic "rit." \tempoOculto 60 s2 |   % c. 16
  \mark \default
  \tempoOculto 66
  s1*4 |                                    % c. 17  b (c. 17–20)
  s1*3 |                                    % c. 21  RT (c. 21–24)
  s2^\markup \italic "poco rit." \tempoOculto 62 s4 \tempoOculto 58 s4 |   % c. 24
  \mark \default
  \tempoOculto 66
  s1^\markup \italic "a tempo" |            % c. 25  a″ (c. 25–32)
  s1*3 |                                    % c. 26
  \tempoOculto 64 s2 \tempoOculto 60 s2 |  % c. 29
  s4 \tempoOculto 58 s4^\markup \italic "allargando" \tempoOculto 62 s2 |   % c. 30
  \tempoOculto 66 s1 |                      % c. 31
  s2 \tempoOculto 60 s2 |                   % c. 32
  \mark \default
  \tempoOculto 64
  s1*2 |                                    % c. 33  Coda (c. 33–36)
  s2^\markup \italic "rit." \tempoOculto 56 s4 \tempoOculto 50 s4 |   % c. 35
  \tempoOculto 46 s1\fermata |              % c. 36
  \bar "|."
}

% --- Violín --------------------------------------------------------------------
violinA = \fixed c' {
  bes2(\p^\markup \italic "dolce" ees'4. d'8) |   % c. 1
  c'4( aes'4) g'4( f'8 ees') |              % c. 2
  ees'4.( d'8) c'2 |                        % c. 3
  c'4.( bes8) bes2 |                        % c. 4
  bes2(\mp g'4. f'8) |                      % c. 5
  ees'4( c'4) c'4.( d'8) |                  % c. 6
  ees'4( g'4) f'4.( ees'8) |                % c. 7
  d'2\p r2 |                                % c. 8
}

violinAdos = \fixed c' {
  bes2( ees'4. d'8) |                       % c. 9
  c'4( aes'4) g'4( f'8 ees') |              % c. 10
  ees'4.( d'8) c'2 |                        % c. 11
  c'4.( bes8) bes2 |                        % c. 12
  bes2(\< aes'4. g'8) |                     % c. 13
  ees'4(\mf c'4) ces'4(\> aes4) |           % c. 14
  bes4( g'4) f'4.( ees'8) |                 % c. 15
  ees'2\p r2 |                              % c. 16
}

violinB = \fixed c' {
  r2 g4.(\p f8) |                           % c. 17
  c4( d8 ees8) b,2 |                        % c. 18
  c2( ees4 aes4) |                          % c. 19
  aes2(\< g2) |                             % c. 20
}

violinRT = \fixed c' {
  aes'2(\f g'4 f'4) |                       % c. 21
  f'4(\> ees'8 d') c'2 |                    % c. 22
  bes2~\p bes8( c' d' ees') |               % c. 23
  f'1 |                                     % c. 24
}

violinAtres = \fixed c' {
  bes2(\mf ees'4. d'8) |                    % c. 25
  c'4( aes'4) g'4( f'8 ees') |              % c. 26
  ees'4.(\< f'8) g'4( bes'4) |              % c. 27
  aes'4.( g'8) aes'4( bes'4) |              % c. 28
  ces''1\f~ |                               % c. 29
  ces''4( bes'4\> aes'2) |                  % c. 30
  g'4.( f'8) ees'4( c'4) |                  % c. 31
  bes4.(\p c'8) ees'2 |                     % c. 32
}

violinCoda = \fixed c' {
  g'2( aes'2) |                             % c. 33
  ces'2(\> bes2) |                          % c. 34
  aes2.( g4) |                              % c. 35
  ees1\pp\fermata |                         % c. 36
}

violin = { \global \violinA \violinAdos \violinB \violinRT \violinAtres \violinCoda }

% --- Piano: mano derecha ---------------------------------------------------------
pianoDerA = \fixed c' {
  <ees g>4( <ees aes> <ees bes> <ees bes>) |   % c. 1
  <ees aes>4( <ees g> <bes, d>2) |          % c. 2
  <bes, ees>4( <bes, f> <c aes> <c g>) |    % c. 3
  <c f>4( <c ees> <d f> <d ees>) |          % c. 4
  <bes, ees>4( <bes, f> <c g> <c aes>) |    % c. 5
  <c aes>4( <bes, g> f2) |                  % c. 6
  <ees g>4( <ees aes> <d bes>2) |           % c. 7
  <bes, f>2 c'4( bes8 aes8) |               % c. 8
}

pianoDerAdos = \fixed c' {
  <ees g>4( <ees aes> <ees bes> <ees bes>) |   % c. 9
  <ees aes>4( <ees g> <bes, d>2) |          % c. 10
  <bes, ees>4( <bes, f> <c aes> <c g>) |    % c. 11
  <c f>4( <c ees> <d f> <d ees>) |          % c. 12
  <bes, ees>4( <bes, f> <c ees>2) |         % c. 13
  <c ees>4( <des f> <ces ees>2) |           % c. 14
  <ees g>4( <ees bes>4) <d aes>2 |          % c. 15
  <ees g>2 <b, d g>2 |                      % c. 16
}

pianoDerB = \fixed c' {
  g2(^\markup \italic "espressivo" c'4. b8) |   % c. 17
  aes4( f'4) ees'4( d'8 c') |               % c. 18
  ees'4.( d'8) c'2 |                        % c. 19
  d'4.( c'8) b2 |                           % c. 20
}

pianoDerRT = \fixed c' {
  <ees c'>8 q q q <c aes> q q q |           % c. 21
  <c f>8 q q q q q q q |                    % c. 22
  <bes, f>8 q q q q q q q |                 % c. 23
  <d aes>8 q q q q q q q |                  % c. 24
}

pianoDerAtres = \fixed c' {
  <ees g>4( <f aes> <ees c'> <ees aes>) |   % c. 25
  <ees aes>4( <ees g> <d bes>2) |          % c. 26
  <c ees>4( <c f> <c e>2) |                 % c. 27
  <c f>4( <c ees> <c ees> <c f>) |          % c. 28
  <ees aes>2 <ees f aes>2 |                 % c. 29
  <d f>2 <f bes>2 |                         % c. 30
  <ees g>4( <ees aes>4) <ees aes>2 |        % c. 31
  <aes, d>2 <g, ees>2 |                     % c. 32
}

pianoDerCoda = \fixed c' {
  <ees bes>2( <ees ces'>2) |                % c. 33
  <ees aes>2( <ees g>2) |                   % c. 34
  <c ees>2( <bes, ees>2) |                  % c. 35
  <g, bes,>1\fermata |                      % c. 36
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerAdos \pianoDerB \pianoDerRT \pianoDerAtres \pianoDerCoda }

% --- Piano: mano izquierda -------------------------------------------------------
pianoIzqA = \fixed c {
  ees,8 bes, g bes, g,8 ees g ees |         % c. 1
  aes,8 ees aes ees f,8 bes, aes bes, |     % c. 2
  g,8 ees g ees aes,8 ees aes ees |         % c. 3
  aes,8 f c f bes,,8 f, bes, f, |           % c. 4
  ees,8 bes, g bes, c,8 g, ees g, |         % c. 5
  aes,8 ees aes ees a,8 c f c |             % c. 6
  bes,8 ees g ees bes,,8 f, bes, f, |       % c. 7
  bes,,8 f, bes, f, bes,,8 f, bes, f, |     % c. 8
}

pianoIzqAdos = \fixed c {
  ees,8 bes, g bes, g,8 ees g ees |         % c. 9
  aes,8 ees aes ees f,8 bes, aes bes, |     % c. 10
  g,8 ees g ees aes,8 ees aes ees |         % c. 11
  aes,8 f c f bes,,8 f, bes, f, |           % c. 12
  ees,8 bes, g bes, c,8 c ees c |           % c. 13
  aes,8 ees aes ees aes,8 ees aes ees |     % c. 14
  bes,,8 g, bes, ees bes,,8 f, bes, f, |    % c. 15
  ees,8 bes, g bes, g,4 g,,4 |              % c. 16
}

pianoIzqB = \fixed c {
  c4 ees g ees |                            % c. 17
  aes,4 c g, d |                            % c. 18
  c4 g aes, ees |                           % c. 19
  f,4 d g, d |                              % c. 20
}

pianoIzqRT = \fixed c {
  aes,4 ees aes ees |                        % c. 21
  a,4 c f a, |                              % c. 22
  bes,1 |                                   % c. 23
  bes,,1 |                                  % c. 24
}

pianoIzqAtres = \fixed c {
  g,,8 g, ees g, aes,,8 aes, ees aes, |     % c. 25
  c8 ees aes ees bes,4 bes,,4 |             % c. 26
  c,8 g, c g, c,8 g, c g, |                 % c. 27
  f,8 c f c f,8 c f c |                     % c. 28
  aes,,8 ees, aes, ees f,8 aes, f aes, |    % c. 29
  bes,,8 f, bes, f, bes,,8 f, bes, f, |     % c. 30
  c,8 g, c g, aes,,8 ees, aes, ees, |       % c. 31
  bes,,8 f, bes, f, ees,2 |                 % c. 32
}

pianoIzqCoda = \fixed c {
  ees,1~ |                                  % c. 33
  ees,1~ |                                  % c. 34
  ees,1 |                                   % c. 35
  <ees, bes,>1\fermata |                    % c. 36
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAdos \pianoIzqB \pianoIzqRT \pianoIzqAtres \pianoIzqCoda }

% --- Piano: dinámicas --------------------------------------------------------------
pianoDin = {
  s1\pp | s1*3 | s1\p | s1*2 | s2 s2\mp |   % c. 1–8
  s1\pp | s1*3 | s1\< | s1\p | s1 | s2 s2\pp |   % c. 9–16
  s1\mp | s1 | s1\< | s1 |                  % c. 17–20
  s1\mf | s1\> | s1\pp | s1 |               % c. 21–24
  s1\p | s1 | s1\< | s1 | s2\f s2\ff | s1\> | s1 | s1\p |   % c. 25–32
  s1\pp | s1 | s1 | s1 |                    % c. 33–36
}

% --- Piano: pedal ------------------------------------------------------------------
P = { s2\sustainOff\sustainOn }
H = { s2 }
pianoPedal = {
  s2\sustainOn \P | \P \P | \P \P | \P \P | \P \P | \P \P | \P \P | \P \P |   % c. 1–8
  \P \P | \P \P | \P \P | \P \P | \P \P | \P \P | \P \P | \P \P |   % c. 9–16
  \P \H | \P \P | \P \P | \P \P |           % c. 17–20
  \P \P | \P \H | \P \H | \P \P |           % c. 21–24
  \P \P | \P \P | \P \P | \P \P | \P \H | \P \P | \P \P | \P \P |   % c. 25–32
  \P \P | \P \P | \P \P | \P s4 s4\sustainOff |   % c. 33–36
}

% --- Ensamblaje ----------------------------------------------------------------------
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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
