\version "2.24.4"
\include "compositor.ly"

%% B a

\header {
  title = "Fragmento"
  subtitle = ""
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key c \minor
  \time 3/4
}
marcas = {
  \tempo "Tempo di valse, con fuoco" 4 = 144
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  \tempoOculto 138 s2. |  % c. 25
  \tempoOculto 132 s2. |  % c. 26
  \tempoOculto 144 s2. |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  \bar "|."
}

violinIntro = \fixed c' {
  \key c \minor
  R2. |  % c. 1
  R2. |  % c. 2
  R2. |  % c. 3
  R2. |  % c. 4
}

violinAb = \fixed c' {
  \key c \minor
  f'2\f( es'4) |  % c. 5
  f'2( d'4) |  % c. 6
  f'2( es'4) |  % c. 7
  fis'2( es'4) |  % c. 8
  es'4( f' g') |  % c. 9
  as'2( es'4) |  % c. 10
  es'2( d'4~) |  % c. 11
  d'2 r4 |  % c. 12
  f'2( es'4) |  % c. 13
  f'2( d'4) |  % c. 14
  f'2( es'4) |  % c. 15
  g'4( a' bes') |  % c. 16
  c''2( as'4) |  % c. 17
  c''2( a'4) |  % c. 18
  c''4.( b'8 d'4) |  % c. 19
  c'2 r4 |  % c. 20
}

violinPuerta = \fixed c' {
  \key c \minor
  as'2.~\mf |  % c. 21
  as'4( des'' c'') |  % c. 22
  b'2.\> |  % c. 23
  b'4( g' d') |  % c. 24
  b2.~\p |  % c. 25
  b2. |  % c. 26
}

violinB = \fixed c' {
  \key e \major
  b4\p( e'2~ |  % c. 27
  e'4 dis'8 cis' dis'4) |  % c. 28
  e'4( gis'2~ |  % c. 29
  gis'4 fis'8 e' fis'4) |  % c. 30
  gis'4( cis''2~ |  % c. 31
  cis''4 b'8 ais' fis'4) |  % c. 32
  fis'4( a'2~ |  % c. 33
  a'4 gis'8 fis' dis'4) |  % c. 34
  b4( e'2~ |  % c. 35
  e'4 dis'8 cis' dis'4) |  % c. 36
  e'4( b'2~ |  % c. 37
  b'4 a'8 gis' a'4) |  % c. 38
  fis'4( a'8 gis' fis'4 |  % c. 39
  e'2.) |  % c. 40
}

violin = { \global \violinIntro \violinAb \violinPuerta \violinB }

pianoDerIntro = \fixed c' {
  \key c \minor
  <as as'>2. |  % c. 1
  <as as'>4( <des' des''> <c' c''>) |  % c. 2
  <b b'>2.~ |  % c. 3
  <b b'>2. |  % c. 4
}

pianoDerAb = \fixed c' {
  \key c \minor
  r4 <g c'>-. q-. |  % c. 5
  r4 <d g>-. q-. |  % c. 6
  r4 <g c'>-. q-. |  % c. 7
  r4 <a c'>-. q-. |  % c. 8
  r4 <as c'>-. q-. |  % c. 9
  r4 <fis c'>-. q-. |  % c. 10
  r4 <g c'>-. <g b>-. |  % c. 11
  r4 as'4(\p g') |  % c. 12
  g2. |  % c. 13
  f2. |  % c. 14
  g2. |  % c. 15
  g2. |  % c. 16
  as2. |  % c. 17
  a2. |  % c. 18
  g2. |  % c. 19
  g2. |  % c. 20
}

pianoDerPuerta = \fixed c' {
  \key c \minor
  r4 <c' f'>2 |  % c. 21
  r4 <f des'>2 |  % c. 22
  r4 <d' f'>2 |  % c. 23
  R2. |  % c. 24
  <d g>2. |  % c. 25
  <d g>2. |  % c. 26
}

