\version "2.24.4"
\include "compositor.ly"
\header { title = "particella a" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key a \major \time 2/4 }
marcas = {
  \tempo "Allegro" 4 = 132
  \mark \default s2*8 |   % c. 1  A1
  \mark \default s2*8 |   % c. 9  A2
  \mark \default s2*10 |   % c. 17  B
  \mark \default s2*6 |   % c. 27  RT
  \mark \default s2*8 |   % c. 33  A3
  \mark \default s2*8 |   % c. 41  Coda
  \bar "|."
}
violin = \fixed c' { \global
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 1
  e'8-. cis'-. d'16( cis' b a) |   % c. 2
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 3
  d'8-. b-. cis'16( b a gis) |   % c. 4
  fis16-. fis-. fis8-. fis'8-> e'16( d') |   % c. 5
  cis'8-. a-. b16( a g fis) |   % c. 6
  e16( fis gis a) b( cis' d' e') |   % c. 7
  fis'16( e' d' cis') b4 |   % c. 8
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 9
  e'8-. cis'-. d'16( cis' b a) |   % c. 10
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 11
  d'8-. b-. cis'16( b a gis) |   % c. 12
  fis16-. fis-. fis8-. fis'8-> a'16( fis') |   % c. 13
  e'8-. cis'-. b'16( a' gis' fis') |   % c. 14
  e'16( d' cis' b) a8-. gis-. |   % c. 15
  a4 r4 |   % c. 16
  \key e \major b2~\p |   % c. 17
  b8( cis' dis' e') |   % c. 18
  fis'2~ |   % c. 19
  fis'8( e' dis' cis') |   % c. 20
  b4( gis8) r8 |   % c. 21
  b2~ |   % c. 22
  b8( cis' dis' e') |   % c. 23
  g'2~ |   % c. 24
  g'8( fis' e' dis') |   % c. 25
  e'4 r4 |   % c. 26
  \key a \major b16-.\mp b-. b8-. b'8-> a'16( gis') |   % c. 27
  fis'8-. e'-. d'16( cis' b a) |   % c. 28
  b16-. b-. b8-. b'8-> a'16( gis') |   % c. 29
  fis'8-. e'-. d'16( cis' b a) |   % c. 30
  b16-.\< b-. b8-. d'16-. d'-. d'8-. |   % c. 31
  e'16( d' cis' b) gis8-. e-.\! |   % c. 32
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 33
  e'8-. cis'-. d'16( cis' b a) |   % c. 34
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 35
  d'8-. b-. cis'16( b a gis) |   % c. 36
  fis16-. fis-. fis8-. fis'8-> e'16( d') |   % c. 37
  cis'8-. a-. b16( a g fis) |   % c. 38
  e16( fis gis a) b( cis' d' e') |   % c. 39
  fis'16( e' d' cis') b4 |   % c. 40
  a16-.\p a-. a8-. a'8-> gis'16( fis') |   % c. 41
  e'8-. cis'-. d'16( cis' b a) |   % c. 42
  gis16-. gis-. gis8-. gis'8-> fis'16( e') |   % c. 43
  d'8-. b-. cis'16( b a gis) |   % c. 44
  fis16-. fis-. fis8-. fis'8-> a'16( fis') |   % c. 45
  e'8-. cis'-. b'16( a' gis' fis') |   % c. 46
  e'16( d' cis' b) a8-. gis-. |   % c. 47
  a4 r4 |   % c. 48
}
pianoDer = { \clef treble \global
  R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 | R2 |   % c. 1
  \fixed c' {
  \key e \major R2 |   % c. 17
  R2 |   % c. 18
  R2 |   % c. 19
  R2 |   % c. 20
  R2 |   % c. 21
  R2 |   % c. 22
  R2 |   % c. 23
  R2 |   % c. 24
  R2 |   % c. 25
  R2 |   % c. 26
  }
  \fixed c' {
  \key a \major R2 |   % c. 27
  R2 |   % c. 28
  R2 |   % c. 29
  R2 |   % c. 30
  R2 |   % c. 31
  R2 |   % c. 32
  R2 |   % c. 33
  R2 |   % c. 34
  R2 |   % c. 35
  R2 |   % c. 36
  R2 |   % c. 37
  R2 |   % c. 38
  R2 |   % c. 39
  R2 |   % c. 40
  R2 |   % c. 41
  R2 |   % c. 42
  R2 |   % c. 43
  R2 |   % c. 44
  R2 |   % c. 45
  R2 |   % c. 46
  R2 |   % c. 47
  R2 |   % c. 48
  }
}
pianoIzq = \fixed c { \clef bass \global
  a,4 cis4 |   % c. 1
  cis4 b,4 |   % c. 2
  e4 e4 |   % c. 3
  gis,4 a,4 |   % c. 4
  d2 |   % c. 5
  a,4 cis4 |   % c. 6
  d4 gis,4 |   % c. 7
  e,8 r8 gis,8 r8 |   % c. 8
  a,4 cis4 |   % c. 9
  cis4 b,4 |   % c. 10
  e4 e4 |   % c. 11
  gis,4 a,4 |   % c. 12
  d4 dis4 |   % c. 13
  e4 e4 |   % c. 14
  e4 e,4 |   % c. 15
  a,4 r4 |   % c. 16
  \key e \major e2 |   % c. 17
  gis,2 |   % c. 18
  a,2 |   % c. 19
  b,2 |   % c. 20
  e,4 r4 |   % c. 21
  e2 |   % c. 22
  gis,2 |   % c. 23
  g,2 |   % c. 24
  b,2 |   % c. 25
  e,4 r4 |   % c. 26
  \key a \major e,2 |   % c. 27
  e,2 |   % c. 28
  e,2 |   % c. 29
  e,2 |   % c. 30
  gis,2 |   % c. 31
  e,4 e4 |   % c. 32
  a,4 cis4 |   % c. 33
  cis4 b,4 |   % c. 34
  e4 e4 |   % c. 35
  gis,4 a,4 |   % c. 36
  d2 |   % c. 37
  a,4 cis4 |   % c. 38
  d4 gis,4 |   % c. 39
  e,8 r8 gis,8 r8 |   % c. 40
  a,4 cis4 |   % c. 41
  cis4 b,4 |   % c. 42
  e4 e4 |   % c. 43
  gis,4 a,4 |   % c. 44
  d4 dis4 |   % c. 45
  e4 e4 |   % c. 46
  e4 e,4 |   % c. 47
  a,4 r4 |   % c. 48
}

pianoDin = { s2\p s2*47 }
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
