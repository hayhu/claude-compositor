\version "2.24.4"
\include "compositor.ly"

%% v3 (método 2.2). Generado por candidatos-v3/gen_v3.py; tema D, clímax d.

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
  f'4~ f'4\f( es'4) |  % c. 5
  f'4~ f'4( d'4) |  % c. 6
  f'4~ f'4( es'4) |  % c. 7
  fis'4~ fis'4( es'4) |  % c. 8
  es'4( f' g') |  % c. 9
  as'4~ as'4( es'4) |  % c. 10
  es'4~ es'4( d'4~) |  % c. 11
  d'4~ d'4 r4 |  % c. 12
  f'4~ f'4( es'4) |  % c. 13
  f'4~ f'4( d'4) |  % c. 14
  f'4~ f'4( es'4) |  % c. 15
  g'4( a' bes') |  % c. 16
  c''4~ c''4( as'4) |  % c. 17
  c''4~ c''4( a'4) |  % c. 18
  c''4.( b'8 d'4) |  % c. 19
  c'4~ c'4 r4 |  % c. 20
}

violinAc = \fixed c' {
  \key c \minor
  r4 <es g>4-.\mf q-. |  % c. 21
  r4 <d f>4-. q-. |  % c. 22
  r4 <des bes>4-. q-. |  % c. 23
  r4 <c es>4-. q-. |  % c. 24
  c'4( es' f') |  % c. 25
  g'4~ g'4(\< as'4) |  % c. 26
  g'4( f' d') |  % c. 27
  es'4~ es'4\f r4 |  % c. 28
}

violinTR = \fixed c' {
  \key c \minor
  as'2.~\mf |  % c. 29
  as'4( des'' c'') |  % c. 30
  b'4~ b'4(\> g'4) |  % c. 31
  f'4( d' c') |  % c. 32
  b2.~\p |  % c. 33
  b2. |  % c. 34
}

violinBb = \fixed c' {
  \key e \major
  b2.~\p |  % c. 35
  b4 cis'( b) |  % c. 36
  ais4( b) cis'8( dis') |  % c. 37
  e'4.( dis'8 cis' dis') |  % c. 38
  fis'4~ fis'4( e'4) |  % c. 39
  a'4( gis' fis') |  % c. 40
  fis'4.( gis'8 fis' e') |  % c. 41
  dis'4~ dis'4 r4 |  % c. 42
}

violinBc = \fixed c' {
  \key e \major
  b,2.~\mf^\markup { \italic "sul G, espressivo" } |  % c. 43
  b,4 cis( b,) |  % c. 44
  ais,4( b,) cis8( dis) |  % c. 45
  e4.( dis8 cis dis) |  % c. 46
  fis4~ fis4( e4) |  % c. 47
  a4( gis fis) |  % c. 48
  fis4.( gis8 fis dis) |  % c. 49
  e4~ e4 r4 |  % c. 50
}

violinBd = \fixed c' {
  \key e \major
  cis'2.~\mp |  % c. 51
  cis'4 dis'( cis') |  % c. 52
  bis4(\< cis' dis') |  % c. 53
  e'4~ e'4( dis'4) |  % c. 54
  fis'4~ fis'4(\> e'4) |  % c. 55
  e'4 d'( c') |  % c. 56
  b4(\! a) e'4 |  % c. 57
}

violinRT = \fixed c' {
  \key c \minor
  e'2.~\mp |  % c. 58
  e'4 f'4~ f'4 |  % c. 59
  as4~ as4(\< g4) |  % c. 60
  as4( b c') |  % c. 61
  es'4~ es'4( d'4) |  % c. 62
  f'8(\f es' d' c' b as) |  % c. 63
  g4(\> c' d') |  % c. 64
}

violinAprima = \fixed c' {
  \key c \minor
  f'4~ f'4\p( es'4) |  % c. 65
  f'4~ f'4( d'4) |  % c. 66
  f'4~ f'4( es'4) |  % c. 67
  fis'4~ fis'4( es'4) |  % c. 68
  es'4( f' g') |  % c. 69
  as'4~ as'4( es'4) |  % c. 70
  es'4~ es'4( d'4~) |  % c. 71
  d'4~ d'4 r4 |  % c. 72
  f'4~ f'4(\< es'4) |  % c. 73
  g'4( a' bes') |  % c. 74
  c''4~ c''4( a'4) |  % c. 75
  c''4~ c''4( b'4) |  % c. 76
  c''2.\f |  % c. 77
  c'8(\< d' es' d' es' fis') |  % c. 78
}

violinCoda = \fixed c' {
  \key c \major
  g'2.~\f |  % c. 79
  g'4 a'( g') |  % c. 80
  fis'4( g') a'8( b') |  % c. 81
  c''4.( b'8 a' b') |  % c. 82
  d''4~ d''4(\< c''4) |  % c. 83
  e''4~ e''4\ff( d''4~ |  % c. 84
  d''4 b'4~ b'4) |  % c. 85
  c''4~ c''4\> r4 |  % c. 86
  r4 <g c'>4-.\f q-. |  % c. 87
  r4 <b d'>4-. q-. |  % c. 88
  r4 <g bes>4-.\> q-. |  % c. 89
  r4 <f a>4-.\mp q-. |  % c. 90
  c''2.~ |  % c. 91
  c''4( b' d'') |  % c. 92
  c''4(\> g' e') |  % c. 93
  f'4~ f'4( e'4) |  % c. 94
  g'4~ g'4( f'4) |  % c. 95
  as'4~ as'4(\p g'4) |  % c. 96
  f'4( e' d') |  % c. 97
  e'2.~\pp |  % c. 98
  e'2.~ |  % c. 99
  e'2.\fermata |  % c. 100
}

violin = { \global \violinIntro \violinAb \violinAc \violinTR \violinBb \violinBc \violinBd \violinRT \violinAprima \violinCoda }

pianoDerIntro = \fixed c' {
  \key c \minor
  <as as'>2( <g g'>4) |  % c. 1
  <f f'>2( <es es'>4) |  % c. 2
  <f f'>2( <d d'>4) |  % c. 3
  <g g'>4( <f f'> <d d'>) |  % c. 4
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

pianoDerAc = \fixed c' {
  \key c \minor
  as'2( g'4) |  % c. 21
  as'2( f'4) |  % c. 22
  as'2( g'4) |  % c. 23
  as'2( es'4) |  % c. 24
  r4 <as c'>-. q-. |  % c. 25
  r4 <bes es'>-. q-. |  % c. 26
  r4 <f bes>-. q-. |  % c. 27
  r4 <g bes>-. r4 |  % c. 28
}

pianoDerTR = \fixed c' {
  \key c \minor
  r4 <c' f'>2 |  % c. 29
  r4 <f des'>2 |  % c. 30
  r4 <d' f'>2 |  % c. 31
  r4 <d g>2 |  % c. 32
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
  gis'4( fis' e') |  % c. 43
  e'4( fis' gis') |  % c. 44
  cis''4( b' fis') |  % c. 45
  a'4( fis' b') |  % c. 46
  b'2( gis'4) |  % c. 47
  cis''4( b' gis') |  % c. 48
  fis'4( b' fis') |  % c. 49
  gis'2 r4 |  % c. 50
}

pianoDerBd = \fixed c' {
  \key e \major
  r4 <e gis>2 |  % c. 51
  r4 <e gis>2 |  % c. 52
  r4 <dis fis>2 |  % c. 53
  r4 <bis, fis>2 |  % c. 54
  r4 <a, cis>2 |  % c. 55
  r4 <a, e>2 |  % c. 56
  r4 <gis, b,>2 |  % c. 57
}

pianoDerRT = \fixed c' {
  \key c \minor
  R2. |  % c. 58
  r4 c'8( bes as g) |  % c. 59
  <b, f>8-. q-. q-. q-. q-. q-. |  % c. 60
  <d f>8-. q-. q-. q-. q-. q-. |  % c. 61
  <f b>8-. q-. q-. q-. q-. q-. |  % c. 62
  <d g>8-. q-. q-. q-. q-. q-. |  % c. 63
  R2. |  % c. 64
}

pianoDerAprima = \fixed c' {
  \key c \minor
  c'2. |  % c. 65
  b2. |  % c. 66
  bes2. |  % c. 67
  a2. |  % c. 68
  c'2. |  % c. 69
  c'2. |  % c. 70
  c'2( b4) |  % c. 71
  b2. |  % c. 72
  c'2. |  % c. 73
  c'2. |  % c. 74
  c'2. |  % c. 75
  d'2. |  % c. 76
  c'2. |  % c. 77
  r2. |  % c. 78
}

pianoDerCoda = \fixed c' {
  \key c \major
  f2( e4) |  % c. 79
  f2( e4) |  % c. 80
  e2( c4) |  % c. 81
  f2( d4) |  % c. 82
  f2( e4) |  % c. 83
  r4 c'8( e' f' a') |  % c. 84
  r4 <d f>2 |  % c. 85
  e2 r4 |  % c. 86
  f'2( e'4) |  % c. 87
  f'2( d'4) |  % c. 88
  f'2( e'4) |  % c. 89
  f'2( c'4) |  % c. 90
  as'2( f'4) |  % c. 91
  g'2( f'4) |  % c. 92
  e'2 r4 |  % c. 93
  R2. |  % c. 94
  R2. |  % c. 95
  R2. |  % c. 96
  R2. |  % c. 97
  r4 <g c'>2 |  % c. 98
  <g c'>2. |  % c. 99
  <e g c'>2.\fermata |  % c. 100
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerTR \pianoDerBb \pianoDerBc \pianoDerBd \pianoDerRT \pianoDerAprima \pianoDerCoda }

