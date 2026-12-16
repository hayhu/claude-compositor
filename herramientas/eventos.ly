%% Extractor de eventos para el análisis automático.
%%
%% Se inyecta con:  lilypond -dinclude-settings=herramientas/eventos.ly ...
%% (no hay que incluirlo en las partituras).
%%
%% Escribe <nombre-salida>.eventos.tsv en el directorio de salida, una línea por
%% evento, separada por tabuladores:
%%
%%   pentagrama  voz  midiInstrument  compas  pos_compas  long_compas  momento  gracia  tipo  valores...
%%
%% Los momentos se expresan en redondas (1 = una redonda). Tipos y valores:
%%   nota      midi  nombre(0-6)  alteracion(x2)  octava  duracion  linea  columna
%%   silencio  duracion
%%   multi     duracion                      (R1*4, etc.)
%%   tempo     cuenta  unidad(redondas)      (4 = 96 -> 96  0.25)
%%   dinamica  texto
%%   cresc / decresc  direccion(-1 inicio, 1 fin)
%%   articulacion  tipo
%%   texto     texto (solo si es una cadena simple)
%%   liga
%%   arpegio                                 (acorde con \arpeggio)
%%
%% Basado en ly/event-listener.ly de LilyPond (Graham Percival, GPL).

\version "2.24.0"

#(define (eventos-num m)
   (if (ly:moment? m)
       (exact->inexact (/ (ly:moment-main-numerator m)
                          (ly:moment-main-denominator m)))
       0))

#(define (eventos-id-contexto ctx)
   ;; Nombre del pentagrama (o del contexto Dynamics); si no tiene nombre, uno único.
   (let ((c (or (ly:context-find ctx 'Staff) (ly:context-find ctx 'Dynamics) ctx)))
     (let ((id (ly:context-id c)))
       (if (and (string? id) (not (string-null? id)))
           id
           (string-append "anon-" (number->string (object-address c) 16))))))

#(define (eventos-id-voz ctx)
   (let ((id (ly:context-id ctx)))
     (if (and (string? id) (not (string-null? id))) id "-")))

#(define (eventos-limpiar x)
   (let ((s (ly:format "~a" x)))
     (string-map (lambda (ch) (if (memv ch '(#\tab #\newline)) #\space ch)) s)))

#(define (eventos-linea engraver tipo . valores)
   (let* ((ctx (ly:translator-context engraver))
          (ahora (ly:context-current-moment ctx))
          (gracia (not (zero? (ly:moment-grace-numerator ahora))))
          (midi-inst (ly:context-property ctx 'midiInstrument))
          (puerto (open-file (string-append (ly:parser-output-name) ".eventos.tsv") "a")))
     (display
      (string-join
       (map eventos-limpiar
            (append
             (list (eventos-id-contexto ctx)
                   (eventos-id-voz ctx)
                   (if (string? midi-inst) midi-inst "-")
                   (ly:context-property ctx 'currentBarNumber)
                   (eventos-num (ly:context-property ctx 'measurePosition))
                   (eventos-num (ly:context-property ctx 'measureLength))
                   (eventos-num ahora)
                   (if gracia 1 0)
                   tipo)
             valores))
       "\t")
      puerto)
     (newline puerto)
     (close-port puerto)))

#(define (eventos-duracion event)
   (let ((d (ly:event-property event 'duration)))
     (if (ly:duration? d) (eventos-num (ly:duration-length d)) 0)))

#(define (eventos-nota engraver event)
   (let ((p (ly:event-property event 'pitch))
         (origen (ly:input-file-line-char-column (ly:event-property event 'origin))))
     (if (ly:pitch? p)
         (eventos-linea engraver "nota"
                        (+ 60 (ly:pitch-semitones p))
                        (ly:pitch-notename p)
                        (inexact->exact (* 2 (ly:pitch-alteration p)))
                        (ly:pitch-octave p)
                        (eventos-duracion event)
                        (cadr origen)
                        (cadddr origen)))))

#(define (eventos-silencio engraver event)
   (eventos-linea engraver "silencio" (eventos-duracion event)))

#(define (eventos-multi engraver event)
   (eventos-linea engraver "multi" (eventos-duracion event)))

#(define (eventos-tempo engraver event)
   (let ((cuenta (ly:event-property event 'metronome-count))
         (unidad (ly:event-property event 'tempo-unit)))
     (if (and (number? cuenta) (ly:duration? unidad))
         (eventos-linea engraver "tempo" cuenta (eventos-num (ly:duration-length unidad))))))

#(define (eventos-dinamica engraver event)
   (eventos-linea engraver "dinamica" (ly:event-property event 'text)))

#(define (eventos-cresc engraver event)
   (eventos-linea engraver "cresc" (ly:event-property event 'span-direction)))

#(define (eventos-decresc engraver event)
   (eventos-linea engraver "decresc" (ly:event-property event 'span-direction)))

#(define (eventos-articulacion engraver event)
   (eventos-linea engraver "articulacion" (ly:event-property event 'articulation-type)))

#(define (eventos-texto engraver event)
   (let ((t (ly:event-property event 'text)))
     (eventos-linea engraver "texto" (if (string? t) t "(markup)"))))

#(define (eventos-liga engraver event)
   (eventos-linea engraver "liga"))

#(define (eventos-arpegio engraver event)
   (eventos-linea engraver "arpegio"))

#(define eventos-engraver
   (make-engraver
    (listeners
     (note-event . eventos-nota)
     (rest-event . eventos-silencio)
     (multi-measure-rest-event . eventos-multi)
     (tempo-change-event . eventos-tempo)
     (dynamic-event . eventos-dinamica)
     (crescendo-event . eventos-cresc)
     (decrescendo-event . eventos-decresc)
     (articulation-event . eventos-articulacion)
     (text-script-event . eventos-texto)
     (tie-event . eventos-liga)
     (arpeggio-event . eventos-arpegio))))

\layout {
  \context { \Voice \consists #eventos-engraver }
  \context { \Dynamics \consists #eventos-engraver }
}
