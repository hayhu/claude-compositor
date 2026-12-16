\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Potencial C"
  subtitle = "prueba de potencial (F5)"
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
  s2 \bar "|." |                                            % c. 8
}

violinA = \fixed c' {
  a8-.\p a16( b) cis'8-. a'8-. |                            % c. 1
  gis8-. gis16( a) b8-. gis'8-. |                           % c. 2
  a16( b cis' a') gis16( a b gis') |                        % c. 3
  fis'16( e' d' b) cis'4 |                                  % c. 4
  d'8-. d'16( e') fis'8-. d''8-. |                          % c. 5
  e'8-. e'16( fis') gis'8-. e''8-. |                        % c. 6
  a8-. a16( b) c'8-. a'8-. |                                % c. 7
  f'16( e' d' b) c'4 |                                      % c. 8
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  e4 e4 |                                                   % c. 1
  d4 d4 |                                                   % c. 2
  cis4 d4 |                                                 % c. 3
  cis2 |                                                    % c. 4
  fis4 fis4 |                                               % c. 5
  gis4 gis4 |                                               % c. 6
  e4 e4 |                                                   % c. 7
  d4 c4 |                                                   % c. 8
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  a,4 a,4 |                                                 % c. 1
  e,4 e,4 |                                                 % c. 2
  a,4 e,4 |                                                 % c. 3
  a,4 r4 |                                                  % c. 4
  d4 d4 |                                                   % c. 5
  e4 e4 |                                                   % c. 6
  a,4 a,4 |                                                 % c. 7
  e,4 a,4 |                                                 % c. 8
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
