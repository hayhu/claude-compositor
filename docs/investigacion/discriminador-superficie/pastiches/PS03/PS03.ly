\version "2.24.4"
% Pieza PS03: rellena la melodía y el bajo, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas («melodia» y «bajo») ni la tonalidad, el compás o la anacrusa.

global = {
  \key f \major
  \time 6/8
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 56
  c'4\p a16( c'16) d'8.( c'16) bes8 |  % c. 1
  e'8.( d'16) c'8 c'16( a16) f8 a8 |  % c. 2
  a8( g16 a16 bes16 g16) f4 c'8 |  % c. 3
  f'8.( e'16) f'8 d'16( f'16 e'16 d'16 c'16 bes16) |  % c. 4
  e'8(\< g'16 e'16) c'8 g'8.( f'16) e'16( f'16) |  % c. 5
  a'4(\mf g'16 f'16) f'16( e'16 d'16 c'16 bes16 a16) |  % c. 6
  bes8(\> a8) c'8 d'8( b8) g8 |  % c. 7
  f'8( d'16 b16) g8\! c'16( d'16 e'16 g'16) f'8 |  % c. 8
  c'16(\p a16 bes16 c'16 d'16 e'16) f'8.( d'16) bes8 |  % c. 9
  e'8( g'16 e'16) c'8 c'16( a16 c'16 a16) f8 |  % c. 10
  a8( g16 a16 bes16 g16) f8 r8 c'8 |  % c. 11
  f'8( e'16 f'16) g'8 f'16( d'16 bes16 d'16 f'16 d'16) |  % c. 12
  c'16(\< e'16 g'16 e'16 c'16 e'16) d'8( c'8) a8 |  % c. 13
  f'4( e'16 d'16) c'16( bes16 a16 g16 f16 a16) |  % c. 14
  bes8(\> a8) c'8 b8.( d'16) g'8 |  % c. 15
  f'8( d'16 b16) d'16( b16) c'4.\! |  % c. 16
  \bar "|."
}

bajo = \fixed c {
  \clef bass \global
  f,4\p a,8 bes,4. |  % c. 1
  c4 a,8 f,4. |  % c. 2
  f,4 c8 a,4 c8 |  % c. 3
  f,4. bes,4 d8 |  % c. 4
  c4 e8 f4 c8 |  % c. 5
  f,4 a,8 c4 a,8 |  % c. 6
  f,4 c8 f4 d8 |  % c. 7
  f4 d8 c8 r8 c,8 |  % c. 8
  f,4. bes,4 r8 |  % c. 9
  c4. f,4 a,8 |  % c. 10
  f,4. a,4 c8 |  % c. 11
  f,4. bes,4 d8 |  % c. 12
  c4 e8 f4. |  % c. 13
  f,4 c8 a,4 f,8 |  % c. 14
  f,4. f4 d8 |  % c. 15
  f4 d8 c4. |  % c. 16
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
