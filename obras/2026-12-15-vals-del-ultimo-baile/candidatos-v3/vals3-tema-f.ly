\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema v3 (F5): tema 1–16, potencial 17–26

\header {
  title = "Tema F"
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
  c'4.\f( d'8 es'4) |  % c. 1
  d'4( as'8 g' d'4) |  % c. 2
  b4.( c'8 d'4) |  % c. 3
  es'4( c''8 bes' g'4) |  % c. 4
  as'4.( g'8 f'4) |  % c. 5
  f'4.( es'8 d'4) |  % c. 6
  es'4( d' c') |  % c. 7
  b2 r4 |  % c. 8
  c'4.( d'8 es'4) |  % c. 9
  d'4( as'8 g' d'4) |  % c. 10
  b4.( c'8 d'4) |  % c. 11
  es'4( c''8 bes' g'4) |  % c. 12
  as'4.( bes'8 c''4) |  % c. 13
  c''2( a'4) |  % c. 14
  c''4( b' d') |  % c. 15
  c'2 r4 |  % c. 16
  c'4.\mp( d'8 es'4) |  % c. 17
  c'4.( d'8 es'4) |  % c. 18
  d'4.( es'8 f'4) |  % c. 19
  es'2 r4 |  % c. 20
  es'4.( f'8 g'4) |  % c. 21
  f'4( c''8 bes' f'4) |  % c. 22
  f'4.( g'8 as'4) |  % c. 23
  g'4( des''8 c'' g'4) |  % c. 24
  c'4.\p( d'8 e'4) |  % c. 25
  d'4( a'8 g' d'4) |  % c. 26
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
  b,4 <d f g>-. q-. |  % c. 2
  g,4 <d f>-. q-. |  % c. 3
  c4 <g c' es'>-. q-. |  % c. 4
  as,4 <c es>-. q-. |  % c. 5
  f,4 <as c'>-. q-. |  % c. 6
  g,4 <b, d>-. <b, d f>-. |  % c. 7
  g,4 <d f>-. r4 |  % c. 8
  c4 <g c' es'>-. q-. |  % c. 9
  b,4 <d f g>-. q-. |  % c. 10
  as,4 <d f>-. q-. |  % c. 11
  g,4 <c es>-. q-. |  % c. 12
  f,4 <as c'>-. q-. |  % c. 13
  fis,4 <a c' es'>-. q-. |  % c. 14
  g,4 <d f>-. q-. |  % c. 15
  c4 <g c' es'>-. r4 |  % c. 16
  c4 <g c' es'>-. q-. |  % c. 17
  c4 <g c' es'>-. q-. |  % c. 18
  g,4 <b, d f>-. q-. |  % c. 19
  c4 <g c'>-. r4 |  % c. 20
  es4 <g bes>-. q-. |  % c. 21
  d4 <f as bes>-. q-. |  % c. 22
  f4 <as c'>-. q-. |  % c. 23
  e4 <g bes des'>-. q-. |  % c. 24
  c4 <g c' e'>-. q-. |  % c. 25
  b,4 <d f g>-. q-. |  % c. 26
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
