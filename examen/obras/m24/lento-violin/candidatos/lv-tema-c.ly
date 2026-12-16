\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*16 \bar "|." }
violinA = \fixed c' {
  bes'4\p bes'8. bes'16 bes'4( g') |    % c. 1
  aes'4 aes'8. aes'16 aes'4( f') |      % c. 2
  g'4 g'8. g'16 c''4( bes') |           % c. 3
  aes'4.( g'8) f'2 |                    % c. 4
  bes'4 bes'8. bes'16 des''4( c'') |    % c. 5
  c''4 c''8. c''16 aes'4( f') |         % c. 6
  g'4( bes'8 aes') g'4( f') |           % c. 7
  g'2 r2 |                              % c. 8
  bes'4 bes'8. bes'16 bes'4( g') |      % c. 9
  aes'4 aes'8. aes'16 aes'4( f') |      % c. 10
  g'4 g'8. g'16 c''4( bes') |           % c. 11
  aes'4.( g'8) f'2 |                    % c. 12
  bes'4 bes'8. bes'16 des''4( c'') |    % c. 13
  c''4 c''8. c''16 aes'4( f') |         % c. 14
  g'4( c''8 bes') a'4( c'') |           % c. 15
  d''2 r2 |                             % c. 16
}
pianoDerA = \fixed c' {
  ees'2 ees'2 | c'2 d'2 | bes2 ees'2 | d'2 d'2 |
  ees'2 ees'2 | aes2 ces'2 | ees'2 aes2 | bes2 r2 |
  ees'2 ees'2 | c'2 d'2 | bes2 ees'2 | d'2 d'2 |
  ees'2 ees'2 | aes2 ces'2 | bes2 ees'2 | f'2 r2 |
}
pianoIzqA = \fixed c {
  ees2 ees2 | f2 bes,2 | ees2 aes,2 | bes,2 bes,2 |
  g,2 aes,2 | f,2 aes,2 | bes,2 bes,2 | ees2 r2 |
  ees2 ees2 | f2 bes,2 | ees2 aes,2 | bes,2 bes,2 |
  g,2 aes,2 | f,2 aes,2 | ees2 f2 | bes,2 r2 |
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
