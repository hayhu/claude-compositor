\version "2.24.4"

\header {
  title = "Vals de prueba"
  subtitle = "Comprobación de la cadena LilyPond → PDF → MIDI → MP3"
  tagline = ##f
}

global = {
  \key g \major
  \time 3/4
}

melodia = \relative c'' {
  \global
  \tempo "Andante" 4 = 96
  d4 b g | a2 b4 | c4 e d | b2. |
  e4 d c | b a g | a4. b8 a4 | g2. \bar "|."
}

acompanamiento = {
  \global
  \clef bass
  g,4 <b, d> <b, d> | d4 <fis a> <fis a> | c4 <e g> <e g> | g,4 <b, d> <b, d> |
  c4 <e g> <e g> | b,4 <d g> <d g> | d4 <fis c'> <fis a> | g,2. |
}

\score {
  \new PianoStaff \with { instrumentName = "Piano" } <<
    \new Staff = "derecha" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "izquierda" \with { midiInstrument = "acoustic grand" } \acompanamiento
  >>
  \layout { }
  \midi { }
}
