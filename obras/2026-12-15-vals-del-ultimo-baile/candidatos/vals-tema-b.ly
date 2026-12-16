\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema (F5): tema 1–16, potencial 17–26

\header {
  title = "Tema B"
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
  g4.\f( as8 g fis) |  % c. 1
  g4( as b) |  % c. 2
  c'4.( d'8 c' b) |  % c. 3
  c'4( d' es') |  % c. 4
  f'4.( g'8 f' e') |  % c. 5
  f'4( as' g') |  % c. 6
  as'2( g'4) |  % c. 7
  f'4( d' b) |  % c. 8
  g4.( as8 g fis) |  % c. 9
  g4( as b) |  % c. 10
  c'4.( d'8 c' b) |  % c. 11
  c'4( d' es') |  % c. 12
  f'4.( g'8 f' e') |  % c. 13
  f'4( as' g') |  % c. 14
  es'4.( d'8 c' b) |  % c. 15
  c'2 r4 |  % c. 16
  g4.\mf( as8 g fis) |  % c. 17
  g4.( as8 g fis) |  % c. 18
  g8( as g fis g as) |  % c. 19
  g8( fis g as g4) |  % c. 20
  c'4.( des'8 c' b) |  % c. 21
  c'4( des' es') |  % c. 22
  bes4.( c'8 bes a) |  % c. 23
  bes4( c' d') |  % c. 24
  g4.\p( a8 g fis) |  % c. 25
  g4( a b) |  % c. 26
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
  es4 <g c'>4-. q-. |  % c. 2
  f,4 <c f as>4-. q-. |  % c. 3
  as,4 <c es as>4-. q-. |  % c. 4
  d4 <f as c'>4-. q-. |  % c. 5
  g,4 <b, d f>4-. q-. |  % c. 6
  g,4 <b, f g>4-. q-. |  % c. 7
  g,4 <b, d f>4-. r4 |  % c. 8
  c4 <g c' es'>4-. q-. |  % c. 9
  es4 <g c'>4-. q-. |  % c. 10
  f,4 <c f as>4-. q-. |  % c. 11
  as,4 <c es as>4-. q-. |  % c. 12
  d4 <f as c'>4-. q-. |  % c. 13
  g,4 <b, d f>4-. q-. |  % c. 14
  g,4 <c es g>-. <b, d f>-. |  % c. 15
  c4 <g c' es'>4-. r4 |  % c. 16
  c4 <g c' es'>4-. q-. |  % c. 17
  b,4 <d f g>4-. q-. |  % c. 18
  es4 <g c'>4-. q-. |  % c. 19
  g,4 <b, d f>4-. q-. |  % c. 20
  f,4 <c f as>4-. q-. |  % c. 21
  as,4 <c f as>4-. q-. |  % c. 22
  es4 <g bes es'>4-. q-. |  % c. 23
  g,4 <es g bes>4-. q-. |  % c. 24
  c4 <e g c'>4-. q-. |  % c. 25
  e4 <g c'>4-. q-. |  % c. 26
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
