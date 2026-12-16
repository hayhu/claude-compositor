\version "2.24.0"
% Escucha a ciegas H8b: A. Vivaldi, L'estro armonico op. 3 n.º 3 RV 310, II. Largo (mi menor, 3/4).
% Modelo del Largo en do que el usuario no ha oído en el kit.
% Envoltorio de audio: incluye la fuente de Mutopia (no la copia). El violín 1 (el solista) suena como
% violín; el resto de la cuerda y el bajo, como piano de cola, que es lo que hace una reducción para
% violín y piano (como la de Nachéz del RV 356 del kit anterior). Sin el violone, que dobla al cello.
% La fuente no da metrónomo: negra = 46 (editorial, «Largo»).
\include "../fuentes/vivaldi-op3/3/notes2.ily"
\score {
  \unfoldRepeats <<
    \new Staff = "violin" \with { midiInstrument = "violin" } << \pMarkings \violinI >>
    \new Staff = "v2" \with { midiInstrument = "acoustic grand" } << \pMarkings \violinII >>
    \new Staff = "v3" \with { midiInstrument = "acoustic grand" } << \pMarkings \violinIII >>
    \new Staff = "v4" \with { midiInstrument = "acoustic grand" } << \pMarkings \violinIV >>
    \new Staff = "va1" \with { midiInstrument = "acoustic grand" } << \pMarkings \violaI >>
    \new Staff = "va2" \with { midiInstrument = "acoustic grand" } << \pMarkings \violaII >>
    \new Staff = "cello" \with { midiInstrument = "acoustic grand" } << \pMarkings \clef bass \cello >>
  >>
  \layout { }
  \midi { \tempo 4 = 46 }
}
