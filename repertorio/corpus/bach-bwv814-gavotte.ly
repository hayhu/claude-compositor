\version "2.24.0"
% Corpus ampliado: J. S. Bach, Suite francesa n.º 3 BWV 814, Gavotte.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 6, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=100
% Licencia: CC BY-SA 4.0 (atribución: Knute Snortum and Joel Mayes, Mutopia Project)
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
\include "fuentes-convertidas/bach-bwv814/french-suite-3-lys/french-suite-3-lys/french-suite-3.ly"
\soltarPartituras
fuente = \sinSaltos \desplegar \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #6
\score { \fuente \layout { } \midi { } }
