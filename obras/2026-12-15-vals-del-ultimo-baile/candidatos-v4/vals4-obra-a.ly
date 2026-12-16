\version "2.24.4"
\include "compositor.ly"

%% v4, mapa m2, B a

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
  \tempoOculto 138 s2. |  % c. 25
  \tempoOculto 132 s2. |  % c. 26
  \bar "||"
  \mark \markup \box "B"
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
  \bar "||"
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  \tempoOculto 138 s2. |  % c. 45
  \tempoOculto 132 s2. |  % c. 46
  \mark \markup \box "A′"
  \tempoOculto 144 s2. |  % c. 47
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
  \bar "||"
  \mark \markup \box "B′"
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
  \bar "||"
  \mark \markup \box "A″"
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
  e'2.~) |  % c. 40
}

violinRT = \fixed c' {
  \key c \minor
  e'2. |  % c. 41
  as'2.~ |  % c. 42
  as'4(\< des'' c'') |  % c. 43
  b'2.\f |  % c. 44
  b'2.~\> |  % c. 45
  b'4( as' g') |  % c. 46
}

violinAprima = \fixed c' {
  \key c \minor
  f'2\p( es'4) |  % c. 47
  f'2( d'4) |  % c. 48
  f'2( es'4) |  % c. 49
  fis'2( es'4) |  % c. 50
  es'4( f' g') |  % c. 51
  as'2( es'4) |  % c. 52
  es'2( d'4~) |  % c. 53
  d'2 r4 |  % c. 54
  f'2(\< es'4) |  % c. 55
  g'4( a' bes') |  % c. 56
  c''2( a'4) |  % c. 57
  c''2( b'4) |  % c. 58
  c''2.\f |  % c. 59
  c'8(\< d' es' d' es' fis') |  % c. 60
}

violinClimax = \fixed c' {
  \key c \major
  g'4\f( c''2~ |  % c. 61
  c''4 b'8 a' b'4) |  % c. 62
  c''4( d''2~ |  % c. 63
  d''4 c''8 b' a'4) |  % c. 64
  b'4( d''2~ |  % c. 65
  d''4 c''8 b' c''4) |  % c. 66
  a'4( c''2~ |  % c. 67
  c''4 b'8 a' g'4) |  % c. 68
  g'4(\< c''2~ |  % c. 69
  c''4 b'8 a' b'4) |  % c. 70
  a'4( e''2~\ff |  % c. 71
  e''4 d''2~ |  % c. 72
  d''4 c''2~ |  % c. 73
  c''4 b'2) |  % c. 74
  d''4(\> b' g') |  % c. 75
  c''2.\mf |  % c. 76
}

violinAsegunda = \fixed c' {
  \key c \minor
  \pizz r4 <g, es>-.^"pizz." q-. |  % c. 77
  r4 <g, d>-. q-. |  % c. 78
  r4 <g, es>-. q-. |  % c. 79
  r4 <a, c>-. q-. |  % c. 80
  r4 <as, c>-. q-. |  % c. 81
  r4 <c fis>-. q-. |  % c. 82
  r4 <g, c>-. <g, b,>-. |  % c. 83
  r4 <g, d>-. r4 |  % c. 84
}

violinLiq = \fixed c' {
  \key c \major
  \arco "violin" r4 <g c'>4-.^"arco"\mf q-. |  % c. 85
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

violin = { \global \violinIntro \violinAb \violinPuerta \violinB \violinRT \violinAprima \violinClimax \violinAsegunda \violinLiq \violinCoda }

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

pianoDerRT = \fixed c' {
  \key c \minor
  r4 <c' e'>2 |  % c. 41
  r4 <c' f'>-. q-. |  % c. 42
  r4 <f des'>-. q-. |  % c. 43
  r4 <d' f'>-. q-. |  % c. 44
  r4 <d' f' as'>2 |  % c. 45
  r4 <d f>2 |  % c. 46
}

pianoDerAprima = \fixed c' {
  \key c \minor
  <g c'>2. |  % c. 47
  <g b>2. |  % c. 48
  <g bes>2. |  % c. 49
  <fis a>2. |  % c. 50
  <as c'>2. |  % c. 51
  <fis c'>2. |  % c. 52
  <g c'>2( <g b>4) |  % c. 53
  <f b>2. |  % c. 54
  <es g>2. |  % c. 55
  <g bes>2. |  % c. 56
  <a c'>2. |  % c. 57
  <g d'>2. |  % c. 58
  <c' es'>2. |  % c. 59
  r4 <c' d' fis'>2 |  % c. 60
}

