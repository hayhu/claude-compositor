\version "2.24.4"
\include "compositor.ly"

\header { title = "Tema A" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key es \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*16 \bar "|." }
violinA = \fixed c' {
  g2\p( g8 es'8 d'8 c'8~ |        % c. 1
  c'8 bes8 aes8 g8 f2) |          % c. 2
  aes2( aes8 f'8 es'8 d'8~ |      % c. 3
  d'8 c'8 bes8 aes8 g4.) bes8( |  % c. 4
  es'4 d'8 es'8 d'4 c'8 d'8 |     % c. 5
  c'8 d'8 es'8 f'8 es'8 g'8 f'4~ |  % c. 6
  f'8 es'4 d'8 c'8 bes8 aes4 |    % c. 7
  g2.) r4 |                       % c. 8
  g2( g8 es'8 d'8 c'8~ |          % c. 9
  c'8 bes8 aes8 g8 f2) |          % c. 10
  aes2( aes8 f'8 es'8 d'8~ |      % c. 11
  d'8 c'8 bes8 aes8 g4.) bes8( |  % c. 12
  es'4 d'8 es'8 d'4 c'8 d'8 |     % c. 13
  c'8 d'8 es'8 f'8 es'8 g'8 f'4~ |  % c. 14
  f'8 es'4 d'8 c'8 bes8 aes4 |    % c. 15
  g2.) r4 |                       % c. 16
}
violin = { \global \violinA }
pianoDer = { \clef treble \global \fixed c {
  <bes es'>2 <g c' es'>2 |        % c. 1
  <aes c' es'>2 <bes d'>2 |       % c. 2
  <bes d' f'>2 <bes f'>2 |        % c. 3
  <bes f'>2 <bes es'>2 |          % c. 4
  <g c' es'>2 <bes d'>2 |          % c. 5
  <aes c' es'>4 <aes ces' es'>4 <bes es' g'>2 |  % c. 6
  <c' es' f'>2 <bes d' f'>2 |     % c. 7
  <c' es'>2. r4 |                 % c. 8
  <bes es'>2 <g c' es'>2 |        % c. 9
  <aes c' es'>2 <bes d'>2 |       % c. 10
  <bes d' f'>2 <bes f'>2 |        % c. 11
  <bes f'>2 <bes es'>2 |          % c. 12
  <g c' es'>2 <bes d'>2 |          % c. 13
  <aes c' es'>4 <aes ces' es'>4 <bes es' g'>2 |  % c. 14
  <c' es' f'>2 <bes d' f'>2 |     % c. 15
  <bes es'>2. r4 |                % c. 16
} }
pianoIzq = { \clef bass \global \fixed c {
  es2 c2 |          % c. 1
  aes,2 bes,2 |     % c. 2
  bes,2 d2 |        % c. 3
  d2 es2 |          % c. 4
  c2 bes,2 |        % c. 5
  aes,2 g,2 |       % c. 6
  aes,2 bes,2 |     % c. 7
  c2. r4 |          % c. 8
  es2 c2 |          % c. 9
  aes,2 bes,2 |     % c. 10
  bes,2 d2 |        % c. 11
  d2 es2 |          % c. 12
  c2 bes,2 |        % c. 13
  aes,2 g,2 |       % c. 14
  aes,2 bes,2 |     % c. 15
  es2. r4 |         % c. 16
} }
pianoDin = { s1*16\p }
partitura = <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
