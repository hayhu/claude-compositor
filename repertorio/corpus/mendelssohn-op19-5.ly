\version "2.24.0"
% Corpus ampliado: F. Mendelssohn, Canciones sin palabras op. 19, n.º 5 (Piano agitato).
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=989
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
\include "fuentes-convertidas/mendelssohn-op19-5/5.Inquietude.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - 1 \repeat volta 1 (barras de repetición de una fuente antigua): se tocan dos veces
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 150: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
tramos = #'((0 . 99/2) (0 . 517/4))
fuente = \sinSaltos \ponerTempo #'(2 0 150) \desplegarTramos \tramos \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
