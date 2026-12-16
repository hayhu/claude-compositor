\version "2.24.4"
\include "compositor.ly"

%% Generado por candidatos/gen_final.py (mapa c de F6, ver tematico.md y plan.toml).

\header {
  title = "Vals del último baile"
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
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  \tempoOculto 138 s2. |  % c. 33
  \tempoOculto 132 s2. |  % c. 34
  \bar "||"
  \mark \markup \box "B"
  \tempoOculto 144 s2. |  % c. 35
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
  \bar "||"
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
  \bar "||"
  \mark \markup \box "A′"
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
  \mark \markup \box "Coda"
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
  \tempoOculto 132 s2. |  % c. 99
  \tempoOculto 110 s2. |  % c. 100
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
  g4.\f( as8 g fis) |  % c. 5
  as4 f'2 |  % c. 6
  f4.( g8 f e) |  % c. 7
  g4 es'2 |  % c. 8
  es'4.( f'8 es' d') |  % c. 9
  c'4.( d'8 c' b) |  % c. 10
  c'4( as'2) |  % c. 11
  g'2 r4 |  % c. 12
  g4.( as8 g fis) |  % c. 13
  as4 f'2 |  % c. 14
  f4.( g8 f e) |  % c. 15
  g4 es'2 |  % c. 16
  es'4.( f'8 es' d') |  % c. 17
  c'4.( d'8 es' f') |  % c. 18
  as'4( g' f') |  % c. 19
  es'2 r4 |  % c. 20
}

violinAc = \fixed c' {
  \key c \minor
  r4 <es g>4-.\mf q-. |  % c. 21
  r4 <es as>4-. q-. |  % c. 22
  c'4.( des'8 c' b) |  % c. 23
  c'4 as'2 |  % c. 24
  d'8(\< es' d' c' d' f') |  % c. 25
  es'8( f' es' d' es' as') |  % c. 26
  g'8( bes' as' g' f' d') |  % c. 27
  es'2\f r4 |  % c. 28
}

violinTR = \fixed c' {
  \key c \minor
  c'4.(\mf d'8 c' b) |  % c. 29
  c'4( es' fis') |  % c. 30
  g'2.~\> |  % c. 31
  g'4( f' d') |  % c. 32
  b2.~\p |  % c. 33
  b2. |  % c. 34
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
  \key e \major
  e8(\mp fis gis fis e dis) |  % c. 43
  gis4( a gis) |  % c. 44
  e4( fis cis) |  % c. 45
  dis4( a b) |  % c. 46
  e8( fis gis fis e gis) |  % c. 47
  cis'4( a fis) |  % c. 48
  b4( a fis) |  % c. 49
  gis2 r4 |  % c. 50
}

violinBd = \fixed c' {
  \key e \major
  cis'2.~\mp |  % c. 51
  cis'4 dis'( cis') |  % c. 52
  bis4(\< cis') a'4 |  % c. 53
  a'2( gis'4) |  % c. 54
  a2.~\> |  % c. 55
  a4 b( a) |  % c. 56
  gis4(\! a) e'4 |  % c. 57
}

violinRT = \fixed c' {
  \key c \minor
  e'2.~\mp |  % c. 58
  e'4 f'2 |  % c. 59
  as4.(\< bes8 as g) |  % c. 60
  b4.( c'8 b ais) |  % c. 61
  d'4.( es'8 d' cis') |  % c. 62
  f'4.( g'8 f' e') |  % c. 63
  g'8(\f f' es' d' c' as) |  % c. 64
}

violinAprima = \fixed c' {
  \key c \minor
  g4.\f( as8 g fis) |  % c. 65
  as4 f'2 |  % c. 66
  f4.( g8 f e) |  % c. 67
  g4 es'2 |  % c. 68
  es'4.( f'8 es' d') |  % c. 69
  c'4.( d'8 c' b) |  % c. 70
  c'4( as'2) |  % c. 71
  g'2 r4 |  % c. 72
  es'4.( f'8 es' d') |  % c. 73
  c'4.( d'8 es' f') |  % c. 74
  as'4( g' f') |  % c. 75
  es'2. |  % c. 76
  c'8(\< d' es' d' es' fis') |  % c. 77
  g'2. |  % c. 78
}

