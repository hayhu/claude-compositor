\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema B"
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
  d'4(\p e') |  % c. 1 (anacrusa)
  fis'4-. fis'-. a'( g') |  % c. 1
  fis'2 e'4( d') |  % c. 2
  c'4-. d'-. e'( c') |  % c. 3
  d'2 d'4( e') |  % c. 4
  fis'4-. fis'-. a'( g') |  % c. 5
  fis'2 b'4( a') |  % c. 6
  g'4( fis') e'( cis') |  % c. 7
  d'2 r2 |  % c. 8
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r2 |  % c. 1 (anacrusa)
  <a d'>2 <a cis'>2 |  % c. 1
  <a d'>2 <g b>2 |  % c. 2
  <e g>2 <e g>2 |  % c. 3
  <fis a>2 <e g>2 |  % c. 4
  <a d'>2 <a cis'>2 |  % c. 5
  <a d'>2 <b d'>2 |  % c. 6
  <b d'>2 <g a>2 |  % c. 7
  <fis a>2 r2 |  % c. 8
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r2 |  % c. 1 (anacrusa)
  d4 e fis d |  % c. 1
  a,4 b, cis a, |  % c. 2
  c2 c4 a, |  % c. 3
  d2 a,2 |  % c. 4
  d4 e fis d |  % c. 5
  b,4 cis d b, |  % c. 6
  g,4 g a, a, |  % c. 7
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
