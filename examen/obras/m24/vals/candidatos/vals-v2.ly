\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Vals en la menor «La carta»"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}


marcas = {
  \tempo "Tempo di valse" 4 = 144
  \mark \default s2.*16 \bar "||"
  \mark \default s2.*15
  \tempoOculto 126 s2.^\markup \italic "poco rit." \bar "||"
  \mark \default \tempoOculto 144 s2.^\markup \italic "a tempo" s2.*10
  \mark \default s2.*3
  \tempoOculto 120 s2.^\markup \italic "rit." \tempoOculto 100 s2.
  \bar "|." 
}


violinAUno = \fixed c' {
  r4\p e'4( f'4~ |                                          % c. 1
  f'4 e'2) |                                                % c. 2
  r4 d'4( e'4~ |                                            % c. 3
  e'4 d'2) |                                                % c. 4
  r4 e'4(\< a'4~ |                                          % c. 5
  a'4 g'4 f'4)\! |                                          % c. 6
  e'4(\> f'4 dis'4 |                                        % c. 7
  e'2.)\! |                                                 % c. 8
}

pianoDerAUno = \fixed c' {
   
  r4 a2~ |                                                  % c. 1
  a4( b4 a4) |                                              % c. 2
  f2. |                                                     % c. 3
  f4( g4 a4) |                                              % c. 4
  a2. |                                                     % c. 5
  b4( c'4 d'4 |                                             % c. 6
  b2.)~ |                                                   % c. 7
  b4( a4 gis4) |                                            % c. 8
}

pianoIzqAUno = \fixed c {
   
  a,4 <c e>4 q4 |                                           % c. 1
  c4 <e a>4 q4 |                                            % c. 2
  d4 <f a>4 q4 |                                            % c. 3
  d4 <f b>4 q4 |                                            % c. 4
  c4 <e a>4 q4 |                                            % c. 5
  b,4 <d f>4 q4 |                                           % c. 6
  e,4 <gis b>4 e4 |                                         % c. 7
  e,4 <b, e>4 q4 |                                          % c. 8
}

violinADos = \fixed c' {
  r4\p e'4( f'4~ |                                          % c. 9
  f'4 e'2) |                                                % c. 10
  r4 d'4( e'4~ |                                            % c. 11
  e'4 d'2) |                                                % c. 12
  r4\mf e'4( a'4~ |                                         % c. 13
  a'4 c''4 b'4) |                                           % c. 14
  e'4( d'4 b4 |                                             % c. 15
  c'2.) |                                                   % c. 16
}

pianoDerADos = \fixed c' {
   
  r4 a2~ |                                                  % c. 9
  a4( b4 a4) |                                              % c. 10
  f2. |                                                     % c. 11
  f4( g4 a4) |                                              % c. 12
  a2. |                                                     % c. 13
  a4( g4 a4) |                                              % c. 14
  gis2. |                                                   % c. 15
  a2. |                                                     % c. 16
}

pianoIzqADos = \fixed c {
   
  a,4 <c e>4 q4 |                                           % c. 9
  c4 <e a>4 q4 |                                            % c. 10
  d4 <f a>4 q4 |                                            % c. 11
  d4 <f b>4 q4 |                                            % c. 12
  c4 <e a>4 q4 |                                            % c. 13
  d4 <f a>4 q4 |                                            % c. 14
  e4 <b e'>4 e,4 |                                          % c. 15
  a,4 <c e>4 q4 |                                           % c. 16
}

violinBUno = \fixed c' {
  \key c \major
  e'8(\mp g' f' e' d' c') |                                 % c. 17
  d'2( f'4) |                                               % c. 18
  g'8( b' a' g' f' e') |                                    % c. 19
  f'2(\< a'4) |                                             % c. 20
  f'8( e' d' e' f' a')\! |                                  % c. 21
  g'2. |                                                    % c. 22
}

pianoDerBUno = \fixed c' {
  \key c \major 
  g2. |                                                     % c. 17
  g2. |                                                     % c. 18
  c'2. |                                                    % c. 19
  c'2. |                                                    % c. 20
  a2. |                                                     % c. 21
  d'2. |                                                    % c. 22
}

pianoIzqBUno = \fixed c {
  \key c \major 
  c4 <e g>4 r4 |                                            % c. 17
  b,4 <d g>4 r4 |                                           % c. 18
  a,4 <c e>4 r4 |                                           % c. 19
  f,4 <a c'>4 r4 |                                          % c. 20
  f,4 <a d'>4 r4 |                                          % c. 21
  g,4 <b, d>4 a,8 b,8 |                                     % c. 22
}

violinBDos = \fixed c' {
  g'2.~\mp\< |                                              % c. 23
  g'2( a'4~ |                                               % c. 24
  a'2.) |                                                   % c. 25
}

pianoDerBDos = \fixed c' {
   
  e8( g f e d c) |                                          % c. 23
  d2( f4) |                                                 % c. 24
  g8( b a g f e) |                                          % c. 25
}

pianoIzqBDos = \fixed c {
   
  c4 <e g>4 r4 |                                            % c. 23
  b,4 <d g>4 r4 |                                           % c. 24
  a,4 <c e>4 r4 |                                           % c. 25
}

violinBTres = \fixed c' {
  a'8( c'' b' a' b' d'') |                                  % c. 26
  e''2->\f e''4->~ |                                        % c. 27
  e''4\< e''2-> |                                           % c. 28
  d''4(\ff c''4 b'4) |                                      % c. 29
}

