\version "2.24.0"
% Corpus ampliado: W. A. Mozart, Sonata para violín y piano K. 379, I. Adagio – Allegro.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=571
% Licencia: Dominio público
\include "corpus.ily"
\include "recortar.ly"
% Con las repeticiones desplegadas, los \barNumberCheck de la fuente ya no cuadran.
barNumberCheck = #(define-music-function (n) (integer?) (make-music 'SequentialMusic 'elements '()))
\capturarPartituras
\include "fuentes-convertidas/mozart-k379/k379-lys/k379-score.ly"
\soltarPartituras
fuente = \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
