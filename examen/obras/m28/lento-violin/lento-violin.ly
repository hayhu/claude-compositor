\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% «Tras la tormenta», romanza (Andante cantabile) para violín y piano, en mi♭ mayor.
% Examen fijo, versión m28, encargo lento-violin. Plan: plan.toml. Particella elegida: particella-a.ly.
% Forma: a (1–8) · a′ (9–16) · b (17–22) · RT (23–24) · a″ (25–32, clímax c. 30) · coda (33–36).
% ============================================================================

\header {
  title = "Tras la tormenta"
  subtitle = "Romanza para violín y piano"
  composer = "Claude (examen m28)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras, agógica ---------------------------
marcas = {
  \tempo "Andante cantabile" 4 = 66
  s1*8 |                                            % c. 1   a (c. 1–8)
  s1*8 |                                            % c. 9   a′ (c. 9–16)
  \bar "||" \mark \default
  s1*6 |                                            % c. 17  b (c. 17–22)
  \bar "||"
  s1 |                                              % c. 23  RT (c. 23–24)
  s2 \tempoOculto 62 s2^\markup \italic "poco rit." |   % c. 24
  \mark \default \tempoOculto 66
  s1^\markup \italic "a tempo, con anima" |         % c. 25  a″ (c. 25–32)
  s1*5 |                                            % c. 26
  s2^\markup \italic "allarg." \tempoOculto 60 s2 | % c. 31
  \tempoOculto 66 s1^\markup \italic "a tempo" |    % c. 32
  s1*2 |                                            % c. 33  coda (c. 33–36)
  s2^\markup \italic "rit." \tempoOculto 60 s2 |    % c. 35
  \tempoOculto 54 s2 \tempoOculto 46 s2 |           % c. 36
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinA = \fixed c' {
  g'2.\p( f'8 g'8 |               % c. 1
  f'4. bes8 ees'2) |              % c. 2
  ees'2.( d'8 ees'8 |             % c. 3
  f'4. c'8 d'2) |                 % c. 4
  ees'4.(\< f'8 g'4. aes'8 |      % c. 5
  aes'2.\> g'8 f'8 |              % c. 6
  ees'2 d'4. c'8\! |              % c. 7
  d'2.) r4 |                      % c. 8
}

violinAdos = \fixed c' {
  g'2.\p( f'8 g'8 |               % c. 9
  f'4. bes8 ees'2) |              % c. 10
  ees'2.( d'8 ees'8 |             % c. 11
  f'4. c'8 d'2) |                 % c. 12
  ees'4.( f'8 g'4. f'8 |          % c. 13
  g'2\< f'4 ees'4) |              % c. 14
  d'4.\mf( c'8 bes4 ees'4 |       % c. 15
  c'4\> a4 bes4)\! r4 |           % c. 16
}

violinB = \fixed c' {
  \key c \minor
  b,2\mp(^\markup \italic "sul G" d2 |   % c. 17
  ees2 d4 b,4 |                   % c. 18
  c4 ees4 g2) |                   % c. 19
  aes2( ees2 |                    % c. 20
  aes2\< bes2 |                   % c. 21
  c'4\f ees'4 ges'2) |             % c. 22
}

violinRT = \fixed c' {
  \key ees \major
  f'2\p( ees'4. d'8 |              % c. 23
  bes4 ces'4 bes4 f'4) |          % c. 24
}

violinAtres = \fixed c' {
  g'2.\mf( f'8 g'8 |              % c. 25
  f'4. bes8 ees'2) |              % c. 26
  ees'2.( d'8 ees'8 |             % c. 27
  f'4. c'8 d'2) |                 % c. 28
  ees'4.(\< f'8 g'4. aes'8 |      % c. 29
  aes'4\ff bes'4 ces''4 a'4) |    % c. 30
  bes'4.\>( g'8 f'4 aes'4) |      % c. 31
  g'2\mp( f'4 ees'4 |             % c. 32
}

violinCoda = \fixed c' {
  f'4. c'8 d'2 |                  % c. 33
  ees'1)\pp |                     % c. 34
  aes'1( |                        % c. 35
  g'4 f'4 ees'2\fermata) |        % c. 36
}

