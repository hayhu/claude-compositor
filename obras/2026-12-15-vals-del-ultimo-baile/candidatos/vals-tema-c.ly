\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema (F5): tema 1–16, potencial 17–26

\header {
  title = "Tema C"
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
  g8\f( as g fis g c') |  % c. 1
  es'8( d' c' b c' d') |  % c. 2
  g'2.( |  % c. 3
  g'4 f' d') |  % c. 4
  f8( g f e f b) |  % c. 5
  d'8( c' b a b d') |  % c. 6
  f'2.( |  % c. 7
  f'4 es' d') |  % c. 8
  g8( as g fis g c') |  % c. 9
  es'8( d' c' b c' d') |  % c. 10
  g'2.( |  % c. 11
  g'4 f' d') |  % c. 12
  as8( bes as g as c') |  % c. 13
  f'8( es' d' c' d' f') |  % c. 14
  as'2( g'4) |  % c. 15
  es'2 r4 |  % c. 16
  g8\mf( as g fis g c') |  % c. 17
  g8( as g fis g c') |  % c. 18
  g8( as g fis g as) |  % c. 19
  g8( as g fis g4) |  % c. 20
  c'8( des' c' b c' f') |  % c. 21
  as'2. |  % c. 22
  bes8( c' bes a bes es') |  % c. 23
  g'2. |  % c. 24
  g8\p( a g fis g c') |  % c. 25
  e'2. |  % c. 26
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
  c4 <g c' es'>4-. q-. |  % c. 1
  g,4 <g c' es'>4-. q-. |  % c. 2
  b,4 <d f g>4-. q-. |  % c. 3
  g,4 <b, d f>4-. q-. |  % c. 4
  d4 <f g b>4-. q-. |  % c. 5
  b,4 <d f g>4-. q-. |  % c. 6
  f,4 <as c' d'>4-. q-. |  % c. 7
  g,4 <b, d f>4-. r4 |  % c. 8
  c4 <g c' es'>4-. q-. |  % c. 9
  g,4 <g c' es'>4-. q-. |  % c. 10
  b,4 <d f g>4-. q-. |  % c. 11
  g,4 <b, d f>4-. q-. |  % c. 12
  f,4 <c f as>4-. q-. |  % c. 13
  d4 <f as c'>4-. q-. |  % c. 14
  g,4 <c es g>-. <b, d f>-. |  % c. 15
  c4 <g c' es'>4-. r4 |  % c. 16
  c4 <g c' es'>4-. q-. |  % c. 17
  b,4 <d f g>4-. q-. |  % c. 18
  es4 <g c'>4-. q-. |  % c. 19
  g,4 <b, d f>4-. q-. |  % c. 20
  f,4 <c f as>4-. q-. |  % c. 21
  c4 <f as>4-. q-. |  % c. 22
  es4 <g bes es'>4-. q-. |  % c. 23
  g,4 <es g bes>4-. q-. |  % c. 24
  c4 <e g c'>4-. q-. |  % c. 25
  g,4 <e g c'>4-. q-. |  % c. 26
}

pianoIzq = { \clef bass \global \pianoIzqx }

pianoDin = {
  s2.\mf |  % c. 1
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
  s2.\mp |  % c. 17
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