pianoDerBTres = \fixed c' {
   
  f4( g4 a4) |                                              % c. 26
  <a c'>2 q4~ |                                             % c. 27
  q4 <b e'>2 |                                              % c. 28
  r4 <e' gis'>4 q4 |                                        % c. 29
}

pianoIzqBTres = \fixed c {
   
  f,4 <a c'>4 q4 |                                          % c. 26
  f,2 fis,4~ |                                              % c. 27
  fis,4 gis,2 |                                             % c. 28
  e,4 <b, e>4 q4 |                                          % c. 29
}

violinRT = \fixed c' {
  \key a \minor
  b'2.~\f\> |                                               % c. 30
  b'2 a'4~ |                                                % c. 31
  a'4 gis'4\p r4 |                                          % c. 32
}

pianoDerRT = \fixed c' {
  \key a \minor 
  r4 b4( c'4~ |                                             % c. 30
  c'4 b4) r4 |                                              % c. 31
  r4 e4( dis4) |                                            % c. 32
}

pianoIzqRT = \fixed c {
  \key a \minor 
  e,4 <gis b>2 |                                            % c. 30
  e,4 <gis b>2 |                                            % c. 31
  e,4 r4 r4 |                                               % c. 32
}

violinATres = \fixed c' {
  r4\p e'4( f'4~ |                                          % c. 33
  f'4 e'2) |                                                % c. 34
  r4 d'4( e'4~ |                                            % c. 35
  e'4 d'2) |                                                % c. 36
  r4\< e'4( a'4~ |                                          % c. 37
  a'4 c''4 b'4) |                                           % c. 38
  e'4( d'4 b4 |                                             % c. 39
  c'2.)\mf |                                                % c. 40
  a'4(\f c''4 b'4 |                                         % c. 41
  a'2 gis'4 |                                               % c. 42
  a'2.) |                                                   % c. 43
}

pianoDerATres = \fixed c' {
   
  e4 c'2 |                                                  % c. 33
  b4( c'4 d'4) |                                            % c. 34
  a2. |                                                     % c. 35
  gis4( a4 gis4) |                                          % c. 36
  a2. |                                                     % c. 37
  fis4( e4 fis4) |                                          % c. 38
  gis2. |                                                   % c. 39
  a4( gis4 a4) |                                            % c. 40
  dis'2. |                                                  % c. 41
  e'2( d'4) |                                               % c. 42
  c'2. |                                                    % c. 43
}

pianoIzqATres = \fixed c {
   
  a,4 <e a>4 q4 |                                           % c. 33
  g,4 <d g>4 q4 |                                           % c. 34
  f,4 <d a>4 q4 |                                           % c. 35
  e,4 <b, e>4 q4 |                                          % c. 36
  d4 <f a>4 q4 |                                            % c. 37
  dis4 <fis a>4 q4 |                                        % c. 38
  e4 <b e'>4 q4 |                                           % c. 39
  c4 <e a>4 q4 |                                            % c. 40
  f4 <a c'>4 q4 |                                           % c. 41
  e4 <a c'>4 <e b>4 |                                       % c. 42
  a,4 <e a>4 q4 |                                           % c. 43
}

violinCoda = \fixed c' {
  r4\p e4(^\markup \italic "sul G" f4~ |                    % c. 44
  f4 e4 c4) |                                               % c. 45
  d2( f4) |                                                 % c. 46
  e4( b,4 gis,4 |                                           % c. 47
  a,2.)\pp |                                                % c. 48
}

pianoDerCoda = \fixed c' {
   
  e'8( g' f' e' d' c') |                                    % c. 44
  c'8( e' d' c' b a) |                                      % c. 45
  a2. |                                                     % c. 46
  r2. |                                                     % c. 47
  <c e>2. |                                                 % c. 48
}

pianoIzqCoda = \fixed c {
   
  a,2.~ |                                                   % c. 44
  a,2. |                                                    % c. 45
  d4 <f a>4 q4 |                                            % c. 46
  e,4 <b, d>4 q4 |                                          % c. 47
  <a, c>2. |                                                % c. 48
}

violin = { \global \violinAUno \violinADos \violinBUno \violinBDos \violinBTres \violinRT \violinATres \violinCoda }

pianoDer = { \clef treble \global \pianoDerAUno \pianoDerADos \pianoDerBUno \pianoDerBDos \pianoDerBTres \pianoDerRT \pianoDerATres \pianoDerCoda }

pianoIzq = { \clef bass \global \pianoIzqAUno \pianoIzqADos \pianoIzqBUno \pianoIzqBDos \pianoIzqBTres \pianoIzqRT \pianoIzqATres \pianoIzqCoda }

pianoDin = {
  s2.\p s2.*11 s2.\mf s2.*3
  s2.\mp s2.*5
  s2.\mf\< s2.*2
  s2. s2.\f s2.\< s2.\ff
  s2.\f\> s2. s2.\p
  s2.\p s2.*3 s2.\< s2. s2. s2.\mf s2.\f s2. s2.
  s2.\p s2.*3 s2.\pp
}

pianoPedal = {
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff\sustainOn
  s4 s4\sustainOff\sustainOn s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s2.\sustainOn
  s2.
  s4 s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s2.\sustainOn
  s4 s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
  s4\sustainOn s4 s4\sustainOff
}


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
