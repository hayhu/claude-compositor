\version "2.24.4"
\include "compositor.ly"

\header {
  title = "La carta sin enviar"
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
  s2.^\markup \italic "dolce" |                             % c. 17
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
  s4.^\markup \italic "rit." \tempoOculto 140 s4. \tempoOculto 120 |% c. 42
  \bar "|."
}

violinA = \fixed c' {
  cis'8(\mf d') | es'8( d') cis'-. d'4-> bes8 |             % c. 1
  c'8( bes) a-. g4. |                                       % c. 2
  es'8( d') cis'-. d'4-> a8 |                               % c. 3
  bes8( a) g-. g'4. |                                       % c. 4
  g'8(\< fis') g'-. bes'4-> a'8 |                           % c. 5
  a'8( g') a'-. c''4->\f bes'8 |                            % c. 6
  bes'8( a') g'-. fis'8(\> g') a'-. |                       % c. 7
  d'4.\mf r4. |                                             % c. 8
}
pianoDerA = \fixed c' {
  r4 | bes,8( a, bes,) d4( c8) |                            % c. 1
  c4.( bes,8 a, g,) |                                       % c. 2
  a,4.( fis,8 g, a,) |                                      % c. 3
  g,4. g,4. |                                               % c. 4
  bes,4.( d4 c8) |                                          % c. 5
  es4. es8( d c) |                                          % c. 6
  g,4.( a,4.) |                                             % c. 7
  <fis, a,>4. r8 cis'8( d') |                               % c. 8
}
pianoIzqA = \fixed c {
  r4 | g,8 d g g, d bes, |                                  % c. 1
  g,8 c es g, d bes, |                                      % c. 2
  d,8 a, d d, a, c |                                        % c. 3
  g,8 d bes, es,8 bes, es |                                 % c. 4
  bes,8 d g bes, d g |                                      % c. 5
  c8 es a c es g |                                          % c. 6
  es8 bes, es d, a, d |                                     % c. 7
  d,4. d,4 r8 |                                             % c. 8
}

violinAb = \fixed c' {
  bes,8-.\p d-. g-. bes,-. d-. g-. |                        % c. 9
  c8-. es-. c-. bes,-. d-. g-. |                            % c. 10
  a,8-. d-. fis-. a-. fis-. d-. |                           % c. 11
  bes,8-. d-. g-. g-. es-. bes,-. |                         % c. 12
  d8-.\< g-. d-. bes,-. d-. g-. |                           % c. 13
  es8-. d-. es-. a-. es-. c-. |                             % c. 14
  g8-. es-. bes-. d-. a-. c'-. |                            % c. 15
  bes8-.\mf d-. bes,-. g,4. |                               % c. 16
}
pianoDerAb = \fixed c' {
  es'8( d') cis'-. d'4-> bes8 |                             % c. 9
  c'8( bes) a-. g4. |                                       % c. 10
  es'8( d') cis'-. d'4-> a8 |                               % c. 11
  bes8( a) g-. g'4. |                                       % c. 12
  g'8( fis') g'-. bes'4-> a'8 |                             % c. 13
  a'8( g') a'-. c''4-> bes'8 |                              % c. 14
  bes'8( a') g'-. fis'8( g') a'-. |                         % c. 15
  <d g bes>4. r4. |                                         % c. 16
}
pianoIzqAb = \fixed c {
  g,4 <d g>8 g,4 <d g>8 |                                   % c. 9
  g,4 <c es>8 g,4 <bes, d>8 |                               % c. 10
  d,4 <a, c>8 d,4 <a, c>8 |                                 % c. 11
  g,4 <bes, d>8 c4 <es g>8 |                                % c. 12
  bes,4 <d g>8 bes,4 <d g>8 |                               % c. 13
  c4 <es g a>8 c4 <es g a>8 |                               % c. 14
  es4 <g bes>8 d,4 a,8 |                                    % c. 15
  g,4. r4. |                                                % c. 16
}

violinB = \fixed c' {
  \key bes \major
  es'4.(\p d'4.) |                                          % c. 17
  c'4.( d'4.~) |                                            % c. 18
  d'4. c'4. |                                               % c. 19
  bes4( c'8) a4. |                                          % c. 20
  bes8( c') d'-. f'4.~ |                                    % c. 21
  f'2. |                                                    % c. 22
  es'4.(\mp d'4.) |                                         % c. 23
  c'4.( d'4.~) |                                            % c. 24
  d'4\< c'8 des'4.~ |                                       % c. 25
  des'4. f'4. |                                             % c. 26
  g'4. bes'4. |                                             % c. 27
  des''2.\f |                                               % c. 28
}
pianoDerB = \fixed c' {
  \key bes \major
  f4.( d4 c8) |                                             % c. 17
  f4( es8 d4 c8) |                                          % c. 18
  d4( bes,8 g,4 c8) |                                       % c. 19
  f4. f4( es8) |                                            % c. 20
  d4( c8 bes,4 d8) |                                        % c. 21
  a4( g8 f4 e8) |                                           % c. 22
  f4.( d4 c8) |                                             % c. 23
  f4( es8 d4 c8) |                                          % c. 24
  f4. f4( bes,8) |                                          % c. 25
  des4( c8 bes,4 f8) |                                      % c. 26
  g,16 bes, es bes, g, bes, g, bes, es bes, g, bes, |       % c. 27
  es16 g bes des' bes g es g bes des' bes g |               % c. 28
}
pianoIzqB = \fixed c {
  \key bes \major
  bes,2. |                                                  % c. 17
  a,4. bes,4. |                                             % c. 18
  g,4. es,4. |                                              % c. 19
  f,4. f,8 g, a, |                                          % c. 20
  bes,4. d4. |                                              % c. 21
  f,2. |                                                    % c. 22
  bes,2. |                                                  % c. 23
  a,4. bes,4. |                                             % c. 24
  bes,2. |                                                  % c. 25
  aes,2. |                                                  % c. 26
  g,4. g,,4. |                                              % c. 27
  <es,, es,>2. |                                            % c. 28
}

