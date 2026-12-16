\version "2.24.0"
% Escucha a ciegas H8: A. Dvořák, 4 piezas románticas op. 75, n.º 1, Allegro moderato
% (violín y piano). Es el modelo de la Romanza en sol.
% Envoltorio de audio: incluye la fuente de Mutopia (no la copia), despliega las repeticiones y
% pone los instrumentos MIDI del resto del kit (violín y piano de cola). La fuente no da
% metrónomo: negra = 92 (editorial; «Allegro moderato», canción lírica). El «Poco meno mosso»
% final no cambia el tempo del MIDI.
\include "../fuentes/dvorak-op75/dvorak-o4-lys/notes1.ily"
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
  \midi { \tempo 4 = 92 }
}
