\version "2.24.4"
\include "compositor.ly"

%% Vals del último baile, mapa a. Generado por candidatos/gen_obra.py.

\header {
  title = "Vals"
  subtitle = "para violín y piano"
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
  \mark \markup \box "Intro"
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  \bar "||"
  \mark \markup \box "A1"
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
  \bar "||"
  \mark \markup \box "A2"
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  \bar "||"
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  \tempoOculto 132 s2. |  % c. 35
  \tempoOculto 120 s2. |  % c. 36
  \bar "||"
  \mark \markup \box "B1"
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  \bar "||"
  \mark \markup \box "B2"
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  \bar "||"
  \mark \markup \box "B3"
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  \bar "||"
  \mark \markup \box "RT"
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  \bar "||"
  \mark \markup \box "Aprima"
  \tempoOculto 144 s2. |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2. |  % c. 77
  s2. |  % c. 78
  s2. |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2. |  % c. 83
  s2. |  % c. 84
  \bar "||"
  \mark \markup \box "Coda"
  s2. |  % c. 85
  s2. |  % c. 86
  \tempoOculto 136 s2. |  % c. 87
  \tempoOculto 132 s2. |  % c. 88
  \tempoOculto 144 s2. |  % c. 89
  s2. |  % c. 90
  s2. |  % c. 91
  s2. |  % c. 92
  s2. |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  s2. |  % c. 96
  s2. |  % c. 97
  s2. |  % c. 98
  s2. |  % c. 99
  s2. |  % c. 100
  s2. |  % c. 101
  s2. |  % c. 102
  s2. |  % c. 103
  \tempoOculto 110 s2. |  % c. 104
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
  g4.\f( as8 g fis) |  % c. 5
  g4 es'2 |  % c. 6
  f4.( g8 f e) |  % c. 7
  f4 d'2 |  % c. 8
  es'4.( f'8 es' d') |  % c. 9
  c'4.( d'8 c' b) |  % c. 10
  c'4( as'2) |  % c. 11
  g'2 r4 |  % c. 12
  g4.( as8 g fis) |  % c. 13
  g4 es'2 |  % c. 14
  f4.( g8 f e) |  % c. 15
  f4 d'2 |  % c. 16
  es'4.( f'8 es' d') |  % c. 17
  c'4.( d'8 es' f') |  % c. 18
  as'4( g' f') |  % c. 19
  es'2 r4 |  % c. 20
}

violinAc = \fixed c' {
  r4 <g bes>4-.\mf q-. |  % c. 21
  r4 <g bes>4-. q-. |  % c. 22
  c'4.( des'8 c' b) |  % c. 23
  c'4 as'2 |  % c. 24
  d'8(\< es' d' c' d' f') |  % c. 25
  es'8( f' es' d' es' as') |  % c. 26
  g'8( bes' as' g' f' d') |  % c. 27
  es'2\f r4 |  % c. 28
}

violinTR = \fixed c' {
  c'4.(\mf d'8 c' b) |  % c. 29
  c'4( es' fis') |  % c. 30
  g'2.~\> |  % c. 31
  g'4( f' d') |  % c. 32
  g'2. |  % c. 33
  g'4( f' d') |  % c. 34
  b2.~\p |  % c. 35
  b2.~ |  % c. 36
}

violinBb = \fixed c' {
  \key e \major
  b2.~\p |  % c. 37
  b4 cis'( b) |  % c. 38
  ais4( b) gis'4 |  % c. 39
  gis'2( fis'4) |  % c. 40
  e'2.( |  % c. 41
  fis'4 e' dis') |  % c. 42
  e'4.( fis'8 e' dis') |  % c. 43
  fis'2 r4 |  % c. 44
}

violinBc = \fixed c' {
  b2.~ |  % c. 45
  b4 cis'( b) |  % c. 46
  ais4( b) gis'4 |  % c. 47
  gis'2( fis'4) |  % c. 48
  e'2.( |  % c. 49
  fis'4 e' dis') |  % c. 50
  e'4.( fis'8 e' dis') |  % c. 51
  e'2 r4 |  % c. 52
}

