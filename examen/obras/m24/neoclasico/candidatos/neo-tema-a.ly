\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tema A"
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
  a4-.\p b-. |  % c. 1 (anacrusa)
  d'4-. a-. fis'-. d'-. |  % c. 1
  g'2 fis'4( e') |  % c. 2
  d'4-. bes( a) d'-. |  % c. 3
  e'2 a4( b) |  % c. 4
  d'4-. a-. fis'-. d'-. |  % c. 5
  g'2 b'4( a') |  % c. 6
  g'4-. e'-. cis'-. e'-. |  % c. 7
  d'2 r2 |  % c. 8
}

violin = { \global \violinA }

pianoDerA = \fixed c' {
  r2 |  % c. 1 (anacrusa)
  <fis a>2 <a d'>2 |  % c. 1
  <b d'>2 <cis' e>2 |  % c. 2
  <d f>2 <e g>2 |  % c. 3
  <cis g>2 <e g>2 |  % c. 4
  <fis a>2 <a d'>2 |  % c. 5
  <b d'>2 <b d'>2 |  % c. 6
  <g b>2 <g a>2 |  % c. 7
  <fis a>2 r2 |  % c. 8
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  r2 |  % c. 1 (anacrusa)
  d2 fis2 |  % c. 1
  g2 a2 |  % c. 2
  bes,2 e2 |  % c. 3
  a,2 cis2 |  % c. 4
  d2 fis2 |  % c. 5
  g2 g,2 |  % c. 6
  e2 a,2 |  % c. 7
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