violinCoda = \fixed c' {
  \key c \major
  g'2.~\ff |  % c. 79
  g'4 a'( g') |  % c. 80
  fis'4( g') e''4 |  % c. 81
  e''2( d''4) |  % c. 82
  c''2.( |  % c. 83
  d''4 c'' b') |  % c. 84
  d''4.( c''8 b' f') |  % c. 85
  e'2\> r4 |  % c. 86
  r4 <c' e'>4-.\mf q-. |  % c. 87
  r4 <a d'>4-. q-. |  % c. 88
  r4 <e' g'>4-. q-. |  % c. 89
  r4 <d' f'>4-. q-. |  % c. 90
  g8(\< a g fis g a) |  % c. 91
  c'8( b c' d' e' c') |  % c. 92
  f'8( e' d' c' b a) |  % c. 93
  b8( c' d' e' f' d') |  % c. 94
  e'4.(\f f'8 e' dis') |  % c. 95
  f'4 d''2 |  % c. 96
  d''4( c'' b') |  % c. 97
  c''2 r4 |  % c. 98
  <g e' c''>4-> r4 <g e' c''>4-> |  % c. 99
  <g e' c''>2.\fermata |  % c. 100
}

violin = { \global \violinIntro \violinAb \violinAc \violinTR \violinBb \violinBc \violinBd \violinRT \violinAprima \violinCoda }

pianoDerIntro = \fixed c' {
  \key c \minor
  <g g'>4.( <as as'>8 <g g'> <fis fis'>) |  % c. 1
  <g g'>4 r4 <b d' f'>4-. |  % c. 2
  r4 <b d' f'>4-. q-. |  % c. 3
  r4 <b d' f' g'>4-. r4 |  % c. 4
}

pianoDerAb = \fixed c' {
  \key c \minor
  R2. |  % c. 5
  r4 c8(\p bes, as, g,) |  % c. 6
  R2. |  % c. 7
  r4 g8( f es d) |  % c. 8
  R2. |  % c. 9
  R2. |  % c. 10
  R2. |  % c. 11
  r4 g8(\mp as g fis) |  % c. 12
  R2. |  % c. 13
  r4 f8(\p es d c) |  % c. 14
  R2. |  % c. 15
  r4 es8( d c b,) |  % c. 16
  R2. |  % c. 17
  R2. |  % c. 18
  R2. |  % c. 19
  r4 <g c'>4-. r4 |  % c. 20
}

pianoDerAc = \fixed c' {
  \key c \minor
  bes4.( c'8 bes a) |  % c. 21
  c'4 as'2 |  % c. 22
  r4 <f as>2 |  % c. 23
  r4 <c' f'>2 |  % c. 24
  R2. |  % c. 25
  R2. |  % c. 26
  R2. |  % c. 27
  R2. |  % c. 28
}

pianoDerTR = \fixed c' {
  \key c \minor
  r4 <c' es'>4-. q-. |  % c. 29
  R2. |  % c. 30
  r4 g8( as g fis) |  % c. 31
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
  R2. |  % c. 39
  R2. |  % c. 40
  R2. |  % c. 41
  R2. |  % c. 42
}

pianoDerBc = \fixed c' {
  \key e \major
  b2.~\mp |  % c. 43
  b4 cis'( b) |  % c. 44
  ais4( b) gis'4 |  % c. 45
  gis'2( fis'4) |  % c. 46
  e'2.( |  % c. 47
  fis'4 e' dis') |  % c. 48
  e'4.( fis'8 e' dis') |  % c. 49
  e'2 r4 |  % c. 50
}

pianoDerBd = \fixed c' {
  \key e \major
  r4 <e gis>2 |  % c. 51
  r4 <e gis>2 |  % c. 52
  r4 <dis fis>2 |  % c. 53
  R2. |  % c. 54
  R2. |  % c. 55
  R2. |  % c. 56
  R2. |  % c. 57
}

pianoDerRT = \fixed c' {
  \key c \minor
  R2. |  % c. 58
  r4 c'8( bes as g) |  % c. 59
  R2. |  % c. 60
  <d f>8-. q-. q-. q-. q-. q-. |  % c. 61
  <f b>8-. q-. q-. q-. q-. q-. |  % c. 62
  <b d'>8-. q-. q-. q-. q-. q-. |  % c. 63
  R2. |  % c. 64
}

