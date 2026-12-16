\version "2.24.0"
% Corpus ampliado: W. A. Mozart, Cuarteto de cuerda K. 458 «La caza», II. Menuetto: Moderato.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 2, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=277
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
\include "fuentes-convertidas/ancla-mozart-k458/k458-lys/k458-lys/k458-score.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 120: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 140)
fuente = \sinSaltos \ponerTempo #'(2 0 120) \desplegar \nombrarPentagramas #'("violin1" "violin2" "viola" "cello") \partituraCapturada #2
\score { \fuente \layout { } \midi { } }
