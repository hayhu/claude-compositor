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
  s2.*8 |                      % c. 1   A1 (c. 1–8)
  \mark \default
  s2.*8 |                      % c. 9   A1c (c. 9–16)
  \mark \default
  s2.*10 |                      % c. 17   A2b (c. 17–26)
  \mark \default
  s2.*8 |                      % c. 27   B1 (c. 27–34)
  \mark \default
  s2.*11 |                      % c. 35   B2x (c. 35–45)
  \mark \default
  s2.*5 |                      % c. 46   RTc (c. 46–51)
  \tempoOculto 60 s2.\fermata |  % c. 51
  \tempoOculto 228
  \mark \default
  s2.*13 |                      % c. 52   A3b (c. 52–64)
  \bar "||" \mark \markup \box "Trio"
  s2.*16 |                      % c. 65   T1 (c. 65–80)
  \mark \default
  s2.*12 |                      % c. 81   T2 (c. 81–92)
  \mark \default
  s2.*8 |                      % c. 93   RT2 (c. 93–100)
  \bar "||" \mark \markup \box "Scherzo"
  s2.*16 |                      % c. 101   Aprima (c. 101–116)
  \mark \default
  s2.*12 |                      % c. 117   Coda (c. 117–138)
  \tempoOculto 60 s2.\fermata |  % c. 129
  \tempoOculto 228
  s2.*7 |                       % c. 130
  \tempoOculto 190 s2 \tempoOculto 150 s4 |  % c. 137
  \tempoOculto 120 s2. |       % c. 138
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
}
celloAunocX = \fixed c {
  d'2.\p |  % c. 9
  e'2. |  % c. 10
  e'2. |  % c. 11
  fis'2. |  % c. 12
  d'2. |  % c. 13
  e'2. |  % c. 14
  d'2 c'4 |  % c. 15
  b2 r4 |  % c. 16
}
pianoDerAunocX = \fixed c' {
  \clef treble
  <g b>4-. b-. b-. |  % c. 9
  <e c'>4-. r4 g'-. |  % c. 10
  <c' e'>4-. e'-. e'-. |  % c. 11
  <d' fis'>4-. r4 g'-. |  % c. 12
  <fis' a'>4-. a'-. a'-. |  % c. 13
  <e' c''>4-. r4 b'-. |  % c. 14
  <c' a'>4( g') fis'-. |  % c. 15
  <d' b>2 r4 |  % c. 16
}
pianoIzqAunocX = \fixed c {
  g,4-. r4 g-. |  % c. 9
  a,4-. r4 a-. |  % c. 10
  c4-. r4 e-. |  % c. 11
  d4-. r4 d,-. |  % c. 12
  fis,4-. r4 a,-. |  % c. 13
  e,4-. r4 c-. |  % c. 14
  d4-. r4 d,-. |  % c. 15
  g,2. |  % c. 16
}
celloAdosbXX = \fixed c {
  e'4-.\mp e'-. e'-. |  % c. 17
  fis'4-. r4 b'-. |  % c. 18
  fis'4-. fis'-. fis'-. |  % c. 19
  g'4-. r4 e'-. |  % c. 20
  g'4-. g'-. g'-. |  % c. 21
  a'4-. r4 d'-. |  % c. 22
  e'4( fis') g'-. |  % c. 23
  fis'2( e'4) |  % c. 24
  e'2 cis'4 |  % c. 25
  d'2 r4 |  % c. 26
}
pianoDerAdosbXX = \fixed c' {
  \clef bass
  <g, c>4-. r2 |  % c. 17
  r2 <fis, b,>4-. |  % c. 18
  <a, d>4-. r2 |  % c. 19
  r2 <g, cis>4-. |  % c. 20
  <d, g,>4-. r2 |  % c. 21
  r2 <fis, a,>4-. |  % c. 22
  <g, b,>4-. r2 |  % c. 23
  <g, cis>4-. r2 |  % c. 24
  <e, g,>4-. r4 <e, g,>-. |  % c. 25
  r4 <fis, a,>2 |  % c. 26
}
pianoIzqAdosbXX = \fixed c {
  c4-. r2 |  % c. 17
  b,4-. r2 |  % c. 18
  a,4-. r2 |  % c. 19
  a,4-. r4 a-. |  % c. 20
  b,4-. r2 |  % c. 21
  fis,4-. r4 fis-. |  % c. 22
  g,4-. r4 g-. |  % c. 23
  a,2. |  % c. 24
  a,2 a4 |  % c. 25
  d2. |  % c. 26
}
celloBunoXXX = \fixed c {
  \clef bass
  a2.~_\markup \italic "espressivo"\p |  % c. 27
  a2. |  % c. 28
  g2.~ |  % c. 29
  g2 a4 |  % c. 30
  fis2. |  % c. 31
  e2. |  % c. 32
  fis2. |  % c. 33
  cis2. |  % c. 34
}
pianoDerBunoXXX = \fixed c' {
  \clef treble
  a'4-. a'-. a'-. |  % c. 27
  g'4-. r4 fis'-. |  % c. 28
  e'4-. e'-. e'-. |  % c. 29
  d'4-. r4 cis'-. |  % c. 30
  b4-. b-. b-. |  % c. 31
  a4-. r4 g-. |  % c. 32
  fis4( e) d-. |  % c. 33
  e2. |  % c. 34
}
pianoIzqBunoXXX = \fixed c {
  d4-. r2 |  % c. 27
  cis4-. r2 |  % c. 28
  g,4-. r2 |  % c. 29
  a,4-. r4 a-. |  % c. 30
  b,4-. r2 |  % c. 31
  cis4-. r2 |  % c. 32
  d4-. r4 d,-. |  % c. 33
  a,2. |  % c. 34
}
celloBdosxXXXX = \fixed c {
  \clef tenor
  g'4-.\f g'-. g'-. |  % c. 35
  a'4-. r4 b'-. |  % c. 36
  c''4-. c''-. c''-. |  % c. 37
  b'4-. r4 a'-. |  % c. 38
  g'2( fis'4~ |  % c. 39
  fis'4) e'2~ |  % c. 40
  e'4 e'-. e'-. |  % c. 41
  e'4-. r4 e'-. |  % c. 42
  e'4-. r2 |  % c. 43
  e'4( dis'2) |  % c. 44
  fis'4-. r2 |  % c. 45
}
pianoDerBdosxXXXX = \fixed c' {
  e2( dis4) |  % c. 35
  c2( b,4) |  % c. 36
  e2( d4) |  % c. 37
  e2( fis4) |  % c. 38
  e4( c) a, |  % c. 39
  b,2( a,4) |  % c. 40
  <fis, a,>4-. r2 |  % c. 41
  r2 <fis, a,>4-. |  % c. 42
  <fis, a, b,>4-. r2 |  % c. 43
  fis,2( b,4) |  % c. 44
  dis4-. r2 |  % c. 45
}
pianoIzqBdosxXXXX = \fixed c {
  e,4-. r4 e-. |  % c. 35
  a,4-. r4 a-. |  % c. 36
  c4-. r2 |  % c. 37
  g,4-. r4 g-. |  % c. 38
  a,2 a,4~ |  % c. 39
  a,4 b,2~ |  % c. 40
  b,2.~ |  % c. 41
  b,2.~ |  % c. 42
  b,2.~ |  % c. 43
  b,2.~ |  % c. 44
  b,4-. r2 |  % c. 45
}
celloRTcXXXXX = \fixed c {
  fis'4-.\p fis'-. fis'-. |  % c. 46
  a'4-. r4 fis'-. |  % c. 47
  d'4-. d'-. d'-. |  % c. 48
  c'4-. r2 |  % c. 49
  c'4-. r2 |  % c. 50
  R2.\fermata |  % c. 51
}
pianoDerRTcXXXXX = \fixed c' {
  \clef treble
  <a, c>2. |  % c. 46
  fis'4-. fis'-. fis'-. |  % c. 47
  a'4-. r4 fis'-. |  % c. 48
  d'4-. d'-. d'-. |  % c. 49
  <fis, a, c>4-. r2 |  % c. 50
  R2.\fermata |  % c. 51
}
pianoIzqRTcXXXXX = \fixed c {
  d,4-. d,-. d,-. |  % c. 46
  d,4-. r4 d,-. |  % c. 47
  d,4-. d,-. d,-. |  % c. 48
  d,4-. r4 d,-. |  % c. 49
  d,4-. d,-. d,-. |  % c. 50
  R2.\fermata |  % c. 51
}
celloAtresbXXXXXX = \fixed c {
  b4-.\p b-. b-. |  % c. 52
  c'4-. r4 g'-. |  % c. 53
  e'4-. e'-. e'-. |  % c. 54
  fis'4-. r4 g'-. |  % c. 55
  a'4-. a'-. a'-. |  % c. 56
  b'4-. r4 b-. |  % c. 57
  e'4-. d'-. cis'-. |  % c. 58
  d'2 r4 |  % c. 59
  a'4-. a'-. a'-. |  % c. 60
  c''4-. r4 b'-. |  % c. 61
  a'4( g') fis'-. |  % c. 62
  a'4( g') fis'-. |  % c. 63
  g'2 r4 |  % c. 64
}
pianoDerAtresbXXXXXX = \fixed c' {
  \clef bass
  <d, g,>4-. r2 |  % c. 52
  r4 <e, a, c>4-. r4 |  % c. 53
  <g, c>4-. r2 |  % c. 54
  r4 <a, d>4-. r4 |  % c. 55
  <a, d>4-. r2 |  % c. 56
  r4 <b, d>4-. r4 |  % c. 57
  <e, a,>4-. r2 |  % c. 58
  r4 <fis, a,>2 |  % c. 59
  <a, d>4-. r2 |  % c. 60
  r4 <e g>4-. r4 |  % c. 61
  <a, c>4-. r2 |  % c. 62
  <a, c>4-. r2 |  % c. 63
  r4 <d, b,>2 |  % c. 64
}
pianoIzqAtresbXXXXXX = \fixed c {
  g,4-. r4 b,-. |  % c. 52
  a,4-. r4 c-. |  % c. 53
  c4-. r4 e-. |  % c. 54
  d4-. r4 d,-. |  % c. 55
  fis,4-. r4 a,-. |  % c. 56
  g,4-. r4 b,-. |  % c. 57
  a,4-. r4 a-. |  % c. 58
  d2. |  % c. 59
  fis,4-. r2 |  % c. 60
  e,4-. r4 c-. |  % c. 61
  d4-. r4 d,-. |  % c. 62
  d,4-. r4 d-. |  % c. 63
  g,2. |  % c. 64
}
celloTunoXXXXXXX = \fixed c {
  \key c \major
  g'2.~^\markup \italic "dolce, cantabile"\p |  % c. 65
  g'2 a'4 |  % c. 66
  f'2 e'4 |  % c. 67
  d'2. |  % c. 68
  e'2.~ |  % c. 69
  e'2 f'4 |  % c. 70
  d'2 c'4 |  % c. 71
  b2. |  % c. 72
  g'2.~ |  % c. 73
  g'2 a'4 |  % c. 74
  b'2 c''4 |  % c. 75
  d''2. |  % c. 76
  c''2 b'4 |  % c. 77
  a'2 f'4 |  % c. 78
  e'2 d'4 |  % c. 79
  c'2. |  % c. 80
}
pianoDerTunoXXXXXXX = \fixed c' {
  \key c \major \clef treble
  r4 e'4( f'4) |  % c. 65
  f'2 e'4 |  % c. 66
  r4 c'4( d'4) |  % c. 67
  d'2 b4 |  % c. 68
  r4 c'4( b4) |  % c. 69
  a2 c'4 |  % c. 70
  r4 b4( d'4) |  % c. 71
  d'2. |  % c. 72
  r4 e'4( f'4) |  % c. 73
  f'2 e'4 |  % c. 74
  r4 g'4( e'4) |  % c. 75
  a'2 f'4 |  % c. 76
  r4 d'4( f'4) |  % c. 77
  c'2 a4 |  % c. 78
  r4 c'4( b4) |  % c. 79
  c'2. |  % c. 80
}
pianoIzqTunoXXXXXXX = \fixed c {
  \key c \major
  c2.~ |  % c. 65
  c2.~ |  % c. 66
  c2.~ |  % c. 67
  c2 b,4 |  % c. 68
  a,2.~ |  % c. 69
  a,2. |  % c. 70
  b,2. |  % c. 71
  g,2 b,4 |  % c. 72
  c2.~ |  % c. 73
  c2. |  % c. 74
  e,2. |  % c. 75
  f,2. |  % c. 76
  g,2. |  % c. 77
  f,2 a,4 |  % c. 78
  g,2. |  % c. 79
  c,2. |  % c. 80
}
celloTdosXXXXXXXX = \fixed c {
  \clef bass
  \pizz r4^"pizz."\p g-. g-. |  % c. 81
  r4 a-. a-. |  % c. 82
  r4 a-. a-. |  % c. 83
  r4 g-. g-. |  % c. 84
  r4 e-. e-. |  % c. 85
  r4 f-. f-. |  % c. 86
  r4 g-. g-. |  % c. 87
  r4 d-. d-. |  % c. 88
  r4 g-. g-. |  % c. 89
  r4 a-. a-. |  % c. 90
  r4 g-. g-. |  % c. 91
  r4 e-. e-. |  % c. 92
}
pianoDerTdosXXXXXXXX = \fixed c' {
  \clef treble
  g2.~ |  % c. 81
  g2 a4 |  % c. 82
  f2 e4 |  % c. 83
  d2. |  % c. 84
  e2.~ |  % c. 85
  e2 f4 |  % c. 86
  d2 c4 |  % c. 87
  b,2. |  % c. 88
  c'2 b4 |  % c. 89
  a2 f4 |  % c. 90
  e2 d4 |  % c. 91
  c2. |  % c. 92
}
pianoIzqTdosXXXXXXXX = \fixed c {
  c2.~ |  % c. 81
  c2.~ |  % c. 82
  c2.~ |  % c. 83
  c2 b,4 |  % c. 84
  a,2.~ |  % c. 85
  a,2. |  % c. 86
  b,2. |  % c. 87
  g,2 b,4 |  % c. 88
  g,2. |  % c. 89
  f,2 a,4 |  % c. 90
  g,2. |  % c. 91
  c,2. |  % c. 92
}
celloRTdosXXXXXXXXX = \fixed c {
  \key g \major
  \arco "cello" g'2.^"arco"\p |  % c. 93
  g'4-. g'-. g'-. |  % c. 94
  fis'4-. fis'-. fis'-. |  % c. 95
  fis'4-. r4 e'-. |  % c. 96
  d'4-. d'-. d'-. |  % c. 97
  c'4-. r4 c'-. |  % c. 98
  c'4-. c'-. c'-. |  % c. 99
  c'4-. r2 |  % c. 100
}
pianoDerRTdosXXXXXXXXX = \fixed c' {
  \key g \major \clef treble
  <e, g,>2. |  % c. 93
  <e, g, bes,>2. |  % c. 94
  <fis, a,>2. |  % c. 95
  <fis, bes,>2. |  % c. 96
  fis'4-. r4 e'-. |  % c. 97
  d'4-. d'-. c'-. |  % c. 98
  r4 c'-. c'-. |  % c. 99
  c'4-. c'-. r4 |  % c. 100
}
pianoIzqRTdosXXXXXXXXX = \fixed c {
  \key g \major
  c2. |  % c. 93
  cis2. |  % c. 94
  d,4-. d,-. d,-. |  % c. 95
  d,4-. r4 d,-. |  % c. 96
  <d b>4-. d,-. d,-. |  % c. 97
  <d b>4-. r4 d,-. |  % c. 98
  <d c'>4-. d,-. d,-. |  % c. 99
  <d c'>4-. r2 |  % c. 100
}
celloAprimaXXXXXXXXXX = \fixed c {
  \clef tenor
  b4-.\mf b-. b-. |  % c. 101
  c'4-. r4 g'-. |  % c. 102
  e'4-. e'-. e'-. |  % c. 103
  fis'4-. r4 g'-. |  % c. 104
  a'4-. a'-. a'-. |  % c. 105
  b'4-. r4 b-. |  % c. 106
  e'4-. d'-. cis'-. |  % c. 107
  d'2 r4 |  % c. 108
  b4-. b-. b-. |  % c. 109
  c'4-. r4 g'-. |  % c. 110
  e'4-. e'-. e'-. |  % c. 111
  fis'4-. r4 g'-. |  % c. 112
  a'4-. a'-. a'-. |  % c. 113
  c''4-. r4 b'-. |  % c. 114
  a'4( g') fis'-. |  % c. 115
  b2 r4 |  % c. 116
}
pianoDerAprimaXXXXXXXXXX = \fixed c' {
  \clef treble
  r4 b-. b-. |  % c. 101
  b-. c'-. r4 |  % c. 102
  g'-. e'-. e'-. |  % c. 103
  e'-. fis'-. r4 |  % c. 104
  g'-. a'-. a'-. |  % c. 105
  a'-. b'-. r4 \clef bass |  % c. 106
  <e, a,>4-. r2 |  % c. 107
  r4 <fis, a,>2 \clef treble |  % c. 108
  r4 b-. b-. |  % c. 109
  b-. c'-. r4 |  % c. 110
  g'-. e'-. e'-. |  % c. 111
  e'-. fis'-. r4 |  % c. 112
  g'-. a'-. a'-. |  % c. 113
  a'-. c''-. r4 \clef bass |  % c. 114
  <a, c>4-. r2 |  % c. 115
  r4 <d, g,>2 \clef treble |  % c. 116
}
pianoIzqAprimaXXXXXXXXXX = \fixed c {
  g,4-. r2 |  % c. 101
  a,4-. r2 |  % c. 102
  c4-. r2 |  % c. 103
  d4-. r4 d,-. |  % c. 104
  fis,4-. r2 |  % c. 105
  g,4-. r4 b,-. |  % c. 106
  a,4-. r4 a-. |  % c. 107
  d2. |  % c. 108
  g,4-. r2 |  % c. 109
  a,4-. r2 |  % c. 110
  c4-. r2 |  % c. 111
  d4-. r4 d,-. |  % c. 112
  fis,4-. r2 |  % c. 113
  e,4-. r4 c-. |  % c. 114
  d4-. r4 d,-. |  % c. 115
  g,2. |  % c. 116
}
celloCodaXXXXXXXXXXX = \fixed c {
  d'4-.\f d'-. d'-. |  % c. 117
  d'4-. r4 d'-. |  % c. 118
  d'4-. d'-. d'-. |  % c. 119
  d'4-. r4 d'-. |  % c. 120
  d'4-. d'-. d'-. |  % c. 121
  d'4-. r4 d'-. |  % c. 122
  d'4-. d'-. d'-. |  % c. 123
  d'4-. r4 d''-. |  % c. 124
  f''2.->\ff |  % c. 125
  f''4( ees'') d''-. |  % c. 126
  c''2.~ |  % c. 127
  c''4-.\> r4 c''-.\! |  % c. 128
  R2.\fermata |  % c. 129
  b4-.^\markup \italic "a tempo"\p b-. b-. |  % c. 130
  c'4-. r4 d'-. |  % c. 131
  e'4-.\< e'-. e'-. |  % c. 132
  fis'4-. r4 g'-. |  % c. 133
  a'4( g') fis'-. |  % c. 134
  g'4-.\f g'-. g'-. |  % c. 135
  fis'4-. g'-. a'-. |  % c. 136
  g'4-.^\markup \italic "poco rit." d'-. g-. |  % c. 137
  g,4->\ff r2 |  % c. 138
}
pianoDerCodaXXXXXXXXXXX = \fixed c' {
  \clef treble
  d'2.~ |  % c. 117
  d'2 e'4 |  % c. 118
  c'2 b4 |  % c. 119
  a2. |  % c. 120
  a2 g4 |  % c. 121
  fis2. |  % c. 122
  <g b d'>4-. r2 |  % c. 123
  <g b d'>4-. r4 <g b>-. |  % c. 124
  <bes' d''>4-> r4 <bes' d''>-. |  % c. 125
  <bes' d''>4-> r4 <bes' d''>-. |  % c. 126
  <fis' a' d''>4-> r4 <d' fis' a'>-. |  % c. 127
  <a d' fis'>4-. r2 |  % c. 128
  R2.\fermata \clef bass |  % c. 129
  <d, g,>4-. r2 |  % c. 130
  r4 <e, a, c>4-. r4 |  % c. 131
  <g, c>4-. r2 |  % c. 132
  r4 <a, d>4-. r4 |  % c. 133
  <fis, c>4-. r4 <fis, c>-. |  % c. 134
  <g, b,>4-. r4 <g, b,>-. \clef treble |  % c. 135
  <a, c fis>4-. r4 <a, c fis>-. |  % c. 136
  <b d' g'>4-> r4 <b d' g'>-. |  % c. 137
  <g b d' g'>4-> r2 |  % c. 138
}
pianoIzqCodaXXXXXXXXXXX = \fixed c {
  g,4 <b, d>2 |  % c. 117
  g,4 <c e>2 |  % c. 118
  g,4 <c e>2 |  % c. 119
  g,4 <c fis>2 |  % c. 120
  fis,4 <a c'>2 |  % c. 121
  d,4 <a c'>2 |  % c. 122
  g,4-. r4 g-. |  % c. 123
  g,4-. r4 g-. |  % c. 124
  <bes,, bes,>4-> r4 <bes, f>-. |  % c. 125
  <bes,, bes,>4-> r4 <bes, f>-. |  % c. 126
  <d, d>4-> r4 <d a>-. |  % c. 127
  d,4-. r2 |  % c. 128
  R2.\fermata |  % c. 129
  g,4-. r2 |  % c. 130
  a,4-. r2 |  % c. 131
  c4-. r2 |  % c. 132
  d4-. r4 d,-. |  % c. 133
  d4-. r4 d,-. |  % c. 134
  g,4-. r4 g-. |  % c. 135
  d4-. r4 d,-. |  % c. 136
  <g,, g,>4-> r4 <g,, g,>-. |  % c. 137
  <g,, g,>4-> r2 |  % c. 138
}
cello = { \clef bass \global \celloAuno \celloAunocX \celloAdosbXX \celloBunoXXX \celloBdosxXXXX \celloRTcXXXXX \celloAtresbXXXXXX \celloTunoXXXXXXX \celloTdosXXXXXXXX \celloRTdosXXXXXXXXX \celloAprimaXXXXXXXXXX \celloCodaXXXXXXXXXXX }
pianoDer = { \clef bass \global \pianoDerAuno \pianoDerAunocX \pianoDerAdosbXX \pianoDerBunoXXX \pianoDerBdosxXXXX \pianoDerRTcXXXXX \pianoDerAtresbXXXXXX \pianoDerTunoXXXXXXX \pianoDerTdosXXXXXXXX \pianoDerRTdosXXXXXXXXX \pianoDerAprimaXXXXXXXXXX \pianoDerCodaXXXXXXXXXXX }
pianoIzq = { \clef bass \global \pianoIzqAuno \pianoIzqAunocX \pianoIzqAdosbXX \pianoIzqBunoXXX \pianoIzqBdosxXXXX \pianoIzqRTcXXXXX \pianoIzqAtresbXXXXXX \pianoIzqTunoXXXXXXX \pianoIzqTdosXXXXXXXX \pianoIzqRTdosXXXXXXXXX \pianoIzqAprimaXXXXXXXXXX \pianoIzqCodaXXXXXXXXXXX }
pianoDin = {
  s2.\p |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2.\p |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2.\p |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2.\< |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2.\mf |  % c. 26
  s2.\mf |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2.\f |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2.\> |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2.\p |  % c. 44
  s2. |  % c. 45
  s2.\p |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2.\> |  % c. 49
  s2.\pp |  % c. 50
  s2. |  % c. 51
  s2.\p |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  s2.\< |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2.\mf |  % c. 64
  s2.\p |  % c. 65
  s2. |  % c. 66
  s2. |  % c. 67
  s2. |  % c. 68
  s2. |  % c. 69
  s2. |  % c. 70
  s2. |  % c. 71
  s2. |  % c. 72
  s2. |  % c. 73
  s2. |  % c. 74
  s2.\< |  % c. 75
  s2.\mf |  % c. 76
  s2. |  % c. 77
  s2.\> |  % c. 78
  s2. |  % c. 79
  s2.\p |  % c. 80
  s2.\mp |  % c. 81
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
  s2.\p |  % c. 93
  s2. |  % c. 94
  s2. |  % c. 95
  s2.\< |  % c. 96
  s2. |  % c. 97
  s2. |  % c. 98
  s2. |  % c. 99
  s2.\mf |  % c. 100
  s2.\mf |  % c. 101
  s2. |  % c. 102
  s2. |  % c. 103
  s2. |  % c. 104
  s2. |  % c. 105
  s2. |  % c. 106
  s2. |  % c. 107
  s2. |  % c. 108
  s2.\< |  % c. 109
  s2. |  % c. 110
  s2. |  % c. 111
  s2. |  % c. 112
  s2. |  % c. 113
  s2. |  % c. 114
  s2. |  % c. 115
  s2. |  % c. 116
  s2.\f |  % c. 117
  s2. |  % c. 118
  s2. |  % c. 119
  s2. |  % c. 120
  s2. |  % c. 121
  s2. |  % c. 122
  s2.\< |  % c. 123
  s2. |  % c. 124
  s2.\ff |  % c. 125
  s2. |  % c. 126
  s2.\> |  % c. 127
  s2.\p |  % c. 128
  s2. |  % c. 129
  s2.\p |  % c. 130
  s2. |  % c. 131
  s2.\< |  % c. 132
  s2. |  % c. 133
  s2. |  % c. 134
  s2.\f |  % c. 135
  s2. |  % c. 136
  s2.\ff |  % c. 137
  s2. |  % c. 138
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
  s2.\sustainOn |  % c. 65
  s2.\sustainOff\sustainOn |  % c. 66
  s2.\sustainOff\sustainOn |  % c. 67
  s2.\sustainOff\sustainOn |  % c. 68
  s2.\sustainOff\sustainOn |  % c. 69
  s2.\sustainOff\sustainOn |  % c. 70
  s2.\sustainOff\sustainOn |  % c. 71
  s2.\sustainOff\sustainOn |  % c. 72
  s2.\sustainOff\sustainOn |  % c. 73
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
  s2.\sustainOff |  % c. 93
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
  s2. |  % c. 105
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
  s2.\sustainOn |  % c. 117
  s2.\sustainOff\sustainOn |  % c. 118
  s2.\sustainOff\sustainOn |  % c. 119
  s2.\sustainOff\sustainOn |  % c. 120
  s2.\sustainOff\sustainOn |  % c. 121
  s2.\sustainOff\sustainOn |  % c. 122
  s2.\sustainOff |  % c. 123
  s2. |  % c. 124
  s2. |  % c. 125
  s2. |  % c. 126
  s2. |  % c. 127
  s2. |  % c. 128
  s2. |  % c. 129
  s2. |  % c. 130
  s2. |  % c. 131
  s2. |  % c. 132
  s2. |  % c. 133
  s2. |  % c. 134
  s2. |  % c. 135
  s2. |  % c. 136
  s2. |  % c. 137
  s2. |  % c. 138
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
