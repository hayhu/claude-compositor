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
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  % c. 21
  % c. 22
  % c. 23
  % c. 24
  % c. 25
  % c. 26
  % c. 27
  % c. 28
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  % c. 21
  % c. 22
  % c. 23
  % c. 24
  % c. 25
  % c. 26
  % c. 27
  % c. 28
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  % c. 0
  % c. 1
  % c. 2
  % c. 3
  % c. 4
  % c. 5
  % c. 6
  % c. 7
  % c. 8
  % c. 9
  % c. 10
  % c. 11
  % c. 12
  % c. 13
  % c. 14
  % c. 15
  % c. 16
  % c. 17
  % c. 18
  % c. 19
  % c. 20
  % c. 21
  % c. 22
  % c. 23
  % c. 24
  % c. 25
  % c. 26
  % c. 27
  % c. 28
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