pianoDerClimax = \fixed c' {
  \key c \major
  <c f>2( <c e>4) |  % c. 61
  <d f>2( <b, d>4) |  % c. 62
  <d f>2( <c e>4) |  % c. 63
  <f a>2( <d f>4) |  % c. 64
  <d f>2( <b, d>4) |  % c. 65
  <c f>2( <c e>4) |  % c. 66
  <f a>2( <c f>4) |  % c. 67
  <d f>2( <b, d>4) |  % c. 68
  <d f>2( <c e>4) |  % c. 69
  <d f>2( <b, d>4) |  % c. 70
  r4 c'8( e' f' a') |  % c. 71
  r4 <d' f' a'>-. q-. |  % c. 72
  r4 <c' e' g'>-. q-. |  % c. 73
  r4 <b d' f'>-. q-. |  % c. 74
  r4 <b d' f'>-. q-. |  % c. 75
  <c' e' g'>4 r4 r4 |  % c. 76
}

pianoDerAsegunda = \fixed c' {
  \key c \minor
  <f f'>2( <es es'>4) |  % c. 77
  <f f'>2( <d d'>4) |  % c. 78
  <f f'>2( <es es'>4) |  % c. 79
  <fis fis'>2( <es es'>4) |  % c. 80
  <es es'>4( <f f'> <g g'>) |  % c. 81
  <as as'>2( <es es'>4) |  % c. 82
  <es es'>2( <d d'>4~) |  % c. 83
  <d d'>2 r4 |  % c. 84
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

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerPuerta \pianoDerB \pianoDerRT \pianoDerAprima \pianoDerClimax \pianoDerAsegunda \pianoDerLiq \pianoDerCoda }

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

pianoIzqRT = \fixed c {
  \key c \minor
  c4 <g bes>2 |  % c. 41
  <f, f>4 <as c'>-. q-. |  % c. 42
  <f, f>4 <f as>-. q-. |  % c. 43
  <g, g>4 <d f>-. q-. |  % c. 44
  <g, g>4 <d f>-. r4 |  % c. 45
  g,4 d2 |  % c. 46
}

pianoIzqAprima = \fixed c {
  \key c \minor
  c,4 <g c'>-. q-. |  % c. 47
  c,4 <d g>-. q-. |  % c. 48
  c,4 <g c'>-. q-. |  % c. 49
  c,4 c'-. q-. |  % c. 50
  as,4 <c es>-. q-. |  % c. 51
  as,4 <c es>-. q-. |  % c. 52
  g,4 <c g>-. <g, d f>-. |  % c. 53
  g,4 <d f>-. r4 |  % c. 54
  c4 <g c'>-. q-. |  % c. 55
  e4 <g c'>-. q-. |  % c. 56
  fis4 <a es'>-. q-. |  % c. 57
  g4 <d' f'>-. r8 g,8 |  % c. 58
  as,4 <c es as>-. q-. |  % c. 59
  as,4 <c d fis>-. q-. |  % c. 60
}

pianoIzqClimax = \fixed c {
  \key c \major
  <g,, g,>4 <c e g>-. q-. |  % c. 61
  <g,, g,>4 <f b>-. q-. |  % c. 62
  <e, e>4 <g c'>-. q-. |  % c. 63
  <f, f>4 <a d'>-. q-. |  % c. 64
  <g, g>4 <f b>-. q-. |  % c. 65
  <a, a>4 <e a c'>-. q-. |  % c. 66
  <f, f>4 <a c'>-. q-. |  % c. 67
  <g, g>4 <d g b>-. q-. |  % c. 68
  <c, c>4 <g c'>-. q-. |  % c. 69
  <d, d>4 <f b>-. q-. |  % c. 70
  <f, f>4 <a c' e'>-. q-. |  % c. 71
  <d, d>4 <f a c'>-. q-. |  % c. 72
  <g,, g,>4 <c e g>-. q-. |  % c. 73
  <g,, g,>4 <f b>-. q-. |  % c. 74
  <g, g>4 <f b d'>-. q-. |  % c. 75
  <c, c>4 <g c' e'>-. r4 |  % c. 76
}

pianoIzqAsegunda = \fixed c {
  \key c \minor
  <c, c>2. |  % c. 77
  <b,, b,>2. |  % c. 78
  <bes,, bes,>2. |  % c. 79
  <a,, a,>2. |  % c. 80
  <as,, as,>2. |  % c. 81
  <as,, as,>2. |  % c. 82
  <g,, g,>2. |  % c. 83
  <g,, g,>4 <b, d>2 |  % c. 84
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

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqPuerta \pianoIzqB \pianoIzqRT \pianoIzqAprima \pianoIzqClimax \pianoIzqAsegunda \pianoIzqLiq \pianoIzqCoda }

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
  s2.\mp |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2.\f |  % c. 44
  s2. |  % c. 45
  s2.\> |  % c. 46
  s2.\pp |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2.\< |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2.\f |  % c. 59
  s2. |  % c. 60
  s2.\f |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2. |  % c. 69
  s2. |  % c. 70
  s2.\ff |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2.\> |  % c. 75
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
  s2.\sustainOff |  % c. 41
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
