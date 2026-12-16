\version "2.24.4"
\include "compositor.ly"

%% Prueba de potencial: c. 1–4 fragmentación, c. 5–6 secuencia de 2 eslabones, c. 7–8 cambio de modo (re mayor)

\header {
  title = "Potencial b"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor, m29)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  \bar "|."
}

celloP = \fixed c {
  a4 a8 a8( a'8 f'8) |  % c. 1
  bes4 bes8 bes8( bes'8 g'8) |  % c. 2
  a8 a( a') bes bes( bes') |  % c. 3
  a8 a( f') e'4. |  % c. 4
  a4 a8 a8( a'8 f'8) |  % c. 5
  c'4 c'8 c'8( c''8 a'8) |  % c. 6
  a4 a8 a8( a'8 fis'8) |  % c. 7
  d'4.~ d'8 cis'( e') |  % c. 8
}

cello = { \clef bass \global \celloP }

pianoDerP = \fixed c' {
  R2. |  % c. 1
  R2. |  % c. 2
  R2. |  % c. 3
  R2. |  % c. 4
  R2. |  % c. 5
  R2. |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
}

pianoDer = { \clef treble \global \pianoDerP }

pianoIzqP = \fixed c {
  d,4. d,4. |  % c. 1
  g,4. g,4. |  % c. 2
  f,4. g,4. |  % c. 3
  a,,4. a,,4. |  % c. 4
  d,4. d,4. |  % c. 5
  f,4. f,4. |  % c. 6
  d,4. d,4. |  % c. 7
  fis,4. a,,4. |  % c. 8
}

pianoIzq = { \clef bass \global \pianoIzqP }

pianoDin = {
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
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
}

partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
