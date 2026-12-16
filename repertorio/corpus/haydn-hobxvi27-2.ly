\version "2.24.0"
% Corpus ampliado: J. Haydn, Sonata para piano Hob. XVI:27, II. Menuetto.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=186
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
\include "fuentes-convertidas/haydn-hobxvi27-2/hob-xvi-27-ii-menuet-trio.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - las repeticiones solo están en piano-der: se aplican a todas las pistas
%%   - da capo: el final del bloque de repetición n.º 2, sin repeticiones
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 120: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 92)
tramos = #'((0 . 21/2) (0 . 63/2) (21/2 . 75/2) (63/2 . 99/2) (75/2 . 99/2) (0 . 63/2))
fuente = \sinSaltos \ponerTempo #'(2 0 120) \desplegarTramos \tramos \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
