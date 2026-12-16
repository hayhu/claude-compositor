\version "2.24.4"
\include "compositor.ly"
\header { title = "Particella" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*34 \bar "|." }
melA = \fixed c' {
  bes4(\p c'8 d') ees'2 |  % c. 1
  f'4.( ees'8) d'2 |  % c. 2
  ees'4( f'8 g') aes'2 |  % c. 3
  c''2( bes'2) |  % c. 4
  bes4( c'8 d') ees'2 |  % c. 5
  aes'4.( g'8) f'2 |  % c. 6
  g'4( f'8 ees') d'4( f') |  % c. 7
  g'2 r2 |  % c. 8
  bes4( c'8 d') ees'2 |  % c. 9
  f'4.( ees'8) d'2 |  % c. 10
  ees'4( f'8 g') aes'2 |  % c. 11
  c''2( bes'2) |  % c. 12
  bes4( c'8 d') ees'2 |  % c. 13
  aes'4.( g'8) f'2 |  % c. 14
  ees'4( d'8 c') c'4( ees') |  % c. 15
  d'2 r2 |  % c. 16
  ees2~ ees8( f g aes) |  % c. 17
  g4( f8 ees) d2 |  % c. 18
  c2~ c8( d ees f) |  % c. 19
  ees2~ ees8( f g aes) |  % c. 20
  f'4( g'8 aes') aes'4( g'4) |  % c. 21
  des''2 c''4( b'4) |  % c. 22
  bes'2 aes'4( g'4) |  % c. 23
  f'4( c'8 d') ees'4( d'8 c') |  % c. 24
  g'2 bes'2 |  % c. 25
  aes'2 f'2 |  % c. 26
  c''1 |  % c. 27
  aes'2( g'4 f'4) |  % c. 28
  bes4( c'8 d') ees'2 |  % c. 29
  aes'4.( g'8) f'2 |  % c. 30
  g'4( f'8 ees') ees'4( d'4) |  % c. 31
  ees'2 r2 |  % c. 32
  bes,4( c8 d) ees2 |  % c. 33
  ees1 |  % c. 34
}
pianoDerA = \fixed c' {
  g2 bes2 |  % c. 1
  c'2 aes2 |  % c. 2
  g2 c'2 |  % c. 3
  d'2 f2 |  % c. 4
  g2 g2 |  % c. 5
  ees'2 ces'2 |  % c. 6
  ees2 aes2 |  % c. 7
  bes2 r2 |  % c. 8
  g2 bes2 |  % c. 9
  c'2 aes2 |  % c. 10
  g2 c'2 |  % c. 11
  d'2 f2 |  % c. 12
  g2 g2 |  % c. 13
  ees'2 ces'2 |  % c. 14
  g2 a2 |  % c. 15
  d'2 r2 |  % c. 16
  g4( aes8 bes) c'2 |  % c. 17
  d'4.( c'8) b2 |  % c. 18
  ees'4( d'8 c') b2 |  % c. 19
  <c' c''>4( <d' d''>8 <ees' ees''>) <f' f''>2 |  % c. 20
  <aes' aes''>4.( <g' g''>8) <f' f''>2 |  % c. 21
  <aes aes'>4( <f f'>8 <ees ees'>) <d d'>2 |  % c. 22
  d'1 |  % c. 23
  aes1 |  % c. 24
  bes4( c'8 d') ees'2 |  % c. 25
  f'4.( ees'8) d'2 |  % c. 26
  ees'4( f'8 g') aes'2 |  % c. 27
  c''2( bes'2) |  % c. 28
  g2 g2 |  % c. 29
  ees'2 ces'2 |  % c. 30
  ees2 aes2 |  % c. 31
  g1 |  % c. 32
  <g bes>2 <aes ces'>2 |  % c. 33
  <g bes>1 |  % c. 34
}
pianoIzqA = \fixed c {
  ees2 g,2 |  % c. 1
  aes,2 bes,2 |  % c. 2
  c2 f,2 |  % c. 3
  bes,2 bes,2 |  % c. 4
  ees2 des2 |  % c. 5
  c2 aes,2 |  % c. 6
  bes,2 bes,2 |  % c. 7
  ees2 r2 |  % c. 8
  ees2 g,2 |  % c. 9
  aes,2 bes,2 |  % c. 10
  c2 f,2 |  % c. 11
  bes,2 bes,2 |  % c. 12
  ees2 des2 |  % c. 13
  c2 aes,2 |  % c. 14
  ees2 f2 |  % c. 15
  bes,2 r2 |  % c. 16
  c1 |  % c. 17
  g,1 |  % c. 18
  aes,2 g,2 |  % c. 19
  aes,2 f,2 |  % c. 20
  d2 g,2 |  % c. 21
  f,2 g,2 |  % c. 22
  bes,1 |  % c. 23
  bes,1 |  % c. 24
  ees2 g,2 |  % c. 25
  aes,2 bes,2 |  % c. 26
  c2 f,2 |  % c. 27
  bes,2 bes,2 |  % c. 28
  ees2 des2 |  % c. 29
  c2 aes,2 |  % c. 30
  bes,2 bes,2 |  % c. 31
  ees,1 |  % c. 32
  ees,1 |  % c. 33
  ees,1 |  % c. 34
}
mel = { \clef treble \global \melA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s1\p s1*15 s1\mp s1*2 s1\< s1 s1\f s1\> s1 s1\p s1*9 }
partitura = <<
  \new Staff = "violin" \with { instrumentName = "Vl." midiInstrument = "violin" } << \marcas \mel >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \mel >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
