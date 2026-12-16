% Bocetos de la Romanza «El eco que responde distinto» (m28): la particella elegida (F6, tematico.md).
% Los candidatos del tema (A, B, C) y sus pruebas de potencial están en candidatos/; la particella b, en particella-b.ly.
\version "2.24.4"
\include "compositor.ly"
\header { title = "Particella" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2.*43 |
  \bar "|."
}
celloA = \fixed c {
  r2. |  % c. 1
  a4 a8 a4 f'8 |  % c. 2
  e'4. d'4. |  % c. 3
  bes4 bes8 bes4 g'8 |  % c. 4
  f'4. e'4. |  % c. 5
  a4 a8 a4 a'8 |  % c. 6
  gis'8 a'4 bes'4 a'8 |  % c. 7
  g'4 f'8 e'4 d'8 |  % c. 8
  cis'2. |  % c. 9
  a4 a8 a4 f'8 |  % c. 10
  e'4. d'4. |  % c. 11
  bes4 bes8 bes4 g'8 |  % c. 12
  f'4. e'4. |  % c. 13
  a4 a8 a4 a'8 |  % c. 14
  gis'8 a'4 bes'4 a'8 |  % c. 15
  g'4 f'8 e'4. |  % c. 16
  f'2. |  % c. 17
  a2. |  % c. 18
  c'4 c'8 c'4 a'8 |  % c. 19
  f'2. |  % c. 20
  d'4. e'4. |  % c. 21
  c'2. |  % c. 22
  d'4 d'8 d'4 bes8 |  % c. 23
  a4. bes4. |  % c. 24
  a2. |  % c. 25
  a4 a8 a4 f'8 |  % c. 26
  b4 b8 b4 gis'8 |  % c. 27
  e'4. cis'4. |  % c. 28
  a4 a8 a4 f'8 |  % c. 29
  e'4. d'4. |  % c. 30
  bes4 bes8 bes4 g'8 |  % c. 31
  f'4. e'4. |  % c. 32
  a4 a8 a4 a'8 |  % c. 33
  gis'8 a'4 bes'4 c''8 |  % c. 34
  cis''8 d''4~ d''4. |  % c. 35
  d''4. cis''4 bes'8 |  % c. 36
  a'4. g'4 e'8 |  % c. 37
  d'2. |  % c. 38
  a4 a8 a4 f'8 |  % c. 39
  e'4. d'4. |  % c. 40
  d'2. |  % c. 41
  f'4. e'4. |  % c. 42
  d'2. |  % c. 43
}
cello = { \clef bass \global \celloA }
pianoDerA = \fixed c' {
  r2. |  % c. 1
  r2. |  % c. 2
  r2. |  % c. 3
  r2. |  % c. 4
  r2. |  % c. 5
  r2. |  % c. 6
  r2. |  % c. 7
  r2. |  % c. 8
  r2. |  % c. 9
  r2. |  % c. 10
  r2. |  % c. 11
  r2. |  % c. 12
  r2. |  % c. 13
  r2. |  % c. 14
  r2. |  % c. 15
  r2. |  % c. 16
  r2. |  % c. 17
  a'4 a'8 a'4 c'8 |  % c. 18
  bes'4. a'4. |  % c. 19
  cis''8 d''4 c''4 a'8 |  % c. 20
  bes'4 a'8 g'4. |  % c. 21
  a'4 a'8 a'4 c'8 |  % c. 22
  cis''8 d''4 c''4 bes'8 |  % c. 23
  a'4. g'4. |  % c. 24
  f'2. |  % c. 25
  r2. |  % c. 26
  r2. |  % c. 27
  r2. |  % c. 28
  r2. |  % c. 29
  r2. |  % c. 30
  r2. |  % c. 31
  r2. |  % c. 32
  r2. |  % c. 33
  r2. |  % c. 34
  r2. |  % c. 35
  r2. |  % c. 36
  r2. |  % c. 37
  r2. |  % c. 38
  r2. |  % c. 39
  r2. |  % c. 40
  r2. |  % c. 41
  r2. |  % c. 42
  r2. |  % c. 43
}
pianoDer = { \clef treble \global \pianoDerA }
pianoIzqA = \fixed c {
  d,2. |  % c. 1
  d,2. |  % c. 2
  c,4. bes,,4. |  % c. 3
  g,,2. |  % c. 4
  a,,2. |  % c. 5
  d,2. |  % c. 6
  f,2. |  % c. 7
  bes,,4. a,,4. |  % c. 8
  a,,2. |  % c. 9
  d,2. |  % c. 10
  c,4. bes,,4. |  % c. 11
  g,,2. |  % c. 12
  a,,2. |  % c. 13
  f,2. |  % c. 14
  d,2. |  % c. 15
  bes,,4. a,,4. |  % c. 16
  d,2. |  % c. 17
  f,2. |  % c. 18
  f,2. |  % c. 19
  d,2. |  % c. 20
  bes,,4. c,4. |  % c. 21
  a,,2. |  % c. 22
  bes,,2. |  % c. 23
  d,4. c,4. |  % c. 24
  f,2. |  % c. 25
  a,,2. |  % c. 26
  a,,2. |  % c. 27
  a,,2. |  % c. 28
  d,2. |  % c. 29
  g,4. f,4. |  % c. 30
  e,2. |  % c. 31
  a,,2. |  % c. 32
  f,2. |  % c. 33
  d,2. |  % c. 34
  bes,,2. |  % c. 35
  a,,2. |  % c. 36
  a,,2. |  % c. 37
  d,2. |  % c. 38
  d,2. |  % c. 39
  d,2. |  % c. 40
  d,2. |  % c. 41
  d,2. |  % c. 42
  d,2. |  % c. 43
}
pianoIzq = { \clef bass \global \pianoIzqA }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Vc." midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff = "piano" <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
\score { \partitura \layout { } }
\score { \articulate << \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >> \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq >> \midi { } }
