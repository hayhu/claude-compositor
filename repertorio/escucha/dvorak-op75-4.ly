\version "2.24.0"
% Escucha a ciegas H8b: A. Dvořák, 4 piezas románticas op. 75, n.º 4, Larghetto (sol menor, 9/8),
% violín y piano. Modelo de la Romanza en sol que el usuario no ha oído en el kit.
% Envoltorio de audio: incluye la fuente de Mutopia (no la copia) y pone los instrumentos MIDI del
% resto del kit. La fuente no da metrónomo: negra con puntillo = 50 (editorial, «Larghetto»).
\include "../fuentes/dvorak-op75/dvorak-o4-lys/notes4.ily"
\score {
  \unfoldRepeats <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new PianoStaff <<
      \new Staff = "up" \with { midiInstrument = "acoustic grand" } \pianoUp
      \pianoDynamics
      \new Staff = "down" \with { midiInstrument = "acoustic grand" } \pianoDown
    >>
  >>
  \layout { }
  \midi { \tempo 4. = 50 }
}
