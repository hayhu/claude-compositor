\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema A"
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
  d'8-. c'-. d'-. es'4( d'8) |  % c. 1
  bes8-. a-. g-. a4. |  % c. 2
  c'8-. bes-. c'-. d'4( c'8) |  % c. 3
  a16( bes a8) fis-. g4. |  % c. 4
  es'8-.\mf d'-. es'-. f'4( es'8) |  % c. 5
  d'8-. c'-. d'-. es'4( d'8) |  % c. 6
  g8-. a-. bes-. c'4( a8) |  % c. 7
  bes8( a) g-. fis4 d'8 |  % c. 8
  d'8-.\p c'-. d'-. es'4( d'8) |  % c. 9
  bes8-. a-. g-. a4. |  % c. 10
  c'8-. bes-. c'-. d'4( c'8) |  % c. 11
  a16( bes a8) fis-. g4. |  % c. 12
  es'8-.\< d'-. es'-. f'4( es'8) |  % c. 13
  d'8-. c'-. d'-. es'4( d'8) |  % c. 14
  g8-. a-. bes-. c'8( bes a) |  % c. 15
  bes4.\mf r4. |  % c. 16
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r8 |  % c. 1 (anacrusa)
  <bes, d>4. <g, bes,>4. |  % c. 1
  <bes, d>4. <a, d>4. |  % c. 2
  <d fis>4. <d g>4. |  % c. 3
  <c es>4. <bes, d>4. |  % c. 4
  <es g>4. <c es>4. |  % c. 5
  <d f>4. <g, bes,>4. |  % c. 6
  <g, c>2. |  % c. 7
  <a, d>2. |  % c. 8
  <bes, d>4. <g, bes,>4. |  % c. 9
  <bes, d>4. <a, d>4. |  % c. 10
  <d fis>4. <d g>4. |  % c. 11
  <c es>4. <bes, d>4. |  % c. 12
  <es g>4. <c es>4. |  % c. 13
  <d f>4. <g, bes,>4. |  % c. 14
  <g, c>4. <fis, d>4. |  % c. 15
  <g, d>4. r4. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r8 |  % c. 1 (anacrusa)
  g,4.~ g,4 g,8 |  % c. 1
  g,4. fis,4. |  % c. 2
  a,4 a,8 bes,4. |  % c. 3
  c4. bes,4. |  % c. 4
  c4 c8 a,4. |  % c. 5
  bes,4. g,4. |  % c. 6
  e,4. es,4. |  % c. 7
  d,4 d8 d4 r8 |  % c. 8
  g,4.~ g,4 g,8 |  % c. 9
  g,4. fis,4. |  % c. 10
  a,4 a,8 bes,4. |  % c. 11
  c4. bes,4. |  % c. 12
  c4 c8 a,4. |  % c. 13
  bes,4. g,4. |  % c. 14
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
  s2. |  % c. 13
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
