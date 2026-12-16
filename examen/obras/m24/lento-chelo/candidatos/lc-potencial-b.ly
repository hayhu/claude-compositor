\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = { \tempo 4. = 50 s2.*10 \bar "|." }
celloA = \fixed c {
  a'4.(\p bes'4 a'8) |    % c. 1  fragmentación
  a'4( bes'8 a'4 g'8) |   % c. 2
  a'8( bes' a') g'8( a' g') | % c. 3
  f'2. |                  % c. 4
  g'4.( a'4 g'8) |        % c. 5  secuencia, eslabón 1
  f'4.~ f'4 e'8 |         % c. 6
  f'4.( g'4 f'8) |        % c. 7  eslabón 2
  e'4.~ e'4 d'8 |         % c. 8
  a4.( b4 a8) |           % c. 9  registro grave y modo mayor
  g4.~ g4 fis8 |          % c. 10
}
pianoDerA = \fixed c' { f4. e4. | d4. d4. | d4. bes,4. | a,4. a,4. | e4. e4. | c4. c4. | d4. d4. | bes,4. a,4. | fis4. e4. | d4. d4. | }
pianoIzqA = \fixed c { d4. c4. | bes,4. bes,4. | g,4. g,4. | f,4. f,4. | c4. c4. | a,4. a,4. | bes,4. bes,4. | g,4. a,4. | d,4. d,4. | b,,4. d,4. | }
cello = { \clef bass \global \celloA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s2.\p s2.*9 }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Vc." midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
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
