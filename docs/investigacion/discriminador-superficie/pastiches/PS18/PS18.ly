\version "2.24.4"
% Pieza PS18: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key d \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegro giusto" 4 = 132
  a8\p-. fis'16( e') d'8-. bes-. |  % c. 1
  a8-. a'16( fis') g'8-. d'-. |  % c. 2
  fis'16( e' d' c') a8-. fis-. |  % c. 3
  g8-. bes16( d') cis'8-. a-. |  % c. 4
  a8-. fis'16( e') d'8-. bes-. |  % c. 5
  d'8-. a'16( fis') bes'8-. g'-. |  % c. 6
  a'16( fis' d' c') a8-. fis-. |  % c. 7
  bes16( d' f' a') g'8-- r8 |  % c. 8
  g16\mp( bes ees' des') c'8-. aes-. |  % c. 9
  a16( c' f' ees') d'8-. bes-. |  % c. 10
  b16( d' g' f') e'8-. c'-. |  % c. 11
  d'16( g' b' a') g'8-. e'-. |  % c. 12
  b16(\cresc d' g' f') e'8-. g'-. |  % c. 13
  cis'16( e' a' g') fis'8-. d'-. |  % c. 14
  e'16( a' g' e') fis'8-. a'-. |  % c. 15
  e'16( a' cis'' a') fis'8-. d'-. |  % c. 16
  g'16( e' cis' a) d'8-. fis'-. |  % c. 17
  dis'16( fis' b' a') g'8-. e'-. |  % c. 18
  fis'16( a' b' a') g'8-. b'-. |  % c. 19
  eis'16( gis' cis'' b') a'8-. fis'-. |  % c. 20
  a'16( fis' d' fis') g'8-. b'-. |  % c. 21
  a'16( fis' a' c'') b'8-. g'-. |  % c. 22
  d''8.->\f bes'16 g'8-. d'-. |  % c. 23
  g'16( d' bes d') g4 |  % c. 24
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  d,8-. a,-. d,-. bes,-. |  % c. 1
  d,8-. a,-. d,-. bes,-. |  % c. 2
  c8-. fis-. a-. fis-. |  % c. 3
  g,8-. bes,-. e,-. a,-. |  % c. 4
  d,8-. a,-. d,-. bes,-. |  % c. 5
  d,8-. a,-. d,-. bes,-. |  % c. 6
  c16( d c a,) fis,8-. a,-. |  % c. 7
  bes,8-. f-. g,-. d-. |  % c. 8
  g,8-. ees-. aes,-. ees-. |  % c. 9
  a,8-. f-. bes,-. f-. |  % c. 10
  b,8-. g-. c-. g-. |  % c. 11
  d8-. g-. c-. g-. |  % c. 12
  b,8-. f-. c-. e-. |  % c. 13
  cis8-. g-. d-. a-. |  % c. 14
  cis16( e g e) d8-. fis-. |  % c. 15
  e8-. cis-. d-. a,-. |  % c. 16
  cis8-. a,-. d-. fis-. |  % c. 17
  dis8-. b,-. e-. b,-. |  % c. 18
  dis16( fis a fis) e8-. g-. |  % c. 19
  eis8-. cis-. fis-. cis-. |  % c. 20
  fis8-. d-. g-. d-. |  % c. 21
  fis16( a c' a) g8-. g,-. |  % c. 22
  g,8-> d-. bes-. d-. |  % c. 23
  g,16( bes, d bes,) g,4 |  % c. 24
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
