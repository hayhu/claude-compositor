\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Gavota"
  subtitle = "para violín y piano"
  composer = "Claude (examen m24)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
  \partial 2
}
marcas = {
  \tempo "Allegretto" 4 = 104
  s2 |  % c. 1 (anacrusa)
  s1 |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
  s1 |  % c. 9
  s1 |  % c. 10
  s1 |  % c. 11
  s1 |  % c. 12
  s1 |  % c. 13
  s1 |  % c. 14
  s1 |  % c. 15
  s1 |  % c. 16
  \bar "||"
  s1 |  % c. 17
  s1 |  % c. 18
  s1 |  % c. 19
  s1 |  % c. 20
  s1 |  % c. 21
  s1 |  % c. 22
  s1 |  % c. 23
  s1 |  % c. 24
  \bar "||"
  s1 |  % c. 25
  s1 |  % c. 26
  \bar "||"
  s1 |  % c. 27
  s1 |  % c. 28
  s1 |  % c. 29
  s1 |  % c. 30
  s1 |  % c. 31
  s1 |  % c. 32
  s1 |  % c. 33
  s1 |  % c. 34
  \bar "|."
}

violinGavota = \fixed c' {
  a4-.\mf b-. |  % c. 1 (anacrusa)
  d'4-. a-. fis'-. d'-. |  % c. 1
  g'2 fis'4( e') |  % c. 2
  d'4-. bes( a) d'-. |  % c. 3
  e'2 a4( b) |  % c. 4
  d'4-. a-. fis'-. d'-. |  % c. 5
  g'2 b'4( a') |  % c. 6
  g'4-. fis'8( e') cis'4-. d'8( e') |  % c. 7
  d'2 a4-.\p b-. |  % c. 8
  d'4-. a-. fis'-. d'-. |  % c. 9
  g'2 fis'4( e') |  % c. 10
  d'4-. bes( a) d'-. |  % c. 11
  e'2 a4( b) |  % c. 12
  d'4-. a-. fis'-. d'-. |  % c. 13
  g'2 b'4( a') |  % c. 14
  g'4-. fis'8( e') es'4( des') |  % c. 15
  d'2 r2 |  % c. 16
}

violinMusette = \fixed c' {
  \key d \minor
  a4( d') e'( f') |  % c. 17
  g'2 f'4( e') |  % c. 18
  d'4( b) c'( a) |  % c. 19
  e'2( d'2) |  % c. 20
  <d a>2-- q2-- |  % c. 21
  <d a>2-- q2-- |  % c. 22
  <d a>2-- q2-- |  % c. 23
  <d a>2-- r2 |  % c. 24
}

violinRT = \fixed c' {
  \key d \major
  cis'4(\< e') a'( g') |  % c. 25
  fis'4( e')\! a4-.\mf b-. |  % c. 26
}

violinGavotac = \fixed c' {
  d'4-. a-. fis'-. d'-. |  % c. 27
  g'2 fis'4( e') |  % c. 28
  d'4-. bes( a) d'-. |  % c. 29
  e'2 a4( b) |  % c. 30
  d'4-.\< a-. fis'-. a'-. |  % c. 31
  g'8( a' b' cis'') d''2\f |  % c. 32
  g'4-.^\markup { \italic rit. } fis'8( e') bes'4(\> g') |  % c. 33
  <d' a'>2->\p r2 |  % c. 34
}

violin = { \global \violinGavota \violinMusette \violinRT \violinGavotac }

pianoDerGavota = \fixed c' {
  r2 |  % c. 1 (anacrusa)
  r4 <d fis>-. r <fis a>-. |  % c. 1
  r4 <b d'>-. r <a cis'>-. |  % c. 2
  r4 <d f>-. r <cis g>-. |  % c. 3
  r4 <cis e>-. r <e g>-. |  % c. 4
  r4 <d fis>-. r <fis a>-. |  % c. 5
  r4 <b d'>-. r <b d'>-. |  % c. 6
  r4 <g b>-. r <g a>-. |  % c. 7
  r4 <fis a>-. r2 |  % c. 8
  fis4( g fis g) |  % c. 9
  b4( cis' d' g) |  % c. 10
  f4( d cis b,) |  % c. 11
  cis4( b, cis d) |  % c. 12
  fis4( g fis g) |  % c. 13
  b4( a g cis') |  % c. 14
  d'2 <g bes>2 |  % c. 15
  fis2 r2 |  % c. 16
}

pianoDerMusette = \fixed c' {
  \key d \minor
  f4( e d c) |  % c. 17
  d4( e f g) |  % c. 18
  a4( g e f) |  % c. 19
  g4( f e d) |  % c. 20
  a4( d') e'( f') |  % c. 21
  g'2 a'4( g') |  % c. 22
  f'4( e') c'( e') |  % c. 23
  <f d'>2 r2 |  % c. 24
}

pianoDerRT = \fixed c' {
  \key d \major
  <e a>2 <e a>2 |  % c. 25
  <cis g>2 r2 |  % c. 26
}

pianoDerGavotac = \fixed c' {
  r4 <d fis>-. r <fis a>-. |  % c. 27
  r4 <b d'>-. r <e a>-. |  % c. 28
  r4 <d f>-. r <e a>-. |  % c. 29
  r4 <cis e>-. r <cis g>-. |  % c. 30
  r4 <d fis>-. r <fis a>-. |  % c. 31
  r4 <e' a'>-. r <b d'>-. |  % c. 32
  b4( d') <g bes des'>2 |  % c. 33
  <fis a d'>2-> r2 |  % c. 34
}

pianoDer = { \clef treble \global \pianoDerGavota \pianoDerMusette \pianoDerRT \pianoDerGavotac }

pianoIzqGavota = \fixed c {
  r2 |  % c. 1 (anacrusa)
  d1 |  % c. 1
  b,2 a,2 |  % c. 2
  bes,2 e2 |  % c. 3
  a,2 cis2 |  % c. 4
  d1 |  % c. 5
  b,2 g,2 |  % c. 6
  e2 a,2 |  % c. 7
  d2 r2 |  % c. 8
  d4 cis d b, |  % c. 9
  g,4 b, a, g, |  % c. 10
  bes,4 f e gis, |  % c. 11
  a,4 cis e a, |  % c. 12
  d4 cis d b, |  % c. 13
  g,4 fis, e, a, |  % c. 14
  b,2 es2 |  % c. 15
  d2 r2 |  % c. 16
}

pianoIzqMusette = \fixed c {
  \key d \minor
  <d, a,>1 |  % c. 17
  <d, a,>1 |  % c. 18
  <d, a,>1 |  % c. 19
  <d, a,>1 |  % c. 20
  d4( c b, a,) |  % c. 21
  g,4( a, b, cis) |  % c. 22
  d4( c a, a,) |  % c. 23
  d,2 r2 |  % c. 24
}

pianoIzqRT = \fixed c {
  \key d \major
  a,1 |  % c. 25
  a,2 r2 |  % c. 26
}

pianoIzqGavotac = \fixed c {
  d2 cis2 |  % c. 27
  b,2 cis2 |  % c. 28
  g,2 cis2 |  % c. 29
  a,2 a,2 |  % c. 30
  d4 cis b, fis, |  % c. 31
  e,4 a, b,2 |  % c. 32
  e2 es2 |  % c. 33
  <d, d>2-> r2 |  % c. 34
}

pianoIzq = { \clef bass \global \pianoIzqGavota \pianoIzqMusette \pianoIzqRT \pianoIzqGavotac }

pianoDin = {
  s2 |  % c. 1 (anacrusa)
  s1\mf |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
  s1\p |  % c. 9
  s1 |  % c. 10
  s1 |  % c. 11
  s1 |  % c. 12
  s1 |  % c. 13
  s1 |  % c. 14
  s1 |  % c. 15
  s1 |  % c. 16
  s1\p |  % c. 17
  s1 |  % c. 18
  s1 |  % c. 19
  s1 |  % c. 20
  s1 |  % c. 21
  s1 |  % c. 22
  s1 |  % c. 23
  s1 |  % c. 24
  s1 |  % c. 25
  s1 |  % c. 26
  s1\mf |  % c. 27
  s1 |  % c. 28
  s1 |  % c. 29
  s1 |  % c. 30
  s1 |  % c. 31
  s1 |  % c. 32
  s1 |  % c. 33
  s1 |  % c. 34
}

pianoPedal = {
  s2 |  % c. 1 (anacrusa)
  s1 |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
  s1 |  % c. 9
  s1 |  % c. 10
  s1 |  % c. 11
  s1 |  % c. 12
  s1 |  % c. 13
  s1 |  % c. 14
  s1 |  % c. 15
  s1 |  % c. 16
  s1 |  % c. 17
  s1 |  % c. 18
  s1 |  % c. 19
  s1 |  % c. 20
  s1 |  % c. 21
  s1 |  % c. 22
  s1 |  % c. 23
  s1 |  % c. 24
  s1 |  % c. 25
  s1 |  % c. 26
  s1 |  % c. 27
  s1 |  % c. 28
  s1 |  % c. 29
  s1 |  % c. 30
  s1 |  % c. 31
  s1 |  % c. 32
  s1 |  % c. 33
  s1 |  % c. 34
}

partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
