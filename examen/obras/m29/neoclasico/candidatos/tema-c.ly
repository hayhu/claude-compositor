\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema C (giro y séptimas)"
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
  a4-. d'-. |                                   % c. 0
  fis'4-. e'8( d') e'4-. cis'-. |               % c. 1
  d'2-- e'4-. fis'-. |                          % c. 2
  g'4-. fis'8( e') fis'4-. d'-. |               % c. 3
  e'2-- a4-. g'-. |                             % c. 4
  fis'4-. b-. a'-. g'-. |                       % c. 5
  f'4-. d'-. e'-. cis'-. |                      % c. 6
  d'4-. b-. cis'-. d'-. |                       % c. 7
  e'2-- a4-. d'-. |                             % c. 8
  fis'4-. e'8( d') e'4-. cis'-. |               % c. 9
  d'2-- e'4-. fis'-. |                          % c. 10
  g'4-. fis'8( e') fis'4-. d'-. |               % c. 11
  e'2-- a4-. g'-. |                             % c. 12
  fis'4-. b-. a'-. g'-. |                       % c. 13
  f'4-. d'-. e'-. cis'-. |                      % c. 14
  d'4-. e'-. g'2-- |                            % c. 15
  fis'2-- r2 |                                  % c. 16
}

violin = { \global \violinT \bar "|." }

pianoDerT = \fixed c' {
  r2 |                                          % c. 0
  <a, fis>2 <e a>2 |                            % c. 1
  <b, fis>2 <cis a>4 <d fis>4 |                 % c. 2
  <e b>2 <fis a>2 |                             % c. 3
  <cis a>2 <cis g>2 |                           % c. 4
  <a, fis>2 <a, e>4 <a, e>4 |                   % c. 5
  <ais, d>2 <cis e>2 |                          % c. 6
  <b, e>2 <g, e>2 |                             % c. 7
  <a, e>2 r2 |                                  % c. 8
  <a, fis>2 <e a>2 |                            % c. 9
  <b, fis>2 <cis a>4 <d fis>4 |                 % c. 10
  <e b>2 <fis a>2 |                             % c. 11
  <cis a>2 <cis g>2 |                           % c. 12
  <a, fis>2 <a, e>4 <a, e>4 |                   % c. 13
  <ais, d>2 <cis e>2 |                          % c. 14
  <b, e>2 <ais, cis>2 |                         % c. 15
  <d fis>2 r2 |                                 % c. 16
}

pianoDer = { \clef treble \global \pianoDerT }

pianoIzqT = \fixed c {
  r2 |                                          % c. 0
  d2-- a,2-- |                                  % c. 1
  b,2-- a,4-. g,-. |                            % c. 2
  e,2-- d2-- |                                  % c. 3
  a,2-- a,2-- |                                 % c. 4
  d4-. d-. cis-. cis-. |                        % c. 5
  bes,2-- a,2-- |                               % c. 6
  g,2-- a,2-- |                                 % c. 7
  a,2-- r2 |                                    % c. 8
  d2-- a,2-- |                                  % c. 9
  b,2-- a,4-. g,-. |                            % c. 10
  e,2-- d2-- |                                  % c. 11
  a,2-- a,2-- |                                 % c. 12
  d4-. d-. cis-. cis-. |                        % c. 13
  bes,2-- a,2-- |                               % c. 14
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
