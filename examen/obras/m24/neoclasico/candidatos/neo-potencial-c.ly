\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Potencial C"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
}
marcas = {
  \tempo "Allegretto" 4 = 104
  \mark \markup \box "F"
  s1 |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  \bar "||"
  \mark \markup \box "M"
  s1 |  % c. 7
  s1 |  % c. 8
  \bar "|."
}

violinF = \fixed c' {
  fis'4 d' a'2 |  % c. 1
  gis'4 a' e'2 |  % c. 2
  g'4 e' b'2 |  % c. 3
  ais'4 b' fis'2 |  % c. 4
  a'4 g' fis' e' |  % c. 5
  d'2 r2 |  % c. 6
}

violinM = \fixed c' {
  \key d \minor
  f'4 d' a'2 |  % c. 7
  cis'4 d' a2 |  % c. 8
}

violin = { \global \violinF \violinM }

pianoDerF = \fixed c' {
  R1 |  % c. 1
  R1 |  % c. 2
  R1 |  % c. 3
  R1 |  % c. 4
  R1 |  % c. 5
  R1 |  % c. 6
}

pianoDerM = \fixed c' {
  \key d \minor
  R1 |  % c. 7
  R1 |  % c. 8
}

pianoDer = { \clef treble \global \pianoDerF \pianoDerM }

pianoIzqF = \fixed c {
  d4 fis a fis |  % c. 1
  e2 a,2 |  % c. 2
  e4 g b g |  % c. 3
  fis2 b,2 |  % c. 4
  a2 a,2 |  % c. 5
  d2 r2 |  % c. 6
}

pianoIzqM = \fixed c {
  \key d \minor
  d4 f a f |  % c. 7
  a,2 d2 |  % c. 8
}

pianoIzq = { \clef bass \global \pianoIzqF \pianoIzqM }

pianoDin = {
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
