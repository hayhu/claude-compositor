\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema B" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2.*16 |
  \bar "|."
}
celloA = \fixed c {
  f'4. e'4 f'8 |  % c. 1
  d'2. |  % c. 2
  g'4. fis'4 g'8 |  % c. 3
  e'2. |  % c. 4
  a'4. gis'4 a'8 |  % c. 5
  bes'4 a'8 g'4 f'8 |  % c. 6
  e'4. d'4 cis'8 |  % c. 7
  e'2. |  % c. 8
  f'4. e'4 f'8 |  % c. 9
  d'2. |  % c. 10
  g'4. fis'4 g'8 |  % c. 11
  e'2. |  % c. 12
  a'4. gis'4 a'8 |  % c. 13
  bes'4 a'8 g'4 f'8 |  % c. 14
  e'4. d'4 cis'8 |  % c. 15
  d'2. |  % c. 16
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
  r2. |  % c. 9
  r2. |  % c. 10
  r2. |  % c. 11
  r2. |  % c. 12
  r2. |  % c. 13
  r2. |  % c. 14
  r2. |  % c. 15
  r2. |  % c. 16
}
pianoDer = { \clef treble \global \pianoDerA }
pianoIzqA = \fixed c {
  d,4. <a, d f>4. |  % c. 1
  bes,,4. <f, bes, d>4. |  % c. 2
  g,,4. <g, bes, d>4. |  % c. 3
  a,,4. <g, cis e>4. |  % c. 4
  f,4. <a, d f>4. |  % c. 5
  bes,,4. <g, bes, d>4. |  % c. 6
  a,,4. <a, cis e>4. |  % c. 7
  a,,4. <a, cis e>4. |  % c. 8
  d,4. <a, d f>4. |  % c. 9
  bes,,4. <f, bes, d>4. |  % c. 10
  g,,4. <g, bes, d>4. |  % c. 11
  a,,4. <g, cis e>4. |  % c. 12
  f,4. <a, d f>4. |  % c. 13
  bes,,4. <g, bes, d>4. |  % c. 14
  a,,4. <g, cis e>4. |  % c. 15
  d,4. <a, d f>4. |  % c. 16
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
