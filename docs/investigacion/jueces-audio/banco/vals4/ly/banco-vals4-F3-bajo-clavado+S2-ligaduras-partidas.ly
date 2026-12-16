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
  s2. |  % c. 53
  s2. |  % c. 54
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
  f'4~\f( f'4 es'4) |  % c. 5
  f'4~( f'4 d'4) |  % c. 6
  f'4~( f'4 es'4) |  % c. 7
  fis'4~( fis'4 es'4) |  % c. 8
  es'4( f'4 g'4) |  % c. 9
  as'4~( as'4 es'4) |  % c. 10
  es'4~( es'4 d'4~) |  % c. 11
  d'4~ d'4 r4 |  % c. 12
  f'4~( f'4 es'4) |  % c. 13
  f'4~( f'4 d'4) |  % c. 14
  f'4~( f'4 es'4) |  % c. 15
  g'4( a'4 bes'4) |  % c. 16
  c''4~( c''4 as'4) |  % c. 17
  c''4~( c''4 a'4) |  % c. 18
  c''8~( c''4 b'8 d'4) |  % c. 19
  c'4~ c'4 r4 |  % c. 20
}

violinAc = \fixed c' {
  \key c \minor
  \pizz r4 <c g>4-.^"pizz." q4-. |  % c. 21
  r4 <g, d>4-. q4-. |  % c. 22
  r4 <c g>4-. q4-. |  % c. 23
  r4 <c a>4-. q4-. |  % c. 24
  r4 <c es>4-. q4-. |  % c. 25
  r4 <c fis>4-. q4-. |  % c. 26
  r4 <c g>4-. <b, g>4-. |  % c. 27
  r4 <g, d>4-. r4 |  % c. 28
}

violinPuerta = \fixed c' {
  \key c \minor
  \arco "violin" as'4~\mf^"arco" as'2~ |  % c. 29
  as'4( des''4 c''4) |  % c. 30
  b'4~\> b'2 |  % c. 31
  b'4( g'4 d'4) |  % c. 32
  b4~\p b2~ |  % c. 33
  b4~ b2 |  % c. 34
}

violinB = \fixed c' {
  \key e \major
  b4\p( e'4~ e'4~ |  % c. 35
  e'4 dis'8 cis'8 dis'4) |  % c. 36
  e'4( gis'4~ gis'4~ |  % c. 37
  gis'4 fis'8 e'8 fis'4) |  % c. 38
  gis'4( cis''4~ cis''4~ |  % c. 39
  cis''4 b'8 ais'8 fis'4) |  % c. 40
  a'4~( a'4 gis'4~ |  % c. 41
  gis'4 fis'4~ fis'4) |  % c. 42
  b4( e'4~ e'4~ |  % c. 43
  e'4 dis'8 cis'8 dis'4) |  % c. 44
  e'4( b'4~ b'4~ |  % c. 45
  b'4 a'8 gis'8 a'4) |  % c. 46
  fis'4( a'8 gis'8 fis'4 |  % c. 47
  e'4~ e'2)~ |  % c. 48
}

violinRT = \fixed c' {
  \key c \minor
  e'4~( e'2 |  % c. 49
  f'4~ f'2)~ |  % c. 50
  f'4~ f'2~ |  % c. 51
  f'4~(\f f'4 es'4) |  % c. 52
  f'4~\> f'2~ |  % c. 53
  f'4~ f'2 |  % c. 54
}

violinAprima = \fixed c' {
  \key c \minor
  f'4~\p( f'4 es'4) |  % c. 55
  f'4~( f'4 d'4) |  % c. 56
  f'4~( f'4 es'4) |  % c. 57
  fis'4~( fis'4 es'4) |  % c. 58
  es'4( f'4 g'4) |  % c. 59
  as'4~( as'4 es'4) |  % c. 60
  es'4~( es'4 d'4~) |  % c. 61
  d'4~ d'4 r4 |  % c. 62
  f'4~(\< f'4 es'4) |  % c. 63
  g'4( a'4 bes'4) |  % c. 64
  c''4~( c''4 a'4) |  % c. 65
  c''4~( c''4 b'4) |  % c. 66
  c''4~\f c''2 |  % c. 67
  c'8(\< d'8 es'8 d'8 es'8 fis'8) |  % c. 68
}

