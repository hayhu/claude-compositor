\version "2.24.0"
% Corpus ampliado: F. Schubert, Nähe des Geliebten D 162 (voz y piano; la voz, como melodía).
% Envoltorio generado por repertorio/corpus/tuberia.py (no editar a mano: ver ampliado.toml).
% Incluye la fuente de Mutopia (su copia convertida en fuentes-convertidas/, que rehace la
% tubería), captura sus partituras sin imprimirlas, toma la n.º 3, despliega las
% repeticiones, quita los saltos de línea y de página y da a los pentagramas nombres canónicos.
% Fuente: https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1050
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
\include "fuentes-convertidas/ancla-schubert-d162/SchubertF-D162_NaeheDesGeliebten.ly"
\score { << \new Staff = "voz" \BmeloNotePart \new PianoStaff << \new Staff = "up" << \BpianoHautNotePart \BpianoDynPart >> \new Staff = "down" \BpianoBasNotePart >> >> \layout { } }
\soltarPartituras
%% Reparado por tuberia.py (reparar; docs/investigacion/correccion-corpus.md):
%%   - la música no trae \tempo de metrónomo (el MIDI iba a negra = 60): 4 = 60: el tempo de referencia (`tempo_negra`; la partitura no trae metrónomo; el \midi de la fuente dice 4 = 50)
fuente = \sinSaltos \ponerTempo #'(2 0 60) \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #3
\score { \fuente \layout { } \midi { } }
