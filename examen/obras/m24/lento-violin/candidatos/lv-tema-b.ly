\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*16 \bar "|." }
violinA = \fixed c' {
  bes4(\p c'8 d') ees'2 |         % c. 1
  f'4.( ees'8) d'2 |              % c. 2
  ees'4( f'8 g') aes'2 |          % c. 3
  c''2( bes'2) |                  % c. 4
  bes4( c'8 d') ees'2 |           % c. 5
  aes'4.( g'8) f'2 |              % c. 6
  g'4( f'8 ees') d'4( f') |       % c. 7
  g'2 r2 |                        % c. 8
  bes4( c'8 d') ees'2 |           % c. 9
  f'4.( ees'8) d'2 |              % c. 10
  ees'4( f'8 g') aes'2 |          % c. 11
  c''2( bes'2) |                  % c. 12
  bes4( c'8 d') ees'2 |           % c. 13
  aes'4.( g'8) f'2 |              % c. 14
  ees'4( d'8 c') c'4( ees') |     % c. 15
  d'2 r2 |                        % c. 16
}
pianoDerA = \fixed c' {
  g2 bes2 | c'2 aes2 | g2 c'2 | d'2 f2 |
  g2 g2 | ees'2 ces'2 | ees2 aes2 | bes2 r2 |
  g2 bes2 | c'2 aes2 | g2 c'2 | d'2 f2 |
  g2 g2 | ees'2 ces'2 | g2 a2 | f2 r2 |
}
pianoIzqA = \fixed c {
  ees2 g,2 | aes,2 bes,2 | c2 f,2 | bes,2 bes,2 |
  ees2 des2 | c2 aes,2 | bes,2 bes,2 | ees2 r2 |
  ees2 g,2 | aes,2 bes,2 | c2 f,2 | bes,2 bes,2 |
  ees2 des2 | c2 aes,2 | ees2 f2 | bes,2 r2 |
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
