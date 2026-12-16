\version "2.24.4"
% Pieza AC28. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key bes \major
  \time 2/2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 80
  d'4 d'8 d'8 bes4 bes4 |  % c. 1
  a4 a8 a8 ees'2 |  % c. 2
  d'4 d'8 d'8 d'8 g16 r16 g4 |  % c. 3
  c'8 b16 c'16 b16 c'16 d'16 c'16 f2 |  % c. 4
  d''4 d''8 d''8 bes'4 bes'4 |  % c. 5
  a'4 a'8 a'8 ees''2 |  % c. 6
  d''4 d''8 d''8 g''4 g''4 |  % c. 7
  c''4. f''8 bes'2 |  % c. 8
  d'4 d'8 d'8 bes4 bes4 |  % c. 9
  a4 a8 a8 ees'2 |  % c. 10
  d'4 d'8 d'8 d'8 g16 r16 g4 |  % c. 11
  c'8 b16 c'16 b16 c'16 d'16 c'16 f2 |  % c. 12
  d''4 d''8 d''8 bes'4 bes'4 |  % c. 13
  a'4 a'8 a'8 ees''2 |  % c. 14
  d''4 d''8 d''8 g''4 g''4 |  % c. 15
  c''4. f''8 bes'2 |  % c. 16
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  f2 f2 |  % c. 1
  ees2 c'2 |  % c. 2
  bes2 f2 |  % c. 3
  ees2 c2 |  % c. 4
  r8 <d' f'>8 <d' f'>8 <d' f'>8 r8 <d' f'>8 <d' f'>8 <d' f'>8 |  % c. 5
  r8 <c' ees'>8 <c' ees'>8 <c' ees'>8 r8 <c' f' a'>8 <c' f' a'>8 <c' f' a'>8 |  % c. 6
  r8 <d' f' bes'>8 <d' f' bes'>8 <d' f' bes'>8 r8 <ees' g' bes'>8 <ees' g' bes'>8 <ees' g' bes'>8 |  % c. 7
  r8 <e' g' bes'>8 r8 <ees' f' a'>8 <d' f'>2 |  % c. 8
  f4 g4 f4 d4 |  % c. 9
  ees2 c'4 a4 |  % c. 10
  bes2 f2 |  % c. 11
  ees4 g4 c2 |  % c. 12
  <f' bes'>2 <d' f'>2 |  % c. 13
  <c' ees'>2 <c' f' a'>2 |  % c. 14
  <f' bes'>2 <ees' g' bes'>2 |  % c. 15
  <e' g' bes'>4 <ees' f' a'>4 <bes d' f'>2 |  % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  bes,8 f8 d'8 f8 bes,8 f8 d'8 f8 |  % c. 1
  f,8 c8 a8 c8 a,8 c8 f8 c8 |  % c. 2
  bes,8 f8 d'8 f8 b,8 d8 g8 d8 |  % c. 3
  c8 g8 c'8 g8 f,8 c8 a8 c8 |  % c. 4
  bes,,8 bes,8 f8 bes8 d'8 bes8 f8 bes,8 |  % c. 5
  f,8 c8 f8 a8 a,8 ees8 f8 c'8 |  % c. 6
  d8 f8 bes8 f8 ees8 g8 bes8 g8 |  % c. 7
  e8 bes8 f8 ees'8 <bes,, bes,>2 |  % c. 8
  \tuplet 3/2 { bes,8 f8 bes8 } \tuplet 3/2 { d'8 bes8 f8 } \tuplet 3/2 { bes,8 f8 bes8 } \tuplet 3/2 { d'8 bes8 f8 } |  % c. 9
  \tuplet 3/2 { f,8 c8 a8 } \tuplet 3/2 { ees'8 a8 c8 } \tuplet 3/2 { a,8 c8 f8 } \tuplet 3/2 { c'8 f8 c8 } |  % c. 10
  \tuplet 3/2 { bes,8 f8 bes8 } \tuplet 3/2 { d'8 bes8 f8 } \tuplet 3/2 { b,8 d8 g8 } \tuplet 3/2 { d'8 g8 d8 } |  % c. 11
  \tuplet 3/2 { c8 g8 c'8 } \tuplet 3/2 { ees'8 c'8 g8 } \tuplet 3/2 { f,8 c8 a8 } \tuplet 3/2 { ees'8 a8 c8 } |  % c. 12
  \tuplet 3/2 { bes,,8 f,8 bes,8 } \tuplet 3/2 { d8 f8 bes8 } \tuplet 3/2 { d'8 bes8 f8 } \tuplet 3/2 { d8 bes,8 f,8 } |  % c. 13
  \tuplet 3/2 { f,8 c8 f8 } \tuplet 3/2 { a8 c'8 a8 } \tuplet 3/2 { a,8 ees8 f8 } \tuplet 3/2 { c'8 f8 ees8 } |  % c. 14
  \tuplet 3/2 { d8 f8 bes8 } \tuplet 3/2 { d'8 bes8 f8 } \tuplet 3/2 { ees8 g8 bes8 } \tuplet 3/2 { ees'8 bes8 g8 } |  % c. 15
  \tuplet 3/2 { e8 g8 bes8 } \tuplet 3/2 { f8 a8 ees'8 } <bes,, bes,>2 |  % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
