\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*10 \bar "|." }
violinA = \fixed c' {
  bes4(\p c'8 d') ees'2 |      % c. 1 fragmentación
  bes4( c'8 d') ees'4( d') |   % c. 2
  c'8( d' ees' d') c'8( d' ees' d') | % c. 3
  c'1 |                        % c. 4
  c'4( d'8 ees') f'2 |         % c. 5 secuencia, eslabón 1
  g'4.( f'8) ees'2 |           % c. 6
  d'4( ees'8 f') g'2 |         % c. 7 eslabón 2
  aes'4.( g'8) f'2 |           % c. 8
  bes,4( c8 des) ees2 |        % c. 9 modo menor y registro grave
  fes4.( ees8) des2 |          % c. 10
}
pianoDerA = \fixed c' { g2 bes2 | g2 bes2 | aes2 aes2 | aes1 | aes2 c'2 | ees'2 c'2 | f2 d'2 | c'2 aes2 | ges,2 ges,2 | aes,2 aes,2 | }
pianoIzqA = \fixed c { ees2 g,2 | ees2 f2 | aes,2 aes,2 | aes,1 | aes,2 aes,2 | c2 aes,2 | bes,2 ees2 | f2 bes,2 | ees,2 ees,2 | aes,2 bes,2 | }
violin = { \clef treble \global \violinA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s1\p s1*9 }
partitura = <<
  \new Staff = "violin" \with { instrumentName = "Vl." midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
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
