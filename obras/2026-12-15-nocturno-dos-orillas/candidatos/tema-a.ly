\version "2.24.4"
\include "compositor.ly"

%% candidato a

\header {
  title = "Tema"
  subtitle = ""
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key fis \minor
  \time 6/8
}
marcas = {
  \tempo "Lento cantabile" 4. = 52
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  \bar "|."
}

celloIntro = \fixed c {
  R2. |  % c. 1
  R2. |  % c. 2
}

celloA = \fixed c {
  \clef tenor cis''4.~\p cis''8 cis'8( d'8) |  % c. 3
  e'4( fis'8 a'4.) |  % c. 4
  b'4.~ b'8 b8( cis'8) |  % c. 5
  d'4( e'8 a'4.) |  % c. 6
  d''4.~ d''8 cis''8( b'8) |  % c. 7
  a'4( gis'8 fis'4 gis'8) |  % c. 8
  a'4.( gis'4.) |  % c. 9
  eis'4.~ eis'4 r8 |  % c. 10
  cis''4.~ cis''8 cis'8( d'8) |  % c. 11
  e'4( fis'8 a'4.) |  % c. 12
  b'4.~ b'8 b8( cis'8) |  % c. 13
  d'4( e'8 a'4.) |  % c. 14
  d''4.~ d''8 cis''8( b'8) |  % c. 15
  a'4.( g'4 fis'8) |  % c. 16
  eis'4( fis'8 gis'4.) |  % c. 17
  a'4.~ a'4 r8 |  % c. 18
}

cello = { \clef bass \global \celloIntro \celloA }

pianoDerIntro = \fixed c' {
  R2. |  % c. 1
  R2. |  % c. 2
}

pianoDerA = \fixed c' {
  R2. |  % c. 3
  R2. |  % c. 4
  R2. |  % c. 5
  R2. |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
  R2. |  % c. 9
  R2. |  % c. 10
  R2. |  % c. 11
  R2. |  % c. 12
  R2. |  % c. 13
  R2. |  % c. 14
  R2. |  % c. 15
  R2. |  % c. 16
  R2. |  % c. 17
  R2. |  % c. 18
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA }

pianoIzqIntro = \fixed c {
  fis,8 cis a fis,8 cis a |  % c. 1
  fis,8 cis a fis,8 d b |  % c. 2
}

pianoIzqA = \fixed c {
  fis,8 cis a fis,8 cis a |  % c. 3
  fis,8 cis a e,8 cis a |  % c. 4
  d,8 a, fis d,8 b, fis |  % c. 5
  a,8 cis a a,8 e cis' |  % c. 6
  b,8 fis d' b,8 fis d' |  % c. 7
  b,8 d gis b,8 fis gis |  % c. 8
  cis,8 fis a cis,8 eis gis |  % c. 9
  cis,8 gis, cis cis,8 gis, eis |  % c. 10
  fis,8 cis a fis,8 cis a |  % c. 11
  fis,8 cis a e,8 cis a |  % c. 12
  d,8 a, fis d,8 b, fis |  % c. 13
  a,8 cis a a,8 e cis' |  % c. 14
  b,8 fis d' b,8 fis d' |  % c. 15
  d8 fis b d8 g b |  % c. 16
  cis8 gis b cis8 eis gis |  % c. 17
  fis,8 cis a fis,8 cis a |  % c. 18
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA }

pianoDin = {
  s2.\mp |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
}

pianoPedal = {
  s2.\sustainOn |  % c. 1
  s2.\sustainOff\sustainOn |  % c. 2
  s2.\sustainOff\sustainOn |  % c. 3
  s2.\sustainOff\sustainOn |  % c. 4
  s2.\sustainOff\sustainOn |  % c. 5
  s2.\sustainOff\sustainOn |  % c. 6
  s2.\sustainOff\sustainOn |  % c. 7
  s2.\sustainOff\sustainOn |  % c. 8
  s2.\sustainOff\sustainOn |  % c. 9
  s2.\sustainOff\sustainOn |  % c. 10
  s2.\sustainOff\sustainOn |  % c. 11
  s2.\sustainOff\sustainOn |  % c. 12
  s2.\sustainOff\sustainOn |  % c. 13
  s2.\sustainOff\sustainOn |  % c. 14
  s2.\sustainOff\sustainOn |  % c. 15
  s2.\sustainOff\sustainOn |  % c. 16
  s2.\sustainOff\sustainOn |  % c. 17
  s2.\sustainOff\sustainOn |  % c. 18
}

partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
