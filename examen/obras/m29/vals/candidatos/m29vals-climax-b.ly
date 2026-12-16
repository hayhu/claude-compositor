\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Clímax"
  subtitle = "para violín y piano"
  composer = "Claude (examen m29)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = { \time 3/4 }

marcas = {
  \tempo "Tempo di valse" 4 = 144
  \mark \markup \box "A" s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  \mark \markup \box "B" s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2^\markup \italic \small "poco rit." \tempoOculto 132 s4 \tempoOculto 120 |  % c. 32
  \mark \markup \box "A′" s2.^\markup \italic \small "a tempo" \tempoOculto 144 |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s4^\markup \italic \small "rit." \tempoOculto 132 s4 \tempoOculto 120 s4 \tempoOculto 108 |  % c. 42
  s2.^\markup \italic \small "a tempo" \tempoOculto 144 |  % c. 43
  \mark \markup \box "Coda" s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s4^\markup \italic \small "rit." \tempoOculto 132 s4 \tempoOculto 120 s4 \tempoOculto 108 |  % c. 47
  s2 \tempoOculto 96 s4 \tempoOculto 60 |  % c. 48
  \bar "|."
}

% --- Violín ------------------------------------------------------------
% A1: c. 1–8
violinAUno = \fixed c' {
  \key a \minor
  a4\p-- a4-- a'4( |                          % c. 1
  e'2 d'4) |                                  % c. 2
  gis4-- gis4-- f'4( |                        % c. 3
  e'2 c'4~ |                                  % c. 4
  c'4 d'8 e' f' a' |                          % c. 5
  a'4. fis'8 a'4 |                            % c. 6
  gis'4 e'4 d'4 |                             % c. 7
  e'2) r4 |                                   % c. 8
}

% A2: c. 9–16
violinADos = \fixed c' {
  \key a \minor
  a4-- a4-- a'4( |                            % c. 9
  e'2 d'4) |                                  % c. 10
  gis4-- gis4-- f'4( |                        % c. 11
  e'2 c'4) |                                  % c. 12
  c'4--\< c'4-- c''4( |                       % c. 13
  a'2\! f'4) |                                % c. 14
  e'4\> d'4 b4 |                              % c. 15
  c'2\! r4 |                                  % c. 16
}

% B1: c. 17–22
violinBUno = \fixed c' {
  \key c \major
  r2. |                                       % c. 17
  r4 g4-- g'4( |                              % c. 18
  d'4 c'2) |                                  % c. 19
  r4 f4-- f'4( |                              % c. 20
  d'2 b4) |                                   % c. 21
  c'2. |                                      % c. 22
}

% B2: c. 23–26
violinBDos = \fixed c' {
  \key c \major
  c'4\mf( g'2~ |                              % c. 23
  g'4 f'2~ |                                  % c. 24
  f'4 e'2 |                                   % c. 25
  d'4\< a'2~ |                                % c. 26
}

% RT: c. 27–32
violinRT = \fixed c' {
  \key a \minor
  c''2 a'4) |                                 % c. 27
  dis'4-- dis'4-- dis''4( |                   % c. 28
  e''2.)\f-> |                                % c. 29
  d''4(\> b'4 gis'4) |                        % c. 30
  fis'4--\p fis'4-- c'4( |                    % c. 31
  b2) r4 |                                    % c. 32
}

% Ar: c. 33–43
violinAr = \fixed c' {
  \key a \minor
  a4\p-- a4-- a'4( |                          % c. 33
  e'2 d'4) |                                  % c. 34
  gis4-- gis4-- f'4( |                        % c. 35
  e'2 c'4) |                                  % c. 36
  c'4--\< c'4-- c''4( |                       % c. 37
  a'2 f'4) |                                  % c. 38
  e'4\> d'4 b4 |                              % c. 39
  a2\! r4 |                                   % c. 40
  f'2\f e'4~ |                                % c. 41
  e'4 b2 |                                    % c. 42
  a2.\> |                                     % c. 43
}

