\version "2.24.4"
% Pieza PS14: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key a \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Menuetto" 4 = 126
  e'4\p cis'16( e' d' cis') a8-. e-.  |  % c. 1
  fis'16( e' dis' e') a4 g4  |  % c. 2
  fis4 a8( d') fis'8-. d'-.  |  % c. 3
  dis'8( a') gis'16( fis' e' dis') e'4  |  % c. 4
  gis'8( b') fis'8-. e'-. dis'8( e')  |  % c. 5
  gis'8( d') b8( d') b'8( fis')  |  % c. 6
  e'4 cis'8( a) cis'16( e' gis' a')  |  % c. 7
  b'4 fis'8( d') b8( cis')  |  % c. 8
  d'4 b16( cis' d' e') fis'8( d')  |  % c. 9
  d'8( b) a8( cis') e'16( fis' e' dis')  |  % c. 10
  e'4\f gis'8-. b'-. b'16( a' gis' fis')  |  % c. 11
  b'8( gis') fis'16( b' d'' b') a'8( fisis')  |  % c. 12
  gis'4\p e'8( fis') gis'8( a')  |  % c. 13
  b'4 d''16( b' fis' d') cis''8( a')  |  % c. 14
  gis'4\cresc e'8( gis') b'8( dis'')  |  % c. 15
  e''4\f dis''16( cis'' b' a') gis'4  |  % c. 16
  fis'8( a') gis'8( e') fis'8( dis')  |  % c. 17
  e'4 r4 r4  |  % c. 18
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  a,4 cis4 e4  |  % c. 1
  a,4 e8( cis) a,4  |  % c. 2
  d4 fis8( a) d4  |  % c. 3
  b,4 e8( gis) b4  |  % c. 4
  e4 b,4 gis,4  |  % c. 5
  e4 b,8( d) fis4  |  % c. 6
  e4 a8( cis') e4  |  % c. 7
  d4 fis8( b) fis4  |  % c. 8
  d4 b,4 fis,4  |  % c. 9
  d4 a,4 cis4  |  % c. 10
  e4 gis8( b) gis4  |  % c. 11
  dis4 fis4 cis4  |  % c. 12
  e4 b,4 gis,4  |  % c. 13
  dis4 fis4 cis4  |  % c. 14
  e4 gis4 b4  |  % c. 15
  e'4 b4 gis8( e)  |  % c. 16
  a,4 b,4 a,4  |  % c. 17
  e4 e,4 r4  |  % c. 18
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
