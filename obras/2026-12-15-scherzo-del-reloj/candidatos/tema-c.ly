\version "2.24.4"
\include "compositor.ly"
\header { title = "Candidato C" subtitle = "ritmo fijo y altura móvil: la célula sube hasta la meta" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key g \major \time 3/4 }
marcas = {
  \tempo "Allegro vivace" 2. = 76
  s2.*16 \bar "|."
}
cello = \fixed c { \clef bass \global
  b4-.\p b-. b-. |  % c. 1
  c'4-. r4 d'-. |  % c. 2
  e'4-. e'-. e'-. |  % c. 3
  fis'4-. r4 g'-. |  % c. 4
  a'4-. a'-. a'-. |  % c. 5
  b'4-. r4 g'-. |  % c. 6
  e'4-. d'-. cis'-. |  % c. 7
  d'2 r4 |  % c. 8
  b4-. b-. b-. |  % c. 9
  c'4-. r4 d'-. |  % c. 10
  e'4-. e'-. e'-. |  % c. 11
  fis'4-. r4 g'-. |  % c. 12
  a'4-. a'-. a'-. |  % c. 13
  c''4-. r4 b'-. |  % c. 14
  a'4( g') fis'-. |  % c. 15
  b2 r4 |  % c. 16
}
pianoDer = \fixed c' { \clef treble \global
  r4 <d, g,>4-. r4 |  % c. 1
  r4 <e, a,>4-. r4 |  % c. 2
  r4 <g, c>4-. r4 |  % c. 3
  r4 <a, c>4-. r4 |  % c. 4
  r4 <a, d>4-. r4 |  % c. 5
  r4 <d g>4-. r4 |  % c. 6
  r4 <e, g,>4-. r4 |  % c. 7
  r4 <fis, a,>4-. r4 |  % c. 8
  r4 <d, g,>4-. r4 |  % c. 9
  r4 <e, a,>4-. r4 |  % c. 10
  r4 <g, c>4-. r4 |  % c. 11
  r4 <a, c>4-. r4 |  % c. 12
  r4 <a, d>4-. r4 |  % c. 13
  r4 <e g>4-. r4 |  % c. 14
  r4 <c fis>4-. r4 |  % c. 15
  r4 <d, g,>4-. r4 |  % c. 16
}
pianoIzq = \fixed c { \clef bass \global
  g,4-. r2 |  % c. 1
  a,4-. r2 |  % c. 2
  c4-. r2 |  % c. 3
  d4-. r2 |  % c. 4
  fis,4-. r2 |  % c. 5
  g,4-. r2 |  % c. 6
  a,4-. r2 |  % c. 7
  d4-. r2 |  % c. 8
  g,4-. r2 |  % c. 9
  a,4-. r2 |  % c. 10
  c4-. r2 |  % c. 11
  d4-. r2 |  % c. 12
  fis,4-. r2 |  % c. 13
  e,4-. r2 |  % c. 14
  d4-. r2 |  % c. 15
  g,4-. r2 |  % c. 16
}
pianoDin = { s2.\p s2.*15 }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