violinBd = \fixed c' {
  cis'2.~ |  % c. 53
  cis'4 dis'( cis') |  % c. 54
  bis4( cis') a'4 |  % c. 55
  a'2( gis'4) |  % c. 56
  a2.~ |  % c. 57
  a4 b( a) |  % c. 58
  gis4( a) e'4 |  % c. 59
  e'2. |  % c. 60
}

violinRT = \fixed c' {
  \key c \minor
  e'2.~\mp |  % c. 61
  e'4 f'2 |  % c. 62
  as4.(\< bes8 as g) |  % c. 63
  as4 c'2 |  % c. 64
  b4.( c'8 b ais) |  % c. 65
  d'4.( es'8 d' cis') |  % c. 66
  f'4.( g'8 f' e') |  % c. 67
  g'8(\f f' es' d' c' as) |  % c. 68
}

violinAprima = \fixed c' {
  g4.\f( as8 g fis) |  % c. 69
  g4 es'2 |  % c. 70
  f4.( g8 f e) |  % c. 71
  f4 d'2 |  % c. 72
  es'4.( f'8 es' d') |  % c. 73
  c'4.( d'8 c' b) |  % c. 74
  c'4( as'2) |  % c. 75
  g'2 r4 |  % c. 76
  g4.( as8 g fis) |  % c. 77
  g4 es'2 |  % c. 78
  f4.( g8 f e) |  % c. 79
  f4 d'2 |  % c. 80
  es'4.( f'8 es' d') |  % c. 81
  c'4.( d'8 es' f') |  % c. 82
  as'4( g' f') |  % c. 83
  es'2 r4 |  % c. 84
}

violinCoda = \fixed c' {
  \key c \major
  g'2.~\ff |  % c. 85
  g'4 a'( g') |  % c. 86
  fis'4( g') e''4 |  % c. 87
  e''2( d''4) |  % c. 88
  c''2.( |  % c. 89
  d''4 c'' b') |  % c. 90
  c''4.( d''8 c'' b') |  % c. 91
  c''2 r4 |  % c. 92
  e'4.(\mf f'8 e' dis') |  % c. 93
  e'4 c''2 |  % c. 94
  r4 <e' g'>4-. q-. |  % c. 95
  r4 <f' a'>4-. q-. |  % c. 96
  g8(\< a g fis g a) |  % c. 97
  g8( a g fis g e') |  % c. 98
  g8( a g fis g c') |  % c. 99
  b8( c' d' e' f' d') |  % c. 100
  g'4.(\f a'8 g' fis') |  % c. 101
  g'4 e''2 |  % c. 102
  d''4( c'' b') |  % c. 103
  <g e' c''>2.\fermata |  % c. 104
}

violin = { \global \violinIntro \violinAb \violinAc \violinTR \violinBb \violinBc \violinBd \violinRT \violinAprima \violinCoda }

pianoDerIntro = \fixed c' {
  \key c \minor
  <g' g''>4.(\f <as' as''>8 <g' g''> <fis' fis''>) |  % c. 1
  <g' g''>4 r4 <b' d'' f''>4-. |  % c. 2
  r4 <b d' f'>4-. q-. |  % c. 3
  r4 <b d' f' g'>4-. r4 |  % c. 4
}

pianoDerAb = \fixed c' {
  R2. |  % c. 5
  r4 es8(\p d c b,) |  % c. 6
  R2. |  % c. 7
  r4 f8( es d c) |  % c. 8
  R2. |  % c. 9
  R2. |  % c. 10
  R2. |  % c. 11
  R2. |  % c. 12
  R2. |  % c. 13
  r4 es8(\p d c b,) |  % c. 14
  R2. |  % c. 15
  r4 f8( es d c) |  % c. 16
  R2. |  % c. 17
  R2. |  % c. 18
  R2. |  % c. 19
  r4 <g c' es'>4-. r4 |  % c. 20
}

