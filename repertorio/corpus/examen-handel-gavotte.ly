\version "2.24.0"
% Referencia del examen de encargos: G. F. Händel, Gavotte (clave).
% Envoltorio generado por repertorio/corpus/examen_refs.py (no editar a mano: ver examen-lista.toml).
% NO es corpus del compositor: no puede entrar en references/, el ADN, las anclas ni los ejemplos de J2.
% Incluye la fuente (su copia convertida en fuentes-convertidas/), captura sus partituras sin imprimirlas, toma
% la n.º 1, despliega las repeticiones, quita los saltos y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=151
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
\include "fuentes-convertidas/examen-handel-gavotte/03-gavotte.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - las repeticiones solo están en piano-der: se aplican a todas las pistas
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 104: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 92)
tramos = #'((0 . 8) (0 . 20) (8 . 20))
fuente = \sinSaltos \ponerTempo #'(2 0 104) \desplegarTramos \tramos \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
