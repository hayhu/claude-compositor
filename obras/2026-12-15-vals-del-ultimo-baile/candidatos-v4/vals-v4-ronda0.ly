\version "2.24.4"
\include "compositor.ly"

%% v4 (método 2.2, F3.5). Generado por candidatos-v4/gen_v4.py; tema D, mapa m1, B a.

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
  \mark \markup \box "A"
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
  \bar "||"
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  \tempoOculto 138 s2. |  % c. 53
  \tempoOculto 132 s2. |  % c. 54
  \mark \markup \box "A′"
  \tempoOculto 144 s2. |  % c. 55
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
  \bar "||"
  \mark \markup \box "B′"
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
  \mark \markup \box "Coda"
  s2. |  % c. 91
  s2. |  % c. 92
  s2. |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  \tempoOculto 138 s2. |  % c. 96
  \tempoOculto 132 s2. |  % c. 97
  s2. |  % c. 98
  \tempoOculto 120 s2. |  % c. 99
  \tempoOculto 104 s2. |  % c. 100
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

violinAc = \fixed c' {
  \key c \minor
  \pizz r4 <g, es>-.^"pizz." q-. |  % c. 21
  r4 <g, d>-. q-. |  % c. 22
  r4 <g, es>-. q-. |  % c. 23
  r4 <c a>-. q-. |  % c. 24
  r4 <c es>-. q-. |  % c. 25
  r4 <c fis>-. q-. |  % c. 26
  r4 <c g>-. <b, g>-. |  % c. 27
  r4 <g, d>-. r4 |  % c. 28
}

violinPuerta = \fixed c' {
  \key c \minor
  \arco "violin" as'2.~\mf^"arco" |  % c. 29
  as'4( des'' c'') |  % c. 30
  b'2.\> |  % c. 31
  b'4( g' d') |  % c. 32
  b2.~\p |  % c. 33
  b2. |  % c. 34
}

violinB = \fixed c' {
  \key e \major
  b4\p( e'2~ |  % c. 35
  e'4 dis'8 cis' dis'4) |  % c. 36
  e'4( gis'2~ |  % c. 37
  gis'4 fis'8 e' fis'4) |  % c. 38
  gis'4( cis''2~ |  % c. 39
  cis''4 b'8 ais' fis'4) |  % c. 40
  fis'4( a'2~ |  % c. 41
  a'4 gis'8 fis' dis'4) |  % c. 42
  b4( e'2~ |  % c. 43
  e'4 dis'8 cis' dis'4) |  % c. 44
  e'4( b'2~ |  % c. 45
  b'4 a'8 gis' a'4) |  % c. 46
  fis'4( a'8 gis' fis'4 |  % c. 47
  e'2.~) |  % c. 48
}

violinRT = \fixed c' {
  \key c \minor
  e'2. |  % c. 49
  as'2.~ |  % c. 50
  as'4(\< des'' c'') |  % c. 51
  b'2.\f |  % c. 52
  b'2.~\> |  % c. 53
  b'4( as' g') |  % c. 54
}

violinAprima = \fixed c' {
  \key c \minor
  f'2\p( es'4) |  % c. 55
  f'2( d'4) |  % c. 56
  f'2( es'4) |  % c. 57
  fis'2( es'4) |  % c. 58
  es'4( f' g') |  % c. 59
  as'2( es'4) |  % c. 60
  es'2( d'4~) |  % c. 61
  d'2 r4 |  % c. 62
  f'2(\< es'4) |  % c. 63
  g'4( a' bes') |  % c. 64
  c''2( a'4) |  % c. 65
  c''2( b'4) |  % c. 66
  c''2.\f |  % c. 67
  c'8(\< d' es' d' es' fis') |  % c. 68
}

