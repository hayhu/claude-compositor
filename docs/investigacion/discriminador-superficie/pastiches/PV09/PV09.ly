\version "2.24.4"
% Pieza PV09: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 12/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro" 4 = 132
  e'4\f cis'8 d'8 b gis a4 e'8 b'8 gis' e' |  % c. 1
  a'4 fis'8 d'4 b8 e'8 gis' b' gis'4 e'8 |  % c. 2
  a'4 fis'8 e'4. fis'4 d'8 e'8 cis' a |  % c. 3
  d'8 f' gis' a'4 fis'8 b'8 gis' e' d'4 b8 |  % c. 4
  cis'4 a'8 fis'8 d' b cis'8 fis' a' gis'4 b'8 |  % c. 5
  a'4 fis'8 e'4. cis'8 e' a' cis'4 e'8 |  % c. 6
  b'4 gis'8 e'8 fis' gis' a'4 fis'8 dis'8 fis' a' |  % c. 7
  gis'4 b'8 a'8 fis' cis' dis'8 fis' b' e'4 gis'8 |  % c. 8
  fis'4\p d'8 e'8 gis' b' fis'4 dis'8 e'4. |  % c. 9
  b'4 fis'8 gis'8 b' e' a'8 fis' dis' e'4 gis'8 |  % c. 10
  a'4\cresc e'8 fis'8 dis' b e'8 gis' b' gis'4 e'8 |  % c. 11
  fis'4. dis'8 fis' b' a'4. fis'4 dis'8\! |  % c. 12
  e'4.\f fis'8 a' dis' e'8 cis' a cis'8 e' a' |  % c. 13
  cis''4. a'8 e' cis' e'4 a'8 b'8 fis' dis' |  % c. 14
  e'4 a'8 cis'8 e' a' fis'4 b'8 a'8 fis' dis' |  % c. 15
  e'4 b'8 a'8 fis' cis' e'4. r4. |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,4\f a8 b,4. cis4 a,8 d4. |  % c. 1
  cis4 a,8 d4 fis8 d4. d4 e8 |  % c. 2
  d4. cis4. d4. cis4. |  % c. 3
  b,4. a,4 d8 gis4. e4 d8 |  % c. 4
  a,4. d4. fis4. gis,4 e,8 |  % c. 5
  a,4 cis8 e,4. e4. e,4 fis,8 |  % c. 6
  gis,4. gis,4 b,8 fis,4 a,8 c4 dis8 |  % c. 7
  e4 gis,8 a,4 cis8 b,4 dis8 b,4. |  % c. 8
  b,4\p d8 b,4. b,4 dis8 b,4. |  % c. 9
  b,4. b,4. b,4 a,8 gis,4 e,8 |  % c. 10
  a,4\cresc cis8 b,4 dis8 gis,4. gis,4 e8 |  % c. 11
  dis4. b,4 fis,8 dis4 fis8 b,4.\! |  % c. 12
  e,4\f gis,8 b,4 dis8 a,4. a,4 cis8 |  % c. 13
  a,4. cis4 e8 a4. a,4 fis,8 |  % c. 14
  cis4 a,8 cis4 e8 dis4. dis4 b,8 |  % c. 15
  e4 gis,8 a,4 cis8 e,4. r4. |  % c. 16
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