% Coda: c. 44–48
violinCoda = \fixed c' {
  \key a \minor
  e''2.\flageolet\pp^\markup \italic \small \column { \line { armónicos } \line { naturales } } | % c. 44
  fis''2.\flageolet^\markup \small \italic { sul Re } | % c. 45
  e''2.\flageolet |                           % c. 46
  fis''2\flageolet e''4\flageolet |           % c. 47
  a'2.\flageolet\fermata |                    % c. 48
}

violin = { \global \violinAUno \violinADos \violinBUno \violinBDos \violinRT \violinAr \violinCoda }

% --- Piano: mano derecha ------------------------------------------------
% A1: c. 1–8
pianoDerAUno = \fixed c' {
  \key a \minor
  e2. |                                       % c. 1
  e4( d4 b,4) |                               % c. 2
  d2. |                                       % c. 3
  c4( b,4 a,4) |                              % c. 4
  a,2. |                                      % c. 5
  c2. |                                       % c. 6
  b,2. |                                      % c. 7
  d4( c4 b,4) |                               % c. 8
}

% A2: c. 9–16
pianoDerADos = \fixed c' {
  \key a \minor
  c2. |                                       % c. 9
  r4 b,4-- b4 |                               % c. 10
  d2. |                                       % c. 11
  r4 a,4-- a4 |                               % c. 12
  f2. |                                       % c. 13
  r4 d4-- d'4 |                               % c. 14
  d2. |                                       % c. 15
  c2 r4 |                                     % c. 16
}

% B1: c. 17–22
pianoDerBUno = \fixed c' {
  \key c \major
  c'4\mp( g'2~ |                              % c. 17
  g'4 f'2~ |                                  % c. 18
  f'4 e'2 |                                   % c. 19
  d'4 a'2~ |                                  % c. 20
  a'4 g'4 f'4 |                               % c. 21
  e'2.) |                                     % c. 22
}

% B2: c. 23–26
pianoDerBDos = \fixed c' {
  \key c \major
  r4 c4-- c'4 |                               % c. 23
  r4 g,4-- g4 |                               % c. 24
  c4( d4 e4) |                                % c. 25
  f4( e4 d4) |                                % c. 26
}

% RT: c. 27–32
pianoDerRT = \fixed c' {
  \key a \minor
  d8( f a f d f) |                            % c. 27
  c8( dis f a f dis) |                        % c. 28
  c8( e a e c e) |                            % c. 29
  d2.( |                                      % c. 30
  dis2. |                                     % c. 31
  e2) r4 |                                    % c. 32
}

% Ar: c. 33–43
pianoDerAr = \fixed c' {
  \key a \minor
  e2. |                                       % c. 33
  e4( d4 b,4) |                               % c. 34
  b,2( d4) |                                  % c. 35
  c4( b,4 a,4) |                              % c. 36
  e4( f4 g4) |                                % c. 37
  f4( e4 d4) |                                % c. 38
  d2. |                                       % c. 39
  c2. |                                       % c. 40
  <f b>2 <e a>4~ |                            % c. 41
  <e a>4 <d gis>2 |                           % c. 42
  <c e>2. |                                   % c. 43
}

% Coda: c. 44–48
pianoDerCoda = \fixed c' {
  \key a \minor
  a4--\p a4-- a'4( |                          % c. 44
  fis'2 d'4) |                                % c. 45
  e'2( c'4) |                                 % c. 46
  fis'4( e'4 d'4 |                            % c. 47
  c'2.)\fermata |                             % c. 48
}

pianoDer = { \clef treble \global \pianoDerAUno \pianoDerADos \pianoDerBUno \pianoDerBDos \pianoDerRT \pianoDerAr \pianoDerCoda }

% --- Piano: mano izquierda ----------------------------------------------
% A1: c. 1–8
pianoIzqAUno = \fixed c {
  \key a \minor
  a,4 <e a>4 <e a>4 |                         % c. 1
  gis,4 <d e>2 |                              % c. 2
  b,4 <d f gis>4 <d f gis>4 |                 % c. 3
  a,4 b,4 c4 |                                % c. 4
  d4 <c f>4 <c f>4 |                          % c. 5
  dis4 <fis a>4 <fis a>4 |                    % c. 6
  e4 <e gis>4 <e gis>4 |                      % c. 7
  e,4 <e gis>2 |                              % c. 8
}

