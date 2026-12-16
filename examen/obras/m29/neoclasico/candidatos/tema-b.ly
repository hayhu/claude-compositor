\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema B (subida con la 7.ª en blanca)"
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
  fis4-. g-. |                                  % c. 0
  a4-. d'-. cis'2-- |                           % c. 1
  b4-. e'-. d'2-- |                             % c. 2
  cis'4-. fis'-. g'2-- |                        % c. 3
  fis'2-- d'8( e' fis' g') |                    % c. 4
  a'4-. a'-. b'2-- |                            % c. 5
  bes'4-. f'-. e'-. cis'-. |                    % c. 6
  d'4-. b-. cis'-. b-. |                        % c. 7
  a2-- fis4-. g-. |                             % c. 8
  a4-. d'-. cis'2-- |                           % c. 9
  b4-. e'-. d'2-- |                             % c. 10
  cis'4-. fis'-. g'2-- |                        % c. 11
  fis'2-- d'8( e' fis' g') |                    % c. 12
  a'4-. a'-. b'2-- |                            % c. 13
  bes'4-. f'-. e'-. cis'-. |                    % c. 14
  d'4-. e'-. g'2-- |                            % c. 15
  fis'2-- r2 |                                  % c. 16
}

violin = { \global \violinT \bar "|." }

pianoDerT = \fixed c' {
  r2 |                                          % c. 0
  <a, fis>4 <g, d>4 <a, fis>4 <a, fis>4 |       % c. 1
  <b, d>4 <a, cis>4 <d fis>4 <d g>4 |           % c. 2
  <a, e>4 <d b>4 <e g>4 <e g>4 |                % c. 3
  <fis a>2 <fis b>2 |                           % c. 4
  <fis a>2 <d g>2 |                             % c. 5
  <d f>2 <e a>2 |                               % c. 6
  <b, d>2 <cis a>2 |                            % c. 7
  <cis e>2 r2 |                                 % c. 8
  <a, fis>4 <g, d>4 <a, fis>4 <a, fis>4 |       % c. 9
  <b, d>4 <a, cis>4 <d fis>4 <d g>4 |           % c. 10
  <a, e>4 <d b>4 <e g>4 <e g>4 |                % c. 11
  <fis a>2 <fis b>2 |                           % c. 12
  <fis a>2 <d g>2 |                             % c. 13
  <d f>2 <e a>2 |                               % c. 14
  <e b>2 <cis ais>2 |                           % c. 15
  <a, fis>2 r2 |                                % c. 16
}

pianoDer = { \clef treble \global \pianoDerT }

pianoIzqT = \fixed c {
  r2 |                                          % c. 0
  d4-. e-. fis-. d-. |                          % c. 1
  g,4-. a,-. b,-. g,-. |                        % c. 2
  a,4-. b,-. cis-. a,-. |                       % c. 3
  d2-- b,2-- |                                  % c. 4
  fis,2-- g,2-- |                               % c. 5
  bes,4-. d-. a,2-- |                           % c. 6
  g,2-- a,2-- |                                 % c. 7
  a,2-- r2 |                                    % c. 8
  d4-. e-. fis-. d-. |                          % c. 9
  g,4-. a,-. b,-. g,-. |                        % c. 10
  a,4-. b,-. cis-. a,-. |                       % c. 11
  d2-- b,2-- |                                  % c. 12
  fis,2-- g,2-- |                               % c. 13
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
