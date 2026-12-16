\version "2.24.4"
% Pieza PI05: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 12/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 132
  a4 e'8 d'8 cis' d' e'4 a'8 gis'8 fis' e' |  % c. 1
  fis'4 e'8 d'8 cis' b gis4 b8 e'4 e'8 |  % c. 2
  fis'4 a'8 e'4 a'8 fis'4 a'8 e'4 cis'8 |  % c. 3
  d'4 b8 a8 d' fis' e'4 b'8 gis'4 r8 |  % c. 4
  a'4 e'8 fis'4 d'8 cis'4 fis'8 b4 e'8 |  % c. 5
  a'8 gis' fis' e'4 e'8 e'8 cis' a e4 r8 |  % c. 6
  b8 e' gis' b'4 gis'8 a'4 fis'8 dis'4 c'8 |  % c. 7
  b8 e' gis' fis'4 a'8 dis'4 fis'8 e'4 r8 |  % c. 8
  fis'8 e' d' e'4 b8 dis'8 e' fis' e'4 b8 |  % c. 9
  fis'8 e' d' e'4 b8 dis'8 fis' a' gis'4 e'8 |  % c. 10
  e'4 a'8 fis'4 b'8 gis'4 e'8 cis'4 e'8 |  % c. 11
  fis'8 e' dis' cis' dis' b fis'4. r4. |  % c. 12
  e'8 gis' b' a'4 fis'8 e'8 fis' gis' a'4 b'8 |  % c. 13
  cis''4. b'8 a' e' cis'4 e'8 fis'8 a' dis' |  % c. 14
  e'4 a'8 cis'4 e'8 dis'4 b8 fis'4 a'8 |  % c. 15
  gis'8 fis' e' fis'4 a'8 gis'4 fis'8 e'4. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,4. b,4. cis8 e a d4. |  % c. 1
  cis4. d4. d8 b, gis, e,4 e8 |  % c. 2
  d4. cis4 a,8 d4. cis4 a,8 |  % c. 3
  b,4 gis,8 a,4. gis,4. e,4. |  % c. 4
  a,4 cis8 d4. fis,4 a,8 gis,4. |  % c. 5
  a,4. e4. e,4 e8 e,4 r8 |  % c. 6
  gis,4. gis,8 b, e fis4. a4. |  % c. 7
  e4 gis8 a4 fis8 b4 dis8 b,4. |  % c. 8
  b,4. b,4 b8 b,4. b,4 b8 |  % c. 9
  b,4. b,4 b8 b,4 fis8 gis4. |  % c. 10
  a4 e8 b4 fis8 gis4. gis,4. |  % c. 11
  dis4 fis8 b4 fis8 dis4. b,4. |  % c. 12
  e4 e,8 b,4. a,4 cis8 e4 a,8 |  % c. 13
  a,4. cis4 a,8 e4 cis8 a,4. |  % c. 14
  cis4. a,4 cis8 dis4. b,4 dis8 |  % c. 15
  e4 gis8 a,4 fis,8 e,2. |  % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "bajo" \with { midiInstrument = "acoustic grand" } \bajo
  >>
  \layout { }
  \midi { }
}
