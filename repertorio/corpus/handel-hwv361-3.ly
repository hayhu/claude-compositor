\version "2.24.0"
% Corpus ampliado: G. F. Händel, Sonata para violín y bajo continuo HWV 361, III. Adagio (bajo realizado).
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 3, despliega las
% repeticiones y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=652
% Licencia: CC BY-SA 2.5 (atribución: Felix Hammer, Mutopia Project)
\include "corpus.ily"
\include "recortar.ly"
%% Compatibilidad con fuentes antiguas: \barNumberCheck no cuadra con las repeticiones
%% desplegadas, y unfold-repeats tenía un solo argumento (la música) antes de 2.24.
barNumberCheck = #(define-music-function (n) (integer?) (make-music 'SequentialMusic 'elements '()))
#(define corpus-unfold-repeats-2.24 unfold-repeats)
#(define (unfold-repeats . args)
   (if (= (length args) 1)
       (corpus-unfold-repeats-2.24 '() (car args))
       (apply corpus-unfold-repeats-2.24 args)))
\capturarPartituras
\include "fuentes-convertidas/handel-hwv361/hwv361-lys/HWV361-score.ly"
\soltarPartituras
fuente = \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #3
\score { \fuente \layout { } \midi { } }
