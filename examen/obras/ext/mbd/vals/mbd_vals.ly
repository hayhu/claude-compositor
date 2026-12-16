\version "2.24.0"

\header {
  title = "Vals (music.build)"
}

\score {
  <<
    \new ChordNames {
      \chordmode {
        a:m1 | e:71 | g:71 | c1 | f1 | d:m1 | e:71 | e:71 | a:m1 | e:71 | g:71 | c1 | d:m1 | a:m1 | e:71 | a:m1 | c1 | a:m1 | d:m71 | g:71 | e:m1 | a:71 | d:71 | g1 | c1 | a:m1 | d:m71 | g:71 | f1 | f:m1 | g:71 | c1 | a:m1 | e:71 | g:71 | c1 | f1 | d:m1 | e:71 | f1 | d:m1 | a:m1 | e:71 | a:m1 | a:m1 | e:71 | a:m1 | a:m1
      }
    }
    \new Staff \with { instrumentName = "violin" } {
      \clef treble
      \key a \minor
      \time 3/4
      \tempo 4 = 144
      e''2 a''4 | gis''2 f''4 | d''2 g''4 | f''2 e''4 | c'''4. b''8 a''4 | f''2 d''4 | c''2 b'4 | e''2 r4 | e''2 a''4 | gis''2 f''4 | d''2 g''4 | f''2 e''4 | f''4 a''4 d'''4 | c'''4 b''4 a''4 | gis''4 b''4 e''4 | a''2 r4 | g'4 e''2 | d''4 c''2 | a'4 f''2 | e''4 d''2 | b'4 g''2 | g''4 f''4 e''4 | fis''4 a''4 c'''4 | b''2 r4 | g'4 e''2 | d''4 c''2 | a'4 f''2 | e''4 d''2 | a''2 g''4~ | g''4 f''2 | e''4 d''4 b'4 | c''2 e''4 | e'''2 a'''4 | gis'''2 f'''4 | d'''2 g'''4 | f'''2 e'''4 | c'''4. b''8 a''4 | f''2 d''4 | e''4 gis''4 b''4 | c'''2 a''4 | f''4 a''4 d'''4 | c'''4 b''4 a''4 | gis''4 b''4 e''4 | a''2. | \tempo "rit." 4 = 144 e''2. | \tempo 4 = 140 d''2 b'4 | \tempo 4 = 130 c''2 b'4 | \tempo 4 = 112 a'4 r4 r4 |
    }
    \new Staff \with { instrumentName = "piano_der" } {
      \clef treble
      \key a \minor
      \time 3/4
      \tempo 4 = 144
      r4 <a c' e'>4 <a c' e'>4 | r4 <gis b d' e'>4 <gis b d' e'>4 | r4 <g b d' f'>4 <g b d' f'>4 | r4 <g c' e'>4 <g c' e'>4 | r4 <a c' f'>4 <a c' f'>4 | r4 <a d' f'>4 <a d' f'>4 | r4 <gis b d' e'>4 <gis b d' e'>4 | r4 <gis b d' e'>4 <gis b d' e'>4 | r4 <a c' e'>4 <a c' e'>4 | r4 <gis b d' e'>4 <gis b d' e'>4 | r4 <g b d' f'>4 <g b d' f'>4 | r4 <g c' e'>4 <g c' e'>4 | r4 <a d' f'>4 <a d' f'>4 | r4 <a c' e'>4 <a c' e'>4 | r4 <gis b d' e'>4 <gis b d' e'>4 | r4 <a c' e'>4 r4 | r2. | r2. | r2. | r2. | r2. | r2. | r2. | r2. | e'4 c''2 | b'4 a'2 | f'4 d''2 | c''4 b'2 | r2 <c'' f''>4 | r2 <aes' c''>4 | r2 <f' g' b'>4 | r2. | e''2 a''4 | gis''2 f''4 | d''2 g''4 | f''2 e''4 | c''4. b'8 a'4 | f'2 d'4 | e'4 gis'4 b'4 | c''2 a'4 | r4 <a' d''>4 <a' d''>4 | r4 <a' c''>4 <a' c''>4 | r4 <gis' b' d''>4 <gis' b' d''>4 | <a' c'' e''>4 r4 r4 | e'2 a'4 | gis'2 f'4 | <c' e'>2. | <a c' e'>4 r4 r4 |
    }
    \new Staff \with { instrumentName = "piano_izq" } {
      \clef bass
      \key a \minor
      \time 3/4
      \tempo 4 = 144
      a,2. | gis,2. | g,2. | c2 a,4 | f,2. | d,2. | e,2. | e,2 gis,4 | a,2. | gis,2. | g,2. | c2 cis4 | d2. | e,2. | e,2. | a,,4 r4 r4 | c4 <g c' e'>4 <g c' e'>4 | a,4 <a c' e'>4 <a c' e'>4 | d4 <a c' f'>4 <a c' f'>4 | g,4 <g b f'>4 <g b f'>4 | e,4 <g b e'>4 <g b e'>4 | a,4 <g cis' e'>4 <g cis' e'>4 | d4 <fis a c'>4 <fis a c'>4 | g,4 <g b d'>4 b,4 | c4 <g c' e'>4 <g c' e'>4 | a,4 <a c' e'>4 <a c' e'>4 | d4 <a c' f'>4 <a c' f'>4 | g,4 <g b f'>4 <g b f'>4 | f,4 <a c' f'>4 <a c' f'>4 | f,4 <aes c' f'>4 <aes c' f'>4 | g,4 <g b d' f'>4 <g b d' f'>4 | c4 <g c' e'>4 <gis b e'>4 | a,4 <a c' e'>4 <a c' e'>4 | gis,4 <b d' e'>4 <b d' e'>4 | g,4 <b d' f'>4 <b d' f'>4 | c4 <g c' e'>4 <g c' e'>4 | f,4 <a c'>4 <a c'>4 | d,4 <a d'>4 <a d'>4 | e,4 <gis d'>4 <gis d'>4 | f,4 <a c'>4 <a c'>4 | d4 <a f'>4 <a f'>4 | e,4 <a c'>4 <a c'>4 | e,4 <gis d'>4 <gis d'>4 | a,4 <a c' e'>4 r4 | a,2. | e,2. | a,2. | <a,, a,>4 r4 r4 |
    }
  >>
  \layout {}
  \midi {}
}
