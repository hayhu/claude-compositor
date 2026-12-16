\version "2.24.0"
% Corpus ampliado: L. van Beethoven, Cuarteto de cuerda op. 59 n.º 3, II. Andante con moto quasi Allegretto.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1041
% Licencia: Dominio público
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
\include "fuentes-convertidas/beethoven-op59-3-2/Quartet_Opus_59No3_2-lys/Quartet_Opus_59No3_2-lys/Quartet_Opus_59No3_2.ly"
\soltarPartituras
fuente = \sinSaltos \desplegar \nombrarPentagramas #'("violin1" "violin2" "viola" "cello") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
