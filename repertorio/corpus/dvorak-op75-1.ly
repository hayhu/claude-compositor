\version "2.24.0"
% Corpus H8: A. Dvořák, 4 piezas románticas op. 75, n.º 1, Allegro moderato (si bemol mayor, 4/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
\include "recortar.ly"
% Los pentagramas del piano se llaman "up" y "down" porque la fuente cambia de pentagrama con
% \change Staff = "up"/"down".
% Corregido (docs/investigacion/correccion-corpus.md): la fuente no pone en la mano izquierda la
% repetición de la segunda parte (c. 17-37) ni ninguna en la línea de dinámicas, y \unfoldRepeats
% las desalineaba (la izquierda acababa 19 redondas antes). \desplegarTramos aplica a todas las
% partes las repeticiones del violín (tramos de repertorio/corpus/auditar.py --tramos dvorak-op75-1).
\include "../fuentes/dvorak-op75/dvorak-o4-lys/notes1.ily"
tramos = #'((0 . 16) (0 . 36) (16 . 35) (36 . 45))
\score {
  \desplegarTramos \tramos <<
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
