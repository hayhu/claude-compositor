\version "2.24.0"
% Corpus ampliado: J. L. Gobbaerts (Streabbog), Les étoiles d'or, n.º 1, Valse.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=2092
% Licencia: CC BY-SA 4.0 (atribución: Masamichi Hosoda, Mutopia Project)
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
\include "fuentes-convertidas/streabbog-etoiles-1/Les_Etoiles_dOr_No1.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - da capo: «D.S.» hasta el «Fine» (c. 32 de la fuente), sin repeticiones
%%   - se toca por tramos de la línea de tiempo plegada (en redondas): \desplegarTramos
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 168: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
tramos = #'((0 . 12) (0 . 24) (12 . 36) (24 . 36) (0 . 24))
fuente = \sinSaltos \ponerTempo #'(2 0 168) \desplegarTramos \tramos \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
