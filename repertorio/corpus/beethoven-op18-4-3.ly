\version "2.24.0"
% Corpus ampliado: L. van Beethoven, Cuarteto de cuerda op. 18 n.º 4, III. Menuetto: Allegretto.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=792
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
\include "fuentes-convertidas/beethoven-op18-4-3/QuartetOpus18_No4_3-lys/QuartetOpus18_No4_3.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - da capo: «Men. D.C.» hasta el «Trio» (c. 52 de la fuente), sin repeticiones
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 138: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 192)
tramos = #'((0 . 6) (0 . 75/2) (6 . 37) (75/2 . 213/4) (153/4 . 74) (0 . 37) (75/2 . 153/4))
fuente = \sinSaltos \ponerTempo #'(2 0 138) \desplegarTramos \tramos \nombrarPentagramas #'("violin1" "violin2" "viola" "cello") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
