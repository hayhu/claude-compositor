\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = { \tempo 4. = 50 s2.*10 \bar "|." }
celloA = \fixed c {
  f'4.(\p e'4 f'8) |      % c. 1  fragmentación: la cabeza
  f'4( e'8 f'4 e'8) |     % c. 2  la cabeza acortada
  f'8( e' f') f'8( e' f') | % c. 3  liquidada
  e'2. |                  % c. 4
  bes'4.( a'4 bes'8) |    % c. 5  secuencia, eslabón 1 (iv)
  c''4.( bes'4 a'8) |     % c. 6
  a'4.( g'4 a'8) |        % c. 7  eslabón 2 (III)
  bes'4.( a'4 g'8) |      % c. 8
  fis4.( e4 fis8) |       % c. 9  registro grave y modo mayor
  g4.( fis4 e8) |         % c. 10
}
pianoDerA = \fixed c' { a,4. a,4. | bes,4. a,4. | a,4. a,4. | cis4. cis4. | d4. d4. | e4. e4. | c4. c4. | d4. c4. | a,4. a,4. | b,4. a,4. | }
pianoIzqA = \fixed c { d4. d4. | bes,4. g,4. | a,4. a,4. | a,4. a,4. | g,4. g,4. | g,4. g,4. | f,4. f,4. | f,4. f,4. | d,4. d,4. | d,4. d,4. | }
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
