\version "2.24.0"

\header {
  title = "Romanza (music.build)"
}

\score {
  <<
    \new ChordNames {
      \chordmode {
        d:m1 | d:m1 | d:m1 | g:m1 | a:71 | d:m1 | bes1 | g:m1 | a:71 | a1 | d:m1 | g:m1 | c:71 | f1 | bes1 | e:m7.5-1 | a:71 | d:m1 | f1 | c:71 | d:m1 | c1 | f1 | g:m1 | c:71 | f1 | bes1 | e:m7.5-1 | a:71 | a:71 | d:m1 | g:m1 | a:71 | d:m1 | bes1 | g:m1 | e:m7.5-1 | bes1 | g:m1 | d:m1 | d:m1 | d:m1
      }
    }
    \new Staff \with { instrumentName = "cello" } {
      \clef treble
      \key d \minor
      \time 6/8
      \tempo 4 = 75
      r2. | r2. | a4. f'4 e'8 | d'4 c'8 bes4 a8 | bes4 a8 g8 f8 e8 | f4 d8 a4. | d'4. bes'4 a'8 | g'4 f'8 ees'4 d'8 | cis'4 e'8 a'4 g'8 | f'4 d'8 e'4. | a4. f'4 e'8 | d'4 c'8 bes4 d'8 | e'4 g'8 bes'4 g'8 | a'4. f'4 c'8 | f'4 bes'8 d''4 c''8 | bes'4 g'8 e'4 cis'8 | d'4 a'8 g'4 e'8 | d'4.~ d'4 r8 | c'8 f'8 a'8 c''4. | bes'4 a'8 g'4. | f'8 a'8 d''8 c''4 a'8 | g'4.~ g'4 r8 | c'8 f'8 a'8 c''4 bes'8 | bes'4 a'8 g'4 d'8 | e'4 g'8 bes'4 a'8 | a'4.~ a'4 r8 | d'8 f'8 bes'8 d''4 c''8 | bes'4 g'8 e'4. | cis'4 e'8 g'4 bes'8 | a'4 e'8 cis'4 a8 | f4. d'4 c'8 | bes4 a8 g4. | e4 cis8 a,4. | d4 f8 a8 d'8 f'8 | f'4 bes'8 d''4 c''8 | bes'4 d''8 f''4 e''8 | d''4 bes'8 g'8 e'8 cis'8 | d'4.~ d'4 f'8 | bes'4 a'8 g'4 e'8 | \tempo "rit." 4 = 75 d'4.~ d'4 r8 | \tempo 4 = 71 a4. f4 e8 | \tempo 4 = 60 d4.~ d4. |
    }
    \new Staff \with { instrumentName = "piano_der" } {
      \clef treble
      \key d \minor
      \time 6/8
      \tempo 4 = 75
      r2. | r4 a'8 f''4 e''8 | d''4. r4. | r2. | r2. | r4. f''4 e''8 | d''4. r4. | r2. | r2. | r4. e''4 g''8 | f''4. <d'' f''>4. | r4. <bes' d''>4. | r4. <c'' e''>4. | r4. <a' c''>4. | r4. <f'' bes''>4. | r4. <e'' g''>4. | r4. <cis'' g''>4. | r4 a'8 f''4 e''8 | f''4. r4. | r2. | r2. | r4. c''8 e''8 g''8 | a''4. r4. | r4. <d'' g''>4. | r4. <c'' e''>4. | r4. f''8 g''8 a''8 | bes''4. r4. | r4. <bes' d''>4. | r4. <e'' g'' bes''>4. | r2. | a'4. f''4 e''8 | d''4 c''8 bes'4 a'8 | bes'4 a'8 g'8 f'8 e'8 | f'4 d'8 a'4. | r8 <d' f'>8 <d' f'>8 r8 <d' f'>8 <d' f'>8 | r8 <bes d' g'>8 <bes d' g'>8 r8 <bes d' g'>8 <bes d' g'>8 | r8 <g bes d'>8 <g bes d'>8 r8 <g cis' e'>8 <g cis' e'>8 | r8 <f' bes'>8 <f' bes'>8 r8 <f' bes'>8 <f' bes'>8 | r8 <d' g'>8 <d' g'>8 r8 <cis' e'>8 <cis' g'>8 | r4. f''4 e''8 | d''4. r4. | <d' f' a'>2. |
    }
    \new Staff \with { instrumentName = "piano_izq" } {
      \clef bass
      \key d \minor
      \time 6/8
      \tempo 4 = 75
      d,8 a,8 d8 f8 d8 a,8 | d,8 a,8 d8 f8 d8 a,8 | d,8 a,8 d8 f8 d8 a,8 | bes,,8 g,8 d8 g8 d8 g,8 | a,,8 e,8 g,8 cis8 g,8 e,8 | d,8 a,8 d8 f8 a8 f8 | bes,,8 f,8 bes,8 d8 bes,8 f,8 | g,,8 d,8 g,8 bes,8 g,8 d,8 | a,,8 e,8 g,8 cis8 g,8 e,8 | a,,8 e,8 a,8 cis8 a,8 e,8 | d,8 a,8 d8 f8 d8 a,8 | bes,,8 g,8 d8 g8 d8 g,8 | c,8 g,8 bes,8 e8 bes,8 g,8 | f,8 c8 f8 a8 f8 c8 | bes,,8 f,8 bes,8 d8 bes,8 f,8 | e,8 bes,8 g8 a,8 cis8 g8 | a,8 d8 f8 a,8 cis8 g8 | d,8 a,8 f8 d4. | f,8 c8 a8 c'8 a8 c8 | e,8 c8 g8 bes8 g8 c8 | d,8 a,8 f8 a8 f8 a,8 | c,8 g,8 e8 g8 e8 g,8 | a,8 c8 f8 c'8 f8 c8 | g,8 d8 bes8 d'8 bes8 d8 | c,8 g,8 e8 bes8 e8 g,8 | f,8 c8 a8 f8 c8 a,8 | bes,,8 f,8 d8 f8 d8 f,8 | e,8 bes,8 d8 g8 d8 bes,8 | a,,8 e,8 g,8 cis8 g,8 e,8 | a,,8 e,8 a,8 cis8 e8 g8 | d,8 a,8 d8 f8 d8 a,8 | bes,,8 g,8 d8 g8 d8 g,8 | a,,4. e,4. | d,2. | bes,,4. f,4. | g,,4. d,4. | e,4. a,,4. | bes,,4. f,4. | g,,4. a,,4. | d,8 a,8 d8 f8 d8 a,8 | d,8 a,8 f8 a,8 f8 a,8 | <d,, d,>2. |
    }
  >>
  \layout {}
  \midi {}
}