pianoDerAc = \fixed c' {
  bes4.(\mf c'8 bes a) |  % c. 21
  bes4 g'2 |  % c. 22
  r4 <f as>2 |  % c. 23
  r4 <c' f'>2 |  % c. 24
  R2. |  % c. 25
  R2. |  % c. 26
  R2. |  % c. 27
  r4 <es' g'>4-. r4 |  % c. 28
}

pianoDerTR = \fixed c' {
  R2. |  % c. 29
  R2. |  % c. 30
  R2. |  % c. 31
  R2. |  % c. 32
  R2. |  % c. 33
  R2. |  % c. 34
  r4 <d g>2 |  % c. 35
  <d g>2. |  % c. 36
}

pianoDerBb = \fixed c' {
  \key e \major
  R2. |  % c. 37
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4 a4( b) |  % c. 41
  R2. |  % c. 42
  R2. |  % c. 43
  R2. |  % c. 44
}

pianoDerBc = \fixed c' {
  R2. |  % c. 45
  R2. |  % c. 46
  R2. |  % c. 47
  R2. |  % c. 48
  R2. |  % c. 49
  R2. |  % c. 50
  R2. |  % c. 51
  R2. |  % c. 52
}

pianoDerBd = \fixed c' {
  R2. |  % c. 53
  R2. |  % c. 54
  R2. |  % c. 55
  R2. |  % c. 56
  r4 <cis' e'>2 |  % c. 57
  R2. |  % c. 58
  R2. |  % c. 59
  R2. |  % c. 60
}

pianoDerRT = \fixed c' {
  \key c \minor
  R2. |  % c. 61
  R2. |  % c. 62
  R2. |  % c. 63
  R2. |  % c. 64
  r4 <d f>2 |  % c. 65
  <b d' f'>8-. q-. q-. q-. q-. q-. |  % c. 66
  <b d' f'>8-. q-. q-. q-. q-. q-. |  % c. 67
  r4 <b d' f'>4-. r4 |  % c. 68
}

pianoDerAprima = \fixed c' {
  R2. |  % c. 69
  r4 es8(\p d c b,) |  % c. 70
  R2. |  % c. 71
  r4 f8( es d c) |  % c. 72
  R2. |  % c. 73
  R2. |  % c. 74
  R2. |  % c. 75
  R2. |  % c. 76
  R2. |  % c. 77
  r4 es8(\p d c b,) |  % c. 78
  R2. |  % c. 79
  r4 f8( es d c) |  % c. 80
  R2. |  % c. 81
  R2. |  % c. 82
  R2. |  % c. 83
  r4 <g c' es'>4-. r4 |  % c. 84
}

pianoDerCoda = \fixed c' {
  \key c \major
  <c' e'>2. |  % c. 85
  <c' e'>2. |  % c. 86
  <a c'>2. |  % c. 87
  <b f'>2. |  % c. 88
  <c' e'>2. |  % c. 89
  <a c' d'>2. |  % c. 90
  <f' g'>2. |  % c. 91
  <g c' e'>2 r4 |  % c. 92
  R2. |  % c. 93
  R2. |  % c. 94
  c'4.( d'8 c' b) |  % c. 95
  c'4 a'2 |  % c. 96
  R2. |  % c. 97
  R2. |  % c. 98
  R2. |  % c. 99
  R2. |  % c. 100
  r4 <c' e'>2 |  % c. 101
  r4 <c' g'>2 |  % c. 102
  <g b d' f'>2. |  % c. 103
  <c' e' g' c''>2.\fermata |  % c. 104
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerTR \pianoDerBb \pianoDerBc \pianoDerBd \pianoDerRT \pianoDerAprima \pianoDerCoda }

pianoIzqIntro = \fixed c {
  \key c \minor
  g,,4 <g, b, d f>-. q-. |  % c. 1
  g,,4 <g, b, d f>-. r4 |  % c. 2
  <g,, g,>4.( <as,, as,>8 <g,, g,> <fis,, fis,>) |  % c. 3
  <g,, g,>4 r4 r4 |  % c. 4
}

