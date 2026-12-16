\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Particella b"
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
  s2.*16 \bar "||"
  s2.*15 \tempoOculto 126 s2. \tempoOculto 144 \bar "||"
  s2.*9 \tempoOculto 126 s2. \tempoOculto 144 s2.
  s2.*3 \tempoOculto 120 s2. \tempoOculto 100 s2.
  \bar "|."
}


violinAUno = \fixed c' {
  \key a \minor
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
  \key a \minor 
  r4 <c e a>4 q4 |                                          % c. 1
  r4 <c e a>4 q4 |                                          % c. 2
  r4 <d f a>4 q4 |                                          % c. 3
  r4 <f a b>4 q4 |                                          % c. 4
  r4 <c e a>4 q4 |                                          % c. 5
  r4 <d f a>4 q4 |                                          % c. 6
  r4 <b, e gis>4 q4 |                                       % c. 7
  r4 <b, e gis>4 q4 |                                       % c. 8
}

pianoIzqAUno = \fixed c {
  \key a \minor 
  a,4 r4 r4 |                                               % c. 1
  c4 r4 r4 |                                                % c. 2
  d4 r4 r4 |                                                % c. 3
  d4 r4 r4 |                                                % c. 4
  c4 r4 r4 |                                                % c. 5
  b,4 r4 r4 |                                               % c. 6
  e,4 r4 r4 |                                               % c. 7
  e,4 r4 r4 |                                               % c. 8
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
   
  r4 <c e a>4 q4 |                                          % c. 9
  r4 <c e a>4 q4 |                                          % c. 10
  r4 <d f a>4 q4 |                                          % c. 11
  r4 <f a b>4 q4 |                                          % c. 12
  r4 <c e a>4 q4 |                                          % c. 13
  r4 <d f a>4 q4 |                                          % c. 14
  r4 <e gis b>4 q4 |                                        % c. 15
  r4 <c e a>4 q4 |                                          % c. 16
}

pianoIzqADos = \fixed c {
   
  a,4 r4 r4 |                                               % c. 9
  c4 r4 r4 |                                                % c. 10
  d4 r4 r4 |                                                % c. 11
  d4 r4 r4 |                                                % c. 12
  c4 r4 r4 |                                                % c. 13
  d4 r4 r4 |                                                % c. 14
  e4 r4 r4 |                                                % c. 15
  a,4 r4 r4 |                                               % c. 16
}

violinBUno = \fixed c' {
  \key c \major
  e'8(\mp g' f' e' d' c') |                                 % c. 17
  d'2( f'4) |                                               % c. 18
  e'8( a' g' e' c'' b') |                                   % c. 19
  a'2(\< f'4) |                                             % c. 20
  f'8( e' d' e' f' a')\! |                                  % c. 21
  g'2. |                                                    % c. 22
}

pianoDerBUno = \fixed c' {
  \key c \major 
  r4 <c e g>4 q4 |                                          % c. 17
  r4 <d g>4 q4 |                                            % c. 18
  r4 <c e a>4 q4 |                                          % c. 19
  r4 <c f a>4 q4 |                                          % c. 20
  r4 <d f a>4 q4 |                                          % c. 21
  r4 <b, d g>4 q4 |                                         % c. 22
}

pianoIzqBUno = \fixed c {
  \key c \major 
  c4 r4 r4 |                                                % c. 17
  b,4 r4 r4 |                                               % c. 18
  a,4 r4 r4 |                                               % c. 19
  f,4 r4 r4 |                                               % c. 20
  f,4 r4 r4 |                                               % c. 21
  g,4 r4 r4 |                                               % c. 22
}

violinBDos = \fixed c' {
  e'8(\mf g' f' e' d' c') |                                 % c. 23
  d'2( f'4) |                                               % c. 24
  e'8( a' g' e' c'' b') |                                   % c. 25
  f'8(\< g' a' b' c'' d'') |                                % c. 26
  e''2.~\ff |                                               % c. 27
  e''2. |                                                   % c. 28
  d''4( c''4 b'4) |                                         % c. 29
}

pianoDerBDos = \fixed c' {
   
  r4 <c e g>4 q4 |                                          % c. 23
  r4 <d g>4 q4 |                                            % c. 24
  r4 <c e a>4 q4 |                                          % c. 25
  r4 <c f a>4 q4 |                                          % c. 26
  <a c'>2 q4~ |                                             % c. 27
  <a c'>4 <b e'>2 |                                         % c. 28
  r4 <gis b d'>4 q4 |                                       % c. 29
}

