\version "2.24.4"
\include "compositor.ly"

%% Vals del último baile, mapa b. Generado por candidatos/gen_obra.py.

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
  \tempoOculto 132 s2. |  % c. 33
  \tempoOculto 120 s2. |  % c. 34
  \bar "||"
  \mark \markup \box "B1"
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  \bar "||"
  \mark \markup \box "B2"
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  \bar "||"
  \mark \markup \box "B3"
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  \bar "||"
  \mark \markup \box "Costura"
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  \tempoOculto 144 s2 \tempoOculto 120 s4 |  % c. 62
  \bar "||"
  \mark \markup \box "Aprima"
  \tempoOculto 144 s2. |  % c. 63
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
  \bar "||"
  \mark \markup \box "Final"
  s2. |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  \tempoOculto 132 s2. |  % c. 82
  \tempoOculto 110 s2. |  % c. 83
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
  b2.~\p |  % c. 33
  b2.~ |  % c. 34
}

violinBb = \fixed c' {
  \key e \major
  b2.~\p |  % c. 35
  b4 cis'( b) |  % c. 36
  ais4( b) gis'4 |  % c. 37
  gis'2( fis'4) |  % c. 38
  e'2.( |  % c. 39
  fis'4 e' dis') |  % c. 40
  e'4.( fis'8 e' dis') |  % c. 41
  fis'2 r4 |  % c. 42
}

violinBc = \fixed c' {
  b2.~ |  % c. 43
  b4 cis'( b) |  % c. 44
  ais4( b) gis'4 |  % c. 45
  gis'2( fis'4) |  % c. 46
  e'2.( |  % c. 47
  fis'4 e' dis') |  % c. 48
  e'4.( fis'8 e' dis') |  % c. 49
  e'2 r4 |  % c. 50
}

violinBd = \fixed c' {
  b2.~ |  % c. 51
  b4 cis'( b) |  % c. 52
  ais4( b) gis'4 |  % c. 53
  gis'2( fis'4) |  % c. 54
  e'2.( |  % c. 55
  fis'4 e' dis') |  % c. 56
  e'4.( fis'8 e' dis') |  % c. 57
  e'2 r4 |  % c. 58
}

violinCostura = \fixed c' {
  \key e \major
  e'2.~\p |  % c. 59
}

violinCosturac = \fixed c' {
  \key c \minor
  e'2.~ |  % c. 60
  e'4( f'2) |  % c. 61
  d'4( c' as) |  % c. 62
}

violinAprima = \fixed c' {
  g4.\f( as8 g fis) |  % c. 63
  g4 es'2 |  % c. 64
  f4.( g8 f e) |  % c. 65
  f4 d'2 |  % c. 66
  es'4.( f'8 es' d') |  % c. 67
  c'4.( d'8 c' b) |  % c. 68
  c'4( as'2) |  % c. 69
  g'2 r4 |  % c. 70
  g4.( as8 g fis) |  % c. 71
  g4 es'2 |  % c. 72
  f4.( g8 f e) |  % c. 73
  f4 d'2 |  % c. 74
  es'4.( f'8 es' d') |  % c. 75
  c'4.( d'8 es' f') |  % c. 76
  as'4( g' f') |  % c. 77
  es'2 r4 |  % c. 78
}

violinFinal = \fixed c' {
  g'4.(\f as'8 g' fis') |  % c. 79
  g'4 es''2 |  % c. 80
  d''4( c'' b') |  % c. 81
  c''2\ff r4 |  % c. 82
  <g es' c''>2.\fermata |  % c. 83
}

violin = { \global \violinIntro \violinAb \violinAc \violinTR \violinBb \violinBc \violinBd \violinCostura \violinCosturac \violinAprima \violinFinal }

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
  r4 <d g>2 |  % c. 33
  <d g>2. |  % c. 34
}

pianoDerBb = \fixed c' {
  \key e \major
  R2. |  % c. 35
  R2. |  % c. 36
  R2. |  % c. 37
  R2. |  % c. 38
  r4 a4( b) |  % c. 39
  R2. |  % c. 40
  R2. |  % c. 41
  R2. |  % c. 42
}

pianoDerBc = \fixed c' {
  R2. |  % c. 43
  R2. |  % c. 44
  R2. |  % c. 45
  R2. |  % c. 46
  R2. |  % c. 47
  R2. |  % c. 48
  R2. |  % c. 49
  R2. |  % c. 50
}

pianoDerBd = \fixed c' {
  R2. |  % c. 51
  R2. |  % c. 52
  R2. |  % c. 53
  R2. |  % c. 54
  R2. |  % c. 55
  R2. |  % c. 56
  R2. |  % c. 57
  R2. |  % c. 58
}

pianoDerCostura = \fixed c' {
  \key e \major
  R2. |  % c. 59
}

pianoDerCosturac = \fixed c' {
  \key c \minor
  R2. |  % c. 60
  R2. |  % c. 61
  R2. |  % c. 62
}