violinClimax = \fixed c' {
  \key c \major
  g'4\f( c''4~ c''4~ |  % c. 69
  c''4 b'8 a'8 b'4) |  % c. 70
  c''4( d''4~ d''4~ |  % c. 71
  d''4 c''8 b'8 a'4) |  % c. 72
  b'4( g'4~ g'4~ |  % c. 73
  g'4 a'8 b'8 c''4) |  % c. 74
  a'4~( a'4 c''4~ |  % c. 75
  c''4 b'4~ b'4) |  % c. 76
  g'4(\< c''4~ c''4~ |  % c. 77
  c''4 b'8 c''8 d''4~ |  % c. 78
  d''4 e''4~\ff e''4~ |  % c. 79
  e''4 d''4~ d''4~ |  % c. 80
  d''4 c''4~ c''4~ |  % c. 81
  c''4 b'4~ b'4) |  % c. 82
  d''4(\> b'4 g'4) |  % c. 83
  c''4~\mf c''2 |  % c. 84
}

violinLiq = \fixed c' {
  \key c \major
  r4 <g c'>4-.\mf q4-. |  % c. 85
  r4 <g d'>4-. q4-. |  % c. 86
  r4 <g bes>4-.\> q4-. |  % c. 87
  r4 <f a>4-.\mp q4-. |  % c. 88
  c''4~ c''2~ |  % c. 89
  c''4( b'4 d''4) |  % c. 90
}

violinCoda = \fixed c' {
  \key c \major
  c''4(\> g'4 e'4) |  % c. 91
  f'4( e'4 c'4) |  % c. 92
  R2. |  % c. 93
  R2. |  % c. 94
  R2. |  % c. 95
  r2 f'4~ |  % c. 96
  f'4~(\pp f'4 e'4~) |  % c. 97
  e'4~ e'2~ |  % c. 98
  e'4~ e'2~ |  % c. 99
  e'4~\fermata e'2 |  % c. 100
}

violin = { \global \violinIntro \violinAb \violinAc \violinPuerta \violinB \violinRT \violinAprima \violinClimax \violinLiq \violinCoda }

pianoDerIntro = \fixed c' {
  \key c \minor
  <as as'>2. |  % c. 1
  <as as'>4( <des' des''>4 <c' c''>4) |  % c. 2
  <b b'>2.~ |  % c. 3
  <b b'>2. |  % c. 4
}

pianoDerAb = \fixed c' {
  \key c \minor
  r4 <g c'>4-. q4-. |  % c. 5
  r4 <d g>4-. q4-. |  % c. 6
  r4 <g c'>4-. q4-. |  % c. 7
  r4 <a c'>4-. q4-. |  % c. 8
  r4 <as c'>4-. q4-. |  % c. 9
  r4 <fis c'>4-. q4-. |  % c. 10
  r4 <g c'>4-. <g b>4-. |  % c. 11
  r4 as'4(\p g'4) |  % c. 12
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
  <es es'>4( <f f'>4 <g g'>4) |  % c. 25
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
  r4 <as c'>4-. q4-. |  % c. 50
  r4 <f as>4-. q4-. |  % c. 51
  r4 <g c'>4-. q4-. |  % c. 52
  r4 <g d'>4-. q4-. |  % c. 53
  r4 <g d'>2 |  % c. 54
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
  g2. |  % c. 63
  <g c'>2. |  % c. 64
  <a c'>2. |  % c. 65
  <g d'>2( <f d'>4) |  % c. 66
  <es as c'>2. |  % c. 67
  r4 <c' d'>2 |  % c. 68
}