pianoIzqBDos = \fixed c {
   
  c4 r4 r4 |                                                % c. 23
  b,4 r4 r4 |                                               % c. 24
  a,4 r4 r4 |                                               % c. 25
  f,4 r4 r4 |                                               % c. 26
  f,2 fis,4~ |                                              % c. 27
  fis,4 gis,2 |                                             % c. 28
  e,4 r4 r4 |                                               % c. 29
}

violinRT = \fixed c' {
  \key a \minor
  r4\f b'4(\> c''4~ |                                       % c. 30
  c''4 b'4) r4 |                                            % c. 31
  r4 e'4(\p dis'4) |                                        % c. 32
}

pianoDerRT = \fixed c' {
  \key a \minor 
  r4 <e gis d'>4 q4 |                                       % c. 30
  r4 <d e gis>4 q4 |                                        % c. 31
  r4 <e gis b>4 q4 |                                        % c. 32
}

pianoIzqRT = \fixed c {
  \key a \minor 
  e,4 r4 r4 |                                               % c. 30
  e,4 r4 r4 |                                               % c. 31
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
   
  r4 <c e a>4 q4 |                                          % c. 33
  r4 <g b d'>4 q4 |                                         % c. 34
  r4 <d f a>4 q4 |                                          % c. 35
  r4 <e gis b>4 q4 |                                        % c. 36
  r4 <d f a>4 q4 |                                          % c. 37
  r4 <fis a>4 q4 |                                          % c. 38
  r4 <e gis b>4 q4 |                                        % c. 39
  r4 <e a>4 q4 |                                            % c. 40
  r4 <a c' dis'>4 q4 |                                      % c. 41
  r4 <a c' e'>4 <e b d'>4 |                                 % c. 42
  r4 <e a c'>4 q4 |                                         % c. 43
}

pianoIzqATres = \fixed c {
   
  a,4 r4 r4 |                                               % c. 33
  g,4 r4 r4 |                                               % c. 34
  f,4 r4 r4 |                                               % c. 35
  e,4 r4 r4 |                                               % c. 36
  d4 r4 r4 |                                                % c. 37
  dis4 r4 r4 |                                              % c. 38
  e4 r4 r4 |                                                % c. 39
  c4 r4 r4 |                                                % c. 40
  f4 r4 r4 |                                                % c. 41
  e4 r4 r4 |                                                % c. 42
  a,4 r4 r4 |                                               % c. 43
}

violinCoda = \fixed c' {
  r4\p e'4( f'4~ |                                          % c. 44
  f'4 e'4 c'4) |                                            % c. 45
  d'2( f'4) |                                               % c. 46
  e'4( b4 gis4 |                                            % c. 47
  a2.)\pp |                                                 % c. 48
}

pianoDerCoda = \fixed c' {
   
  r4 <c e a>4 q4 |                                          % c. 44
  r4 <c e a>4 q4 |                                          % c. 45
  r4 <d f a>4 q4 |                                          % c. 46
  r4 <d e>4 q4 |                                            % c. 47
  r4 <c e>4 q4 |                                            % c. 48
}

pianoIzqCoda = \fixed c {
   
  a,4 r4 r4 |                                               % c. 44
  a,4 r4 r4 |                                               % c. 45
  d4 r4 r4 |                                                % c. 46
  e,4 r4 r4 |                                               % c. 47
  a,4 r4 r4 |                                               % c. 48
}

violin = { \global \violinAUno \violinADos \violinBUno \violinBDos \violinRT \violinATres \violinCoda }

pianoDer = { \clef treble \global \pianoDerAUno \pianoDerADos \pianoDerBUno \pianoDerBDos \pianoDerRT \pianoDerATres \pianoDerCoda }

pianoIzq = { \clef bass \global \pianoIzqAUno \pianoIzqADos \pianoIzqBUno \pianoIzqBDos \pianoIzqRT \pianoIzqATres \pianoIzqCoda }

pianoDin = {
  s2.\p s2.*47
}

pianoPedal = {
  \repeat unfold 48 { s4\sustainOn s4 s4\sustainOff }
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
