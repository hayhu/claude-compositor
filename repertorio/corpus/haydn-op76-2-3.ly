\version "2.24.0"
% Corpus ampliado: J. Haydn, Cuarteto de cuerda op. 76 n.º 2 «Quintas», III. Menuetto: Allegro ma non troppo.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 3, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=384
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
\include "fuentes-convertidas/haydn-op76/op76-n3-lys/op76-n3-lys/2/score.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - las repeticiones solo están en violin1, violin2, viola, cello: se aplican a todas las pistas
%%   - da capo: el final del bloque de repetición n.º 2, sin repeticiones
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 138: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
tramos = #'((0 . 17/2) (1/4 . 28) (17/2 . 109/4) (28 . 157/4) (115/4 . 77/2) (157/4 . 243/4) (159/4 . 243/4) (0 . 109/4) (28 . 57/2))
fuente = \sinSaltos \ponerTempo #'(2 0 138) \desplegarTramos \tramos \nombrarPentagramas #'("violin1" "violin2" "viola" "cello") \partituraCapturada #3
\score { \fuente \layout { } \midi { } }