pianoDerClimax = \fixed c' {
  \key c \major
  <c' e'>2. |  % c. 69
  <d' f'>2( <d' g'>4) |  % c. 70
  <e' g'>2( <c' e'>4) |  % c. 71
  <f' a'>2( <d' f'>4) |  % c. 72
  <d' f'>2( <d' g'>4) |  % c. 73
  <c' f'>2( <c' e'>4) |  % c. 74
  <c' f'>2 <c' e'>4~ |  % c. 75
  <c' e'>4 <d' g'>2 |  % c. 76
  <d' f'>2( <c' e'>4) |  % c. 77
  <c' e'>2( <c' g'>4) |  % c. 78
  r4 c'8( d'8 f'8 a'8) |  % c. 79
  r4 <d' f' a'>4-. q4-. |  % c. 80
  r4 <c' e' g'>4-. q4-. |  % c. 81
  <d' f'>2. |  % c. 82
  r4 <d' f'>4-. q4-. |  % c. 83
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
  <as as'>4( <des' des''>4 <c' c''>4) |  % c. 94
  <b b'>2. |  % c. 95
  <b b'>4( <g g'>4) r4 |  % c. 96
  <g c'>2 <e g c'>4 |  % c. 97
  <e g c'>2. |  % c. 98
  r4 <g c'>2 |  % c. 99
  <e g c'>2.\fermata |  % c. 100
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerPuerta \pianoDerB \pianoDerRT \pianoDerAprima \pianoDerClimax \pianoDerLiq \pianoDerCoda }

pianoIzqIntro = \fixed c {
  \key c \minor
  f,4 <as c'>4-. q4-. |  % c. 1
  f,4 <f as>4-. q4-. |  % c. 2
  f,4 <d f>4-. q4-. |  % c. 3
  f,4 <d f>4-. r4 |  % c. 4
}

pianoIzqAb = \fixed c {
  \key c \minor
  c2. |  % c. 5
  c2. |  % c. 6
  c2. |  % c. 7
  c2. |  % c. 8
  as,2. |  % c. 9
  as,2. |  % c. 10
  as,2. |  % c. 11
  as,4 <as, d>2 |  % c. 12
  c4 <g c'>4-. r8 d8 |  % c. 13
  c4 <as c'>4-. q4-. |  % c. 14
  c4 <c c'>4-. r8 c8 |  % c. 15
  c4 <c c'>4-. q4-. |  % c. 16
  f4 <as c'>4-. r8 fis8 |  % c. 17
  f4 <f es'>4-. q4-. |  % c. 18
  f4 <f es'>4-. <f b f'>4-. |  % c. 19
  f4 <g c' es'>4-. r4 |  % c. 20
}

pianoIzqAc = \fixed c {
  \key c \minor
  c2. |  % c. 21
  c2. |  % c. 22
  c2. |  % c. 23
  c2. |  % c. 24
  as,2. |  % c. 25
  as,2. |  % c. 26
  as,2. |  % c. 27
  as,4 <as, d>2 |  % c. 28
}

pianoIzqPuerta = \fixed c {
  \key c \minor
  f,4 <as c'>4-. q4-. |  % c. 29
  f,4 <f as>4-. q4-. |  % c. 30
  f,4 <d g>4-. q4-. |  % c. 31
  f,4 <d f>4-. r4 |  % c. 32
  g,2. |  % c. 33
  g,2. |  % c. 34
}