% A2: c. 9–16
pianoIzqADos = \fixed c {
  \key a \minor
  a,4 <e a>4 <e a>4 |                         % c. 9
  gis,4 <d e>2 |                              % c. 10
  gis,4 <d f>4 <d f>4 |                       % c. 11
  a,4 <c e>4 g,4 |                            % c. 12
  f,4 <c f>4 <c f a>4 |                       % c. 13
  d4 <f a>2 |                                 % c. 14
  e,4 <e gis b>4 <e gis b>4 |                 % c. 15
  a,4 <c e>2 |                                % c. 16
}

% B1: c. 17–22
pianoIzqBUno = \fixed c {
  \key c \major
  c4 <e g>4 <e g>4 |                          % c. 17
  d4 <f b>4 <f b>4 |                          % c. 18
  e4 <g c'>4 <g c'>4 |                        % c. 19
  f4 <a c' d'>2 |                             % c. 20
  g4 <b d'>4 <b d'>4 |                        % c. 21
  c4 <e g>4 <e g>4 |                          % c. 22
}

% B2: c. 23–26
pianoIzqBDos = \fixed c {
  \key c \major
  c4 <e g>2 |                                 % c. 23
  b,4 <d f>4 <d f>4 |                         % c. 24
  bes,4 <e g>4 <e g>4 |                       % c. 25
  a,4 <c f>4 <c f>4 |                         % c. 26
}

% RT: c. 27–32
pianoIzqRT = \fixed c {
  \key a \minor
  f,4 <a, d>4 <a, d>4 |                       % c. 27
  f,4 <a, c>4 <a, c>4 |                       % c. 28
  e,4 <a, c>4 <a, c>4 |                       % c. 29
  e,4 <gis b>4 <gis b>4 |                     % c. 30
  e,4 <fis a>4 <fis a>4 |                     % c. 31
  e,4 <gis b>4 r4 |                           % c. 32
}

% Ar: c. 33–43
pianoIzqAr = \fixed c {
  \key a \minor
  a,4 <e a>4 <e a>4 |                         % c. 33
  g,4 <d e>4 <d e>4 |                         % c. 34
  f,4 <d gis>4 d,4 |                          % c. 35
  e,4 <a, c>4 <a, c>4 |                       % c. 36
  c,4 <e a>4 <e a>4 |                         % c. 37
  d,4 <a, f>4 <a, f>4 |                       % c. 38
  e,4 <e gis b>4 <e gis b>4 |                 % c. 39
  f,4 <c f a>4 <c f a>4 |                     % c. 40
  d,2 e,4~ |                                  % c. 41
  e,4 e2 |                                    % c. 42
  a,4 <e a>2 |                                % c. 43
}

% Coda: c. 44–48
pianoIzqCoda = \fixed c {
  \key a \minor
  a,4 <e c'>2 |                               % c. 44
  a,4 <d fis>2 |                              % c. 45
  a,4 <e c'>2 |                               % c. 46
  a,4 <d fis>2 |                              % c. 47
  <a,, a,>2.\fermata |                        % c. 48
}

pianoIzq = { \clef bass \global \pianoIzqAUno \pianoIzqADos \pianoIzqBUno \pianoIzqBDos \pianoIzqRT \pianoIzqAr \pianoIzqCoda }

pianoDin = { s2.\p s2. s2. s2. s2. s2. s2. s2. s2. s2.\< s2. s2. s2.\! s2. s2.\> s2.\! s2.\mp s2. s2. s2. s2. s2. s2.\mf s2. s2. s2.\< s2. s2. s2.\f s2.\> s2.\p s2. s2.\p s2. s2. s2. s2.\< s2. s2.\> s2.\! s2.\f s2. s2.\> s2.\p s2. s2.\> s2. s2.\pp }

pianoPedal = { s2.\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn s2\sustainOff\sustainOn s4\sustainOff }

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
