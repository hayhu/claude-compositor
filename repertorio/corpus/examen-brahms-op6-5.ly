\version "2.24.0"
% Referencia del examen de encargos: J. Brahms, Wie die Wolke nach der Sonne op. 6 n.º 5 (voz y piano; la voz, como cuerda).
% Envoltorio generado por repertorio/corpus/examen_refs.py (no editar a mano: ver examen-lista.toml).
% NO es corpus del compositor: no puede entrar en references/, el ADN, las anclas ni los ejemplos de J2.
% Incluye la fuente (su copia convertida en fuentes-convertidas/), captura sus partituras sin imprimirlas, toma
% la n.º 1, despliega las repeticiones, quita los saltos y da a los pentagramas nombres canónicos.
% Fuente: https://github.com/OpenScore/Lieder/blob/main/scores/Brahms%2C_Johannes/6_Songs%2C_Op.6/5_Wie_die_Wolke_nach_der_Sonne/lc5098732.mxl
% Licencia: CC0 1.0 (OpenScore Lieder Corpus)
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
\include "fuentes-convertidas/examen-brahms-op6-5/partitura.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - las repeticiones solo están en violin, piano-der, piano-izq: se aplican a todas las pistas
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 92: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
tramos = #'((0 . 12) (0 . 10) (12 . 39))
fuente = \sinSaltos \ponerTempo #'(2 0 92) \desplegarTramos \tramos \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
