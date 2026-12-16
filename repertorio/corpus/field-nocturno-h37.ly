\version "2.24.0"
% Corpus ampliado: J. Field, Nocturno H. 37.
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 2, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=2137
% Licencia: CC BY-SA 4.0 (atribución: Alex Schreiber, Mutopia Project)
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
\include "fuentes-convertidas/field-nocturno-h37/Field_Nocturne_5.ly"
\score { \new PianoStaff << \new Staff = "rightNotes" \rightNotes \new Staff = "leftNotes" \leftNotes >> \layout { } }
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 66: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo)
fuente = \sinSaltos \ponerTempo #'(2 0 66) \desplegar \nombrarPentagramas #'("piano-der" "piano-izq") \partituraCapturada #2
\score { \fuente \layout { } \midi { } }