pianoIzqAb = \fixed c {
  c4 <g c' es'>-. q-. |  % c. 5
  es4 <g c'>2 |  % c. 6
  d4 <f g b>-. q-. |  % c. 7
  b,4 <d f g>2 |  % c. 8
  c4. d8 <g c'>4-. |  % c. 9
  f,4 <as c' d'>-. q-. |  % c. 10
  g,4 <c es g>-. <g, b, f>-. |  % c. 11
  g,4 <b, d f>-. r4 |  % c. 12
  c4 <g c' es'>-. q-. |  % c. 13
  es4 <g c'>2 |  % c. 14
  d4 <f g b>-. q-. |  % c. 15
  b,4 <d f g>2 |  % c. 16
  c4. d8 <g c'>4-. |  % c. 17
  f,4 <as c' d'>-. q-. |  % c. 18
  g,4 <c es g>-. <g, b, f>-. |  % c. 19
  c4 <g c'>-. r4 |  % c. 20
}

pianoIzqAc = \fixed c {
  es4 <g bes>-. q-. |  % c. 21
  g,4 <es g bes>-. q-. |  % c. 22
  f,4 <c f as>-. q-. |  % c. 23
  as,4 <c f>-. r8 bes,8 |  % c. 24
  bes,4 <d f as>-. q-. |  % c. 25
  g,4. as,8 <es g bes>4-. |  % c. 26
  bes,4 <es g>-. <d f as>-. |  % c. 27
  es4 <g bes>-. r4 |  % c. 28
}

pianoIzqTR = \fixed c {
  as,4 <c es as>-. q-. |  % c. 29
  as,4 <c es fis>-. q-. |  % c. 30
  g,4 <b, d g>-. q-. |  % c. 31
  g,4 <b, d f>-. r4 |  % c. 32
  g,4 <b, d g>-. q-. |  % c. 33
  g,4 <b, d f>-. r4 |  % c. 34
  g,2. |  % c. 35
  g,2. |  % c. 36
}

pianoIzqBb = \fixed c {
  \key e \major
  e,4 <b, e gis>2 |  % c. 37
  gis,4 <b, e>2 |  % c. 38
  fis,4 <ais, cis e>2 |  % c. 39
  b,4 <dis a>2 |  % c. 40
  cis4 <e a>2 |  % c. 41
  fis,4 <a cis'>2 |  % c. 42
  b,4 <e gis>-. <dis fis a>-. |  % c. 43
  b,4 <dis fis a>-. r4 |  % c. 44
}

pianoIzqBc = \fixed c {
  e,4 <b, e gis>2 |  % c. 45
  gis,4 <b, e>2 |  % c. 46
  fis,4 <ais, cis e>2 |  % c. 47
  b,4 <dis a>2 |  % c. 48
  cis4 <e a>2 |  % c. 49
  fis,4 <a cis'>2 |  % c. 50
  b,4 <e gis>-. <dis fis a>-. |  % c. 51
  e,4 <b, e gis>-. r4 |  % c. 52
}

pianoIzqBd = \fixed c {
  cis4 <e gis>2 |  % c. 53
  e4 <gis cis'>2 |  % c. 54
  gis,4 <bis, dis fis>2 |  % c. 55
  gis,4 <bis, dis fis>-. r4 |  % c. 56
  a,4 <cis e>2 |  % c. 57
  fis,4 <a cis'>2 |  % c. 58
  e,4 <gis b d'>2 |  % c. 59
  e,4 <gis b d'>-. r4 |  % c. 60
}

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <e g bes>2 |  % c. 61
  f,4 <c f as>2 |  % c. 62
  as,4 <c f>-. q-. |  % c. 63
  as,4 <c f>-. q-. |  % c. 64
  g,4 <b, d f>-. q-. |  % c. 65
  g,4 <b, d f>-. q-. |  % c. 66
  g,4 <b, d f>-. q-. |  % c. 67
  g,4 <b, d f>-. r4 |  % c. 68
}

