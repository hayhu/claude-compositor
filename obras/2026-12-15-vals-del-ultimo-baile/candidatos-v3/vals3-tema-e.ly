\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema v3 (F5): tema 1–16, potencial 17–26

\header {
  title = "Tema E"
  subtitle = "candidato"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key c \minor
  \time 3/4
}
marcas = {
  \tempo "Tempo di valse, con fuoco" 4 = 144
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
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  \bar "|."
}

violinx = \fixed c' {
  c'2\f( d'4~ |  % c. 1
  d'4 es'2) |  % c. 2
  f'2( g'4~ |  % c. 3
  g'4 f'2) |  % c. 4
  es'2( d'4~ |  % c. 5
  d'4 c'2) |  % c. 6
  es'2( c'4) |  % c. 7
  b2 r4 |  % c. 8
  c'2( d'4~ |  % c. 9
  d'4 es'2) |  % c. 10
  f'2( g'4~ |  % c. 11
  g'4 as'2) |  % c. 12
  g'2( as'4~ |  % c. 13
  as'4 f'2) |  % c. 14
  es'2( d'4) |  % c. 15
  c'2 r4 |  % c. 16
  c'2\mp( d'4~ |  % c. 17
  d'4 es'2) |  % c. 18
  d'2( es'4~ |  % c. 19
  es'4 f'2) |  % c. 20
  es'2( f'4~ |  % c. 21
  f'4 g'2) |  % c. 22
  as'2( bes'4~ |  % c. 23
  bes'4 c''2) |  % c. 24
  c'2\p( d'4~ |  % c. 25
  d'4 e'2) |  % c. 26
}

violin = { \global \violinx }

pianoDerx = \fixed c' {
  R2. |  % c. 1
  R2. |  % c. 2
  R2. |  % c. 3
  R2. |  % c. 4
  R2. |  % c. 5
  R2. |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
  R2. |  % c. 9
  R2. |  % c. 10
  R2. |  % c. 11
  R2. |  % c. 12
  R2. |  % c. 13
  R2. |  % c. 14
  R2. |  % c. 15
  R2. |  % c. 16
  R2. |  % c. 17
  R2. |  % c. 18
  R2. |  % c. 19
  R2. |  % c. 20
  R2. |  % c. 21
  R2. |  % c. 22
  R2. |  % c. 23
  R2. |  % c. 24
  R2. |  % c. 25
  R2. |  % c. 26
}

pianoDer = { \clef treble \global \pianoDerx }

pianoIzqx = \fixed c {
  c4 <g c' es'>-. q-. |  % c. 1
  bes,4 <es g>-. q-. |  % c. 2
  as,4 <c f>-. q-. |  % c. 3
  g,4 <b, d>-. q-. |  % c. 4
  c4 <g c'>-. q-. |  % c. 5
  f,4 <as c'>-. q-. |  % c. 6
  fis,4 <a c' es'>-. q-. |  % c. 7
  g,4 <d g>-. r4 |  % c. 8
  c4 <g c' es'>-. q-. |  % c. 9
  bes,4 <es g>-. q-. |  % c. 10
  a,4 <c f>-. q-. |  % c. 11
  b,4 <d f>-. q-. |  % c. 12
  c4 <g c'>-. q-. |  % c. 13
  d4 <f as c'>-. q-. |  % c. 14
  g,4 <c es>-. <b, d f>-. |  % c. 15
  c4 <g c' es'>-. r4 |  % c. 16
  c4 <g c'>-. q-. |  % c. 17
  bes,4 <es g>-. q-. |  % c. 18
  g,4 <b, d>-. q-. |  % c. 19
  as,4 <c f>-. q-. |  % c. 20
  es4 <g bes>-. q-. |  % c. 21
  bes,4 <es g>-. q-. |  % c. 22
  f4 <as c'>-. q-. |  % c. 23
  es4 <g bes des'>-. q-. |  % c. 24
  c4 <g c'>-. q-. |  % c. 25
  c4 <g c'>-. q-. |  % c. 26
}

pianoIzq = { \clef bass \global \pianoIzqx }

pianoDin = {
  s2.\mp |  % c. 1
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
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
}

pianoPedal = {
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
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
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