violin = { \global \violinA \violinAdos \violinB \violinRT \violinAtres \violinCoda }

% --- Piano: mano derecha ------------------------------------------------------
% a: voz interior por grados (alto), que se mueve cuando el violín se queda.
pianoDerA = \fixed c' {
  ees4( f4 g2 |                   % c. 1
  aes2 g2) |                      % c. 2
  g4( f4 ees2) |                  % c. 3
  aes2( f2) |                     % c. 4
  bes2( g2) |                     % c. 5
  c'2( aes2) |                    % c. 6
  f2( aes2 |                      % c. 7
  aes2 g4 aes4) |                 % c. 8
}

% a′: contracanto en los huecos del violín (la célula invertida: bordadura superior).
pianoDerAdos = \fixed c' {
  g4 bes4( c'8 bes8 g4) |         % c. 9
  aes2( g2) |                     % c. 10
  r4 g4( aes8 g8 ees4) |          % c. 11
  aes4( g4 f2) |                  % c. 12
  g2( ees2) |                     % c. 13
  c'2( f2) |                      % c. 14
  f2( g2) |                       % c. 15
  ees2( d2) |                     % c. 16
}

% b: el piano canta (la célula invertida); el violín le responde por debajo.
pianoDerB = \fixed c' {
  \key c \minor
  d'2.( ees'8 d'8 |               % c. 17
  c'4. g'8 f'2) |                 % c. 18
  ees'2.( d'8 c'8) |              % c. 19
  ees'2.( des'8 c'8 |             % c. 20
  c'4. aes'8 g'2) |               % c. 21
  <c ees ges>2 \tuplet 3/2 4 { c8 ees c' c ees c' } |   % c. 22
}

% RT: acordes en tresillos (la figura de a″), la nota superior sube por grados.
pianoDerRT = \fixed c' {
  \key ees \major
  \tuplet 3/2 4 { aes,8 d f aes, d f aes, f bes aes, f bes } |   % c. 23
  \tuplet 3/2 4 { aes,8 d f aes, d f aes, d f aes, d f } |   % c. 24
}

% a″: tresillos de acordes; la nota superior, voz interior bajo el violín.
pianoDerAtres = \fixed c' {
  \tuplet 3/2 4 { g,8 ees g bes, ees g bes, ees bes bes, ees bes } |    % c. 25
  \tuplet 3/2 4 { bes,8 d f bes, d f bes, ees bes bes, ees g } |        % c. 26
  \tuplet 3/2 4 { c8 ees aes c ees aes c f aes c ees aes } |            % c. 27
  \tuplet 3/2 4 { c8 f c' c f c' bes, f aes bes, f aes } |            % c. 28
  \tuplet 3/2 4 { c8 ees g c ees g c ees g c ees g } |                  % c. 29
  \tuplet 3/2 4 { ees8 aes ees' ees aes ees' ees ges ees' ees ges ees' } |   % c. 30
  \tuplet 3/2 4 { g8 bes ees' g bes ees' d f bes d f bes } |           % c. 31
  \tuplet 3/2 4 { c8 ees g c ees g c f aes c f aes } |                  % c. 32
}

% coda: la cabeza del tema bajo la tónica del violín y el Do–Do♭–Si♭ del plagal.
pianoDerCoda = \fixed c' {
  \tuplet 3/2 4 { ees8 aes c' ees aes c' } <f bes>2 |   % c. 33
  g2.( f8 g8) |                   % c. 34
  <ees c'>2( <ees ces'>2) |       % c. 35
  <ees g bes>4 <d aes bes>4 <ees g bes>2\fermata |   % c. 36
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerAdos \pianoDerB \pianoDerRT \pianoDerAtres \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------------
% Dos voces: el bajo, tenido, y un arpegio de corcheas a contratiempo.
izqArpA = \fixed c {
  r8 g bes g r8 g bes g |         % c. 1
  r8 f bes f r8 g bes g |         % c. 2
  r8 ees g ees r8 ees g ees |     % c. 3
  r8 c ees c r8 f bes f |         % c. 4
  r8 ees g ees r8 ees g ees |     % c. 5
  r8 c ees c r8 ees aes ees |     % c. 6
  r8 f bes f r8 f bes f |         % c. 7
  r8 f bes f r8 f bes f |         % c. 8
}
izqBajoA = \fixed c {
  ees1 | d2 ees2 | c1 | aes,2 bes,2 | g,2 c2 | aes,2 ces2 | bes,1 | bes,1 |   % c. 1–8
}

