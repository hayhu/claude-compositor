\version "2.24.0"
% Corpus ampliado: M. Reger, Sonata para violín solo op. 42 n.º 3, II. Andante semplice (Canon).
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 3, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1690
% Licencia: CC BY 3.0 (atribución: Carl M. Bolstad, Mutopia Project)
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
\include "fuentes-convertidas/estilo-reger-op42-3/sonate3-lys/sonate3-lys/sonate3.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 69: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 8 = 66)
fuente = \sinSaltos \ponerTempo #'(2 0 69) \desplegar \nombrarPentagramas #'("violin") \partituraCapturada #3
\score { \fuente \layout { } \midi { } }