pianoIzqB = \fixed c {
  \key e \major
  g,8( b,8 e8 gis8 b8 gis8) |  % c. 35
  g,8( g,8 fis8 a8 fis8 g,8) |  % c. 36
  gis,8( b,8 e8 gis8 e8 b,8) |  % c. 37
  gis,8( gis,8 e8 fis8 e8 gis,8) |  % c. 38
  gis,8( gis8 cis'8 e'8 cis'8 gis8) |  % c. 39
  gis,8( cis8 e8 fis8 e8 cis8) |  % c. 40
  b,2 <fis a dis'>4~ |  % c. 41
  <fis a dis'>4 <b, dis fis>2 |  % c. 42
  b,8( b8 e'8 gis'8 e'8 b8) |  % c. 43
  b,8( b,8 fis8 a8 fis8 b,8) |  % c. 44
  gis,8( b,8 e8 gis8 e8 b,8) |  % c. 45
  gis,8( e8 a8 cis'8 a8 e8) |  % c. 46
  gis,4 <fis b dis'>2 |  % c. 47
  gis,4 <b, e gis>4-. r4 |  % c. 48
}

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <g bes>2 |  % c. 49
  <c c'>4 <f as c'>4-. q4-. |  % c. 50
  <c c'>4 <f as>4-. q4-. |  % c. 51
  <c c'>4 <g c'>4-. q4-. |  % c. 52
  <b,, b,>4 <d g>4-. q4-. |  % c. 53
  <b,, b,>4 <d g>4-. r4 |  % c. 54
}

pianoIzqAprima = \fixed c {
  \key c \minor
  b,,4 <g c'>4-. q4-. |  % c. 55
  b,,4 <d g>4-. q4-. |  % c. 56
  c,4 <g c'>4-. q4-. |  % c. 57
  c,4 c'4-. q4-. |  % c. 58
  c,4 <c, es>4-. q4-. |  % c. 59
  c,4 <c, es>4-. q4-. |  % c. 60
  g,4 <c g>4-. <g, d f>4-. |  % c. 61
  g,4 <d g>4-. r4 |  % c. 62
  g,4 <g c'>4-. q4-. |  % c. 63
  g,4 <g, c'>4-. r8 g,8 |  % c. 64
  fis4 <a es'>4-. q4-. |  % c. 65
  g4 <d' f'>4-. r8 fis8 |  % c. 66
  fis4 <fis es as>4-. q4-. |  % c. 67
  fis4 <fis d fis>4-. q4-. |  % c. 68
}

pianoIzqClimax = \fixed c {
  \key c \major
  <g, g>4 <c g>4-. q4-. |  % c. 69
  g,4 <d g>4-. q4-. |  % c. 70
  g,4 <g c'>4-. q4-. |  % c. 71
  g,4 <a d'>4-. q4-. |  % c. 72
  g,4 <d g>4-. q4-. |  % c. 73
  g,4 <a c'>4-. q4-. |  % c. 74
  <g, g>2 <a c'>4~ |  % c. 75
  <a c'>4 <g, d g>2 |  % c. 76
  <c, c>4 <g c'>4-. q4-. |  % c. 77
  c,4 <g c'>4-. q4-. |  % c. 78
  <c, c>2. |  % c. 79
  <c, c>4 <f a c'>2 |  % c. 80
  <g, g>4 <c e g>4-. q4-. |  % c. 81
  <g, g>2. |  % c. 82
  <g, g>4 <d g>2 |  % c. 83
  <g, g>4 <g c' e'>4-. r4 |  % c. 84
}

pianoIzqLiq = \fixed c {
  \key c \major
  c4 <g c'>4-. r8 b,8 |  % c. 85
  b,4 <b, g>4-. q4-. |  % c. 86
  b,4 <b, g>4-. r8 b,8 |  % c. 87
  b,4 <b, f>4-. q4-. |  % c. 88
  as,4 <c f>4-. q4-. |  % c. 89
  as,4 <d g>4-. q4-. |  % c. 90
}

pianoIzqCoda = \fixed c {
  \key c \major
  as,4 <g c' e'>4-. q4-. |  % c. 91
  as,4 <as, f>4-. q4-. |  % c. 92
  as,4 <c f>2 |  % c. 93
  as,4 <f as>2 |  % c. 94
  as,4 <d f>2 |  % c. 95
  as,4 d2 |  % c. 96
  c4 <g c'>2 |  % c. 97
  c4 <c g c'>4-. r4 |  % c. 98
  <c c'>2. |  % c. 99
  <c c'>2.\fermata |  % c. 100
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
  s2.\< |  % c. 50
  s2. |  % c. 51
  s2.\f |  % c. 52
  s2.\> |  % c. 53
  s2. |  % c. 54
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
  s2.\mf |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2.\< |  % c. 75
  s2. |  % c. 76
  s2.\f |  % c. 77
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
