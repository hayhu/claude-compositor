\version "2.24.4"
\include "compositor.ly"
\header { title = "Particella" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = { \tempo 4. = 50 s2.*42 \bar "|." }
melA = \fixed c {
  r2. |  % c. 1
  r2. |  % c. 2
  a'4.(\p bes'4 a'8) |  % c. 3
  g'4.~ g'4 f'8 |  % c. 4
  e'4.( f'4 e'8) |  % c. 5
  d'4.~ d'4 r8 |  % c. 6
  bes'4.( c''4 bes'8) |  % c. 7
  a'4.~ a'4 g'8 |  % c. 8
  f'8.( e'16 d'8 e'4.) |  % c. 9
  e'4.( cis'4) r8 |  % c. 10
  a'4.( bes'4 a'8) |  % c. 11
  g'4.~ g'4 f'8 |  % c. 12
  e'4.( f'4 e'8) |  % c. 13
  d'4.~ d'4 r8 |  % c. 14
  bes'4.( c''4 bes'8) |  % c. 15
  a'4.~ a'4 g'8 |  % c. 16
  f'4( d'8 e'4 cis'8) |  % c. 17
  d'4.~ d'4 r8 |  % c. 18
  f4.~ f4 a8 |  % c. 19
  bes4.( c'4.) |  % c. 20
  bes4.( a4.) |  % c. 21
  g4.~ g4 g8 |  % c. 22
  c'4.( d'4.) |  % c. 23
  f'4.( g'4.) |  % c. 24
  d''2.~ |  % c. 25
  d''4.( gis'4.) |  % c. 26
  a'4.( bes'4 a'8) |  % c. 27
  g'4.( a'4 g'8) |  % c. 28
  e'4.( f'4 e'8) |  % c. 29
  cis'4.( d'4 cis'8) |  % c. 30
  a'4.( bes'4 a'8) |  % c. 31
  g'4.~ g'4 f'8 |  % c. 32
  e'4.( f'4 e'8) |  % c. 33
  d'4.~ d'4 r8 |  % c. 34
  bes'4.( c''4 bes'8) |  % c. 35
  a'4.~ a'4 g'8 |  % c. 36
  f'4( d'8 e'4 cis'8) |  % c. 37
  d'4.~ d'4 r8 |  % c. 38
  a4.( bes4 a8) |  % c. 39
  g4.( f4.) |  % c. 40
  g4.( a4.) |  % c. 41
  d2. |  % c. 42
}
pianoDerA = \fixed c' {
  f'4.( fis'4.) |  % c. 1
  <g' bes'>4.( <f' a'>4.) |  % c. 2
  f4. e4. |  % c. 3
  d4. cis4. |  % c. 4
  bes,4. bes,4. |  % c. 5
  a,4. a,4. |  % c. 6
  d4. d4. |  % c. 7
  d4. f4. |  % c. 8
  d4. cis4. |  % c. 9
  cis4. a,4. |  % c. 10
  f4. e4. |  % c. 11
  d4. cis4. |  % c. 12
  bes,4. bes,4. |  % c. 13
  a,4. a,4. |  % c. 14
  d4. d4. |  % c. 15
  d4. f4. |  % c. 16
  a,4. g,4. |  % c. 17
  f,4. a,4. |  % c. 18
  a4( c'8 f'4.) |  % c. 19
  e'4( d'8) c'4. |  % c. 20
  d'4( f'8) fis'4. |  % c. 21
  g'4.( e'4.) |  % c. 22
  a'4( g'8 f'4 d'8) |  % c. 23
  c'4.( <e bes>4.) |  % c. 24
  <a a'>4.( <bes bes'>4 <a a'>8) |  % c. 25
  <f f'>4.( <d d'>4.) |  % c. 26
  <cis' e'>2. |  % c. 27
  <cis' e'>2. |  % c. 28
  cis'2. |  % c. 29
  e'4.( g'4.) |  % c. 30
  f4. f4. |  % c. 31
  e4. e4. |  % c. 32
  g4. g4. |  % c. 33
  g4. g4. |  % c. 34
  d'4. d'4. |  % c. 35
  cis'4. cis'4. |  % c. 36
  f'4. g'4. |  % c. 37
  f'2. |  % c. 38
  f'4.( fis'4.) |  % c. 39
  bes'4.( a'4.) |  % c. 40
  <g' bes'>4.( <f' a'>4.) |  % c. 41
  fis'2. |  % c. 42
}
pianoIzqA = \fixed c {
  d,2. |  % c. 1
  d,2. |  % c. 2
  d4. c4. |  % c. 3
  bes,4. a,4. |  % c. 4
  g,4. g,4. |  % c. 5
  f,4. f,4. |  % c. 6
  g,4. g,4. |  % c. 7
  f,4. d,4. |  % c. 8
  bes,4. a,4. |  % c. 9
  a,4. a,4. |  % c. 10
  d4. c4. |  % c. 11
  bes,4. a,4. |  % c. 12
  g,4. g,4. |  % c. 13
  f,4. f,4. |  % c. 14
  g,4. g,4. |  % c. 15
  f,4. d,4. |  % c. 16
  a,4. a,4. |  % c. 17
  d4. d,4. |  % c. 18
  f,2. |  % c. 19
  g,4. a,4. |  % c. 20
  bes,4. c4. |  % c. 21
  bes,4. c4. |  % c. 22
  a,4. bes,4. |  % c. 23
  c4. c4. |  % c. 24
  <d, d>4. <a,, a,>4. |  % c. 25
  <bes,, bes,>2. |  % c. 26
  a,,2. |  % c. 27
  a,,2. |  % c. 28
  a,,2. |  % c. 29
  a,,2. |  % c. 30
  d4. d4. |  % c. 31
  cis4. cis4. |  % c. 32
  c4. c4. |  % c. 33
  b,4. bes,4. |  % c. 34
  g,4. g,4. |  % c. 35
  a,4. a,4. |  % c. 36
  a,4. a,4. |  % c. 37
  d4. d,4. |  % c. 38
  d,2. |  % c. 39
  d,2. |  % c. 40
  d,2. |  % c. 41
  d,2. |  % c. 42
}
mel = { \clef bass \global \melA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s2.\p s2.*17 s2.\mp s2.*5 s2.\ff s2. s2.\f s2.*3 s2.\p s2.*11 }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Vc." midiInstrument = "cello" } << \marcas \mel >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \mel >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
