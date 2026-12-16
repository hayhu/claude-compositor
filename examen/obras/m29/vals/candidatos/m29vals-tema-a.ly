\version "2.24.4"
\include "compositor.ly"

\header { title = "Tema A" tagline = ##f }
\paper { #(set-paper-size "a4") }

global = { \key a \minor \time 3/4 }

marcas = {
  \tempo "Tempo di valse" 4 = 144
  s2.*16 |                        % c. 1
  \bar "|."
}

violin = \fixed c' {
  \global
  e'4.\p( f'8 e'4 |               % c. 1
  b4 c'4 d'4~ |                   % c. 2
  d'4. e'8 d'4 |                  % c. 3
  a4 b4 c'4~) |                   % c. 4
  c'4( b8 c' d' e' |              % c. 5
  fis'4. e'8 a'4 |                % c. 6
  gis'8 a' gis' fis' e'4 |        % c. 7
  gis2) r4 |                      % c. 8
  e'4.( f'8 e'4 |                 % c. 9
  b4 c'4 d'4~ |                   % c. 10
  d'4. e'8 d'4 |                  % c. 11
  a4 b4 c'4~) |                   % c. 12
  c'4\<( d'8 e' f' g' |           % c. 13
  a'4.\! g'8 f'4 |                % c. 14
  e'4\> d'4 b4 |                  % c. 15
  c'2)\! r4 |                     % c. 16
}

pianoDer = \fixed c' {
  \clef treble \global
  e2. |                           % c. 1
  d2. |                           % c. 2
  d2. |                           % c. 3
  c2. |                           % c. 4
  c2. |                           % c. 5
  c2. |                           % c. 6
  e2. |                           % c. 7
  e2. |                           % c. 8
  e2. |                           % c. 9
  d2. |                           % c. 10
  d2. |                           % c. 11
  c2. |                           % c. 12
  c2. |                           % c. 13
  f2. |                           % c. 14
  d2. |                           % c. 15
  c2. |                           % c. 16
}

pianoIzq = \fixed c {
  \clef bass \global
  a,4 <e a c'>4 <c e a>4 |        % c. 1
  gis,4 <e b d'>4 <d e b>4 |      % c. 2
  b,4 <e gis d'>4 <d e gis>4 |    % c. 3
  a,4 <e a c'>4 <c e a>4 |        % c. 4
  d4 <f a c'>4 <f a>4 |           % c. 5
  dis4 <fis a c'>4 <fis a>4 |     % c. 6
  e4 <gis b d'>4 <gis b>4 |       % c. 7
  e,4 <e gis b>4 r4 |             % c. 8
  a,4 <e a c'>4 <c e a>4 |        % c. 9
  gis,4 <e b d'>4 <d e b>4 |      % c. 10
  e,4 <e gis d'>4 <d e gis>4 |    % c. 11
  a,4 <e a c'>4 <c e a>4 |        % c. 12
  f,4 <f a c'>4 <c f a>4 |        % c. 13
  d4 <f a d'>4 <f a>4 |           % c. 14
  e,4 <e gis d'>4 <d e gis>4 |    % c. 15
  a,4 <e a c'>4 r4 |              % c. 16
}

pianoDin = { s2.\p s2.*15 }
pianoPedal = { s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff s4\sustainOn s2\sustainOff }

partitura = <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" <<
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