violinClimax = \fixed c' {
  \key c \major
  g'4\f( c''2~ |  % c. 69
  c''4 b'8 a' b'4) |  % c. 70
  c''4( d''2~ |  % c. 71
  d''4 c''8 b' a'4) |  % c. 72
  b'4( g'2~ |  % c. 73
  g'4 a'8 b' c''4) |  % c. 74
  a'4( c''2~ |  % c. 75
  c''4 b'8 a' g'4) |  % c. 76
  g'4(\< c''2~ |  % c. 77
  c''4 b'8 a' b'4) |  % c. 78
  a'4( e''2~\ff |  % c. 79
  e''4 d''2~ |  % c. 80
  d''4 c''2~ |  % c. 81
  c''4 b'2) |  % c. 82
  d''4(\> b' g') |  % c. 83
  c''2.\mf |  % c. 84
}

violinLiq = \fixed c' {
  \key c \major
  r4 <g c'>4-.\mf q-. |  % c. 85
  r4 <g d'>4-. q-. |  % c. 86
  r4 <g bes>4-.\> q-. |  % c. 87
  r4 <f a>4-.\mp q-. |  % c. 88
  c''2.~ |  % c. 89
  c''4( b' d'') |  % c. 90
}

violinCoda = \fixed c' {
  \key c \major
  c''4(\> g' e') |  % c. 91
  f'4( e' c') |  % c. 92
  R2. |  % c. 93
  R2. |  % c. 94
  R2. |  % c. 95
  R2. |  % c. 96
  e'2.~\pp |  % c. 97
  e'2.~ |  % c. 98
  e'2.~ |  % c. 99
  e'2.\fermata |  % c. 100
}

violin = { \global \violinIntro \violinAb \violinAc \violinPuerta \violinB \violinRT \violinAprima \violinClimax \violinLiq \violinCoda }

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

pianoDerAc = \fixed c' {
  \key c \minor
  <f f'>2( <es es'>4) |  % c. 21
  <f f'>2( <d d'>4) |  % c. 22
  <f f'>2( <es es'>4) |  % c. 23
  <fis fis'>2( <es es'>4) |  % c. 24
  <es es'>4( <f f'> <g g'>) |  % c. 25
  <as as'>2( <es es'>4) |  % c. 26
  <es es'>2( <d d'>4~) |  % c. 27
  <d d'>2 r4 |  % c. 28
}

pianoDerPuerta = \fixed c' {
  \key c \minor
  r4 <c' f'>2 |  % c. 29
  r4 <f des'>2 |  % c. 30
  r4 <d' f'>2 |  % c. 31
  R2. |  % c. 32
  <d g>2. |  % c. 33
  <d g>2. |  % c. 34
}

pianoDerB = \fixed c' {
  \key e \major
  R2. |  % c. 35
  R2. |  % c. 36
  R2. |  % c. 37
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  R2. |  % c. 41
  R2. |  % c. 42
  R2. |  % c. 43
  R2. |  % c. 44
  R2. |  % c. 45
  R2. |  % c. 46
  R2. |  % c. 47
  R2. |  % c. 48
}

pianoDerRT = \fixed c' {
  \key c \minor
  r4 <c' g'>2 |  % c. 49
  r4 <c' f'>-. q-. |  % c. 50
  r4 <f des'>-. q-. |  % c. 51
  r4 <d' f'>-. q-. |  % c. 52
  r4 <d' f' as'>2 |  % c. 53
  r4 <d f>2 |  % c. 54
}

pianoDerAprima = \fixed c' {
  \key c \minor
  <g c'>2. |  % c. 55
  <g b>2. |  % c. 56
  <g bes>2. |  % c. 57
  <a c'>2. |  % c. 58
  <as c'>2. |  % c. 59
  <fis c'>2. |  % c. 60
  <g c'>2( <g b>4) |  % c. 61
  <f b>2. |  % c. 62
  <es g>2. |  % c. 63
  <g c'>2. |  % c. 64
  <a c'>2. |  % c. 65
  <g d'>2( <f d'>4) |  % c. 66
  <as c'>2. |  % c. 67
  r4 <c' d' fis'>2 |  % c. 68
}

