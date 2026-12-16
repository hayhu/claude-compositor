\version "2.24.0"

\header {
  title = "Rondó (music.build)"
}

\score {
  <<
    \new ChordNames {
      \chordmode {
        a1 | a1 | e:71 | e:71 | a1 | d1 | e:71 | e1 | a1 | a1 | e:71 | e:71 | d1 | a1 | e:71 | a1 | e1 | e1 | b:71 | e1 | cis:m1 | fis:m1 | b:71 | e1 | e1 | b:71 | e1 | a1 | fis:71 | b:71 | e:71 | e:71 | a1 | a1 | e:71 | e:71 | a1 | d1 | e:71 | e1 | a1 | a1 | e:71 | e:71 | d1 | a1 | e:71 | a1
      }
    }
    \new Staff \with { instrumentName = "piano_der" } {
      \clef treble
      \key a \major
      \time 2/4
      \tempo 4 = 132
      <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <e' a'>8 r8 <e' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <d' fis' a'>8 r8 <d' fis' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <b e' gis'>8 r8 gis'16 a'16 b'16 cis''16 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <e' a'>8 r8 <e' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' fis' a'>8 r8 <d' fis' a'>8 r8 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <d' e' gis' b'>8 r8 <d' e' gis' b'>8 r8 | <cis' e' a'>8 r8 r4 | r8 <gis b e'>8 r8 <gis b e'>8 | r8 <b e'>8 r8 <b e'>8 | r8 <b dis' fis'>8 r8 <b dis' fis'>8 | r8 <b e'>8 r8 <b e'>8 | r8 <cis' e' gis'>8 r8 <cis' e' gis'>8 | r8 <cis' fis' a'>8 r8 <cis' fis' a'>8 | r8 <dis' fis' a'>8 r8 <dis' fis' a'>8 | r8 <e' gis' b'>8 r4 | <e gis b>8 <e gis b>8 <e gis b>8 <e gis b>8 | <b dis' fis' a'>8 <b dis' fis' a'>8 <b dis' fis' a'>8 <b dis' fis' a'>8 | <e gis b>8 <e gis b>8 <e gis b>8 <e gis b>8 | <a cis' e'>8 <a cis' e'>8 <a cis' e'>8 <a cis' e'>8 | <fis ais cis' e'>8 <fis ais cis' e'>8 <fis ais cis' e'>8 <fis ais cis' e'>8 | <b dis' fis' a'>8 <b dis' fis' a'>8 <b dis' fis' a'>8 <b dis' fis' a'>8 | <e gis b d'>8 <e gis b d'>8 <e gis b d'>8 <e gis b d'>8 | <e gis b d'>8 <e gis b d'>8 <e gis b d'>8 <e gis b d'>8 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <e' a'>8 r8 <e' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <d' fis' a'>8 r8 <d' fis' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <b e' gis'>8 r8 gis'16 a'16 b'16 cis''16 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | <e' a'>8 r8 <e' a'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' e' gis'>8 r8 <d' e' gis'>8 r8 | <d' fis' a'>8 r8 <d' fis' a'>8 r8 | <cis' e' a'>8 r8 <cis' e' a'>8 r8 | \tempo "rit." 4 = 132 <d' e' gis' b'>8 r8 <d' e' gis' b'>8 r8 | \tempo 4 = 120 <cis' e' a'>8 r8 <e' a' cis''>8 r8 |
    }
    \new Staff \with { instrumentName = "violin" } {
      \clef treble
      \key a \major
      \time 2/4
      \tempo 4 = 132
      a'8-. cis''8-. e''8-. a''8-. | cis'''4-> b''16 a''16 gis''16 a''16 | b'8-. e''8-. gis''8-. b''8-. | d'''4-> cis'''16 b''16 a''16 b''16 | cis'''8-. a''8-. e''8-. cis''8-. | d''16 e''16 fis''16 gis''16 a''16 b''16 cis'''16 d'''16 | e'''4-> d'''16 cis'''16 b''16 a''16 | b''8-. gis''8-. e''4 | a'8-. cis''8-. e''8-. a''8-. | cis'''4-> b''16 a''16 gis''16 a''16 | b'8-. e''8-. gis''8-. b''8-. | d'''4-> cis'''16 b''16 a''16 b''16 | d'''8-. a''8-. fis''8-. d''8-. | cis''16 d''16 e''16 fis''16 gis''16 a''16 b''16 cis'''16 | e'''8-. d'''8-. b''4 | a''8-. e''8-. a'8-. r8 | b'4-- e''4-- | gis''8. fis''16 e''4 | fis''4 a''4 | gis''2 | cis'''4 b''4 | a''8. gis''16 fis''4 | b'8 dis''8 fis''8 a''8 | gis''4 r4 | b'16 gis''16 e''16 gis''16 b'16 gis''16 e''16 gis''16 | b'16 a''16 fis''16 a''16 b'16 a''16 fis''16 a''16 | b'16 gis''16 e''16 gis''16 b'16 b''16 gis''16 b''16 | cis''16 a''16 e''16 a''16 cis''16 a''16 e''16 a''16 | cis''16 ais''16 fis''16 ais''16 e''16 ais''16 fis''16 ais''16 | dis''16 b''16 fis''16 b''16 a''16 b''16 fis''16 b''16 | e''16 fis''16 gis''16 a''16 b''16 cis'''16 d'''16 e'''16 | d'''16 b''16 gis''16 e''16 d''16 b'16 gis'16 e'16 | a'8-. cis''8-. e''8-. a''8-. | cis'''4-> b''16 a''16 gis''16 a''16 | b'8-. e''8-. gis''8-. b''8-. | d'''4-> cis'''16 b''16 a''16 b''16 | cis'''8-. a''8-. e''8-. cis''8-. | d''16 e''16 fis''16 gis''16 a''16 b''16 cis'''16 d'''16 | e'''4-> d'''16 cis'''16 b''16 a''16 | b''8-. gis''8-. e''4 | a'8-. cis''8-. e''8-. a''8-. | cis'''4-> b''16 a''16 gis''16 a''16 | b'8-. e''8-. gis''8-. b''8-. | d'''4-> cis'''16 b''16 a''16 b''16 | d''16 fis''16 a''16 d'''16 fis'''8-. d'''8-. | e'''16 cis'''16 a''16 e''16 cis''16 e''16 a''16 cis'''16 | gis''16 a''16 b''16 cis'''16 d'''16 e'''16 fis'''16 gis'''16 | a'''8-> r8 <e' cis'' a''>8 r8 |
    }
    \new Staff \with { instrumentName = "piano_izq" } {
      \clef bass
      \key a \major
      \time 2/4
      \tempo 4 = 132
      a,8 e8 cis8 e8 | cis8 a8 e8 a8 | b,8 gis8 d8 gis8 | gis,8 e8 d8 e8 | a,8 e8 cis8 e8 | fis,8 d8 a,8 d8 | e,8 d8 b,8 d8 | e,8-. r8 r4 | a,8 e8 cis8 e8 | cis8 a8 e8 a8 | b,8 gis8 d8 gis8 | gis,8 e8 d8 e8 | d8 a8 fis8 a8 | e,8 cis8 a,8 cis8 | e,8 d8 b,8 d8 | a,8-. e,8-. a,,8-. r8 | e,2 | gis,2 | a,2 | gis,2 | cis2 | fis,2 | b,2 | e,4 r4 | e,4 a,4 | b,4 dis,4 | e,4 gis,4 | a,4 e,4 | fis,4 a,4 | b,4 dis,4 | e,4 gis,4 | b,4 gis,4 | a,8 e8 cis8 e8 | cis8 a8 e8 a8 | b,8 gis8 d8 gis8 | gis,8 e8 d8 e8 | a,8 e8 cis8 e8 | fis,8 d8 a,8 d8 | e,8 d8 b,8 d8 | e,8-. r8 r4 | a,8 e8 cis8 e8 | cis8 a8 e8 a8 | b,8 gis8 d8 gis8 | gis,8 e8 d8 e8 | d8 a8 fis8 a8 | e,8 cis8 a,8 cis8 | e,8 d8 b,8 d8 | <a,, a,>8 r8 <a,, a,>8 r8 |
    }
  >>
  \layout {}
  \midi {}
}
