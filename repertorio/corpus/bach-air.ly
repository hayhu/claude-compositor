\version "2.24.0"
% Corpus H8: J. S. Bach, Suite orquestal n.º 3 BWV 1068, Air (re mayor, 4/4, 18 compases).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
\include "recortar.ly"
% La fuente escribe las partes de corrido (1.ª y 2.ª vez incluidas); sus repeticiones solo están
% en `global` (A: 5 c. y dos casillas; B: 12 c.). Corregido (docs/investigacion/correccion-corpus.md):
% `global` va en el violín primero y \desplegarTramos aplica sus repeticiones a las cuatro partes
% (tramos de repertorio/corpus/auditar.py --tramos bach-air).
\include "fuentes-convertidas/air-bach/bach-air-lys/bach-air-notes.ly"
marcas = { \key d \major \time 4/4 }
tramos = #'((0 . 6) (0 . 5) (6 . 19) (7 . 19))
\score {
  \desplegarTramos \tramos <<
    \new Staff = "violin1" << \global \violinone >>
    \new Staff = "violin2" << \marcas \violintwo >>
    \new Staff = "viola" << \marcas \viola >>
    \new Staff = "continuo" << \marcas \continuo >>
  >>
  \layout { }
  \midi { }
}
