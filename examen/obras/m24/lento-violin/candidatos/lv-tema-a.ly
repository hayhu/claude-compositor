\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*16 \bar "|." }
violinA = \fixed c' {
  g'2~\p g'8( f' g' aes') |       % c. 1
  bes'4.( aes'8 g'4 f') |         % c. 2
  ees'2~ ees'8( d' ees' f') |     % c. 3
  g'4( f'8 ees') f'2 |            % c. 4
  bes'2~ bes'8( aes' bes' c'') |  % c. 5
  des''4.( c''8 bes'4 aes') |     % c. 6
  aes'4( c'') bes'( aes') |       % c. 7
  g'2 r2 |                        % c. 8
  g'2~ g'8( f' g' aes') |         % c. 9
  bes'4.( aes'8 g'4 f') |         % c. 10
  ees'2~ ees'8( d' ees' f') |     % c. 11
  g'4( f'8 ees') f'2 |            % c. 12
  bes'2~ bes'8( aes' bes' c'') |  % c. 13
  des''4.( c''8 bes'4 aes') |     % c. 14
  c''4( bes'8 a') bes'4( c'') |   % c. 15
  d''2 r2 |                       % c. 16
}
pianoDerA = \fixed c' {
  bes2 ees'2 | c'2 d'2 | bes2 c'2 | d'2 aes2 |
  g2 g2 | aes2 aes2 | c'2 ces'2 | bes2 r2 |
  bes2 ees'2 | c'2 d'2 | bes2 c'2 | d'2 aes2 |
  g2 g2 | aes2 aes2 | g2 a2 | f2 r2 |
}
pianoIzqA = \fixed c {
  ees2 c2 | aes,2 bes,2 | g,2 aes,2 | bes,2 d2 |
  ees2 des2 | c2 c2 | aes,2 aes,2 | ees2 r2 |
  ees2 c2 | aes,2 bes,2 | g,2 aes,2 | bes,2 d2 |
  ees2 des2 | c2 c2 | ees2 f2 | bes,2 r2 |
}
violin = { \clef treble \global \violinA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s1\p s1*15 }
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
