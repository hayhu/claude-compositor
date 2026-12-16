\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema D"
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
  d'8-. d'-. d'-. d'8( c') d'-. |  % c. 1
  c'4. c'8( bes) c'-. |  % c. 2
  bes8-. bes-. bes-. bes8( a) bes-. |  % c. 3
  a4.~ a8 g-. fis-. |  % c. 4
  g8-.\< a-. bes-. c'-. d'-. es'-. |  % c. 5
  es'4(\mf d'8) c'4( bes8) |  % c. 6
  a8-. bes-. c'-. d'-. es'-. fis'-. |  % c. 7
  g'4.~ g'8( fis') d'-.\p |  % c. 8
  d'8-.\p d'-. d'-. d'8( c') d'-. |  % c. 9
  c'4. c'8( bes) c'-. |  % c. 10
  bes8-. bes-. bes-. bes8( a) bes-. |  % c. 11
  a4.~ a8 g-. fis-. |  % c. 12
  g8-.\< a-. bes-. c'-. d'-. es'-. |  % c. 13
  f'4.~\f f'8( es') d'-. |  % c. 14
  es'8( d') c'-. a4( fis8) |  % c. 15
  g4. r4. |  % c. 16
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r8 |  % c. 1 (anacrusa)
  <bes, d>2. |  % c. 1
  <d fis>2. |  % c. 2
  <d g>2. |  % c. 3
  <a, d>2. |  % c. 4
  <d g>2. |  % c. 5
  <a, es>4. <fis, a,>4. |  % c. 6
  <a, c>2. |  % c. 7
  <a, d>2. |  % c. 8
  <bes, d>2. |  % c. 9
  <d fis>2. |  % c. 10
  <d g>2. |  % c. 11
  <a, d>2. |  % c. 12
  <c es>2. |  % c. 13
  <a, es>4. <bes, d>4. |  % c. 14
  <g, c>4. <a, c>4. |  % c. 15
  <g, bes,>4. r4. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r8 |  % c. 1 (anacrusa)
  g,4.~ g,4 g,8 |  % c. 1
  a,4. a,4 a,8 |  % c. 2
  bes,4. bes,4. |  % c. 3
  c4. c4 c8 |  % c. 4
  bes,4. bes,4 bes,8 |  % c. 5
  c4. d4. |  % c. 6
  d,4 d8 d,4 d8 |  % c. 7
  d,4.~ d,4 r8 |  % c. 8
  g,4.~ g,4 g,8 |  % c. 9
  a,4. a,4 a,8 |  % c. 10
  bes,4. bes,4. |  % c. 11
  c4. c4 c8 |  % c. 12
  c4. c4 c8 |  % c. 13
  f,4. bes,4. |  % c. 14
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
  s2. |  % c. 5
  s2.\mf |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2.\p |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2.\f |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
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