pianoDerB = \fixed c' {
  \key e \major
  R2. |  % c. 27
  R2. |  % c. 28
  R2. |  % c. 29
  R2. |  % c. 30
  R2. |  % c. 31
  R2. |  % c. 32
  R2. |  % c. 33
  R2. |  % c. 34
  R2. |  % c. 35
  R2. |  % c. 36
  R2. |  % c. 37
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerPuerta \pianoDerB }

pianoIzqIntro = \fixed c {
  \key c \minor
  f,4 <as c'>-. q-. |  % c. 1
  f,4 <f as>-. q-. |  % c. 2
  g,4 <d f>-. q-. |  % c. 3
  g,4 <d f>-. r4 |  % c. 4
}

pianoIzqAb = \fixed c {
  \key c \minor
  c2. |  % c. 5
  b,2. |  % c. 6
  bes,2. |  % c. 7
  a,2. |  % c. 8
  as,2. |  % c. 9
  as,2. |  % c. 10
  g,2. |  % c. 11
  g,4 <b, d>2 |  % c. 12
  c4 <g c'>-. r8 d8 |  % c. 13
  d4 <as c'>-. q-. |  % c. 14
  es4 <g c'>-. r8 e8 |  % c. 15
  e4 <g c'>-. q-. |  % c. 16
  f4 <as c'>-. r8 fis8 |  % c. 17
  fis4 <a es'>-. q-. |  % c. 18
  g4 <c' es'>-. <g b f'>-. |  % c. 19
  c4 <g c' es'>-. r4 |  % c. 20
}

pianoIzqPuerta = \fixed c {
  \key c \minor
  f,4 <as c'>-. q-. |  % c. 21
  f,4 <f as>-. q-. |  % c. 22
  g,4 <d g>-. q-. |  % c. 23
  g,4 <d f>-. r4 |  % c. 24
  g,2. |  % c. 25
  g,2. |  % c. 26
}

pianoIzqB = \fixed c {
  \key e \major
  e,8( b, e gis b gis) |  % c. 27
  fis,8( b, dis a dis b,) |  % c. 28
  gis,8( b, e gis e b,) |  % c. 29
  a,8( cis e fis e cis) |  % c. 30
  cis8( gis cis' e' cis' gis) |  % c. 31
  fis,8( cis e ais e cis) |  % c. 32
  b,8( fis a dis' a fis) |  % c. 33
  b,8( fis b dis' b fis) |  % c. 34
  e,8( b, e gis b gis) |  % c. 35
  fis,8( b, dis a dis b,) |  % c. 36
  gis,8( b, e gis e b,) |  % c. 37
  a,8( e a cis' a e) |  % c. 38
  b,8( fis a dis' a fis) |  % c. 39
  e,8( b, e gis b, e,) |  % c. 40
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqPuerta \pianoIzqB }

pianoDin = {
  s2.\mf |  % c. 1
  s2. |  % c. 2
  s2.\> |  % c. 3
  s2. |  % c. 4
  s2.\mp |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2.\mp |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2.\mp |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2.\p |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
}

pianoPedal = {
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2.\sustainOn |  % c. 27
  s2.\sustainOff\sustainOn |  % c. 28
  s2.\sustainOff\sustainOn |  % c. 29
  s2.\sustainOff\sustainOn |  % c. 30
  s2.\sustainOff\sustainOn |  % c. 31
  s2.\sustainOff\sustainOn |  % c. 32
  s2.\sustainOff\sustainOn |  % c. 33
  s2.\sustainOff\sustainOn |  % c. 34
  s2.\sustainOff\sustainOn |  % c. 35
  s2.\sustainOff\sustainOn |  % c. 36
  s2.\sustainOff\sustainOn |  % c. 37
  s2.\sustainOff\sustainOn |  % c. 38
  s2.\sustainOff\sustainOn |  % c. 39
  s2.\sustainOff\sustainOn |  % c. 40
}

partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