pianoDerAprima = \fixed c' {
  R2. |  % c. 63
  r4 g2 |  % c. 64
  r4 c'8( b c' as) |  % c. 65
  r4 g2 |  % c. 66
  R2. |  % c. 67
  R2. |  % c. 68
  R2. |  % c. 69
  R2. |  % c. 70
  R2. |  % c. 71
  r4 es8(\p d c b,) |  % c. 72
  R2. |  % c. 73
  r4 f8( es d c) |  % c. 74
  R2. |  % c. 75
  R2. |  % c. 76
  R2. |  % c. 77
  r4 <g c' es'>4-. r4 |  % c. 78
}

pianoDerFinal = \fixed c' {
  r4 <c' es'>2 |  % c. 79
  r4 <c' g'>2 |  % c. 80
  <g b d' f'>2. |  % c. 81
  <g c' es'>2 r4 |  % c. 82
  <c' es' g' c''>2.\fermata |  % c. 83
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerTR \pianoDerBb \pianoDerBc \pianoDerBd \pianoDerCostura \pianoDerCosturac \pianoDerAprima \pianoDerFinal }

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
  b,4 <d f g>-. q-. |  % c. 15
  g,4 <b, d f>2 |  % c. 16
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
  g,2. |  % c. 33
  g,2. |  % c. 34
}

pianoIzqBb = \fixed c {
  \key e \major
  e,4 <b, e gis>2 |  % c. 35
  gis,4 <b, e>2 |  % c. 36
  fis,4 <ais, cis e>2 |  % c. 37
  b,4 <dis a>2 |  % c. 38
  cis4 <e a>2 |  % c. 39
  fis,4 <a cis'>2 |  % c. 40
  b,4 <e gis>-. <dis fis a>-. |  % c. 41
  b,4 <dis fis a>-. r4 |  % c. 42
}

pianoIzqBc = \fixed c {
  gis,4 <b, e>2 |  % c. 43
  gis,4 <b, e>2 |  % c. 44
  fis,4 <ais, cis e>2 |  % c. 45
  b,4 <dis a>2 |  % c. 46
  gis,4 <b, e>2 |  % c. 47
  a,4 <cis e fis>2 |  % c. 48
  b,4 <e gis>-. <dis fis a>-. |  % c. 49
  e,4 <b, e gis>-. r4 |  % c. 50
}

pianoIzqBd = \fixed c {
  e,4 <b, e gis>2 |  % c. 51
  e,4 <gis, b, e>2 |  % c. 52
  e,4 <fis, ais, cis>2 |  % c. 53
  dis,4 <fis, b,>2 |  % c. 54
  cis4 <e gis>2 |  % c. 55
  a,4 <cis e fis>2 |  % c. 56
  b,4 <e gis>-. <dis fis a>-. |  % c. 57
  e,4 <b, e gis>-. r4 |  % c. 58
}

pianoIzqCostura = \fixed c {
  \key e \major
  e,4 <gis, b, e>2 |  % c. 59
}

pianoIzqCosturac = \fixed c {
  \key c \minor
  c4 <e g bes>2 |  % c. 60
  f,4 <c f as>2 |  % c. 61
  g,4 <b, d f>-. r4 |  % c. 62
}

pianoIzqAprima = \fixed c {
  c4 <g c' es'>4-. r8 bes,8 |  % c. 63
  bes,4 <es g c'>-. r8 as,8 |  % c. 64
  as,4 <c f>4-. q-. |  % c. 65
  g,4 <b, d f>-. r8 f,8 |  % c. 66
  f,4 <as c' es'>-. r8 es,8 |  % c. 67
  f,4 <as c' d'>-. q-. |  % c. 68
  g,4 <c es g>-. <g, b, f>-. |  % c. 69
  g,4 <b, d f>-. r4 |  % c. 70
  c4 <g c' es'>-. q-. |  % c. 71
  es4 <g c'>2 |  % c. 72
  b,4 <d f g>-. q-. |  % c. 73
  g,4 <b, d f>2 |  % c. 74
  c4. d8 <g c'>4-. |  % c. 75
  f,4 <as c' d'>-. q-. |  % c. 76
  g,4 <c es g>-. <g, b, f>-. |  % c. 77
  c4 <g c'>-. r4 |  % c. 78
}

pianoIzqFinal = \fixed c {
  es4 <g c'>-. q-. |  % c. 79
  g,4 <c es g>2 |  % c. 80
  g,4 <b, d f>2 |  % c. 81
  c4 <es g c'>-. r4 |  % c. 82
  <c, c>2.\fermata |  % c. 83
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqAc \pianoIzqTR \pianoIzqBb \pianoIzqBc \pianoIzqBd \pianoIzqCostura \pianoIzqCosturac \pianoIzqAprima \pianoIzqFinal }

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
  s2.\mp |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2. |  % c. 69
  s2. |  % c. 70
  s2.\mp |  % c. 71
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