pianoDerAprima = \fixed c' {
  \key c \minor
  R2. |  % c. 65
  r4 d2 |  % c. 66
  r4 es8( d c b,) |  % c. 67
  r4 g2 |  % c. 68
  R2. |  % c. 69
  r4 g8( f g es) |  % c. 70
  R2. |  % c. 71
  r4 g8( as g fis) |  % c. 72
  R2. |  % c. 73
  R2. |  % c. 74
  R2. |  % c. 75
  r4 <as c'>2 |  % c. 76
  R2. |  % c. 77
  <b d' f'>8-. q-. q-. q-. q-. q-. |  % c. 78
}

pianoDerCoda = \fixed c' {
  \key c \major
  <c' e'>2. |  % c. 79
  <c' e'>2. |  % c. 80
  <a d'>2. |  % c. 81
  f'2.~ |  % c. 82
  f'4( e' g') |  % c. 83
  a'4( f' d') |  % c. 84
  <d' g'>2. |  % c. 85
  <g c'>2 r4 |  % c. 86
  g4.( a8 g fis) |  % c. 87
  a4 f'2 |  % c. 88
  c'4.( d'8 c' b) |  % c. 89
  c'4 a'2 |  % c. 90
  R2. |  % c. 91
  R2. |  % c. 92
  R2. |  % c. 93
  R2. |  % c. 94
  r4 <g c'>2 |  % c. 95
  r4 <f' a'>2 |  % c. 96
  <f' g'>2. |  % c. 97
  <g c' e'>2 r4 |  % c. 98
  <e g c'>4-> r4 <e g c'>4-> |  % c. 99
  <e g c'>2.\fermata |  % c. 100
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
  \key c \minor
  c4 <g c' es'>-. q-. |  % c. 5
  as,4 <c f>2 |  % c. 6
  g,4 <b, d>-. q-. |  % c. 7
  es4 <g c'>2 |  % c. 8
  c4. d8 <g c'>4-. |  % c. 9
  f,4 <as d'>-. q-. |  % c. 10
  g,4 <c es g>-. <g, b, f>-. |  % c. 11
  g,4 <b, d f>-. r4 |  % c. 12
  c4 <g c' es'>-. r8 c8 |  % c. 13
  as,4 <c f>-. q-. |  % c. 14
  b,4 <d g>-. q-. |  % c. 15
  c4 <g c'>2 |  % c. 16
  c4. d8 <g c'>4-. |  % c. 17
  f,4 <as d'>-. q-. |  % c. 18
  g,4 <c es g>-. <g, b, d>-. |  % c. 19
  c4 <g c'>-. r4 |  % c. 20
}

pianoIzqAc = \fixed c {
  \key c \minor
  es4 r4 r4 |  % c. 21
  as,4 r4 r4 |  % c. 22
  f,4 <c f as>-. q-. |  % c. 23
  as,4 <c f>-. r8 bes,8 |  % c. 24
  bes,4 <f as>-. q-. |  % c. 25
  g,4. as,8 <es g bes>4-. |  % c. 26
  bes,4 <es g>-. <bes, as>-. |  % c. 27
  <es g>4 <bes es'>-. r4 |  % c. 28
}

pianoIzqTR = \fixed c {
  \key c \minor
  as,2. |  % c. 29
  as,4 <c es fis>-. q-. |  % c. 30
  g,4 <b, d g>-. q-. |  % c. 31
  g,4 <b, d>-. r4 |  % c. 32
  g,2. |  % c. 33
  g,2. |  % c. 34
}

