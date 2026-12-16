\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*10 \bar "|." }
violinA = \fixed c' {
  bes'4\p bes'8. bes'16 bes'4( g') |  % c. 1 fragmentación
  bes'4 bes'8. bes'16 bes'4 bes'8. bes'16 | % c. 2
  bes'8. bes'16 g'8. g'16 bes'8. bes'16 g'4 | % c. 3
  aes'1 |                            % c. 4
  c''4 c''8. c''16 c''4( aes') |     % c. 5 secuencia, eslabón 1
  bes'4 bes'8. bes'16 bes'4( g') |   % c. 6
  aes'4 aes'8. aes'16 aes'4( f') |   % c. 7 eslabón 2
  g'4 g'8. g'16 g'4( ees') |         % c. 8
  ges4 ges8. ges16 ges4( ees) |      % c. 9 modo menor y registro grave
  f4 f8. f16 f4( des) |              % c. 10
}
pianoDerA = \fixed c' { ees'2 ees'2 | ees'2 ees'2 | ees'2 ees'2 | d'1 | f'2 f'2 | ees'2 ees'2 | d'2 d'2 | bes2 bes2 | bes,2 bes,2 | aes,2 aes,2 | }
pianoIzqA = \fixed c { ees2 ees2 | ees2 ees2 | ees2 ees2 | bes,1 | aes,2 aes,2 | g,2 g,2 | f,2 f,2 | ees2 ees2 | ees,2 ees,2 | bes,,2 bes,,2 | }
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
