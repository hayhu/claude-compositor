\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Potencial A"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}


marcas = {
  \tempo "Tempo di valse" 4 = 144
  s2.*12 |
  \bar "|."
}


violinP = \fixed c' {
  r4 e'4( f'4~ |                                            % c. 1
  f'4 e'4 f'4~ |                                            % c. 2
  f'4 e'4 f'4~ |                                            % c. 3
  f'4 e'2) |                                                % c. 4
  r4 a'4( bes'4~ |                                          % c. 5
  bes'4 a'2) |                                              % c. 6
  r4 g'4( a'4~ |                                            % c. 7
  a'4 g'2) |                                                % c. 8
  r4 g'4( a'4~ |                                            % c. 9
  a'4 g'2) |                                                % c. 10
  r4 f'4( g'4~ |                                            % c. 11
  g'4 e'2) |                                                % c. 12
}

pianoDerP = \fixed c' {
   
  r4 <c e a>4 q4 |                                          % c. 1
  r4 <c e a>4 q4 |                                          % c. 2
  r4 <d f a>4 q4 |                                          % c. 3
  r4 <e gis b>4 q4 |                                        % c. 4
  r4 <d f a>4 q4 |                                          % c. 5
  r4 <d f a>4 q4 |                                          % c. 6
  r4 <c e g>4 q4 |                                          % c. 7
  r4 <c e g>4 q4 |                                          % c. 8
  r4 <c e g>4 q4 |                                          % c. 9
  r4 <c e g>4 q4 |                                          % c. 10
  r4 <d f a>4 q4 |                                          % c. 11
  r4 <c e g>4 q4 |                                          % c. 12
}

pianoIzqP = \fixed c {
   
  a,4 r4 r4 |                                               % c. 1
  c4 r4 r4 |                                                % c. 2
  d4 r4 r4 |                                                % c. 3
  e,4 r4 r4 |                                               % c. 4
  d4 r4 r4 |                                                % c. 5
  f,4 r4 r4 |                                               % c. 6
  c4 r4 r4 |                                                % c. 7
  e4 r4 r4 |                                                % c. 8
  c4 r4 r4 |                                                % c. 9
  e4 r4 r4 |                                                % c. 10
  d4 r4 r4 |                                                % c. 11
  c4 r4 r4 |                                                % c. 12
}

violin = { \global \violinP }

pianoDer = { \clef treble \global \pianoDerP }

pianoIzq = { \clef bass \global \pianoIzqP }

pianoDin = {
  s2.\p s2.*11
}

pianoPedal = {
  \repeat unfold 12 { s4\sustainOn s4 s4\sustainOff }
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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
