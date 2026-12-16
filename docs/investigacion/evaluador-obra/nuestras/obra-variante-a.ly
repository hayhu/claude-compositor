\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Scherzo del reloj, para violonchelo y piano. Método 2.1 (generado por candidatos/gen_v3.py).
% ============================================================================

\header {
  title = "Scherzo del reloj"
  subtitle = "para violonchelo y piano"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 3/4
}
marcas = {
  \tempo "Allegro vivace" 2. = 76
  \mark \default
  s2.*16 |                      % c. 1   A1 (c. 1–16)
  \mark \default
  s2.*16 |                      % c. 17   A2 (c. 17–32)
  \mark \default
  s2.*8 |                      % c. 33   B1 (c. 33–40)
  \mark \default
  s2.*8 |                      % c. 41   B2 (c. 41–48)
  \mark \default
  s2.*7 |                      % c. 49   RT (c. 49–56)
  \tempoOculto 60 s2.\fermata |  % c. 56
  \tempoOculto 228
  \mark \default
  s2.*16 |                      % c. 57   A3 (c. 57–72)
  \bar "||" \mark \markup \box "Trio"
  s2.*16 |                      % c. 73   T1 (c. 73–88)
  \mark \default
  s2.*16 |                      % c. 89   T2 (c. 89–104)
  \mark \default
  s2.*8 |                      % c. 105   RT2 (c. 105–112)
  \bar "||" \mark \markup \box "Scherzo"
  s2.*16 |                      % c. 113   Aprima (c. 113–128)
  \mark \default
  s2.*14 |                      % c. 129   Coda (c. 129–152)
  \tempoOculto 60 s2.\fermata |  % c. 143
  \tempoOculto 228
  s2.*7 |                       % c. 144
  \tempoOculto 190 s2 \tempoOculto 150 s4 |  % c. 151
  \tempoOculto 120 s2. |       % c. 152
  \bar "|."
}
celloAuno = \fixed c {
  \clef tenor
  b4-.^\markup \italic "leggiero"\p b-. b-. |  % c. 1
  c'4-. r4 g'-. |  % c. 2
  e'4-. e'-. e'-. |  % c. 3
  fis'4-. r4 g'-. |  % c. 4
  a'4-. a'-. a'-. |  % c. 5
  b'4-. r4 b-. |  % c. 6
  e'4-. d'-. cis'-. |  % c. 7
  d'2 r4 |  % c. 8
  b4-. b-. b-. |  % c. 9
  c'4-. r4 g'-. |  % c. 10
  e'4-. e'-. e'-. |  % c. 11
  fis'4-. r4 g'-. |  % c. 12
  a'4-. a'-. a'-. |  % c. 13
  c''4-. r4 b'-. |  % c. 14
  a'4( g') fis'-. |  % c. 15
  b2 r4 |  % c. 16
}
pianoDerAuno = \fixed c' {
  \clef bass
  <d, g,>4-. r2 |  % c. 1
  r4 <e, a, c>4-. r4 |  % c. 2
  <g, c>4-. r2 |  % c. 3
  r4 <a, d>4-. r4 |  % c. 4
  <a, d>4-. r2 |  % c. 5
  r4 <b, d>4-. r4 |  % c. 6
  <e, a,>4-. r2 |  % c. 7
  r4 <fis, a,>2 |  % c. 8
  <d, g,>4-. r2 |  % c. 9
  r4 <e, a, c>4-. r4 |  % c. 10
  <g, c>4-. r2 |  % c. 11
  r4 <a, d>4-. r4 |  % c. 12
  <a, d>4-. r2 |  % c. 13
  r4 <e g>4-. r4 |  % c. 14
  <a, c>4-. r2 |  % c. 15
  r4 <d, g,>2 |  % c. 16
}
pianoIzqAuno = \fixed c {
  g,4-. r2 |  % c. 1
  a,4-. r2 |  % c. 2
  c4-. r2 |  % c. 3
  d4-. r4 d,-. |  % c. 4
  fis,4-. r2 |  % c. 5
  g,4-. r4 b,-. |  % c. 6
  a,4-. r4 a-. |  % c. 7
  d2. |  % c. 8
  g,4-. r2 |  % c. 9
  a,4-. r2 |  % c. 10
  c4-. r2 |  % c. 11
  d4-. r4 d,-. |  % c. 12
  fis,4-. r2 |  % c. 13
  e,4-. r4 c-. |  % c. 14
  d4-. r4 d,-. |  % c. 15
  g,2. |  % c. 16
}
celloAdosX = \fixed c {
  b4-. b-. b-. |  % c. 17
  c'4-. r4 g'-. |  % c. 18
  e'4-. e'-. e'-. |  % c. 19
  fis'4-. r4 g'-. |  % c. 20
  a'4-. a'-. a'-. |  % c. 21
  b'4-. r4 b-. |  % c. 22
  e'4-. d'-. cis'-. |  % c. 23
  d'2 r4 |  % c. 24
  b4-. b-. b-. |  % c. 25
  c'4-. r4 g'-. |  % c. 26
  e'4-. e'-. e'-. |  % c. 27
  fis'4-. r4 g'-. |  % c. 28
  a'4-. a'-. a'-. |  % c. 29
  b'4-. r4 g'-. |  % c. 30
  g'4( fis') e'-. |  % c. 31
  d'2 r4 |  % c. 32
}
pianoDerAdosX = \fixed c' {
  <d, g,>4-. r2 |  % c. 17
  r4 <e, a, c>4-. r4 |  % c. 18
  <g, c>4-. r2 |  % c. 19
  r4 <a, d>4-. r4 |  % c. 20
  <a, d>4-. r2 |  % c. 21
  r4 <b, d>4-. r4 |  % c. 22
  <e, a,>4-. r2 |  % c. 23
  r4 <fis, a,>2 |  % c. 24
  <d, g,>4-. r2 |  % c. 25
  r4 <e, a, c>4-. r4 |  % c. 26
  <g, c>4-. r2 |  % c. 27
  r4 <a, d>4-. r4 |  % c. 28
  <a, d>4-. r2 |  % c. 29
  r4 <b, d>4-. r4 |  % c. 30
  <e, g, cis>4-. r2 |  % c. 31
  r4 <fis, a,>2 |  % c. 32
}
pianoIzqAdosX = \fixed c {
  g,4-. r2 |  % c. 17
  a,4-. r2 |  % c. 18
  c4-. r2 |  % c. 19
  d4-. r4 d,-. |  % c. 20
  fis,4-. r2 |  % c. 21
  g,4-. r4 b,-. |  % c. 22
  a,4-. r4 a-. |  % c. 23
  d2. |  % c. 24
  g,4-. r2 |  % c. 25
  a,4-. r2 |  % c. 26
  c4-. r2 |  % c. 27
  d4-. r4 d,-. |  % c. 28
  fis,4-. r2 |  % c. 29
  g,4-. r4 g-. |  % c. 30
  a,4-. r4 a-. |  % c. 31
  d2. |  % c. 32
}
celloBunoXX = \fixed c {
  \clef bass
  a2.~_\markup \italic "espressivo"\p |  % c. 33
  a2. |  % c. 34
  g2.~ |  % c. 35
  g2 a4 |  % c. 36
  fis2. |  % c. 37
  e2. |  % c. 38
  fis2. |  % c. 39
  cis2. |  % c. 40
}
pianoDerBunoXX = \fixed c' {
  \clef treble
  a'4-. a'-. a'-. |  % c. 33
  g'4-. r4 fis'-. |  % c. 34
  e'4-. e'-. e'-. |  % c. 35
  d'4-. r4 cis'-. |  % c. 36
  b4-. b-. b-. |  % c. 37
  a4-. r4 g-. |  % c. 38
  fis4( e) d-. |  % c. 39
  e2. |  % c. 40
}
pianoIzqBunoXX = \fixed c {
  d4-. r2 |  % c. 33
  cis4-. r2 |  % c. 34
  g,4-. r2 |  % c. 35
  a,4-. r4 a-. |  % c. 36
  b,4-. r2 |  % c. 37
  cis4-. r2 |  % c. 38
  d4-. r4 d,-. |  % c. 39
  a,2. |  % c. 40
}
celloBdosXXX = \fixed c {
  \clef tenor
  g'4-.\f g'-. g'-. |  % c. 41
  a'4-. r4 b'-. |  % c. 42
  c''4-. c''-. c''-. |  % c. 43
  b'4-. r4 a'-. |  % c. 44
  g'2( fis'4~ |  % c. 45
  fis'4) e'2~ |  % c. 46
  e'4( dis'2) |  % c. 47
  fis'4-. r2 |  % c. 48
}
pianoDerBdosXXX = \fixed c' {
  e2( dis4) |  % c. 41
  c2( b,4) |  % c. 42
  e2( d4) |  % c. 43
  e2( fis4) |  % c. 44
  e4( c) a, |  % c. 45
  b,2( a,4) |  % c. 46
  fis,2( b,4) |  % c. 47
  dis4-. r2 |  % c. 48
}
pianoIzqBdosXXX = \fixed c {
  e,4-. r4 e-. |  % c. 41
  a,4-. r4 a-. |  % c. 42
  c4-. r2 |  % c. 43
  g,4-. r4 g-. |  % c. 44
  a,2 a,4~ |  % c. 45
  a,4 b,2~ |  % c. 46
  b,2.~ |  % c. 47
  b,4-. r2 |  % c. 48
}
celloRTXXXX = \fixed c {
  fis'4-.\p fis'-. fis'-. |  % c. 49
  a'4-. r4 fis'-. |  % c. 50
  d'4-. d'-. d'-. |  % c. 51
  c'4-. r2 |  % c. 52
  c'4-. r2 |  % c. 53
  R2. |  % c. 54
  R2. |  % c. 55
  R2.\fermata |  % c. 56
}
pianoDerRTXXXX = \fixed c' {
  \clef treble
  <a, c>2. |  % c. 49
  fis'4-. fis'-. fis'-. |  % c. 50
  a'4-. r4 fis'-. |  % c. 51
  d'4-. d'-. d'-. |  % c. 52
  c'4-. r2 |  % c. 53
  <fis, a, c>4-. r2 |  % c. 54
  r4 <fis, a, c>-. r4 |  % c. 55
  R2.\fermata |  % c. 56
}
pianoIzqRTXXXX = \fixed c {
  d,4-. d,-. d,-. |  % c. 49
  d,4-. r4 d,-. |  % c. 50
  d,4-. d,-. d,-. |  % c. 51
  d,4-. r4 d,-. |  % c. 52
  d,4-. d,-. d,-. |  % c. 53
  d,4-. r4 d,-. |  % c. 54
  d,4-. r2 |  % c. 55
  R2.\fermata |  % c. 56
}
celloAtresXXXXX = \fixed c {
  b4-.\p b-. b-. |  % c. 57
  c'4-. r4 g'-. |  % c. 58
  e'4-. e'-. e'-. |  % c. 59
  fis'4-. r4 g'-. |  % c. 60
  a'4-. a'-. a'-. |  % c. 61
  b'4-. r4 b-. |  % c. 62
  e'4-. d'-. cis'-. |  % c. 63
  d'2 r4 |  % c. 64
  b4-. b-. b-. |  % c. 65
  c'4-. r4 g'-. |  % c. 66
  e'4-. e'-. e'-. |  % c. 67
  fis'4-. r4 g'-. |  % c. 68
  a'4-. a'-. a'-. |  % c. 69
  c''4-. r4 b'-. |  % c. 70
  a'4( g') fis'-. |  % c. 71
  g'2 r4 |  % c. 72
}
pianoDerAtresXXXXX = \fixed c' {
  \clef bass
  <d, g,>4-. r2 |  % c. 57
  r4 <e, a, c>4-. r4 |  % c. 58
  <g, c>4-. r2 |  % c. 59
  r4 <a, d>4-. r4 |  % c. 60
  <a, d>4-. r2 |  % c. 61
  r4 <b, d>4-. r4 |  % c. 62
  <e, a,>4-. r2 |  % c. 63
  r4 <fis, a,>2 |  % c. 64
  <d, g,>4-. r2 |  % c. 65
  r4 <e, a, c>4-. r4 |  % c. 66
  <g, c>4-. r2 |  % c. 67
  r4 <a, d>4-. r4 |  % c. 68
  <a, d>4-. r2 |  % c. 69
  r4 <e g>4-. r4 |  % c. 70
  <a, c>4-. r2 |  % c. 71
  r4 <d, b,>2 |  % c. 72
}
pianoIzqAtresXXXXX = \fixed c {
  g,4-. r2 |  % c. 57
  a,4-. r2 |  % c. 58
  c4-. r2 |  % c. 59
  d4-. r4 d,-. |  % c. 60
  fis,4-. r2 |  % c. 61
  g,4-. r4 b,-. |  % c. 62
  a,4-. r4 a-. |  % c. 63
  d2. |  % c. 64
  g,4-. r2 |  % c. 65
  a,4-. r2 |  % c. 66
  c4-. r2 |  % c. 67
  d4-. r4 d,-. |  % c. 68
  fis,4-. r2 |  % c. 69
  e,4-. r4 c-. |  % c. 70
  d4-. r4 d,-. |  % c. 71
  g,2. |  % c. 72
}
celloTunoXXXXXX = \fixed c {
  \key c \major
  g'2.~^\markup \italic "dolce, cantabile"\p |  % c. 73
  g'2 a'4 |  % c. 74
  f'2 e'4 |  % c. 75
  d'2. |  % c. 76
  e'2.~ |  % c. 77
  e'2 f'4 |  % c. 78
  d'2 c'4 |  % c. 79
  b2. |  % c. 80
  g'2.~ |  % c. 81
  g'2 a'4 |  % c. 82
  b'2 c''4 |  % c. 83
  d''2. |  % c. 84
  c''2 b'4 |  % c. 85
  a'2 f'4 |  % c. 86
  e'2 d'4 |  % c. 87
  c'2. |  % c. 88
}
pianoDerTunoXXXXXX = \fixed c' {
  \key c \major \clef treble
  r4 e'4( f'4) |  % c. 73
  f'2 e'4 |  % c. 74
  r4 c'4( d'4) |  % c. 75
  d'2 b4 |  % c. 76
  r4 c'4( b4) |  % c. 77
  a2 c'4 |  % c. 78
  r4 b4( d'4) |  % c. 79
  d'2. |  % c. 80
  r4 e'4( f'4) |  % c. 81
  f'2 e'4 |  % c. 82
  r4 g'4( e'4) |  % c. 83
  a'2 f'4 |  % c. 84
  r4 d'4( f'4) |  % c. 85
  c'2 a4 |  % c. 86
  r4 c'4( b4) |  % c. 87
  c'2. |  % c. 88
}
pianoIzqTunoXXXXXX = \fixed c {
  \key c \major
  c2.~ |  % c. 73
  c2.~ |  % c. 74
  c2.~ |  % c. 75
  c2 b,4 |  % c. 76
  a,2.~ |  % c. 77
  a,2. |  % c. 78
  b,2. |  % c. 79
  g,2 b,4 |  % c. 80
  c2.~ |  % c. 81
  c2. |  % c. 82
  e,2. |  % c. 83
  f,2. |  % c. 84
  g,2. |  % c. 85
  f,2 a,4 |  % c. 86
  g,2. |  % c. 87
  c,2. |  % c. 88
}
celloTdosXXXXXXX = \fixed c {
  \clef bass
  \pizz r4^"pizz."\p g-. g-. |  % c. 89
  r4 a-. a-. |  % c. 90
  r4 a-. a-. |  % c. 91
  r4 g-. g-. |  % c. 92
  r4 e-. e-. |  % c. 93
  r4 f-. f-. |  % c. 94
  r4 g-. g-. |  % c. 95
  r4 d-. d-. |  % c. 96
  r4 g-. g-. |  % c. 97
  r4 a-. a-. |  % c. 98
  r4 g-. g-. |  % c. 99
  r4 a-. a-. |  % c. 100
  r4 g-. g-. |  % c. 101
  r4 a-. a-. |  % c. 102
  r4 g-. g-. |  % c. 103
  r4 e-. e-. |  % c. 104
}
pianoDerTdosXXXXXXX = \fixed c' {
  \clef treble
  g2.~ |  % c. 89
  g2 a4 |  % c. 90
  f2 e4 |  % c. 91
  d2. |  % c. 92
  e2.~ |  % c. 93
  e2 f4 |  % c. 94
  d2 c4 |  % c. 95
  b,2. |  % c. 96
  g2.~ |  % c. 97
  g2 a4 |  % c. 98
  b2 c'4 |  % c. 99
  d'2. |  % c. 100
  c'2 b4 |  % c. 101
  a2 f4 |  % c. 102
  e2 d4 |  % c. 103
  c2. |  % c. 104
}
pianoIzqTdosXXXXXXX = \fixed c {
  c2.~ |  % c. 89
  c2.~ |  % c. 90
  c2.~ |  % c. 91
  c2 b,4 |  % c. 92
  a,2.~ |  % c. 93
  a,2. |  % c. 94
  b,2. |  % c. 95
  g,2 b,4 |  % c. 96
  c2.~ |  % c. 97
  c2. |  % c. 98
  e,2. |  % c. 99
  f,2. |  % c. 100
  g,2. |  % c. 101
  f,2 a,4 |  % c. 102
  g,2. |  % c. 103
  c,2. |  % c. 104
}
celloRTdosXXXXXXXX = \fixed c {
  \key g \major
  \arco "cello" g'2.^"arco"\p |  % c. 105
  g'4-. g'-. g'-. |  % c. 106
  fis'4-. fis'-. fis'-. |  % c. 107
  fis'4-. r4 e'-. |  % c. 108
  d'4-. d'-. d'-. |  % c. 109
  c'4-. r4 c'-. |  % c. 110
  c'4-. c'-. c'-. |  % c. 111
  c'4-. r2 |  % c. 112
}
pianoDerRTdosXXXXXXXX = \fixed c' {
  \key g \major \clef treble
  <e, g,>2. |  % c. 105
  <e, g, bes,>2. |  % c. 106
  <fis, a,>2. |  % c. 107
  <fis, bes,>2. |  % c. 108
  fis'4-. r4 e'-. |  % c. 109
  d'4-. d'-. c'-. |  % c. 110
  r4 c'-. c'-. |  % c. 111
  c'4-. c'-. r4 |  % c. 112
}
pianoIzqRTdosXXXXXXXX = \fixed c {
  \key g \major
  c2. |  % c. 105
  cis2. |  % c. 106
  d,4-. d,-. d,-. |  % c. 107
  d,4-. r4 d,-. |  % c. 108
  <d b>4-. d,-. d,-. |  % c. 109
  <d b>4-. r4 d,-. |  % c. 110
  <d c'>4-. d,-. d,-. |  % c. 111
  <d c'>4-. r2 |  % c. 112
}
celloAprimaXXXXXXXXX = \fixed c {
  \clef tenor
  b4-.\mf b-. b-. |  % c. 113
  c'4-. r4 g'-. |  % c. 114
  e'4-. e'-. e'-. |  % c. 115
  fis'4-. r4 g'-. |  % c. 116
  a'4-. a'-. a'-. |  % c. 117
  b'4-. r4 b-. |  % c. 118
  e'4-. d'-. cis'-. |  % c. 119
  d'2 r4 |  % c. 120
  b4-. b-. b-. |  % c. 121
  c'4-. r4 g'-. |  % c. 122
  e'4-. e'-. e'-. |  % c. 123
  fis'4-. r4 g'-. |  % c. 124
  a'4-. a'-. a'-. |  % c. 125
  c''4-. r4 b'-. |  % c. 126
  a'4( g') fis'-. |  % c. 127
  b2 r4 |  % c. 128
}
pianoDerAprimaXXXXXXXXX = \fixed c' {
  \clef treble
  r4 b-. b-. |  % c. 113
  b-. c'-. r4 |  % c. 114
  g'-. e'-. e'-. |  % c. 115
  e'-. fis'-. r4 |  % c. 116
  g'-. a'-. a'-. |  % c. 117
  a'-. b'-. r4 \clef bass |  % c. 118
  <e, a,>4-. r2 |  % c. 119
  r4 <fis, a,>2 \clef treble |  % c. 120
  r4 b-. b-. |  % c. 121
  b-. c'-. r4 |  % c. 122
  g'-. e'-. e'-. |  % c. 123
  e'-. fis'-. r4 |  % c. 124
  g'-. a'-. a'-. |  % c. 125
  a'-. c''-. r4 \clef bass |  % c. 126
  <a, c>4-. r2 |  % c. 127
  r4 <d, g,>2 \clef treble |  % c. 128
}
pianoIzqAprimaXXXXXXXXX = \fixed c {
  g,4-. r2 |  % c. 113
  a,4-. r2 |  % c. 114
  c4-. r2 |  % c. 115
  d4-. r4 d,-. |  % c. 116
  fis,4-. r2 |  % c. 117
  g,4-. r4 b,-. |  % c. 118
  a,4-. r4 a-. |  % c. 119
  d2. |  % c. 120
  g,4-. r2 |  % c. 121
  a,4-. r2 |  % c. 122
  c4-. r2 |  % c. 123
  d4-. r4 d,-. |  % c. 124
  fis,4-. r2 |  % c. 125
  e,4-. r4 c-. |  % c. 126
  d4-. r4 d,-. |  % c. 127
  g,2. |  % c. 128
}
celloCodaXXXXXXXXXX = \fixed c {
  d'4-.\f d'-. d'-. |  % c. 129
  d'4-. r4 d'-. |  % c. 130
  d'4-. d'-. d'-. |  % c. 131
  d'4-. r4 d'-. |  % c. 132
  d'4-. d'-. d'-. |  % c. 133
  d'4-. r4 d'-. |  % c. 134
  d'4-. d'-. d'-. |  % c. 135
  d'4-. r4 d'-. |  % c. 136
  d'4-. d'-. d'-. |  % c. 137
  d'4-. r4 d''-. |  % c. 138
  f''2.->\ff |  % c. 139
  f''4( ees'') d''-. |  % c. 140
  c''2.~ |  % c. 141
  c''4-.\> r4 c''-.\! |  % c. 142
  R2.\fermata |  % c. 143
  b4-.^\markup \italic "a tempo"\p b-. b-. |  % c. 144
  c'4-. r4 d'-. |  % c. 145
  e'4-.\< e'-. e'-. |  % c. 146
  fis'4-. r4 g'-. |  % c. 147
  a'4( g') fis'-. |  % c. 148
  g'4-.\f g'-. g'-. |  % c. 149
  fis'4-. g'-. a'-. |  % c. 150
  g'4-.^\markup \italic "poco rit." d'-. g-. |  % c. 151
  g,4->\ff r2 |  % c. 152
}
pianoDerCodaXXXXXXXXXX = \fixed c' {
  \clef treble
  d'2.~ |  % c. 129
  d'2 e'4 |  % c. 130
  c'2 b4 |  % c. 131
  a2. |  % c. 132
  b2.~ |  % c. 133
  b2 c'4 |  % c. 134
  a2 g4 |  % c. 135
  fis2. |  % c. 136
  <g b d'>4-. r2 |  % c. 137
  <g b d'>4-. r4 <g b>-. |  % c. 138
  <bes' d''>4-> r4 <bes' d''>-. |  % c. 139
  <bes' d''>4-> r4 <bes' d''>-. |  % c. 140
  <fis' a' d''>4-> r4 <d' fis' a'>-. |  % c. 141
  <a d' fis'>4-. r2 |  % c. 142
  R2.\fermata \clef bass |  % c. 143
  <d, g,>4-. r2 |  % c. 144
  r4 <e, a, c>4-. r4 |  % c. 145
  <g, c>4-. r2 |  % c. 146
  r4 <a, d>4-. r4 |  % c. 147
  <fis, c>4-. r4 <fis, c>-. |  % c. 148
  <g, b,>4-. r4 <g, b,>-. \clef treble |  % c. 149
  <a, c fis>4-. r4 <a, c fis>-. |  % c. 150
  <b d' g'>4-> r4 <b d' g'>-. |  % c. 151
  <g b d' g'>4-> r2 |  % c. 152
}
pianoIzqCodaXXXXXXXXXX = \fixed c {
  g,4 <b, d>2 |  % c. 129
  g,4 <c e>2 |  % c. 130
  g,4 <c e>2 |  % c. 131
  g,4 <c fis>2 |  % c. 132
  e,4 <g b>2 |  % c. 133
  e,4 <g c'>2 |  % c. 134
  fis,4 <a c'>2 |  % c. 135
  d,4 <a c'>2 |  % c. 136
  g,4-. r4 g-. |  % c. 137
  g,4-. r4 g-. |  % c. 138
  <bes,, bes,>4-> r4 <bes, f>-. |  % c. 139
  <bes,, bes,>4-> r4 <bes, f>-. |  % c. 140
  <d, d>4-> r4 <d a>-. |  % c. 141
  d,4-. r2 |  % c. 142
  R2.\fermata |  % c. 143
  g,4-. r2 |  % c. 144
  a,4-. r2 |  % c. 145
  c4-. r2 |  % c. 146
  d4-. r4 d,-. |  % c. 147
  d4-. r4 d,-. |  % c. 148
  g,4-. r4 g-. |  % c. 149
  d4-. r4 d,-. |  % c. 150
  <g,, g,>4-> r4 <g,, g,>-. |  % c. 151
  <g,, g,>4-> r2 |  % c. 152
}
cello = { \clef bass \global \celloAuno \celloAdosX \celloBunoXX \celloBdosXXX \celloRTXXXX \celloAtresXXXXX \celloTunoXXXXXX \celloTdosXXXXXXX \celloRTdosXXXXXXXX \celloAprimaXXXXXXXXX \celloCodaXXXXXXXXXX }
pianoDer = { \clef bass \global \pianoDerAuno \pianoDerAdosX \pianoDerBunoXX \pianoDerBdosXXX \pianoDerRTXXXX \pianoDerAtresXXXXX \pianoDerTunoXXXXXX \pianoDerTdosXXXXXXX \pianoDerRTdosXXXXXXXX \pianoDerAprimaXXXXXXXXX \pianoDerCodaXXXXXXXXXX }
pianoIzq = { \clef bass \global \pianoIzqAuno \pianoIzqAdosX \pianoIzqBunoXX \pianoIzqBdosXXX \pianoIzqRTXXXX \pianoIzqAtresXXXXX \pianoIzqTunoXXXXXX \pianoIzqTdosXXXXXXX \pianoIzqRTdosXXXXXXXX \pianoIzqAprimaXXXXXXXXX \pianoIzqCodaXXXXXXXXXX }
pianoDin = {
  s2.\p |  % c. 1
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
  s2.\< |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2.\mf |  % c. 32
  s2.\mf |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2.\f |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2.\> |  % c. 46
  s2. |  % c. 47
  s2.\p |  % c. 48
  s2.\p |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2.\> |  % c. 53
  s2. |  % c. 54
  s2.\pp |  % c. 55
  s2. |  % c. 56
  s2.\p |  % c. 57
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
  s2.\< |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2.\mf |  % c. 72
  s2.\p |  % c. 73
  s2. |  % c. 74
  s2. |  % c. 75
  s2. |  % c. 76
  s2. |  % c. 77
  s2. |  % c. 78
  s2. |  % c. 79
  s2. |  % c. 80
  s2. |  % c. 81
  s2. |  % c. 82
  s2.\< |  % c. 83
  s2.\mf |  % c. 84
  s2. |  % c. 85
  s2.\> |  % c. 86
  s2. |  % c. 87
  s2.\p |  % c. 88
  s2.\mp |  % c. 89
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
  s2.\p |  % c. 105
  s2. |  % c. 106
  s2. |  % c. 107
  s2.\< |  % c. 108
  s2. |  % c. 109
  s2. |  % c. 110
  s2. |  % c. 111
  s2.\mf |  % c. 112
  s2.\mf |  % c. 113
  s2. |  % c. 114
  s2. |  % c. 115
  s2. |  % c. 116
  s2. |  % c. 117
  s2. |  % c. 118
  s2. |  % c. 119
  s2. |  % c. 120
  s2.\< |  % c. 121
  s2. |  % c. 122
  s2. |  % c. 123
  s2. |  % c. 124
  s2. |  % c. 125
  s2. |  % c. 126
  s2. |  % c. 127
  s2. |  % c. 128
  s2.\f |  % c. 129
  s2. |  % c. 130
  s2. |  % c. 131
  s2. |  % c. 132
  s2. |  % c. 133
  s2. |  % c. 134
  s2. |  % c. 135
  s2. |  % c. 136
  s2.\< |  % c. 137
  s2. |  % c. 138
  s2.\ff |  % c. 139
  s2. |  % c. 140
  s2.\> |  % c. 141
  s2.\p |  % c. 142
  s2. |  % c. 143
  s2.\p |  % c. 144
  s2. |  % c. 145
  s2.\< |  % c. 146
  s2. |  % c. 147
  s2. |  % c. 148
  s2.\f |  % c. 149
  s2. |  % c. 150
  s2.\ff |  % c. 151
  s2. |  % c. 152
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
  s2.\sustainOn |  % c. 73
  s2.\sustainOff\sustainOn |  % c. 74
  s2.\sustainOff\sustainOn |  % c. 75
  s2.\sustainOff\sustainOn |  % c. 76
  s2.\sustainOff\sustainOn |  % c. 77
  s2.\sustainOff\sustainOn |  % c. 78
  s2.\sustainOff\sustainOn |  % c. 79
  s2.\sustainOff\sustainOn |  % c. 80
  s2.\sustainOff\sustainOn |  % c. 81
  s2.\sustainOff\sustainOn |  % c. 82
  s2.\sustainOff\sustainOn |  % c. 83
  s2.\sustainOff\sustainOn |  % c. 84
  s2.\sustainOff\sustainOn |  % c. 85
  s2.\sustainOff\sustainOn |  % c. 86
  s2.\sustainOff\sustainOn |  % c. 87
  s2.\sustainOff\sustainOn |  % c. 88
  s2.\sustainOff\sustainOn |  % c. 89
  s2.\sustainOff\sustainOn |  % c. 90
  s2.\sustainOff\sustainOn |  % c. 91
  s2.\sustainOff\sustainOn |  % c. 92
  s2.\sustainOff\sustainOn |  % c. 93
  s2.\sustainOff\sustainOn |  % c. 94
  s2.\sustainOff\sustainOn |  % c. 95
  s2.\sustainOff\sustainOn |  % c. 96
  s2.\sustainOff\sustainOn |  % c. 97
  s2.\sustainOff\sustainOn |  % c. 98
  s2.\sustainOff\sustainOn |  % c. 99
  s2.\sustainOff\sustainOn |  % c. 100
  s2.\sustainOff\sustainOn |  % c. 101
  s2.\sustainOff\sustainOn |  % c. 102
  s2.\sustainOff\sustainOn |  % c. 103
  s2.\sustainOff\sustainOn |  % c. 104
  s2.\sustainOff |  % c. 105
  s2. |  % c. 106
  s2. |  % c. 107
  s2. |  % c. 108
  s2. |  % c. 109
  s2. |  % c. 110
  s2. |  % c. 111
  s2. |  % c. 112
  s2. |  % c. 113
  s2. |  % c. 114
  s2. |  % c. 115
  s2. |  % c. 116
  s2. |  % c. 117
  s2. |  % c. 118
  s2. |  % c. 119
  s2. |  % c. 120
  s2. |  % c. 121
  s2. |  % c. 122
  s2. |  % c. 123
  s2. |  % c. 124
  s2. |  % c. 125
  s2. |  % c. 126
  s2. |  % c. 127
  s2. |  % c. 128
  s2.\sustainOn |  % c. 129
  s2.\sustainOff\sustainOn |  % c. 130
  s2.\sustainOff\sustainOn |  % c. 131
  s2.\sustainOff\sustainOn |  % c. 132
  s2.\sustainOff\sustainOn |  % c. 133
  s2.\sustainOff\sustainOn |  % c. 134
  s2.\sustainOff\sustainOn |  % c. 135
  s2.\sustainOff\sustainOn |  % c. 136
  s2.\sustainOff |  % c. 137
  s2. |  % c. 138
  s2. |  % c. 139
  s2. |  % c. 140
  s2. |  % c. 141
  s2. |  % c. 142
  s2. |  % c. 143
  s2. |  % c. 144
  s2. |  % c. 145
  s2. |  % c. 146
  s2. |  % c. 147
  s2. |  % c. 148
  s2. |  % c. 149
  s2. |  % c. 150
  s2. |  % c. 151
  s2. |  % c. 152
}
partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