pianoIzqAprima = \fixed c {
  c4 <g c' es'>-. q-. |  % c. 69
  es4 <g c'>2 |  % c. 70
  d4 <f g b>-. q-. |  % c. 71
  b,4 <d f g>2 |  % c. 72
  c4. d8 <g c'>4-. |  % c. 73
  f,4 <as c' d'>-. q-. |  % c. 74
  g,4 <c es g>-. <g, b, f>-. |  % c. 75
  g,4 <b, d f>-. r4 |  % c. 76
  c4 <g c' es'>-. q-. |  % c. 77
  es4 <g c'>2 |  % c. 78
  d4 <f g b>-. q-. |  % c. 79
  b,4 <d f g>2 |  % c. 80
  c4. d8 <g c'>4-. |  % c. 81
  f,4 <as c' d'>-. q-. |  % c. 82
  g,4 <c es g>-. <g, b, f>-. |  % c. 83
  c4 <g c'>-. r4 |  % c. 84
}

pianoIzqCoda = \fixed c {
  \key c \major
  c4 <g c' e'>2 |  % c. 85
  c4 <g c' e'>2 |  % c. 86
  c4 <fis a d'>2 |  % c. 87
  g,4 f2 |  % c. 88
  e4 <g c'>2 |  % c. 89
  f,4 <a c' d'>2 |  % c. 90
  g,4 <b, f>2 |  % c. 91
  c4 <e g c'>-. r4 |  % c. 92
  c4 <e g c'>-. q-. |  % c. 93
  a,4 <c e a>-. q-. |  % c. 94
  f,4 <a c'>-. q-. |  % c. 95
  d4 <f a c'>-. q-. |  % c. 96
  g,4 <b, d f>-. q-. |  % c. 97
  c4. d8 <e g>4-. |  % c. 98
  f,4 <a c' d'>-. q-. |  % c. 99
  g,4 <b, d f>-. q-. |  % c. 100
  e4 <g c'>-. q-. |  % c. 101
  g,4 <c e g>2 |  % c. 102
  g,4 <b, d f>2 |  % c. 103
  <c, c>2.\fermata |  % c. 104
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqAc \pianoIzqTR \pianoIzqBb \pianoIzqBc \pianoIzqBd \pianoIzqRT \pianoIzqAprima \pianoIzqCoda }

pianoDin = {
  s2.\f |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2.\> |  % c. 4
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
  s2.\mf |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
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
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2.\mp |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2.\mp |  % c. 77
  s2. |  % c. 78
  s2. |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2. |  % c. 83
  s2. |  % c. 84
  s2.\f |  % c. 85
  s2. |  % c. 86
  s2. |  % c. 87
  s2. |  % c. 88
  s2. |  % c. 89
  s2. |  % c. 90
  s2. |  % c. 91
  s2. |  % c. 92
  s2.\mf |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  s2. |  % c. 96
  s2. |  % c. 97
  s2. |  % c. 98
  s2. |  % c. 99
  s2. |  % c. 100
  s2. |  % c. 101
  s2. |  % c. 102
  s2. |  % c. 103
  s2. |  % c. 104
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
  s2. |  % c. 27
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
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2. |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2. |  % c. 77
  s2. |  % c. 78
  s2. |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2. |  % c. 83
  s2. |  % c. 84
  s2. |  % c. 85
  s2. |  % c. 86
  s2. |  % c. 87
  s2. |  % c. 88
  s2. |  % c. 89
  s2. |  % c. 90
  s2. |  % c. 91
  s2. |  % c. 92
  s2. |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  s2. |  % c. 96
  s2. |  % c. 97
  s2. |  % c. 98
  s2. |  % c. 99
  s2. |  % c. 100
  s2. |  % c. 101
  s2. |  % c. 102
  s2. |  % c. 103
  s2. |  % c. 104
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
