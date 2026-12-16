\version "2.24.0"
% Corpus H8: A. Dvořák, 4 piezas románticas op. 75, n.º 3, Allegro appassionato (si bemol mayor, 4/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Los pentagramas del piano se llaman "up" y "down" porque la fuente cambia de pentagrama con
% \change Staff = "up"/"down".
% Sin \unfoldRepeats: la fuente solo escribe las repeticiones en el violín (el piano va de corrido).
\include "../fuentes/dvorak-op75/dvorak-o4-lys/notes3.ily"
\score {
  <<
    \new Staff = "violin" \violin
    \new PianoStaff <<
      \new Staff = "up" \pianoUp
      \pianoDynamics
      \new Staff = "down" \pianoDown
    >>
  >>
  \layout { }
  \midi { }
}
