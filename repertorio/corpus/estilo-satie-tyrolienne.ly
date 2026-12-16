\version "2.24.0"
% Corpus ampliado: E. Satie, Croquis et agaceries d'un gros bonhomme en bois, n.º 1, Tyrolienne turque.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 1, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=2024
% Licencia: CC BY-SA 4.0 (atribución: Knute Snortum, Mutopia Project)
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
\include "fuentes-convertidas/estilo-satie-tyrolienne/Tyrolienne.ly"
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 120: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 120)
fuente = \sinSaltos \ponerTempo #'(2 0 120) \desplegar \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #1
\score { \fuente \layout { } \midi { } }
