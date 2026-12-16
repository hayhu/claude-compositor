\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Tema B"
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
  s2.*16 |
  \bar "|."
}


violinA = \fixed c' {
  a4.(\p b8 c'4) |                                          % c. 1
  e'2( d'4) |                                               % c. 2
  c'4.( d'8 e'4) |                                          % c. 3
  f'2( e'4) |                                               % c. 4
  d'8(\< e' f' g' a'4) |                                    % c. 5
  c''2(\! b'4) |                                            % c. 6
  a'4(\> gis'4 dis'4 |                                      % c. 7
  e'2.)\! |                                                 % c. 8
  a4.(\p b8 c'4) |                                          % c. 9
  e'2( d'4) |                                               % c. 10
  c'4.( d'8 e'4) |                                          % c. 11
  f'2( e'4) |                                               % c. 12
  d'8(\mf e' f' g' a'4) |                                   % c. 13
  d''2( c''4) |                                             % c. 14
  b'4( e'4 d'4 |                                            % c. 15
  c'2.) |                                                   % c. 16
}

pianoDerA = \fixed c' {
   
  r4 <c e>4 q4 |                                            % c. 1
  r4 <d e gis>4 q4 |                                        % c. 2
  r4 <e a>4 q4 |                                            % c. 3
  r4 <d f a>4 q4 |                                          % c. 4
  r4 <d f a>4 q4 |                                          % c. 5
  r4 <c e a>4 q4 |                                          % c. 6
  r4 <e gis b>4 q4 |                                        % c. 7
  r4 <e gis b>4 q4 |                                        % c. 8
  r4 <c e>4 q4 |                                            % c. 9
  r4 <d e gis>4 q4 |                                        % c. 10
  r4 <e a>4 q4 |                                            % c. 11
  r4 <d f a>4 q4 |                                          % c. 12
  r4 <d f a>4 q4 |                                          % c. 13
  r4 <d f a>4 q4 |                                          % c. 14
  r4 <e gis b>4 q4 |                                        % c. 15
  r4 <c e a>4 q4 |                                          % c. 16
}

pianoIzqA = \fixed c {
   
  a,4 r4 r4 |                                               % c. 1
  b,4 r4 r4 |                                               % c. 2
  c4 r4 r4 |                                                % c. 3
  d4 r4 r4 |                                                % c. 4
  b,4 r4 r4 |                                               % c. 5
  e,4 r4 r4 |                                               % c. 6
  e,4 r4 r4 |                                               % c. 7
  e,4 r4 r4 |                                               % c. 8
  a,4 r4 r4 |                                               % c. 9
  b,4 r4 r4 |                                               % c. 10
  c4 r4 r4 |                                                % c. 11
  d4 r4 r4 |                                                % c. 12
  b,4 r4 r4 |                                               % c. 13
  d4 r4 r4 |                                                % c. 14
  e4 r4 r4 |                                                % c. 15
  a,4 r4 r4 |                                               % c. 16
}

violin = { \global \violinA }

pianoDer = { \clef treble \global \pianoDerA }

pianoIzq = { \clef bass \global \pianoIzqA }

pianoDin = {
  s2.\p s2.*11 s2.\mf s2.*3
}

pianoPedal = {
  \repeat unfold 16 { s4\sustainOn s4 s4\sustainOff }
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
