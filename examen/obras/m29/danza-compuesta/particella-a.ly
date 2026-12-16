\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Particella a"
  subtitle = "para violín y piano"
  composer = " "
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
  \partial 4
}

marcas = {
  \tempo "Allegro vivace" 4. = 112
  s4 | s2. |                                                % c. 1
  s2. |                                                     % c. 2
  s2. |                                                     % c. 3
  s2. |                                                     % c. 4
  s2. |                                                     % c. 5
  s2. |                                                     % c. 6
  s2. |                                                     % c. 7
  s2. |                                                     % c. 8
  s2. |                                                     % c. 9
  s2. |                                                     % c. 10
  s2. |                                                     % c. 11
  s2. |                                                     % c. 12
  s2. |                                                     % c. 13
  s2. |                                                     % c. 14
  s2. |                                                     % c. 15
  s2. |                                                     % c. 16
  s2. |                                                     % c. 17
  s2. |                                                     % c. 18
  s2. |                                                     % c. 19
  s2. |                                                     % c. 20
  s2. |                                                     % c. 21
  s2. |                                                     % c. 22
  s2. |                                                     % c. 23
  s2. |                                                     % c. 24
  s2. |                                                     % c. 25
  s2. |                                                     % c. 26
  s2. |                                                     % c. 27
  s2. |                                                     % c. 28
  s2. |                                                     % c. 29
  s2. |                                                     % c. 30
  s2. |                                                     % c. 31
  s2. |                                                     % c. 32
  s2. |                                                     % c. 33
  s2. |                                                     % c. 34
  s2. |                                                     % c. 35
  s2. |                                                     % c. 36
  s2. |                                                     % c. 37
  s2. |                                                     % c. 38
  s2. |                                                     % c. 39
  s2. |                                                     % c. 40
  s2. |                                                     % c. 41
  s2. |                                                     % c. 42
  \bar "|."
}

violinA = \fixed c' {
  cis'8( d') | es'8( d') cis'-. d'4-> bes8 |                % c. 1
  c'8( bes) a-. g4. |                                       % c. 2
  es'8( d') cis'-. d'4-> a8 |                               % c. 3
  bes8( a) g-. g'4. |                                       % c. 4
  g'8( fis') g'-. bes'4-> a'8 |                             % c. 5
  a'8( g') a'-. c''4-> bes'8 |                              % c. 6
  bes'8( a') g'-. fis'8( g') a'-. |                         % c. 7
  d'4. r8 cis'8( d') |                                      % c. 8
}
pianoDerA = \fixed c' {
  r4 | r2. |                                                % c. 1
  r2. |                                                     % c. 2
  r2. |                                                     % c. 3
  r2. |                                                     % c. 4
  r2. |                                                     % c. 5
  r2. |                                                     % c. 6
  r2. |                                                     % c. 7
  r2. |                                                     % c. 8
}
pianoIzqA = \fixed c {
  r4 | g,4. g,4. |                                          % c. 1
  fis,4. g,4. |                                             % c. 2
  d,4. d,4. |                                               % c. 3
  g,4. es4. |                                               % c. 4
  bes,4. bes,4. |                                           % c. 5
  c4. c4. |                                                 % c. 6
  d4. d,4. |                                                % c. 7
  d,4. d,4. |                                               % c. 8
}

violinAb = \fixed c' {
  es'8( d') cis'-. d'4-> bes8 |                             % c. 9
  c'8( bes) a-. g4. |                                       % c. 10
  es'8( d') cis'-. d'4-> a8 |                               % c. 11
  bes8( a) g-. g'4. |                                       % c. 12
  g'8( fis') g'-. bes'4-> a'8 |                             % c. 13
  a'8( g') a'-. c''4-> bes'8 |                              % c. 14
  bes'8( a') g'-. fis'8( g') a'-. |                         % c. 15
  bes'4. r4. |                                              % c. 16
}
pianoDerAb = \fixed c' {
  r2. |                                                     % c. 9
  r2. |                                                     % c. 10
  r2. |                                                     % c. 11
  r2. |                                                     % c. 12
  r2. |                                                     % c. 13
  r2. |                                                     % c. 14
  r2. |                                                     % c. 15
  r2. |                                                     % c. 16
}
pianoIzqAb = \fixed c {
  g,4. g,4. |                                               % c. 9
  fis,4. g,4. |                                             % c. 10
  d,4. d,4. |                                               % c. 11
  g,4. es4. |                                               % c. 12
  bes,4. bes,4. |                                           % c. 13
  c4. c4. |                                                 % c. 14
  d4. d,4. |                                                % c. 15
  g,4. r4. |                                                % c. 16
}

