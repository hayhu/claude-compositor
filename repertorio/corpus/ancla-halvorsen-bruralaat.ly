\version "2.24.0"
% Corpus ampliado: Tradicional (arr. J. Halvorsen), Danzas noruegas, n.º 2: Bruralaat (tradicional, arr. J. Halvorsen), violín y piano.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1890
% Licencia: CC BY-SA 3.0 (atribución: Helge Hafting, Mutopia Project)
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
\include "fuentes-convertidas/ancla-halvorsen-bruralaat/no2Bruralaat.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 96: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
fuente = \sinSaltos \ponerTempo #'(2 0 96) \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