pianoDerClimax = \fixed c' {
  \key c \major
  <c f>2( <c e>4) |  % c. 69
  <d f>2( <d g>4) |  % c. 70
  <d f>2( <c e>4) |  % c. 71
  <f a>2( <d f>4) |  % c. 72
  <d f>2( <d g>4) |  % c. 73
  <c f>2( <c e>4) |  % c. 74
  <f a>2( <c f>4) |  % c. 75
  <d f>2( <d g>4) |  % c. 76
  <d f>2( <c e>4) |  % c. 77
  <d f>2( <d g>4) |  % c. 78
  r4 c'8( d' f' a') |  % c. 79
  r4 <d' f' a'>-. q-. |  % c. 80
  r4 <c' e' g'>-. q-. |  % c. 81
  <d' f'>2. |  % c. 82
  r4 <d' f'>-. q-. |  % c. 83
  <g c' e'>4 r4 r4 |  % c. 84
}

pianoDerLiq = \fixed c' {
  \key c \major
  <d' f'>2( <c' e'>4) |  % c. 85
  <d' f'>2( <b d'>4) |  % c. 86
  <d' f'>2( <c' e'>4) |  % c. 87
  <c' f'>2( <a c'>4) |  % c. 88
  <f' as'>2( <c' f'>4) |  % c. 89
  <d' g'>2( <b f'>4) |  % c. 90
}

pianoDerCoda = \fixed c' {
  \key c \major
  <c' e'>2 r4 |  % c. 91
  R2. |  % c. 92
  <as as'>2.\p |  % c. 93
  <as as'>4( <des' des''> <c' c''>) |  % c. 94
  <b b'>2. |  % c. 95
  <b b'>4( <g g'> <f f'>) |  % c. 96
  <e g c'>2. |  % c. 97
  <e g c'>2. |  % c. 98
  r4 <g c'>2 |  % c. 99
  <e g c'>2.\fermata |  % c. 100
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerPuerta \pianoDerB \pianoDerRT \pianoDerAprima \pianoDerClimax \pianoDerLiq \pianoDerCoda }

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

pianoIzqAc = \fixed c {
  \key c \minor
  c2. |  % c. 21
  b,2. |  % c. 22
  bes,2. |  % c. 23
  a,2. |  % c. 24
  as,2. |  % c. 25
  as,2. |  % c. 26
  g,2. |  % c. 27
  g,4 <b, d>2 |  % c. 28
}

pianoIzqPuerta = \fixed c {
  \key c \minor
  f,4 <as c'>-. q-. |  % c. 29
  f,4 <f as>-. q-. |  % c. 30
  g,4 <d g>-. q-. |  % c. 31
  g,4 <d f>-. r4 |  % c. 32
  g,2. |  % c. 33
  g,2. |  % c. 34
}

pianoIzqB = \fixed c {
  \key e \major
  e,8( b, e gis b gis) |  % c. 35
  fis,8( b, fis a fis b,) |  % c. 36
  gis,8( b, e gis e b,) |  % c. 37
  a,8( cis e fis e cis) |  % c. 38
  cis8( gis cis' e' cis' gis) |  % c. 39
  fis,8( cis e fis e cis) |  % c. 40
  b,4 <fis b dis'>2 |  % c. 41
  b,8( fis b dis' b fis) |  % c. 42
  e,8( b, e gis b gis) |  % c. 43
  fis,8( b, fis a fis b,) |  % c. 44
  gis,8( b, e gis e b,) |  % c. 45
  a,8( e a cis' a e) |  % c. 46
  b,4 <fis b dis'>2 |  % c. 47
  e,4 <b, e gis>-. r4 |  % c. 48
}

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <g bes>2 |  % c. 49
  <f, f>4 <as c'>-. q-. |  % c. 50
  <f, f>4 <f as>-. q-. |  % c. 51
  <g, g>4 <d g>-. q-. |  % c. 52
  <g, g>4 <d g>-. r4 |  % c. 53
  g,4 d2 |  % c. 54
}

pianoIzqAprima = \fixed c {
  \key c \minor
  c,4 <g c'>-. q-. |  % c. 55
  c,4 <d g>-. q-. |  % c. 56
  c,4 <g c'>-. q-. |  % c. 57
  c,4 c'-. q-. |  % c. 58
  as,4 <c es>-. q-. |  % c. 59
  as,4 <c es>-. q-. |  % c. 60
  g,4 <c g>-. <g, d f>-. |  % c. 61
  g,4 <d g>-. r4 |  % c. 62
  c4 <g c'>-. q-. |  % c. 63
  e4 <g c'>-. q-. |  % c. 64
  fis4 <a es'>-. q-. |  % c. 65
  g4 <d' f'>-. r8 g,8 |  % c. 66
  as,4 <c es as>-. q-. |  % c. 67
  as,4 <c d fis>-. q-. |  % c. 68
}

pianoIzqClimax = \fixed c {
  \key c \major
  <g, g>4 <c e g>-. q-. |  % c. 69
  <g, g>4 <d g>-. q-. |  % c. 70
  <e, e>4 <g c'>-. q-. |  % c. 71
  <f, f>4 <a d'>-. q-. |  % c. 72
  <g, g>4 <d g>-. q-. |  % c. 73
  <a, a>4 <e a c'>-. q-. |  % c. 74
  <f, f>4 <a c'>-. q-. |  % c. 75
  <g, g>4 <d g>2 |  % c. 76
  <c, c>4 <g c'>-. q-. |  % c. 77
  <d, d>4 <g d'>-. q-. |  % c. 78
  <f, f>2. |  % c. 79
  <d, d>4 <f a c'>2 |  % c. 80
  <g, g>4 <c e g>-. q-. |  % c. 81
  <g, g>2. |  % c. 82
  <g, g>4 <d g>2 |  % c. 83
  <c, c>4 <g c' e'>-. r4 |  % c. 84
}

pianoIzqLiq = \fixed c {
  \key c \major
  c4 <g c'>-. r8 b,8 |  % c. 85
  b,4 <d g>-. q-. |  % c. 86
  bes,4 <c g>-. r8 a,8 |  % c. 87
  a,4 <c f>-. q-. |  % c. 88
  as,4 <c f>-. q-. |  % c. 89
  g,4 <d g>-. q-. |  % c. 90
}

pianoIzqCoda = \fixed c {
  \key c \major
  c4 <g c' e'>-. q-. |  % c. 91
  a,4 <c f>-. q-. |  % c. 92
  as,4 <c f>2 |  % c. 93
  f,4 <f as>2 |  % c. 94
  g,4 <d f>2 |  % c. 95
  g,4 d2 |  % c. 96
  c4 <e g>2 |  % c. 97
  c4 <e g c'>2 |  % c. 98
  <c, c>2. |  % c. 99
  <c, c>2.\fermata |  % c. 100
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqAc \pianoIzqPuerta \pianoIzqB \pianoIzqRT \pianoIzqAprima \pianoIzqClimax \pianoIzqLiq \pianoIzqCoda }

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
  s2.\mf |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  s2.\mp |  % c. 29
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
  s2.\mp |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2.\f |  % c. 52
  s2. |  % c. 53
  s2.\> |  % c. 54
  s2.\pp |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2.\< |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2.\f |  % c. 67
  s2. |  % c. 68
  s2.\f |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2. |  % c. 77
  s2. |  % c. 78
  s2.\ff |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2.\> |  % c. 83
  s2. |  % c. 84
  s2.\f |  % c. 85
  s2. |  % c. 86
  s2. |  % c. 87
  s2.\mp |  % c. 88
  s2. |  % c. 89
  s2. |  % c. 90
  s2. |  % c. 91
  s2.\p |  % c. 92
  s2. |  % c. 93
  s2. |  % c. 94
  s2.\> |  % c. 95
  s2. |  % c. 96
  s2.\pp |  % c. 97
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
  s2.\sustainOff\sustainOn |  % c. 43
  s2.\sustainOff\sustainOn |  % c. 44
  s2.\sustainOff\sustainOn |  % c. 45
  s2.\sustainOff\sustainOn |  % c. 46
  s2.\sustainOff\sustainOn |  % c. 47
  s2.\sustainOff\sustainOn |  % c. 48
  s2.\sustainOff |  % c. 49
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
