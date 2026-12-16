\version "2.24.4"
% Pieza PS20: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key e \minor
  \time 4/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 69
  b2\p ~ b8( c'8 b8 g8) |  % c. 1
  a4( c'8 dis'8 e'4 g'4) |  % c. 2
  fis'4( dis'8 b8) e'4( g'8 fis'8) |  % c. 3
  dis'4( e'4 dis'4) r8 d'8 |  % c. 4
  g'4.(\< f'8 e'4. cis'8)\! |  % c. 5
  d'4.( cis'8 d'4 f'8 e'8) |  % c. 6
  dis'4( e'8 g'8 fis'8 e'8 cis'8 ais8) |  % c. 7
  b8( dis'8 c'4 b8 d'8 c'8 a8) |  % c. 8
  g4(\< b8 e'8 g'4. fis'8) |  % c. 9
  fis'4( a'4 ~ a'8 g'8 fis'8 dis'8) |  % c. 10
  b'4.\f( a'8 g'4 e'4) |  % c. 11
  fis'8(\> dis'8 e'8 g'8 fis'2)\! |  % c. 12
  r8 fis8(\p b8 d'8 fis'4. e'8) |  % c. 13
  d'4( g8 b8 e'4. d'8) |  % c. 14
  cis'4(\< e'8 g'8 f'4. e'8) |  % c. 15
  dis'4( fis'8 a'8 g'4 e'4)\! |  % c. 16
  fis'2\mf ~ fis'8(\> e'8 d'8 cis'8) |  % c. 17
  b4( a8 fis8 g4 b4)\! |  % c. 18
  ais4(\pp cis'8 e'8 d'4 b4\fermata) |  % c. 19
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  \tuplet 3/2 4 { e,8\sustainOn b, e g e b, e, b, e g e b, } |  % c. 1
  \tuplet 3/2 4 { fis,8 c dis a dis c g, c e b e c } |  % c. 2
  \tuplet 3/2 4 { dis,8 a, b, fis b, a, e, b, e g e b, } |  % c. 3
  \tuplet 3/2 4 { b,8 dis fis g, cis e b, dis fis b fis dis } |  % c. 4
  \tuplet 3/2 4 { g,8 d f b f d fis, cis e ais e cis } |  % c. 5
  \tuplet 3/2 4 { b,8 fis b d' b fis b, f aes d' aes f } |  % c. 6
  \tuplet 3/2 4 { fis,8 b dis' e, g b ais, e fis cis' fis e } |  % c. 7
  \tuplet 3/2 4 { b,8 dis fis a, c e g, b, d fis, a c } |  % c. 8
  \tuplet 3/2 4 { e,8 b, e g b g e, b, e g e b, } |  % c. 9
  \tuplet 3/2 4 { fis,8 dis a b a dis fis, dis a b a fis } |  % c. 10
  \tuplet 3/2 4 { fis,8 dis a b a dis e, g b e' b g } |  % c. 11
  \tuplet 3/2 4 { b,8 fis dis' b, e g b, dis fis b fis dis } |  % c. 12
  \tuplet 3/2 4 { b,8 fis b d' b fis b, e g c' g e } |  % c. 13
  \tuplet 3/2 4 { g,8 d g b g d c, g, c e c g, } |  % c. 14
  \tuplet 3/2 4 { cis8 e g a g e d, a, d f d a, } |  % c. 15
  \tuplet 3/2 4 { dis,8 a c fis c a e, b, e g e b, } |  % c. 16
  \tuplet 3/2 4 { fis,8 b, d fis d b, fis, b, d fis d b, } |  % c. 17
  \tuplet 3/2 4 { b,8 fis a dis' a fis e, b, e g e b, } |  % c. 18
  \tuplet 3/2 4 { fis,8 cis e ais e cis fis, b, d } fis,4\fermata |  % c. 19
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
