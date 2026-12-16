\version "2.24.0"
% Referencia del examen de encargos: Claribel (C. A. Barnard), Strangers Yet (balada de salón; voz y piano; la voz, como cuerda).
% Envoltorio generado por repertorio/corpus/examen_refs.py (no editar a mano: ver examen-lista.toml).
% NO es corpus del compositor: no puede entrar en references/, el ADN, las anclas ni los ejemplos de J2.
% Incluye la fuente (su copia convertida en fuentes-convertidas/), captura sus partituras sin imprimirlas, toma
% la n.º 1, despliega las repeticiones, quita los saltos y da a los pentagramas nombres canónicos.
% Fuente: https://github.com/OpenScore/Lieder/blob/main/scores/Barnard%2C_Charlotte_Alington/_/Strangers_Yet/lc6585571.mxl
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
\include "fuentes-convertidas/examen-claribel-strangers-yet/partitura.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 100: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
fuente = \sinSaltos \ponerTempo #'(2 0 100) \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
