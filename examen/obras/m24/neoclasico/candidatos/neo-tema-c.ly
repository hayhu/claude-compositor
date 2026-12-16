\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema C"
  subtitle = "para violín y piano"
  composer = ""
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
  \bar "|."
}

violinA = \fixed c' {
  a4(\p d') |  % c. 1 (anacrusa)
  fis'4-. d'-. a'2 |  % c. 1
  gis'4( a') e'4-. a-. |  % c. 2
  b4-. g'-. fis'( e') |  % c. 3
  e'2 a4( d') |  % c. 4
  fis'4-. d'-. a'2 |  % c. 5
  bes'4( a') f'2 |  % c. 6
  e'4( g') cis'( e') |  % c. 7
  d'2 r2 |  % c. 8
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r2 |  % c. 1 (anacrusa)
  <a d'>2 <a d'>2 |  % c. 1
  <b d'>2 <g cis'>2 |  % c. 2
  <d g>2 <e g>2 |  % c. 3
  <e g>2 <cis e>2 |  % c. 4
  <a d'>2 <a d'>2 |  % c. 5
  <d' f'>2 <a d'>2 |  % c. 6
  <g bes>2 <g a>2 |  % c. 7
  <fis a>2 r2 |  % c. 8
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r2 |  % c. 1 (anacrusa)
  d4 fis a fis |  % c. 1
  e2 a,2 |  % c. 2
  g2 e2 |  % c. 3
  a,2 a2 |  % c. 4
  d4 fis a fis |  % c. 5
  d2 d2 |  % c. 6
  a,2 a,2 |  % c. 7
  d2 r2 |  % c. 8
}

pianoIzq = { \clef bass \global \pianoIzqA }

pianoDin = {
  s2 |  % c. 1 (anacrusa)
  s1 |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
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
