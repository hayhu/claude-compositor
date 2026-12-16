\version "2.24.4"
% Pieza AC16. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \minor
  \time 2/4
  \partial 8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Vivace assai" 4 = 152
  a8 |  % c. 0
  d'8 d'4 e'16 cis'16 |  % c. 1
  d'8 f'8 gis'8 a'8 |  % c. 2
  d'8 d'4 e'16 cis'16 |  % c. 3
  d'8 f'8 gis'8 a'8 |  % c. 4
  gis'8 gis'8 gis'16 a'16 b'16 gis'16 |  % c. 5
  a'4 a8 a'8 |  % c. 6
  gis'8 gis'8 gis'16 a'16 b'16 gis'16 |  % c. 7
  a'4 e''8 a8 |  % c. 8
  d'8 d'4 e'16 cis'16 |  % c. 9
  d'8 f'8 gis'8 a'8 |  % c. 10
  d'8 d'4 e'16 cis'16 |  % c. 11
  d'8 f'8 gis'8 a'8 |  % c. 12
  gis'8 gis'8 gis'16 a'16 b'16 gis'16 |  % c. 13
  a'4 a8 a'8 |  % c. 14
  gis'8 gis'8 gis'16 a'16 b'16 gis'16 |  % c. 15
  a'4 e''8 a8 |  % c. 16
  e'8 e'4 d'16 f'16 |  % c. 17
  e'8 g'8 bes'8 a'8 |  % c. 18
  e'8 e'4 d'16 f'16 |  % c. 19
  e'8 g'8 bes'8 a'8 |  % c. 20
  d''8 d''8 d'16 e'16 f'16 d'16 |  % c. 21
  e'8 g'8 e'8 g'8 |  % c. 22
  a8 a8 a16 b16 cis'16 a16 |  % c. 23
  d'8 f'4 a'8 |  % c. 24
  d''8 d''8 d'16 e'16 f'16 d'16 |  % c. 25
  e'8 g'8 e'8 g'8 |  % c. 26
  a8 a8 a16 b16 cis'16 a16 |  % c. 27
  d'4 r4 |  % c. 28
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  r8 |  % c. 0
  r8 <f a>8\p r8 <e g>8 |  % c. 1
  r8 <f a>8 r8 <e g>8 |  % c. 2
  r8 <f a>8 r8 <e g>8 |  % c. 3
  r8 <f a>8 r8 <gis b>8 |  % c. 4
  r8 <b d'>8 r8 <b d'>8 |  % c. 5
  r8 <c' e'>8 r8 <c' e'>8 |  % c. 6
  r8 <b d'>8 r8 <b d'>8 |  % c. 7
  r8 <a cis'>8 r4 |  % c. 8
  <f a>4 <e g>4 |  % c. 9
  <f a>4 <e a>4 |  % c. 10
  <f a>4 <e g>4 |  % c. 11
  <f a>4 <gis b>4 |  % c. 12
  <b d'>2 |  % c. 13
  <c' e'>4 r8 <c' e'>8 |  % c. 14
  <b d'>2 |  % c. 15
  <a cis'>4 r4 |  % c. 16
  <g cis'>8 <g cis'>8 <g cis'>8 <f a>8 |  % c. 17
  <g cis'>8 <g cis'>8 <g cis'>8 <g cis'>8 |  % c. 18
  <g cis'>8 <g cis'>8 <g cis'>8 <f a>8 |  % c. 19
  <g cis'>8 <g cis'>8 <g cis'>8 <g cis'>8 |  % c. 20
  <bes d'>4\f <f bes>4 |  % c. 21
  r8 <g bes>8 r8 <g bes>8 |  % c. 22
  r8 <e g>8 r8 <e g>8 |  % c. 23
  r8 <f a>8 r8 <f a>8 |  % c. 24
  <bes d'>4 <g bes>4 |  % c. 25
  r8 <g bes>8 r8 <g bes>8 |  % c. 26
  r8 <e g>8 r8 <e g>8 |  % c. 27
  <f a>4 r4 |  % c. 28
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  r8 |  % c. 0
  r8 d'8\p r8 cis'8 |  % c. 1
  r8 d'8 r8 cis'8 |  % c. 2
  r8 d'8 r8 cis'8 |  % c. 3
  r8 d'8 r8 f'8 |  % c. 4
  r8 e'8 r8 e'8 |  % c. 5
  r8 e'8 r8 e'8 |  % c. 6
  r8 e'8 r8 e'8 |  % c. 7
  r8 e'8 r4 |  % c. 8
  d'4 cis'4 |  % c. 9
  d'4 cis'4 |  % c. 10
  d'4 cis'4 |  % c. 11
  d'4 f'4 |  % c. 12
  e'2 |  % c. 13
  e'2 |  % c. 14
  e'2 |  % c. 15
  e'4 r4 |  % c. 16
  e'8 e'8 e'8 d'8 |  % c. 17
  e'8 e'8 e'8 e'8 |  % c. 18
  e'8 e'8 e'8 d'8 |  % c. 19
  e'8 e'8 e'8 e'8 |  % c. 20
  d'2\f |  % c. 21
  r8 e'8 r8 e'8 |  % c. 22
  r8 cis'8 r8 cis'8 |  % c. 23
  r8 d'8 r8 d'8 |  % c. 24
  d'2 |  % c. 25
  r8 cis'8 r8 e'8 |  % c. 26
  r8 cis'8 r8 cis'8 |  % c. 27
  <a d'>4 r4 |  % c. 28
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  r8 |  % c. 0
  d8\p r8 a,8 r8 |  % c. 1
  f8 r8 e8 r8 |  % c. 2
  d8 r8 a,8 r8 |  % c. 3
  f8 r8 d8 r8 |  % c. 4
  e8 r8 e,8 r8 |  % c. 5
  a,8 r8 a,8 r8 |  % c. 6
  e8 r8 e,8 r8 |  % c. 7
  a,8 r8 a,8 r8 |  % c. 8
  d8 d8 a,8 a,8 |  % c. 9
  f8 f8 e8 e8 |  % c. 10
  d8 d8 a,8 a,8 |  % c. 11
  f8 f8 d8 d8 |  % c. 12
  e8 e8 e,8 e,8 |  % c. 13
  a,8 a,8 a,8 a,8 |  % c. 14
  e8 e8 e,8 e,8 |  % c. 15
  a,8 a8 a,8 r8 |  % c. 16
  a,8 a,8 a,8 a,8 |  % c. 17
  a,8 a,8 a,8 a,8 |  % c. 18
  a,8 a8 a,8 a8 |  % c. 19
  a,8 a8 a,8 a8 |  % c. 20
  bes,8\f r8 d8 r8 |  % c. 21
  g,8 r8 g,8 r8 |  % c. 22
  a,8 r8 a,8 r8 |  % c. 23
  d8 r8 d,8 r8 |  % c. 24
  g,8 r8 g8 r8 |  % c. 25
  e8 r8 cis8 r8 |  % c. 26
  a,8 r8 a,8 r8 |  % c. 27
  <d, d>4 r4 |  % c. 28
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "violin2" \with { midiInstrument = "violin" } \violinDos
    \new Staff = "viola" \with { midiInstrument = "viola" } \viola
    \new Staff = "cello" \with { midiInstrument = "cello" } \cello
  >>
  \layout { }
  \midi { }
}
