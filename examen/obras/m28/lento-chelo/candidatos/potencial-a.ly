\version "2.24.4"
\include "compositor.ly"
\header { title = "Potencial A" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2.*8 |
  \bar "|."
}
celloA = \fixed c {
  a4. d'4 e'8 |  % c. 1
  a4. d'4 f'8 |  % c. 2
  d'4 e'8 f'4 g'8 |  % c. 3
  a'2. |  % c. 4
  c'4. f'4 g'8 |  % c. 5
  d'4. g'4 a'8 |  % c. 6
  a,4. d4 e8 |  % c. 7
  fis2. |  % c. 8
}
cello = { \clef bass \global \celloA }
pianoDerA = \fixed c' {
  r2. |  % c. 1
  r2. |  % c. 2
  r2. |  % c. 3
  r2. |  % c. 4
  r2. |  % c. 5
  r2. |  % c. 6
  r2. |  % c. 7
  r2. |  % c. 8
}
pianoDer = { \clef treble \global \pianoDerA }
pianoIzqA = \fixed c {
  d,4. <a, d f>4. |  % c. 1
  f,4. <a, d f>4. |  % c. 2
  bes,,4. <g, bes, d>4. |  % c. 3
  a,,4. <a, cis e>4. |  % c. 4
  f,4. <a, c f>4. |  % c. 5
  g,4. <bes, d g>4. |  % c. 6
  d,4. <a, d fis>4. |  % c. 7
  d,4. <a, d fis>4. |  % c. 8
}
pianoIzq = { \clef bass \global \pianoIzqA }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Vc." midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff = "piano" <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
\score { \partitura \layout { } }
\score { \articulate << \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >> \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq >> \midi { } }
