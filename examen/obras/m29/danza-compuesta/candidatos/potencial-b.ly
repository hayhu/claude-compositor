\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Potencial B"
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
  \bar "|."
}

violinF = \fixed c' {
  cis'8( d') | es'8( d') cis'-. d'4-> bes8 |                % c. 1
  es'8( d') cis'-. d'8( es') cis'-. |                       % c. 2
  d'8( es') d'-. es'8( f') es'-. |                          % c. 3
  f'8( g') f'-. d'4. |                                      % c. 4
  f'8( e') dis'-. e'4-> c'8 |                               % c. 5
  g'8( fis') eis'-. fis'4-> d'8 |                           % c. 6
}
pianoDerF = \fixed c' {
  r4 | r2. |                                                % c. 1
  r2. |                                                     % c. 2
  r2. |                                                     % c. 3
  r2. |                                                     % c. 4
  r2. |                                                     % c. 5
  r2. |                                                     % c. 6
}
pianoIzqF = \fixed c {
  r4 | g,4. g,4. |                                          % c. 1
  d,4. d,4. |                                               % c. 2
  bes,4. c4. |                                              % c. 3
  d4. d,4. |                                                % c. 4
  c4. c4. |                                                 % c. 5
  d4. d4. |                                                 % c. 6
}

violinM = \fixed c' {
  \key bes \major
  c'8( bes) a-. bes4-> g8 |                                 % c. 7
  a8( g) f-. f'4. |                                         % c. 8
}
pianoDerM = \fixed c' {
  \key bes \major
  r2. |                                                     % c. 7
  r2. |                                                     % c. 8
}
pianoIzqM = \fixed c {
  \key bes \major
  es4. es4. |                                               % c. 7
  f,4. bes,4. |                                             % c. 8
}

violin = { \global \violinF \violinM }
pianoDer = { \clef treble \global \pianoDerF \pianoDerM }
pianoIzq = { \clef bass \global \pianoIzqF \pianoIzqM }

pianoDin = {
  s4 | s2. |                                                % c. 1
  s2. |                                                     % c. 2
  s2. |                                                     % c. 3
  s2. |                                                     % c. 4
  s2. |                                                     % c. 5
  s2. |                                                     % c. 6
  s2. |                                                     % c. 7
  s2. |                                                     % c. 8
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

