\version "2.24.4"
\include "compositor.ly"
\header { title = "climax x" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key a \major \time 2/4 }
marcas = { \tempo "Allegro" 4 = 132 s2*3 \tempoOculto 132 s2 s2*4 \bar "|." }
violin = \fixed c' { \global
  a16-.\mf a-. a8-. a'8-> gis'16( fis') |   % c. 1
  e'8-. cis'-. d'16(\< cis' b a) |   % c. 2
  cis'8-. a-. b16( a g fis) |   % c. 3
  g'8->\f r8 r4\fermata |   % c. 4
  fis'16-.\ff fis'-. fis'8-. fis''4-> |   % c. 5
  e''16( d'' cis'' b') a'8-. fis'-. |   % c. 6
  e''16( cis'' a' cis'') d''( b' gis' b') |   % c. 7
  a'4-> r4 |   % c. 8
}
pianoDer = \fixed c' { \clef treble \global
  e4( cis4) |   % c. 1
  e4( d4) |   % c. 2
  e4 g4 |   % c. 3
  <e a cis'>8-> r8 r4\fermata |   % c. 4
  d16( e fis g a b cis' d') |   % c. 5
  a16( cis' e' cis') d( fis a fis) |   % c. 6
  a16( cis' e' cis') gis( b d' b) |   % c. 7
  <e a cis'>4-> r4 |   % c. 8
}
pianoIzq = \fixed c { \clef bass \global
  a,8-. a-. cis-. cis'-. |   % c. 1
  cis8-. cis'-. b,-. b-. |   % c. 2
  a,8-. a-. cis-. cis'-. |   % c. 3
  a,8-> r8 r4\fermata |   % c. 4
  d,8-. d-. d,-. d-. |   % c. 5
  a,8-. a-. d-. d'-. |   % c. 6
  e8-. e'-. e,-. e-. |   % c. 7
  a,4-> r4 |   % c. 8
}
pianoDin = { s2\mf s2 s2\< s2\f s2\ff s2*3 }
partitura = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
