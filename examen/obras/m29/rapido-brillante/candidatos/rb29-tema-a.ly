\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema A"
  subtitle = "candidato de tema (F5)"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

marcas = {
  \tempo "Allegro brillante" 4 = 132 \mark \default s2 |    % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2 |                                                      % c. 5
  s2 |                                                      % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2 |                                                      % c. 13
  s2 |                                                      % c. 14
  s2 |                                                      % c. 15
  s2 \bar "|." |                                            % c. 16
}

violinA = \fixed c' {
  cis'8-.\p cis'16( d') cis'8-. e'8-. |                     % c. 1
  e'16( d' cis' b) cis'4 |                                  % c. 2
  b8-. b16( cis') b8-. d'8-. |                              % c. 3
  d'16( cis' b a) b4 |                                      % c. 4
  cis'16(\< d' e' fis') g'4~ |                              % c. 5
  g'16( fis') e'8-. fis'16( e') d'8-.\! |                   % c. 6
  d'16( cis' b cis') a16( b c' a) |                         % c. 7
  b4 r4 |                                                   % c. 8
  cis'8-. cis'16( d') cis'8-. e'8-. |                       % c. 9
  e'16( d' cis' b) cis'4 |                                  % c. 10
  b8-. b16( cis') b8-. d'8-. |                              % c. 11
  d'16( cis' b a) b4 |                                      % c. 12
  cis'16(\< d' e' fis') g'4~ |                              % c. 13
  g'16( fis') e'8-. a'8-. fis'8-.\f |                       % c. 14
  fis'16( e' d' b) d'16( cis' b gis) |                      % c. 15
  a4 r4 |                                                   % c. 16
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  e4 e4 |                                                   % c. 1
  d4 e4 |                                                   % c. 2
  fis4 fis4 |                                               % c. 3
  e4 gis4 |                                                 % c. 4
  cis4 e4 |                                                 % c. 5
  d4 fis4 |                                                 % c. 6
  fis4 fis4 |                                               % c. 7
  e2 |                                                      % c. 8
  e4 e4 |                                                   % c. 9
  d4 e4 |                                                   % c. 10
  fis4 fis4 |                                               % c. 11
  e4 gis4 |                                                 % c. 12
  cis4 e4 |                                                 % c. 13
  d4 fis4 |                                                 % c. 14
  a4 e4 |                                                   % c. 15
  e2 |                                                      % c. 16
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  a,4 a,4 |                                                 % c. 1
  gis,4 a,4 |                                               % c. 2
  d4 d4 |                                                   % c. 3
  e4 e4 |                                                   % c. 4
  a,4 g,4 |                                                 % c. 5
  fis,4 fis,4 |                                             % c. 6
  d,4 dis,4 |                                               % c. 7
  e,4 r4 |                                                  % c. 8
  a,4 a,4 |                                                 % c. 9
  gis,4 a,4 |                                               % c. 10
  d4 d4 |                                                   % c. 11
  e4 e4 |                                                   % c. 12
  a,4 g,4 |                                                 % c. 13
  fis,4 fis,4 |                                             % c. 14
  d,4 e,4 |                                                 % c. 15
  a,4 r4 |                                                  % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqA }

pianoDin = {
  s2\p |                                                    % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2 |                                                      % c. 5
  s2 |                                                      % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2 |                                                      % c. 13
  s2 |                                                      % c. 14
  s2 |                                                      % c. 15
  s2 |                                                      % c. 16
}

pianoPedal = {
  s2 |                                                      % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2 |                                                      % c. 5
  s2 |                                                      % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2 |                                                      % c. 13
  s2 |                                                      % c. 14
  s2 |                                                      % c. 15
  s2 |                                                      % c. 16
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
