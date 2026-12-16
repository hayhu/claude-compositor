\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Potencial B"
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
  fis'4 fis' a' g' |  % c. 1
  g'4 g' b' a' |  % c. 2
  a'4 a' c'' b' |  % c. 3
  b'4 b' d'' c'' |  % c. 4
  a'2 g'4 fis' |  % c. 5
  e'2 r2 |  % c. 6
}

violinM = \fixed c' {
  \key d \minor
  f'4 f' a' g' |  % c. 7
  f'2 e'2 |  % c. 8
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
  d4 e fis d |  % c. 1
  e4 fis g e |  % c. 2
  fis4 g a fis |  % c. 3
  g4 a b g |  % c. 4
  a2 a,2 |  % c. 5
  a,2 r2 |  % c. 6
}

pianoIzqM = \fixed c {
  \key d \minor
  d4 e f d |  % c. 7
  a,2 a,2 |  % c. 8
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