violinB = \fixed c' {
  \key bes \major
  es'4.( d'4.) |                                            % c. 17
  c'4.( d'4.~) |                                            % c. 18
  d'4. c'4. |                                               % c. 19
  bes4.( a4.) |                                             % c. 20
  bes4. f'4.~ |                                             % c. 21
  f'2. |                                                    % c. 22
  es'4.( d'4.) |                                            % c. 23
  c'4.( d'4.~) |                                            % c. 24
  d'4. des'4.~ |                                            % c. 25
  des'4. f'4. |                                             % c. 26
  g'4. bes'4. |                                             % c. 27
  des''2. |                                                 % c. 28
}
pianoDerB = \fixed c' {
  \key bes \major
  r2. |                                                     % c. 17
  r2. |                                                     % c. 18
  r2. |                                                     % c. 19
  r2. |                                                     % c. 20
  r2. |                                                     % c. 21
  r2. |                                                     % c. 22
  r2. |                                                     % c. 23
  r2. |                                                     % c. 24
  r2. |                                                     % c. 25
  r2. |                                                     % c. 26
  r2. |                                                     % c. 27
  r2. |                                                     % c. 28
}
pianoIzqB = \fixed c {
  \key bes \major
  bes,4. bes,4. |                                           % c. 17
  a,4. d4. |                                                % c. 18
  g,4. es,4. |                                              % c. 19
  f,4. f,4. |                                               % c. 20
  bes,4. d4. |                                              % c. 21
  f,2. |                                                    % c. 22
  bes,4. bes,4. |                                           % c. 23
  a,4. d4. |                                                % c. 24
  bes,2. |                                                  % c. 25
  aes,2. |                                                  % c. 26
  g,2. |                                                    % c. 27
  es,2. |                                                   % c. 28
}

violinR = \fixed c' {
  \key g \minor
  cis''2. |                                                 % c. 29
  d''8 es'' d'' c'' bes' a' |                               % c. 30
  fis'8( g') a'-. r8 cis''8( d'') |                         % c. 31
  a'4. r8 cis'8( d') |                                      % c. 32
}
pianoDerR = \fixed c' {
  \key g \minor
  r2. |                                                     % c. 29
  r2. |                                                     % c. 30
  r2. |                                                     % c. 31
  r2. |                                                     % c. 32
}
pianoIzqR = \fixed c {
  \key g \minor
  es,2. |                                                   % c. 29
  <d,, d,>2. |                                              % c. 30
  d,4. d,4. |                                               % c. 31
  d,4. r4. |                                                % c. 32
}

violinAa = \fixed c' {
  es'8( d') cis'-. d'4-> bes8 |                             % c. 33
  c'8( bes) a-. g4. |                                       % c. 34
  es'8( d') cis'-. d'4-> a8 |                               % c. 35
  bes8( a) g-. g'4. |                                       % c. 36
  g'8( fis') g'-. bes'4-> a'8 |                             % c. 37
  a'8( g') a'-. c''4-> bes'8 |                              % c. 38
  bes'8( a') g'-. fis'8( g') a'-. |                         % c. 39
  g'4. r8 cis'8( d') |                                      % c. 40
  g'4. r8 cis'8( d') |                                      % c. 41
  g'4. r4. |                                                % c. 42
}
pianoDerAa = \fixed c' {
  r2. |                                                     % c. 33
  r2. |                                                     % c. 34
  r2. |                                                     % c. 35
  r2. |                                                     % c. 36
  r2. |                                                     % c. 37
  r2. |                                                     % c. 38
  r2. |                                                     % c. 39
  r2. |                                                     % c. 40
  r2. |                                                     % c. 41
  r2. |                                                     % c. 42
}
pianoIzqAa = \fixed c {
  g,4. g,4. |                                               % c. 33
  fis,4. g,4. |                                             % c. 34
  d,4. d,4. |                                               % c. 35
  g,4. es4. |                                               % c. 36
  bes,4. bes,4. |                                           % c. 37
  c4. c4. |                                                 % c. 38
  d4. d,4. |                                                % c. 39
  g,4. g,4. |                                               % c. 40
  g,4. g,4. |                                               % c. 41
  g,4. r4. |                                                % c. 42
}

violin = { \global \violinA \violinAb \violinB \violinR \violinAa }
pianoDer = { \clef treble \global \pianoDerA \pianoDerAb \pianoDerB \pianoDerR \pianoDerAa }
pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAb \pianoIzqB \pianoIzqR \pianoIzqAa }

