\version "2.24.4"
\include "compositor.ly"

%% clímax a

\header {
  title = "Fragmento"
  subtitle = ""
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
  \bar "|."
}

violinx = \fixed c' {
  \key c \minor
  f'2(\< es'4) |  % c. 1
  g'4( a' bes') |  % c. 2
  c''2( a'4) |  % c. 3
  c''2( b'4) |  % c. 4
  c''2.\f |  % c. 5
  c'8(\< d' es' d' es' fis') |  % c. 6
}

violiny = \fixed c' {
  \key c \major
  g'2.~\f |  % c. 7
  g'4 a'( g') |  % c. 8
  fis'4( g' a') |  % c. 9
  c''2( b'4) |  % c. 10
  d''2(\< c''4) |  % c. 11
  e''2.\ff |  % c. 12
  e''4( d'' b') |  % c. 13
  c''2\> r4 |  % c. 14
  r4 <g c'>4-.\mf q-. |  % c. 15
  r4 <b d'>4-. q-. |  % c. 16
  r4 <g bes>4-. q-. |  % c. 17
  r4 <f a>4-. q-. |  % c. 18
  c''2.~ |  % c. 19
  c''4( b' d'') |  % c. 20
}

violin = { \global \violinx \violiny }

pianoDerx = \fixed c' {
  \key c \minor
  c'2. |  % c. 1
  c'2. |  % c. 2
  c'2. |  % c. 3
  d'2. |  % c. 4
  c'2. |  % c. 5
  r2. |  % c. 6
}

pianoDery = \fixed c' {
  \key c \major
  r4 <c' e' g'>-. q-. |  % c. 7
  r4 <c' e' g'>-. q-. |  % c. 8
  r4 <c' d' fis'>-. q-. |  % c. 9
  r4 <d' f' g'>-. q-. |  % c. 10
  r4 <c' e' a'>-. q-. |  % c. 11
  r4 <c' f' a'>-. q-. |  % c. 12
  r4 <d' f' g'>-. q-. |  % c. 13
  r4 <c' e' g'>-. r4 |  % c. 14
  f'2(\mf e'4) |  % c. 15
  f'2( d'4) |  % c. 16
  f'2( e'4) |  % c. 17
  f'2( c'4) |  % c. 18
  as'2( f'4) |  % c. 19
  g'2( f'4) |  % c. 20
}

pianoDer = { \clef treble \global \pianoDerx \pianoDery }

pianoIzqx = \fixed c {
  \key c \minor
  c4 <g c'>-. q-. |  % c. 1
  e4 <g c'>-. q-. |  % c. 2
  fis4 <a es'>-. q-. |  % c. 3
  g4 <d' f'>-. r8 g,8 |  % c. 4
  as,4 <c es as>-. q-. |  % c. 5
  as,4 <c d fis>-. g,4 |  % c. 6
}

pianoIzqy = \fixed c {
  \key c \major
  <c, c>4 <g c' e'>-. q-. |  % c. 7
  <e, e>4 <g c' e'>-. q-. |  % c. 8
  <d, d>4 <fis a c'>-. q-. |  % c. 9
  <g, g>4 <f g b>-. q-. |  % c. 10
  <a, a>4 <e a c'>-. q-. |  % c. 11
  <f, f>4 <a c' e'>-. q-. |  % c. 12
  <g, g>4 <f g b>-. q-. |  % c. 13
  <c, c>4 <e g c'>-. r4 |  % c. 14
  c4 <g c'>-. r8 b,8 |  % c. 15
  b,4 <d g>-. q-. |  % c. 16
  bes,4 <c g>-. r8 a,8 |  % c. 17
  a,4 <c f>-. q-. |  % c. 18
  as,4 <c f>-. q-. |  % c. 19
  g,4 <d g>-. q-. |  % c. 20
}

pianoIzq = { \clef bass \global \pianoIzqx \pianoIzqy }

pianoDin = {
  s2.\< |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2.\f |  % c. 5
  s2. |  % c. 6
  s2.\f |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2.\ff |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2.\mf |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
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
