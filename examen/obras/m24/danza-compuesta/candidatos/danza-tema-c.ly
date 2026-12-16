\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema C"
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
  d'8\p |  % c. 1 (anacrusa)
  es'4( d'8) c'4( bes8) |  % c. 1
  a4( bes8) c'4( a8) |  % c. 2
  d'4( c'8) bes4( a8) |  % c. 3
  g4( fis8) g4. |  % c. 4
  c'4(\mf bes8) a4( g8) |  % c. 5
  fis4( g8) a4( bes8) |  % c. 6
  c'4( es'8) d'4( c'8) |  % c. 7
  bes4( a8) a4 d'8 |  % c. 8
  es'4(\p d'8) c'4( bes8) |  % c. 9
  a4( bes8) c'4( a8) |  % c. 10
  d'4( c'8) bes4( a8) |  % c. 11
  g4( fis8) g4. |  % c. 12
  c'4(\mf bes8) a4( g8) |  % c. 13
  fis4( g8) a4( bes8) |  % c. 14
  es'4( c'8) a4( c'8) |  % c. 15
  bes4.\mf r4. |  % c. 16
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r8 |  % c. 1 (anacrusa)
  g,8 bes, d g, bes, d |  % c. 1
  fis,8 a, d fis, a, c |  % c. 2
  f,8 bes, d f, a, d |  % c. 3
  e,8 g, c es, g, c |  % c. 4
  es,8 g, c es, g, c |  % c. 5
  fis,8 a, c fis, a, d |  % c. 6
  es,8 g, c d, fis, c |  % c. 7
  d,8 fis, a, d, fis, a, |  % c. 8
  g,8 bes, d g, bes, d |  % c. 9
  fis,8 a, d fis, a, c |  % c. 10
  f,8 bes, d f, a, d |  % c. 11
  e,8 g, c es, g, c |  % c. 12
  es,8 g, c es, g, c |  % c. 13
  fis,8 a, c fis, a, d |  % c. 14
  es,8 g, c d, fis, c |  % c. 15
  <g, bes, d>4. r4. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r8 |  % c. 1 (anacrusa)
  g,4. g,4. |  % c. 1
  fis,4. fis,4. |  % c. 2
  f,4. f,4. |  % c. 3
  e,4. es,4. |  % c. 4
  c4. c4. |  % c. 5
  d4. d,4. |  % c. 6
  c4. d4. |  % c. 7
  d,4. d,4 r8 |  % c. 8
  g,4. g,4. |  % c. 9
  fis,4. fis,4. |  % c. 10
  f,4. f,4. |  % c. 11
  e,4. es,4. |  % c. 12
  c4. c4. |  % c. 13
  d4. d,4. |  % c. 14
  es,4. d,4. |  % c. 15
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