pianoDin = {
  s4 | s2. |                                                % c. 1
  s2. |                                                     % c. 2
  s2. |                                                     % c. 3
  s2. |                                                     % c. 4
  s2. |                                                     % c. 5
  s2. |                                                     % c. 6
  s2. |                                                     % c. 7
  s2. |                                                     % c. 8
  s2. |                                                     % c. 9
  s2. |                                                     % c. 10
  s2. |                                                     % c. 11
  s2. |                                                     % c. 12
  s2. |                                                     % c. 13
  s2. |                                                     % c. 14
  s2. |                                                     % c. 15
  s2. |                                                     % c. 16
  s2. |                                                     % c. 17
  s2. |                                                     % c. 18
  s2. |                                                     % c. 19
  s2. |                                                     % c. 20
  s2. |                                                     % c. 21
  s2. |                                                     % c. 22
  s2. |                                                     % c. 23
  s2. |                                                     % c. 24
  s2. |                                                     % c. 25
  s2. |                                                     % c. 26
  s2. |                                                     % c. 27
  s2. |                                                     % c. 28
  s2. |                                                     % c. 29
  s2. |                                                     % c. 30
  s2. |                                                     % c. 31
  s2. |                                                     % c. 32
  s2. |                                                     % c. 33
  s2. |                                                     % c. 34
  s2. |                                                     % c. 35
  s2. |                                                     % c. 36
  s2. |                                                     % c. 37
  s2. |                                                     % c. 38
  s2. |                                                     % c. 39
  s2. |                                                     % c. 40
  s2. |                                                     % c. 41
  s2. |                                                     % c. 42
}
pianoPedal = {
  s4 | s2. |                                                % c. 1
  s2. |                                                     % c. 2
  s2. |                                                     % c. 3
  s2. |                                                     % c. 4
  s2. |                                                     % c. 5
  s2. |                                                     % c. 6
  s2. |                                                     % c. 7
  s2. |                                                     % c. 8
  s2. |                                                     % c. 9
  s2. |                                                     % c. 10
  s2. |                                                     % c. 11
  s2. |                                                     % c. 12
  s2. |                                                     % c. 13
  s2. |                                                     % c. 14
  s2. |                                                     % c. 15
  s2. |                                                     % c. 16
  s2. |                                                     % c. 17
  s2. |                                                     % c. 18
  s2. |                                                     % c. 19
  s2. |                                                     % c. 20
  s2. |                                                     % c. 21
  s2. |                                                     % c. 22
  s2. |                                                     % c. 23
  s2. |                                                     % c. 24
  s2. |                                                     % c. 25
  s2. |                                                     % c. 26
  s2. |                                                     % c. 27
  s2. |                                                     % c. 28
  s2. |                                                     % c. 29
  s2. |                                                     % c. 30
  s2. |                                                     % c. 31
  s2. |                                                     % c. 32
  s2. |                                                     % c. 33
  s2. |                                                     % c. 34
  s2. |                                                     % c. 35
  s2. |                                                     % c. 36
  s2. |                                                     % c. 37
  s2. |                                                     % c. 38
  s2. |                                                     % c. 39
  s2. |                                                     % c. 40
  s2. |                                                     % c. 41
  s2. |                                                     % c. 42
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

