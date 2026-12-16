\version "2.24.0"
% Corpus ampliado: J. S. Bach, Partita para violín solo n.º 2 BWV 1004, Sarabanda.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1427
% Licencia: CC BY-SA 3.0 (atribución: Benjamin D. Esham, Mutopia Project)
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
\include "fuentes-convertidas/bach-bwv1004-zarabanda/bwv-1004_3_sarabanda.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - repeticiones escritas con barras (\bar ":|."), sin \repeat
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 50: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 60)
tramos = #'((0 . 6) (0 . 75/4) (27/4 . 69/4) (75/4 . 45/2))
fuente = \sinSaltos \ponerTempo #'(2 0 50) \desplegarTramos \tramos \nombrarPentagramas #'("violin") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
