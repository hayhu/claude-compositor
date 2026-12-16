\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema A"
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
  \bar "|."
}

violinA = \fixed c' {
  cis'8(\mf d') | g'8-. g'-. a'-. bes'4-> a'8 |             % c. 1
  g'8( fis') g'-. d'4. |                                    % c. 2
  a'8-. a'-. bes'-. c''4-> bes'8 |                          % c. 3
  a'8( g') fis'-. g'4. |                                    % c. 4
  bes'8-.\< bes'-. c''-. d''4-> c''8 |                      % c. 5
  c''8-. c''-. d''-. es''4->\f d''8 |                       % c. 6
  d''8( c'') bes'-. a'8(\> g') fis'-. |                     % c. 7
  a'4.\mf r8 cis'8( d') |                                   % c. 8
  g'8-. g'-. a'-. bes'4-> a'8 |                             % c. 9
  g'8( fis') g'-. d'4. |                                    % c. 10
  a'8-. a'-. bes'-. c''4-> bes'8 |                          % c. 11
  a'8( g') fis'-. g'4. |                                    % c. 12
  bes'8-.\< bes'-. c''-. d''4-> c''8 |                      % c. 13
  c''8-. c''-. d''-. es''4->\f d''8 |                       % c. 14
  d''8( c'') bes'-. a'8( g') a'-. |                         % c. 15
  bes'4. r4. |                                              % c. 16
}
pianoDerA = \fixed c' {
  r4 | <bes, d g>4. q4. |                                   % c. 1
  <bes, d g>4. q4. |                                        % c. 2
  <a, c d>4. <c d fis>4. |                                  % c. 3
  <bes, d g>4. q4. |                                        % c. 4
  <bes, d f>4. q4. |                                        % c. 5
  <c es g>4. q4. |                                          % c. 6
  <bes, d g>4. <a, c fis>4. |                               % c. 7
  <a, d fis>4. q4. |                                        % c. 8
  <bes, d g>4. q4. |                                        % c. 9
  <bes, d g>4. q4. |                                        % c. 10
  <a, c d>4. <c d fis>4. |                                  % c. 11
  <bes, d g>4. q4. |                                        % c. 12
  <bes, d f>4. q4. |                                        % c. 13
  <c es g>4. q4. |                                          % c. 14
  <bes, d g>4. <a, c fis>4. |                               % c. 15
  <bes, d g>4. r4. |                                        % c. 16
}
pianoIzqA = \fixed c {
  r4 | g,4. g,4. |                                          % c. 1
  g,4. g,4. |                                               % c. 2
  fis,4. a,4. |                                             % c. 3
  bes,4. g,4. |                                             % c. 4
  d4. d4. |                                                 % c. 5
  es4. c4. |                                                % c. 6
  d4. d,4. |                                                % c. 7
  d,4. d,4. |                                               % c. 8
  g,4. g,4. |                                               % c. 9
  g,4. g,4. |                                               % c. 10
  fis,4. a,4. |                                             % c. 11
  bes,4. g,4. |                                             % c. 12
  d4. d4. |                                                 % c. 13
  es4. c4. |                                                % c. 14
  d4. d,4. |                                                % c. 15
  g,4. r4. |                                                % c. 16
}

violin = { \global \violinA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }

pianoDin = {
  s4 | s2.\mf |                                             % c. 1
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

