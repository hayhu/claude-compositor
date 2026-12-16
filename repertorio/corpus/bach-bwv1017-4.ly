\version "2.24.0"
% Corpus ampliado: J. S. Bach, Sonata para violín y clave n.º 4 BWV 1017, IV. Allegro.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 4, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1733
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
\include "fuentes-convertidas/bach-bwv1017/bwv1017.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - las repeticiones solo están en violin: se aplican a todas las pistas
%%   - repeticiones escritas con barras (\bar ":|."), sin \repeat
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 132: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
tramos = #'((0 . 27) (0 . 53/2) (27 . 119/2) (55/2 . 119/2))
fuente = \sinSaltos \ponerTempo #'(2 0 132) \desplegarTramos \tramos \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #4
\score { \fuente \layout { } \midi { } }