pianoIzqIntro = \fixed c {
  \key c \minor
  g,4 <d g b>-. q-. |  % c. 1
  g,4 <d g b>-. q-. |  % c. 2
  g,4 <d g b>-. q-. |  % c. 3
  g,4 <d g b>-. r4 |  % c. 4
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

pianoIzqAc = \fixed c {
  \key c \minor
  es4 <g bes>-. q-. |  % c. 21
  d4 <f bes>-. q-. |  % c. 22
  des4 <es bes>-. q-. |  % c. 23
  c4 <es as>-. q-. |  % c. 24
  as,4 <c f>-. q-. |  % c. 25
  g,4 <bes, es>-. q-. |  % c. 26
  bes,4 <f as>-. q-. |  % c. 27
  es4 <g bes>-. r4 |  % c. 28
}

pianoIzqTR = \fixed c {
  \key c \minor
  f,4 <as c'>-. q-. |  % c. 29
  f,4 <f as>-. q-. |  % c. 30
  g,4 <d g>-. q-. |  % c. 31
  g,4 <b, d>-. r4 |  % c. 32
  g,2. |  % c. 33
  g,2. |  % c. 34
}

pianoIzqBb = \fixed c {
  \key e \major
  e,8( b, e gis b gis) |  % c. 35
  gis,8( b, e gis e b,) |  % c. 36
  fis,8( cis e ais e cis) |  % c. 37
  b,8( fis a b a fis) |  % c. 38
  cis8( a cis' a cis' a) |  % c. 39
  fis,8( cis fis a fis cis) |  % c. 40
  b,8( fis a dis' a fis) |  % c. 41
  b,8( fis a b a fis) |  % c. 42
}

pianoIzqBc = \fixed c {
  \key e \major
  gis,4 <b, e>2 |  % c. 43
  gis,4 <b, e>2 |  % c. 44
  fis,4 <cis fis>2 |  % c. 45
  b,4 <fis a>2 |  % c. 46
  gis,4 b,2 |  % c. 47
  a,4 <cis fis>2 |  % c. 48
  b,4 <fis a>2 |  % c. 49
  e,4 <b, e gis>-. r4 |  % c. 50
}

pianoIzqBd = \fixed c {
  \key e \major
  e2. |  % c. 51
  cis2. |  % c. 52
  gis,2. |  % c. 53
  gis,2. |  % c. 54
  a,2. |  % c. 55
  a,2. |  % c. 56
  e,2. |  % c. 57
}

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <g bes>2 |  % c. 58
  f,4 <c f as>2 |  % c. 59
  g,4 r4 g,4 |  % c. 60
  g,4 r4 g,4 |  % c. 61
  g,4 r4 g,4 |  % c. 62
  g,4 r4 g,4 |  % c. 63
  g,4 <d f b>-. r4 |  % c. 64
}

pianoIzqAprima = \fixed c {
  \key c \minor
  c,4 <g c'>-. q-. |  % c. 65
  c,4 <d g>-. q-. |  % c. 66
  c,4 <g c'>-. q-. |  % c. 67
  c,4 c'-. q-. |  % c. 68
  as,4 <c es>-. q-. |  % c. 69
  as,4 <c fis>-. q-. |  % c. 70
  g,4 <c g>-. <g, d f>-. |  % c. 71
  g,4 <d f>-. r4 |  % c. 72
  c4 <g c'>-. q-. |  % c. 73
  e4 <g c'>-. q-. |  % c. 74
  fis4 <a es'>-. q-. |  % c. 75
  g4 <d' f'>-. r8 g,8 |  % c. 76
  as,4 <c es as>-. q-. |  % c. 77
  as,4 <c d fis>-. g,4 |  % c. 78
}

pianoIzqCoda = \fixed c {
  \key c \major
  c,4 <g c'>-. q-. |  % c. 79
  e,4 <g c'>-. r8 d,8 |  % c. 80
  d,4 <a c'>-. r8 fis,8 |  % c. 81
  g,4 <d g>-. q-. |  % c. 82
  <a, a>4 <a c'>-. r8 <g, g>8 |  % c. 83
  <f, f>2 <d, d>4~ |  % c. 84
  <d, d>4 <g, g>2 |  % c. 85
  <c, c>4 <g c'>-. r4 |  % c. 86
  c4 <g c'>-. r8 b,8 |  % c. 87
  b,4 <d g>-. q-. |  % c. 88
  bes,4 <c g>-. r8 a,8 |  % c. 89
  a,4 <c f>-. q-. |  % c. 90
  as,4 <c f>-. q-. |  % c. 91
  g,4 <d g>-. q-. |  % c. 92
  c4 <g c' e'>-. q-. |  % c. 93
  a,4 <a c'>-. q-. |  % c. 94
  a,4 <c f>-. q-. |  % c. 95
  as,4 <c f>2 |  % c. 96
  g,4 <b, d>2 |  % c. 97
  c4 <e g>2 |  % c. 98
  c4 <e g c'>2 |  % c. 99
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
  s2.\p |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  s2.\p |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2.\mp |  % c. 51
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
  s2.\f |  % c. 63
  s2.\> |  % c. 64
  s2.\pp |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2. |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2.\< |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2.\f |  % c. 77
  s2. |  % c. 78
  s2.\f |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2. |  % c. 83
  s2.\ff |  % c. 84
  s2. |  % c. 85
  s2. |  % c. 86
  s2.\f |  % c. 87
  s2. |  % c. 88
  s2. |  % c. 89
  s2.\mp |  % c. 90
  s2. |  % c. 91
  s2. |  % c. 92
  s2. |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  s2.\p |  % c. 96
  s2. |  % c. 97
  s2.\pp |  % c. 98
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
