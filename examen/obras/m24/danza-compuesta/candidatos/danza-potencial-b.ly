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
  \key g \minor
  \time 6/8
}
marcas = {
  \tempo "Allegro" 4. = 112
  \mark \markup \box "Frag"
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  \bar "||"
  \mark \markup \box "Sec"
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  \bar "||"
  \mark \markup \box "Mayor"
  s2. |  % c. 9
  s2. |  % c. 10
  \bar "|."
}

violinFrag = \fixed c' {
  d8 d d d d'( c') |  % c. 1
  d8 d d d d'( c') |  % c. 2
  d8 d d'( c') d d' |  % c. 3
  d8 d' d d' d d' |  % c. 4
}

violinSec = \fixed c' {
  f8 f f f f'( es') |  % c. 5
  d'4( c'8) bes4( a8) |  % c. 6
  es8 es es es es'( d') |  % c. 7
  c'4( bes8) a4( g8) |  % c. 8
}

violinMayor = \fixed c' {
  \key bes \major
  d'8 d' d' d' d''( c'') |  % c. 9
  bes'4( a'8) g'4( f'8) |  % c. 10
}

violin = { \global \violinFrag \violinSec \violinMayor }

pianoDerFrag = \fixed c' {
  R2. |  % c. 1
  R2. |  % c. 2
  R2. |  % c. 3
  R2. |  % c. 4
}

pianoDerSec = \fixed c' {
  R2. |  % c. 5
  R2. |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
}

pianoDerMayor = \fixed c' {
  \key bes \major
  R2. |  % c. 9
  R2. |  % c. 10
}

pianoDer = { \clef treble \global \pianoDerFrag \pianoDerSec \pianoDerMayor }

pianoIzqFrag = \fixed c {
  g,4. g,4. |  % c. 1
  es,4. es,4. |  % c. 2
  c4. a,4. |  % c. 3
  d4. d,4. |  % c. 4
}

pianoIzqSec = \fixed c {
  bes,4. bes,4. |  % c. 5
  f4. f,4. |  % c. 6
  es,4. es,4. |  % c. 7
  d4. d,4. |  % c. 8
}

pianoIzqMayor = \fixed c {
  \key bes \major
  bes,4. bes,4. |  % c. 9
  f4. f,4. |  % c. 10
}

pianoIzq = { \clef bass \global \pianoIzqFrag \pianoIzqSec \pianoIzqMayor }

pianoDin = {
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
}

pianoPedal = {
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
