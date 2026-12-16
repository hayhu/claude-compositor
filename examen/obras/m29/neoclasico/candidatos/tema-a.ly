\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema A (campana)"
  subtitle = "para violín y piano"
  composer = "m29"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
  \set Score.currentBarNumber = #0
  \partial 2
}

marcas = \fixed c' {
  \tempo "Allegretto" 4 = 104 s2 |              % c. 0
  \set Score.currentBarNumber = #1 s1 |         % c. 1
  s1 |                                          % c. 2
  s1 |                                          % c. 3
  s1 |                                          % c. 4
  s1 |                                          % c. 5
  s1 |                                          % c. 6
  s1 |                                          % c. 7
  s1 |                                          % c. 8
  s1 |                                          % c. 9
  s1 |                                          % c. 10
  s1 |                                          % c. 11
  s1 |                                          % c. 12
  s1 |                                          % c. 13
  s1 |                                          % c. 14
  s1 |                                          % c. 15
  s1 |                                          % c. 16
}

violinT = \fixed c' {
  a4-. a-. |                                    % c. 0
  a'2-- g'4-. fis'-. |                          % c. 1
  e'2-- g4-. g-. |                              % c. 2
  g'2-- fis'4-. e'-. |                          % c. 3
  d'2-- b8-. b-. b'4-. |                        % c. 4
  a8-. a-. a'4-. g'8( fis' e' d') |             % c. 5
  d'4-. f'-. e'-. cis'-. |                      % c. 6
  b4-. e'-. cis'-. d'-. |                       % c. 7
  e'2-- a4-. a-. |                              % c. 8
  a'2-- g'4-. fis'-. |                          % c. 9
  e'2-- g4-. g-. |                              % c. 10
  g'2-- fis'4-. e'-. |                          % c. 11
  d'2-- b8-. b-. b'4-. |                        % c. 12
  a8-. a-. a'4-. g'8( fis' e' d') |             % c. 13
  d'4-. f'-. e'-. cis'-. |                      % c. 14
  b4-. e'-. g'2-- |                             % c. 15
  fis'2-- r2 |                                  % c. 16
}

violin = { \global \violinT \bar "|." }

pianoDerT = \fixed c' {
  r2 |                                          % c. 0
  <a, fis>4 <a, e>4 <b, g>4 <b, g>4 |           % c. 1
  <cis e>2 <cis e>4 <cis e>4 |                  % c. 2
  <cis e>2 <cis e>2 |                           % c. 3
  <d fis>2 <d g>2 |                             % c. 4
  <a, d>2 <g, d>2 |                             % c. 5
  <ais, d>2 <e a>2 |                            % c. 6
  <g, e>2 <g, e>2 |                             % c. 7
  <a, e>2 r2 |                                  % c. 8
  <a, fis>4 <a, e>4 <b, g>4 <b, g>4 |           % c. 9
  <cis e>2 <cis e>4 <cis e>4 |                  % c. 10
  <cis e>2 <cis e>2 |                           % c. 11
  <d fis>2 <d g>2 |                             % c. 12
  <a, d>2 <g, d>2 |                             % c. 13
  <ais, d>2 <e a>2 |                            % c. 14
  <g, e>2 <g, cis>2 |                           % c. 15
  <a, d>2 r2 |                                  % c. 16
}

pianoDer = { \clef treble \global \pianoDerT }

pianoIzqT = \fixed c {
  r2 |                                          % c. 0
  d4-. cis-. b,-. g,-. |                        % c. 1
  a,2-- cis4-. a,-. |                           % c. 2
  cis2-- a,2-- |                                % c. 3
  d2-- g,2-- |                                  % c. 4
  fis,2-- e,2-- |                               % c. 5
  bes,4-. d-. a,2-- |                           % c. 6
  g,2-- a,2-- |                                 % c. 7
  a,2-- r2 |                                    % c. 8
  d4-. cis-. b,-. g,-. |                        % c. 9
  a,2-- cis4-. a,-. |                           % c. 10
  cis2-- a,2-- |                                % c. 11
  d2-- g,2-- |                                  % c. 12
  fis,2-- e,2-- |                               % c. 13
  bes,4-. d-. a,2-- |                           % c. 14
  g,2-- ees,2-- |                               % c. 15
  d,2-- r2 |                                    % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqT }

pianoDin = \fixed c' {
  s2\mf |                                       % c. 0
  s1 |                                          % c. 1
  s1 |                                          % c. 2
  s1 |                                          % c. 3
  s1 |                                          % c. 4
  s1 |                                          % c. 5
  s1 |                                          % c. 6
  s1 |                                          % c. 7
  s1\p |                                        % c. 8
  s1 |                                          % c. 9
  s1 |                                          % c. 10
  s1 |                                          % c. 11
  s1 |                                          % c. 12
  s1 |                                          % c. 13
  s1 |                                          % c. 14
  s1 |                                          % c. 15
  s1 |                                          % c. 16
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
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