violinR = \fixed c' {
  \key g \minor
  cis''8(\< d'') cis''-. d''8( cis'') d''-. |               % c. 29
  es''2.\ff |                                               % c. 30
  es''8(\> d'') cis''-. d''4 a'8 |                          % c. 31
  d'8-.\p r4 r8 cis'8( d') |                                % c. 32
}
pianoDerR = \fixed c' {
  \key g \minor
  g16 bes cis' bes g es g bes cis' bes g es |               % c. 29
  <d g bes d'>8 q q q q q |                                 % c. 30
  <d fis a>4. r8 cis8( d) |                                 % c. 31
  <a, fis>4. r4. |                                          % c. 32
}
pianoIzqR = \fixed c {
  \key g \minor
  <es,, es,>2. |                                            % c. 29
  <d,, d,>2. |                                              % c. 30
  d,8 d, d, d, d, d, |                                      % c. 31
  d,8 d, d, d,4. |                                          % c. 32
}

violinAa = \fixed c' {
  es'8(\mf d') cis'-. d'4-> bes8 |                          % c. 33
  c'8( bes) a-. g4. |                                       % c. 34
  es'8( d') cis'-. d'4-> a8 |                               % c. 35
  bes8( a) g-. g'4. |                                       % c. 36
  g'8(\< fis') g'-. bes'4-> a'8 |                           % c. 37
  a'8( g') a'-. c''4->\f bes'8 |                            % c. 38
  bes'8( a') g'-. fis'8(\> g') a'-. |                       % c. 39
  g'4( a'8 bes' c''4) |                                     % c. 40
  cis''4(\f d''8) d''4. |                                   % c. 41
  d''8( c'') a'-. g'4. |                                    % c. 42
}
pianoDerAa = \fixed c' {
  bes,8 g bes, bes, d f |                                   % c. 33
  c8 es g, c es g, |                                        % c. 34
  g8 e g a, d fis |                                         % c. 35
  g8 d bes, es bes, g, |                                    % c. 36
  d8 g bes, d g bes, |                                      % c. 37
  es8 c a, es c a, |                                        % c. 38
  es8 g bes, c d a, |                                       % c. 39
  es8 g bes, es g c |                                       % c. 40
  g16 bes cis' bes g es bes d' bes g d g |                  % c. 41
  <a, c fis>4. <g, bes, d g>4. |                            % c. 42
}
pianoIzqAa = \fixed c {
  g4 g8 f4 f8 |                                             % c. 33
  es4 es8 c4 c8 |                                           % c. 34
  bes,4 bes,8 a,4 a,8 |                                     % c. 35
  g,4 g,8 es,4 es,8 |                                       % c. 36
  bes,4 d8 bes,4 d8 |                                       % c. 37
  c4 g8 c4 g8 |                                             % c. 38
  es4 bes,8 d,4 a,8 |                                       % c. 39
  es,4 bes,8 es,4 c8 |                                      % c. 40
  <es,, es,>4. <d,, d,>4. |                                 % c. 41
  d,8 a, c <g,, g,>4. |                                     % c. 42
}

violin = { \global \violinA \violinAb \violinB \violinR \violinAa }
pianoDer = { \clef treble \global \pianoDerA \pianoDerAb \pianoDerB \pianoDerR \pianoDerAa }
pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAb \pianoIzqB \pianoIzqR \pianoIzqAa }

pianoDin = {
  s4 | s2.\mf |                                             % c. 1
  s2. |                                                     % c. 2
  s2. |                                                     % c. 3
  s2. |                                                     % c. 4
  s2. |                                                     % c. 5
  s2. |                                                     % c. 6
  s2. |                                                     % c. 7
  s2. |                                                     % c. 8
  s2.\p |                                                   % c. 9
  s2. |                                                     % c. 10
  s2. |                                                     % c. 11
  s2. |                                                     % c. 12
  s2.\< |                                                   % c. 13
  s2. |                                                     % c. 14
  s2. |                                                     % c. 15
  s2.\mf |                                                  % c. 16
  s2.\p |                                                   % c. 17
  s2. |                                                     % c. 18
  s2. |                                                     % c. 19
  s2. |                                                     % c. 20
  s2. |                                                     % c. 21
  s2. |                                                     % c. 22
  s2.\mp |                                                  % c. 23
  s2. |                                                     % c. 24
  s2.\< |                                                   % c. 25
  s2. |                                                     % c. 26
  s2. |                                                     % c. 27
  s2.\f |                                                   % c. 28
  s2.\< |                                                   % c. 29
  s2.\ff |                                                  % c. 30
  s2.\> |                                                   % c. 31
  s2.\p |                                                   % c. 32
  s2.\mf |                                                  % c. 33
  s2. |                                                     % c. 34
  s2. |                                                     % c. 35
  s2. |                                                     % c. 36
  s2. |                                                     % c. 37
  s2. |                                                     % c. 38
  s2. |                                                     % c. 39
  s2.\f |                                                   % c. 40
  s2. |                                                     % c. 41
  s2.\f |                                                   % c. 42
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

