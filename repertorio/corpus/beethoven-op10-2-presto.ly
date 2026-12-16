\version "2.24.0"
% Corpus (tempo rápido): L. van Beethoven, Sonata para piano n.º 6 op. 10 n.º 2, III. Presto (fa mayor, 2/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: el de la fuente, negra = 148.
\include "corpus.ily"
\include "recortar.ly"
% La fuente escribe la música dentro del \score: preparar_fuentes.py la deja en partituraFuente.
\include "fuentes-convertidas/beethoven-op10-2-presto/lvb_sonate_10no2_3.ly"
fuente = \desplegar \renombrarPentagramas #'(("up" . "piano-der") ("down" . "piano-izq")) \partituraFuente
\score { \fuente \layout { } \midi { } }