pianoIzqBb = \fixed c {
  \key e \major
  e,8( b, e gis b gis) |  % c. 35
  gis,8( b, e gis e b,) |  % c. 36
  fis,8( cis e ais e cis) |  % c. 37
  b,8( dis a b a dis) |  % c. 38
  cis8( a e' a e cis) |  % c. 39
  fis,8( cis fis a fis cis) |  % c. 40
  b,8( e b, gis b, a) |  % c. 41
  b,8( fis a dis' a fis) |  % c. 42
}

pianoIzqBc = \fixed c {
  \key e \major
  gis,4 <b, e>2 |  % c. 43
  gis,4 <b, e>-. q-. |  % c. 44
  fis,4 <ais, cis>2 |  % c. 45
  b,2. |  % c. 46
  gis,4 <b, e>-. q-. |  % c. 47
  a,4 <cis fis>2 |  % c. 48
  b,4 <e gis>-. <b, fis a>-. |  % c. 49
  e,4 <b, e gis>-. r4 |  % c. 50
}

pianoIzqBd = \fixed c {
  \key e \major
  cis2. |  % c. 51
  e2. |  % c. 52
  gis,2. |  % c. 53
  gis,4 <bis, dis fis>-. r4 |  % c. 54
  a,4 <cis e>-. q-. |  % c. 55
  fis,4 <a cis'>-. q-. |  % c. 56
  e,4 <gis b d'>2 |  % c. 57
}

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <g bes>2 |  % c. 58
  f,4 <c f as>2 |  % c. 59
  as,4 <c f>-. q-. |  % c. 60
  g,4 r4 g,4 |  % c. 61
  g,4 r4 g,4 |  % c. 62
  g,4 r4 g,4 |  % c. 63
  g,4 <b, d>-. r4 |  % c. 64
}

pianoIzqAprima = \fixed c {
  \key c \minor
  c4 <g c' es'>4-. r8 bes,8 |  % c. 65
  bes,4 f4-. r8 as,8 |  % c. 66
  as,4 <c f>4-. q-. |  % c. 67
  g,4 <c es>-. r8 f,8 |  % c. 68
  f,4 <as c'>-. r8 es,8 |  % c. 69
  es,4 <g c'>-. q-. |  % c. 70
  d4 <f as>4-. q-. |  % c. 71
  g,4 <b, d f>-. r4 |  % c. 72
  as,4 <c es>-. q-. |  % c. 73
  f,4 <as d'>-. q-. |  % c. 74
  g,4 <c es g>-. <g, b, d>-. |  % c. 75
  as,4 <c es as>-. q-. |  % c. 76
  as,4 <c es fis>-. q-. |  % c. 77
  g,4 r4 g,4 |  % c. 78
}

pianoIzqCoda = \fixed c {
  \key c \major
  <c, c>4 <g c' e'>2 |  % c. 79
  c4 <g c' e'>2 |  % c. 80
  c4 <fis a d'>2 |  % c. 81
  b,4 g2 |  % c. 82
  e4 <g c'>2 |  % c. 83
  f,4 <a d'>2 |  % c. 84
  g,4 <d g>2 |  % c. 85
  c4 <e g c'>-. r4 |  % c. 86
  c4 <e g>-. q-. |  % c. 87
  f,4 <a d'>-. r8 a,8 |  % c. 88
  a,4 <c e>-. q-. |  % c. 89
  d4 <f a c'>-. q-. |  % c. 90
  g,4 <b, d g>-. q-. |  % c. 91
  c4. d8 <e g>4-. |  % c. 92
  f,4 <a d'>-. q-. |  % c. 93
  g,4 <d g>-. g,4 |  % c. 94
  e4 <g c'>-. q-. |  % c. 95
  f4 <a d'>2 |  % c. 96
  g,4 <d g>2 |  % c. 97
  <c, c>4 <e g c'>-. r4 |  % c. 98
  <c, c>4-> r4 <c, c>4-> |  % c. 99
  <c, c>2.\fermata |  % c. 100
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqAc \pianoIzqTR \pianoIzqBb \pianoIzqBc \pianoIzqBd \pianoIzqRT \pianoIzqAprima \pianoIzqCoda }

pianoDin = {
  s2.\mf |  % c. 1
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
  s2. |  % c. 13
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
  s2.\p |  % c. 35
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
  s2.\mp |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2.\f |  % c. 64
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
  s2.\f |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2. |  % c. 83
  s2. |  % c. 84
  s2. |  % c. 85
  s2. |  % c. 86
  s2.\mf |  % c. 87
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
  s2.\sustainOn |  % c. 35
  s2.\sustainOff\sustainOn |  % c. 36
  s2.\sustainOff\sustainOn |  % c. 37
  s2.\sustainOff\sustainOn |  % c. 38
  s2.\sustainOff\sustainOn |  % c. 39
  s2.\sustainOff\sustainOn |  % c. 40
  s2.\sustainOff\sustainOn |  % c. 41
  s2.\sustainOff\sustainOn |  % c. 42
  s2.\sustainOff |  % c. 43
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
