\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*10 \bar "|." }
violinA = \fixed c' {
  g'2~\p g'8( f' g' aes') |   % c. 1  fragmentación: la cabeza
  g'4~ g'8( f' g' aes') g'4 |  % c. 2  acortada
  g'8( f' g' aes') g'8( f' g' aes') | % c. 3 liquidada
  g'1 |                        % c. 4
  c''2~ c''8( bes' c'' des'') | % c. 5 secuencia: eslabón 1 (ii)
  ees''4.( des''8 c''4 bes') |  % c. 6
  bes'2~ bes'8( aes' bes' c'') | % c. 7 eslabón 2 (I)
  des''4.( c''8 bes'4 aes') |   % c. 8
  ges2~ ges8( f ges aes) |      % c. 9 modo menor y registro grave
  bes4.( aes8 ges4 f) |         % c. 10
}
pianoDerA = \fixed c' { bes2 ees'2 | bes2 bes2 | bes2 bes2 | bes1 | f'2 f'2 | g'2 f'2 | g'2 g'2 | aes'2 f'2 | bes,2 ces2 | des2 des2 | }
pianoIzqA = \fixed c { ees2 c2 | ees2 ees2 | ees2 ees2 | ees1 | f2 aes,2 | bes,2 bes,2 | ees2 des2 | c2 c2 | ees,2 aes,2 | bes,2 bes,2 | }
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