izqArpAdos = \fixed c {
  r8 g bes g r8 g bes g |         % c. 9
  r8 f bes f r8 g bes g |         % c. 10
  r8 ees g ees r8 ees g ees |     % c. 11
  r8 c ees c r8 f bes f |         % c. 12
  r8 ees g ees r8 ees g ees |     % c. 13
  r8 c ees c r8 c f c |           % c. 14
  r8 f bes f r8 bes, ees bes, |   % c. 15
  r8 a, c f r8 f r8 b, |          % c. 16
}
izqBajoAdos = \fixed c {
  ees1 | d2 ees2 | c1 | aes,2 bes,2 | g,2 c2 | a,1 | bes,2 ees,2 | f,2 bes,4 g,4 |   % c. 9–16
}

izqArpB = \fixed c {
  \key c \minor
  r8 d g d r8 d g d |             % c. 17
  r8 c ees c r8 d g d |           % c. 18
  r8 ees g ees r8 ees g ees |     % c. 19
  r8 ees aes ees r8 ees aes ees | % c. 20
  r8 c f c r8 bes, ees bes, |     % c. 21
  r8 c ees c r2 |                 % c. 22
}
izqBajoB = \fixed c {
  g,1 | g,1 | c1 | aes,1 | f,2 g,2 | a,1 |   % c. 17–22
}

izqRT = \fixed c {
  \key ees \major
  bes,1 |                         % c. 23
  bes,1 |                         % c. 24
}

izqAtres = \fixed c {
  <ees, ees>1 |                   % c. 25
  <f, f>2 <g, g>2 |               % c. 26
  <aes, aes>1 |                   % c. 27
  <a,, a,>2 <bes,, bes,>2 |       % c. 28
  <c, c>1 |                       % c. 29
  <ces, ces>1 |                   % c. 30
  <bes,, bes,>1 |                 % c. 31
  <c, c>1 |                       % c. 32
}

izqArpCoda = \fixed c {
  r8 c aes c r8 f bes f |         % c. 33
  r8 bes, ees bes, ees2 |         % c. 34
  r8 aes, ees aes, r8 aes, ees aes, |   % c. 35
  r8 bes, ees bes, ees2 |         % c. 36
}
izqBajoCoda = \fixed c {
  aes,2 bes,2 | ees,1 | ees,1 | ees,1\fermata |   % c. 33–36
}

pianoIzq = {
  \clef bass \global
  << \izqArpA \\ \izqBajoA >>
  << \izqArpAdos \\ \izqBajoAdos >>
  << \izqArpB \\ \izqBajoB >>
  \izqRT
  \izqAtres
  << \izqArpCoda \\ \izqBajoCoda >>
}

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\p | s1*3 | s1\< | s1\> | s1 | s1\! |     % c. 1–8
  s1\p | s1*4 | s1\< | s1\mf | s1\mp |        % c. 9–16
  s1\mp | s1*4 | s1\f |                       % c. 17–22
  s1\p | s1\< |                               % c. 23–24
  s1\mf | s1*3 | s1\< | s1\ff | s1\> | s1\mp | % c. 25–32
  s1 | s1\pp | s1*2 |                         % c. 33–36
}

% --- Piano: pedal (debajo de la mano izquierda): cambia con la armonía ---------
pianoPedal = {
  s1\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |   % c. 1–4
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1 |          % c. 5–8
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |   % c. 9–12
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn s4\sustainOff\sustainOn |   % c. 13–16
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |   % c. 17–22
  s1\sustainOff\sustainOn | s1 |                                                                                % c. 23–24
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |   % c. 25–28
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |   % c. 29–32
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s1\sustainOff\sustainOn |   % c. 33–36
  s4\sustainOff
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
