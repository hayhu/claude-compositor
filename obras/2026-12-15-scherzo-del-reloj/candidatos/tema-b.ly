\version "2.24.4"
\include "compositor.ly"
\header { title = "Candidato B" subtitle = "nota repetida y salto de 8.ª a contratiempo que vuelve" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key g \major \time 3/4 }
marcas = {
  \tempo "Allegro vivace" 2. = 76
  s2.*16 \bar "|."
}
cello = \fixed c { \clef bass \global
  d'4-.\p d'-. d'-. |  % c. 1
  d'4-. r4 d''8( c'') |  % c. 2
  b4-. b-. b-. |  % c. 3
  b4-. r4 b'8( a') |  % c. 4
  c'4-. c'-. c'-. |  % c. 5
  c'4-. r4 c''8( b') |  % c. 6
  e'4-. d'-. cis'-. |  % c. 7
  d'2 r4 |  % c. 8
  d'4-. d'-. d'-. |  % c. 9
  d'4-. r4 d''8( c'') |  % c. 10
  b4-. b-. b-. |  % c. 11
  b4-. r4 b'8( a') |  % c. 12
  c'4-. c'-. c'-. |  % c. 13
  c'4-. r4 c''8( b') |  % c. 14
  a'4( g') fis'-. |  % c. 15
  b2 r4 |  % c. 16
}
pianoDer = \fixed c' { \clef treble \global
  r4 <g, b,>4-. r4 |  % c. 1
  r4 <a, c>4-. r4 |  % c. 2
  r4 <d, g,>4-. r4 |  % c. 3
  r4 <d, g,>4-. r4 |  % c. 4
  r4 <e, g,>4-. r4 |  % c. 5
  r4 <e, g,>4-. r4 |  % c. 6
  r4 <e, g,>4-. r4 |  % c. 7
  r4 <fis, a,>4-. r4 |  % c. 8
  r4 <g, b,>4-. r4 |  % c. 9
  r4 <a, c>4-. r4 |  % c. 10
  r4 <d, g,>4-. r4 |  % c. 11
  r4 <d, g,>4-. r4 |  % c. 12
  r4 <e, g,>4-. r4 |  % c. 13
  r4 <fis, a,>4-. r4 |  % c. 14
  r4 <c fis>4-. r4 |  % c. 15
  r4 <d, g,>4-. r4 |  % c. 16
}
pianoIzq = \fixed c { \clef bass \global
  g,4-. r2 |  % c. 1
  fis,4-. r2 |  % c. 2
  g,4-. r2 |  % c. 3
  g,4-. r2 |  % c. 4
  a,4-. r2 |  % c. 5
  a,4-. r2 |  % c. 6
  a,4-. r2 |  % c. 7
  d4-. r2 |  % c. 8
  g,4-. r2 |  % c. 9
  fis,4-. r2 |  % c. 10
  g,4-. r2 |  % c. 11
  g,4-. r2 |  % c. 12
  a,4-. r2 |  % c. 13
  d4-. r2 |  % c. 14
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
