\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema B"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
  \partial 8
}
marcas = {
  \tempo "Allegro" 4. = 112
  s8 |  % c. 1 (anacrusa)
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  \bar "|."
}

violinA = \fixed c' {
  d8\p |  % c. 1 (anacrusa)
  d8-. d-. d-. d8-. d'( c') |  % c. 1
  bes4( a8) g4( fis8) |  % c. 2
  c8-. c-. c-. c8-. c'( bes) |  % c. 3
  a4( g8) fis4( d8) |  % c. 4
  es8-.\mf es-. es-. es8-. es'( d') |  % c. 5
  c'4( bes8) a4( g8) |  % c. 6
  fis8-. g-. a-. bes-. c'-. a-. |  % c. 7
  d'4. r4 d8 |  % c. 8
  d8-.\p d-. d-. d8-. d'( c') |  % c. 9
  bes4( a8) g4( fis8) |  % c. 10
  c8-. c-. c-. c8-. c'( bes) |  % c. 11
  a4( g8) fis4( d8) |  % c. 12
  es8-.\mf es-. es-. es8-. es'( d') |  % c. 13
  c'4( bes8) a4( g8) |  % c. 14
  c'8-. bes-. a-. g8( fis a) |  % c. 15
  bes4.\mf r4. |  % c. 16
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r8 |  % c. 1 (anacrusa)
  <g, bes,>2. |  % c. 1
  <g, bes,>4. <c fis>4. |  % c. 2
  <es, g,>2. |  % c. 3
  <c fis>4. <a, c>4. |  % c. 4
  <g, bes,>2. |  % c. 5
  <es g>4. <c fis>4. |  % c. 6
  <a, c>4. <c fis>4. |  % c. 7
  <a, d>4. r4. |  % c. 8
  <g, bes,>2. |  % c. 9
  <g, bes,>4. <c fis>4. |  % c. 10
  <es, g,>2. |  % c. 11
  <c fis>4. <a, c>4. |  % c. 12
  <g, bes,>2. |  % c. 13
  <es g>4. <c fis>4. |  % c. 14
  <es g>4. <a, c>4. |  % c. 15
  <d g>4. r4. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r8 |  % c. 1 (anacrusa)
  g,4. g,4. |  % c. 1
  g,4. d,4. |  % c. 2
  c4. c4. |  % c. 3
  d4. d,4. |  % c. 4
  g,4. g,4. |  % c. 5
  c4. d4. |  % c. 6
  d,4. d4. |  % c. 7
  d,4. r4. |  % c. 8
  g,4. g,4. |  % c. 9
  g,4. d,4. |  % c. 10
  c4. c4. |  % c. 11
  d4. d,4. |  % c. 12
  g,4. g,4. |  % c. 13
  c4. d4. |  % c. 14
  c4. d4. |  % c. 15
  g,4. r4. |  % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqA }

pianoDin = {
  s8 |  % c. 1 (anacrusa)
  s2.\p |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2.\mf |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2.\p |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2.\mf |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2.\mf |  % c. 16
}

pianoPedal = {
  s8 |  % c. 1 (anacrusa)
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
