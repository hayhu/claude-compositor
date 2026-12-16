\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Potencial B"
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
  a4.( b8 c'4) |                                            % c. 1
  a4.( b8 c'4) |                                            % c. 2
  a4.( b8 c'4) |                                            % c. 3
  b2.) |                                                    % c. 4
  d'4.( e'8 f'4) |                                          % c. 5
  a'2( g'4) |                                               % c. 6
  c'4.( d'8 e'4) |                                          % c. 7
  g'2( f'4) |                                               % c. 8
  c'4.( d'8 e'4) |                                          % c. 9
  g'2( f'4) |                                               % c. 10
  e'4.( f'8 g'4) |                                          % c. 11
  c''2.) |                                                  % c. 12
}

pianoDerP = \fixed c' {
   
  r4 <c e>4 q4 |                                            % c. 1
  r4 <e a>4 q4 |                                            % c. 2
  r4 <d f>4 q4 |                                            % c. 3
  r4 <e gis>4 q4 |                                          % c. 4
  r4 <d f a>4 q4 |                                          % c. 5
  r4 <e g a>4 q4 |                                          % c. 6
  r4 <e a>4 q4 |                                            % c. 7
  r4 <d e gis>4 q4 |                                        % c. 8
  r4 <e g>4 q4 |                                            % c. 9
  r4 <d g>4 q4 |                                            % c. 10
  r4 <e g>4 q4 |                                            % c. 11
  r4 <c f a>4 q4 |                                          % c. 12
}

pianoIzqP = \fixed c {
   
  a,4 r4 r4 |                                               % c. 1
  c4 r4 r4 |                                                % c. 2
  d4 r4 r4 |                                                % c. 3
  e,4 r4 r4 |                                               % c. 4
  d4 r4 r4 |                                                % c. 5
  cis4 r4 r4 |                                              % c. 6
  c4 r4 r4 |                                                % c. 7
  b,4 r4 r4 |                                               % c. 8
  c4 r4 r4 |                                                % c. 9
  b,4 r4 r4 |                                               % c. 10
  c4 r4 r4 |                                                % c. 11
  f,4 r4 r4 |                                               % c. 12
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
