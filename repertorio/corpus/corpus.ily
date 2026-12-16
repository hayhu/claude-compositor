%% Utilidades de los envoltorios del corpus H8 (repertorio/corpus/*.ly).
%%
%% \nombrar "nombre" \musica
%%   Da nombre a un \new Staff que viene ya hecho dentro de una variable de la fuente
%%   (perfil_estilo.py identifica las partes por el nombre del pentagrama).
%%
%% \aSonido \musica
%%   Pasa un instrumento transpositor a sonido real: aplica cada \transposition a las notas que
%%   la siguen y la deja en c' (el extractor de eventos lee la altura escrita).

\version "2.24.0"

nombrar =
#(define-music-function (nombre musica) (string? ly:music?)
   (ly:music-set-property! musica 'context-id nombre)
   musica)

aSonido =
#(define-music-function (musica) (ly:music?)
   (let ((trans #f))
     (define (recorre m)
       (let ((tono (ly:music-property m 'pitch)))
         (cond
          ((and (eq? (ly:music-property m 'name) 'PropertySet)
                (eq? (ly:music-property m 'symbol) 'instrumentTransposition))
           (set! trans (ly:music-property m 'value))
           (ly:music-set-property! m 'value (ly:make-pitch 0 0 0)))
          ((and (ly:pitch? tono) trans)
           (ly:music-set-property! m 'pitch (ly:pitch-transpose tono trans))))
         (for-each recorre (ly:music-property m 'elements))
         (let ((e (ly:music-property m 'element)))
           (if (ly:music? e) (recorre e)))))
     (recorre musica)
     musica))

%% \renombrarPentagramas #'(("up" . "piano-der") ("down" . "piano-izq")) \musica
%%   Cambia los nombres de pentagrama de una fuente por los canónicos (analizar.py reconoce el
%%   instrumento por el nombre: violin…, cello…, piano…), también en los \change Staff.
renombrarPentagramas =
#(define-music-function (pares musica) (list? ly:music?)
   (define (nuevo id)
     (let ((par (and (string? id) (assoc id pares))))
       (if par (cdr par) id)))
   (define (recorre m)
     (let ((id (ly:music-property m 'context-id #f))
           (cambio (ly:music-property m 'change-to-id #f)))
       (if id (ly:music-set-property! m 'context-id (nuevo id)))
       (if cambio (ly:music-set-property! m 'change-to-id (nuevo cambio))))
     (for-each recorre (ly:music-property m 'elements))
     (let ((e (ly:music-property m 'element)))
       (if (ly:music? e) (recorre e))))
   (recorre musica)
   musica)

%% \quitarTempos \musica
%%   Quita las indicaciones de tempo de una fuente (de metrónomo y de texto), para que el
%%   envoltorio ponga la suya: `{ \tempo "Presto" 4. = 104 \quitarTempos \violin }`.
%%   Ver el campo `tempo` de corpus.toml.
quitarTempos =
#(define-music-function (musica) (ly:music?)
   (music-filter
    (lambda (m) (not (eq? (ly:music-property m 'name) 'TempoChangeEvent)))
    musica))

%% \desplegar \musica
%%   Como \unfoldRepeats, pero deja cada repetición como música seguida (SequentialMusic con
%%   copias del cuerpo y sus casillas), para que \recortarCompases (recortar.ly) pueda cortar
%%   por momentos: sobre un UnfoldedRepeatedMusic recortaría el cuerpo y lo repetiría igual.
%%   Si hay menos casillas que vueltas, la 1.ª casilla sirve a las primeras vueltas (como LilyPond).
#(define (corpus-desplegar musica)
   (define (seguida m)
     (let ((e (ly:music-property m 'element #f))
           (es (ly:music-property m 'elements '())))
       (if (ly:music? e) (ly:music-set-property! m 'element (seguida e)))
       (if (pair? es) (ly:music-set-property! m 'elements (map seguida es)))
       (if (eq? (ly:music-property m 'name) 'UnfoldedRepeatedMusic)
           (let* ((n (ly:music-property m 'repeat-count))
                  (cuerpo (ly:music-property m 'element))
                  (casillas (ly:music-property m 'elements '()))
                  (k (length casillas))
                  (vuelta (lambda (i)
                            (append
                             (list (ly:music-deep-copy cuerpo))
                             (if (= k 0)
                                 '()
                                 (list (ly:music-deep-copy
                                        (if (< i (- n k))
                                            (car casillas)
                                            (list-ref casillas (- i (- n k)))))))))))
             (make-sequential-music (append-map vuelta (iota n))))
           m)))
   (seguida (unfold-repeats '() musica)))

%% Sin los \set Score.currentBarNumber de la fuente: al desplegar se repetían y la numeración
%% volvía atrás (op. 129, Haydn op. 76): los compases se cuentan desde 1 (correccion-corpus.md).
desplegar =
#(define-music-function (musica) (ly:music?)
   (music-filter (lambda (x) (not (corpus-numero-de-compas? x))) (corpus-desplegar musica)))

%% --------------------------------------------------------------------------- corpus ampliado
%% Envoltorios genéricos (repertorio/corpus/tuberia.py): la fuente se incluye tal cual, con sus
%% \score, y en vez de imprimirse se capturan; el envoltorio elige una y le pone nombres.
%%
%%   \capturarPartituras
%%   \include "fuentes-convertidas/<carpeta>/<fichero>.ly"
%%   \soltarPartituras
%%   fuente = \desplegar \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \partituraCapturada #2
%%
%% Se capturan los \score de primer nivel, los de dentro de \book y \bookpart, y la música suelta
%% de primer nivel. Las partituras solo con \midi (copias para el MIDI) no cuentan: el número es
%% el de orden entre las que tienen \layout (o ninguna salida explícita), desde 1.

#(define corpus-capturadas '())
#(define corpus-original-score #f)
#(define corpus-original-book #f)
#(define corpus-original-bookpart #f)
#(define corpus-original-music #f)

#(define (corpus-solo-midi? score)
   (let ((defs (ly:score-output-defs score)))
     (and (pair? defs)
          (not (any (lambda (d) (eq? (ly:output-def-lookup d 'output-def-kind #f) 'layout)) defs)))))

#(define (corpus-guardar! score)
   (if (not (corpus-solo-midi? score))
       (set! corpus-capturadas (append corpus-capturadas (list score)))))

#(define (corpus-guardar-libro! book)
   (for-each corpus-guardar-libro! (reverse (ly:book-book-parts book)))
   (for-each (lambda (s) (if (ly:score? s) (corpus-guardar! s))) (reverse (ly:book-scores book))))

capturarPartituras =
#(define-void-function () ()
   (set! corpus-original-score (ly:parser-lookup 'toplevel-score-handler))
   (set! corpus-original-book (ly:parser-lookup 'toplevel-book-handler))
   (set! corpus-original-bookpart (ly:parser-lookup 'toplevel-bookpart-handler))
   (set! corpus-original-music (ly:parser-lookup 'toplevel-music-handler))
   (ly:parser-define! 'toplevel-score-handler corpus-guardar!)
   (ly:parser-define! 'toplevel-book-handler corpus-guardar-libro!)
   (ly:parser-define! 'toplevel-bookpart-handler corpus-guardar-libro!)
   (ly:parser-define! 'toplevel-music-handler
                      (lambda (m) (corpus-guardar! (ly:make-score m)))))

soltarPartituras =
#(define-void-function () ()
   (ly:parser-define! 'toplevel-score-handler corpus-original-score)
   (ly:parser-define! 'toplevel-book-handler corpus-original-book)
   (ly:parser-define! 'toplevel-bookpart-handler corpus-original-bookpart)
   (ly:parser-define! 'toplevel-music-handler corpus-original-music))

partituraCapturada =
#(define-music-function (n) (index?)
   (if (> n (length corpus-capturadas))
       (begin (ly:error "la fuente solo tiene ~a partituras" (length corpus-capturadas))
              (make-music 'SequentialMusic 'elements '()))
       (ly:music-deep-copy (ly:score-music (list-ref corpus-capturadas (- n 1))))))

#(define (corpus-cadena x)
   (cond ((string? x) x)
         ((markup? x) (markup->string x))
         ((symbol? x) (symbol->string x))
         (else "")))

#(define (corpus-pentagrama? m)
   (and (eq? (ly:music-property m 'name) 'ContextSpeccedMusic)
        (eq? (ly:music-property m 'context-type) 'Staff)))

%% Un pentagrama «de verdad»: \new Staff o \context Staff = "x" (un \context Staff sin nombre
%% solo se refiere al pentagrama en curso).
#(define (corpus-pentagrama-nuevo? m)
   (and (corpus-pentagrama? m)
        (or (ly:music-property m 'create-new #f)
            (let ((id (ly:music-property m 'context-id "")))
              (and (string? id) (not (string-null? id)))))))

#(define (corpus-hijos m)
   (let ((e (ly:music-property m 'element)))
     (append (ly:music-property m 'elements) (if (ly:music? e) (list e) '()))))

%% \nombrarPentagramas #'("violin" "piano-der" "piano-izq") \musica
%%   Da los nombres, en orden de aparición, a los pentagramas de primer nivel de la música (\new
%%   Staff o \context Staff = "x"; el mismo nombre a las apariciones repetidas de un mismo "x") y
%%   traduce los \context Staff = "x" y \change Staff = "x" que se refieren a ellos. Los \new Staff
%%   anidados dentro de otro pentagrama (ossias) se vacían. Si la música no crea ningún
%%   pentagrama, la envuelve en uno con el primer nombre.
nombrarPentagramas =
#(define-music-function (nombres musica) (list? ly:music?)
   (let ((memo '()) (resto nombres) (vistos 0))
     (define (nombre-para id)
       (let ((par (and (string? id) (not (string-null? id)) (assoc id memo))))
         (cond (par (cdr par))
               ((null? resto) (if (string? id) id ""))
               (else
                (let ((n (car resto)))
                  (set! resto (cdr resto))
                  (if (and (string? id) (not (string-null? id)))
                      (set! memo (cons (cons id n) memo)))
                  n)))))
     (define (pasa1 m dentro)
       (cond
        ((and (corpus-pentagrama-nuevo? m) (not dentro))
         (set! vistos (1+ vistos))
         (ly:music-set-property! m 'context-id (nombre-para (ly:music-property m 'context-id "")))
         (for-each (lambda (x) (pasa1 x #t)) (corpus-hijos m)))
        ((and (eq? (ly:music-property m 'name) 'ContextSpeccedMusic)
              (eq? (ly:music-property m 'context-type) 'RhythmicStaff))
         ;; pentagramas rítmicos (pedales, percusión): no son una parte
         (ly:music-set-property! m 'element (make-music 'SequentialMusic 'elements '())))
        ((and (corpus-pentagrama? m) dentro (ly:music-property m 'create-new #f))
         (ly:music-set-property! m 'context-id "ossia")
         (ly:music-set-property! m 'element (make-music 'SequentialMusic 'elements '())))
        (else
         (for-each (lambda (x) (pasa1 x dentro)) (corpus-hijos m)))))
     (define (pasa2 m)
       (let ((c (ly:music-property m 'change-to-id #f)))
         (if (and (string? c) (eq? (ly:music-property m 'change-to-type) 'Staff))
             (let ((par (assoc c memo)))
               (if par (ly:music-set-property! m 'change-to-id (cdr par))))))
       (if (and (corpus-pentagrama? m) (not (ly:music-property m 'create-new #f)))
           (let ((par (assoc (ly:music-property m 'context-id "") memo)))
             (if par (ly:music-set-property! m 'context-id (cdr par)))))
       (for-each pasa2 (corpus-hijos m)))
     (pasa1 musica #f)
     (pasa2 musica)
     (if (and (= vistos 0) (pair? nombres))
         (context-spec-music musica 'Staff (car nombres))
         musica)))

%% \sondearPentagramas \musica
%%   Escribe en el registro una línea por pentagrama de primer nivel (orden de aparición) con lo
%%   que ayuda a reconocer el instrumento: nombre, instrumentName, midiInstrument, contexto padre
%%   y alturas. Lo lee tuberia.py para escribir el \nombrarPentagramas del envoltorio.
sondearPentagramas =
#(define-music-function (musica) (ly:music?)
   (let ((i 0))
     (define (pistas m)
       ;; instrumentName / shortInstrumentName / midiInstrument dentro del pentagrama y en su \with
       (let ((res '()))
         (define (mira-op op)
           (if (and (pair? op) (memq (car op) '(assign push)) (pair? (cdr op)) (pair? (cddr op))
                    (memq (cadr op) '(instrumentName shortInstrumentName midiInstrument)))
               (set! res (cons (corpus-cadena (caddr op)) res))))
         (for-each mira-op (ly:music-property m 'property-operations '()))
         (let recorre ((x m))
           (if (and (eq? (ly:music-property x 'name) 'PropertySet)
                    (memq (ly:music-property x 'symbol) '(instrumentName shortInstrumentName midiInstrument)))
               (set! res (cons (corpus-cadena (ly:music-property x 'value)) res)))
           (for-each recorre (corpus-hijos x)))
         (reverse res)))
     (define (alturas m)
       (let ((ps '()))
         (let recorre ((x m))
           (let ((p (ly:music-property x 'pitch)))
             (if (and (ly:pitch? p) (eq? (ly:music-property x 'name) 'NoteEvent))
                 (set! ps (cons (+ 60 (ly:pitch-semitones p)) ps))))
           (if (not (and (corpus-pentagrama? x) (not (eq? x m)) (ly:music-property x 'create-new #f)))
               (for-each recorre (corpus-hijos x))))
         ps))
     (define (recorre m padre dentro)
       (if (and (corpus-pentagrama-nuevo? m) (not dentro))
           (let* ((ps (alturas m))
                  (n (length ps)))
             (set! i (1+ i))
             (ly:message "PENTAGRAMA\t~a\t~a\t~a\t~a\t~a\t~a\t~a\t~a"
                         i (corpus-cadena (ly:music-property m 'context-id ""))
                         (string-join (pistas m) "|") padre n
                         (if (> n 0) (exact->inexact (/ (apply + ps) n)) 0)
                         (if (> n 0) (apply min ps) 0) (if (> n 0) (apply max ps) 0))
             (for-each (lambda (x) (recorre x padre #t)) (corpus-hijos m)))
           (let ((padre2 (if (and (eq? (ly:music-property m 'name) 'ContextSpeccedMusic)
                                  (not (corpus-pentagrama? m)))
                             (symbol->string (ly:music-property m 'context-type))
                             padre)))
             (for-each (lambda (x) (recorre x padre2 dentro)) (corpus-hijos m)))))
     (recorre musica "-" #f)
     musica))

%% \sondearPartituras: una línea por partitura capturada (número, título de su \header, notas).
sondearPartituras =
#(define-void-function () ()
   (let loop ((ss corpus-capturadas) (i 1))
     (if (pair? ss)
         (let* ((s (car ss))
                (h (ly:score-header s))
                (campo (lambda (k) (if (module? h)
                                       (corpus-cadena (if (module-defined? h k) (module-ref h k) ""))
                                       ""))))
           (ly:message "PARTITURA\t~a\t~a\t~a\t~a" i (campo 'piece) (campo 'title) (campo 'subtitle))
           (loop (cdr ss) (1+ i))))))

%% \sinSaltos \musica
%%   Quita los \break, \pageBreak, \noPageBreak… de la edición: no sirven con las repeticiones
%%   desplegadas y alguno hace fallar el reparto de páginas de LilyPond 2.24.
sinSaltos =
#(define-music-function (musica) (ly:music?)
   (music-filter
    (lambda (m) (not (memq (ly:music-property m 'name) '(LineBreakEvent PageBreakEvent PageTurnEvent))))
    musica))

%% --------------------------------------------------------------------------- repeticiones (auditoría)
%% Lo usan repertorio/corpus/auditar.py y tuberia.py (docs/investigacion/correccion-corpus.md).
%%
%% \plegarRepeticiones \musica
%%   Deja la música «como se imprime»: cada \repeat volta (o segno) pasa a música seguida con su
%%   cuerpo una vez y sus casillas a continuación; los \repeat unfold, percent y tremolo se
%%   despliegan (son escritura abreviada). De paso escribe en el registro, con su momento en esa
%%   línea de tiempo plegada (en redondas), lo que dice la fuente sobre la forma:
%%     CORPUS-PISTA      n  tipo  nombre  inicio  largo-plegado  largo-desplegado
%%     CORPUS-REPETICION n  momento  vueltas  largo-cuerpo  largos-casillas…
%%     CORPUS-BARRA      n  momento  tipo        (\bar con «:», repeticiones escritas con barras)
%%     CORPUS-ORDEN      n  momento  repeatCommands
%%     CORPUS-TEXTO      n  momento  texto       (\markup, \mark, \fine, \segnoMark, \codaMark…)
%%     CORPUS-TEMPO      n  momento  cuenta  unidad  texto
%%   n es la pista: el primer contexto que no es de grupo (Staff, Dynamics, Voice…).

#(define corpus-grupos '(Score PianoStaff GrandStaff StaffGroup ChoirStaff InnerStaffGroup
                         InnerChoirStaff Timing))

%% (los momentos, como fracción exacta: 33/4)
#(define (corpus-mom x) (ly:moment-main x))

#(define (corpus-texto-de x)
   (cond ((string? x) x)
         ((markup? x) (let ((s (markup->string x)))
                        (if (string-null? s) (ly:format "~a" x) s)))
         ((number? x) (number->string x))
         (else "")))

%% Las partituras capturadas traen el largo de cada música guardado (la propiedad 'length, que
%% LilyPond fija al crear el \score): tras cambiar repeticiones hay que borrarlo para que se
%% vuelva a calcular.
#(define (corpus-sin-largos! m)
   (ly:music-set-property! m 'length '())
   (let ((e (ly:music-property m 'element #f)))
     (if (ly:music? e) (corpus-sin-largos! e)))
   (for-each (lambda (x) (if (ly:music? x) (corpus-sin-largos! x))) (ly:music-property m 'elements '()))
   (for-each (lambda (x) (if (ly:music? x) (corpus-sin-largos! x))) (ly:music-property m 'articulations '()))
   m)

#(define (corpus-plegar m pos pista contador informar)
   ;; Devuelve la música plegada. `pista` es el número de pista en curso (o 0 fuera de pistas).
   (let ((nombre (ly:music-property m 'name)))
     (define (hijo! sym valor) (ly:music-set-property! m sym valor))
     (define (anota-eventos! lista)
       (for-each
        (lambda (a)
          (let ((n (ly:music-property a 'name)))
            (cond ((memq n '(TextScriptEvent MarkEvent SectionLabelEvent))
                   (informar "CORPUS-TEXTO" pista pos
                             (corpus-texto-de (or (ly:music-property a 'text #f)
                                                  (ly:music-property a 'label "")))))
                  ((memq n '(FineEvent SegnoMarkEvent CodaMarkEvent DalSegnoEvent))
                   (informar "CORPUS-TEXTO" pista pos (symbol->string n))))))
        lista))
     (cond
      ((or (music-is-of-type? m 'volta-repeated-music) (music-is-of-type? m 'segno-repeated-music))
       (let* ((cuerpo (corpus-plegar (ly:music-property m 'element) pos pista contador informar))
              (lb (ly:music-length cuerpo))
              (p (ly:moment-add pos lb))
              (casillas
               (map (lambda (c)
                      (let ((r (corpus-plegar c p pista contador informar)))
                        (set! p (ly:moment-add p (ly:music-length r)))
                        r))
                    (ly:music-property m 'elements '()))))
         (informar "CORPUS-REPETICION" pista pos
                   (string-join (map (lambda (x) (if (number? x) (number->string x) (ly:format "~a" x)))
                                     (append (list (ly:music-property m 'repeat-count) (corpus-mom lb))
                                             (map (lambda (c) (corpus-mom (ly:music-length c))) casillas)))
                                "\t"))
         (make-sequential-music (cons cuerpo casillas))))
      ((music-is-of-type? m 'repeated-music)
       (unfold-repeats '() m))
      ((memq nombre '(SequentialMusic SequentialAlternativeMusic))
       (let ((p pos))
         (let ((es (map (lambda (e)
                          (let ((r (corpus-plegar e p pista contador informar)))
                            (set! p (ly:moment-add p (ly:music-length r)))
                            r))
                        (ly:music-property m 'elements '()))))
           (if (eq? nombre 'SequentialMusic)
               (begin (hijo! 'elements es) m)
               (make-sequential-music es)))))
      ((eq? nombre 'SimultaneousMusic)
       (hijo! 'elements (map (lambda (e) (corpus-plegar e pos pista contador informar))
                             (ly:music-property m 'elements '())))
       m)
      ((and (eq? nombre 'ContextSpeccedMusic) (= pista 0)
            (not (memq (ly:music-property m 'context-type) corpus-grupos)))
       ;; una pista nueva
       (vector-set! contador 0 (1+ (vector-ref contador 0)))
       (let* ((n (vector-ref contador 0))
              (desplegada (ly:music-length (corpus-desplegar (corpus-sin-largos! (ly:music-deep-copy m)))))
              (r (corpus-plegar (ly:music-property m 'element) pos n contador informar)))
         (hijo! 'element r)
         (informar "CORPUS-PISTA" n pos
                   (ly:format "~a\t~a\t~a\t~a" (ly:music-property m 'context-type)
                              (let ((id (ly:music-property m 'context-id ""))) (if (string? id) id ""))
                              (number->string (corpus-mom (ly:music-length m))) (number->string (corpus-mom desplegada))))
         m))
      (else
       (cond
        ((eq? nombre 'BarEvent)
         (let ((t (ly:music-property m 'bar-type "")))
           (if (and (string? t) (string-index t #\:))
               (informar "CORPUS-BARRA" pista pos t))))
        ((and (eq? nombre 'PropertySet) (eq? (ly:music-property m 'symbol) 'whichBar))
         (let ((t (ly:music-property m 'value "")))
           (if (and (string? t) (string-index t #\:))
               (informar "CORPUS-BARRA" pista pos t))))
        ((and (eq? nombre 'PropertySet) (eq? (ly:music-property m 'symbol) 'repeatCommands))
         (informar "CORPUS-ORDEN" pista pos (ly:format "~s" (ly:music-property m 'value))))
        ((eq? nombre 'TempoChangeEvent)
         (let ((u (ly:music-property m 'tempo-unit #f))
               (c (ly:music-property m 'metronome-count #f)))
           (informar "CORPUS-TEMPO" pista pos
                     (ly:format "~a\t~a\t~a" (if (pair? c) (car c) (or c ""))
                                (if (ly:duration? u) (number->string (corpus-mom (ly:duration-length u))) "")
                                (corpus-texto-de (ly:music-property m 'text ""))))))
        ((memq nombre '(TextScriptEvent MarkEvent SectionLabelEvent FineEvent SegnoMarkEvent
                        CodaMarkEvent DalSegnoEvent))
         (anota-eventos! (list m))))
       (anota-eventos! (ly:music-property m 'articulations '()))
       (if (eq? nombre 'EventChord) (anota-eventos! (ly:music-property m 'elements '())))
       (let ((e (ly:music-property m 'element #f)))
         (if (ly:music? e) (hijo! 'element (corpus-plegar e pos pista contador informar))))
       (if (not (eq? nombre 'EventChord))
           (let ((es (ly:music-property m 'elements '())))
             (if (pair? es)
                 (hijo! 'elements (map (lambda (e) (corpus-plegar e pos pista contador informar)) es)))))
       m))))

#(define (corpus-informar-registro etiqueta pista pos resto)
   (ly:message "~a\t~a\t~a\t~a" etiqueta pista (number->string (corpus-mom pos)) resto))

plegarRepeticiones =
#(define-music-function (musica) (ly:music?)
   (corpus-plegar (corpus-sin-largos! musica) ZERO-MOMENT 0 (vector 0) corpus-informar-registro))

%% \desplegarTramos #'((desde . hasta) …) \musica
%%   El despliegue explícito: pliega la música (\plegarRepeticiones, sin registro) y la toca por
%%   tramos de esa línea de tiempo plegada, en redondas (fracciones exactas: 33/4). Cada pista
%%   (pentagrama, Dynamics…) se corta igual, así que sirve también cuando la fuente pone las
%%   repeticiones en una sola voz (una voz de silencios invisibles, una mano), cuando las escribe
%%   con barras (\bar ":|.") o con \set Score.repeatCommands, y para el *da capo*. Los tramos los
%%   calcula tuberia.py (auditar.py) y los escribe en el envoltorio.
#(define (corpus-numero-de-compas? x)
   (let ((n (ly:music-property x 'name)))
     (cond ((eq? n 'PropertySet) (eq? (ly:music-property x 'symbol) 'currentBarNumber))
           ((eq? n 'ContextSpeccedMusic)
            (let ((e (ly:music-property x 'element #f)))
              (and (ly:music? e) (eq? (ly:music-property e 'name) 'PropertySet)
                   (eq? (ly:music-property e 'symbol) 'currentBarNumber))))
           (else #f))))

#(define (corpus-tramo-pista musica desde hasta)
   ;; Como \recortarCompases (recortar.ly), pero los ajustes sin duración posteriores al tramo
   ;; se quitan (si no, un \time o un \partial de más adelante caería al final del tramo), y el
   ;; \partial solo se queda en el tramo que empieza en 0.
   (let ((m (ly:music-deep-copy musica)))
     (expand-repeat-chords! (list 'rhythmic-event) m)
     (if (ly:moment<? ZERO-MOMENT desde)
         (set! m (music-filter (lambda (x) (not (eq? (ly:music-property x 'name) 'PartialSet))) m)))
     ;; los \set Score.currentBarNumber de la fuente (numeración seguida entre movimientos)
     ;; volverían a sonar en cada tramo y la numeración daría saltos atrás (BWV 1017/4): fuera,
     ;; los compases se cuentan desde 1
     (set! m (music-filter (lambda (x) (not (corpus-numero-de-compas? x))) m))
     (let ((r (corpus-recortar m ZERO-MOMENT desde hasta (vector #f '()))))
       (if (= (length r) 1) (car r) (make-sequential-music r)))))

#(define (corpus-recortar m pos desde hasta est)
   (let* ((nombre (ly:music-property m 'name))
          (largo (ly:music-length m))
          (fin (ly:moment-add pos largo))
          (cero (equal? largo ZERO-MOMENT)))
     (cond
      ((eq? nombre 'SequentialMusic)
       (let bucle ((es (ly:music-property m 'elements '())) (p pos) (acc '()))
         (if (null? es)
             (begin (ly:music-set-property! m 'elements (reverse acc)) (list m))
             (let ((e (car es)))
               (bucle (cdr es) (ly:moment-add p (ly:music-length e))
                      (append (reverse (corpus-recortar e p desde hasta est)) acc))))))
      ((eq? nombre 'SimultaneousMusic)
       (ly:music-set-property! m 'elements
             (append-map (lambda (e)
                           (corpus-recortar e pos desde hasta (vector (vector-ref est 0) (vector-ref est 1))))
                         (ly:music-property m 'elements '())))
       (list m))
      ((and (not cero) (ly:music? (ly:music-property m 'element #f)) (not (eq? nombre 'TimeScaledMusic)))
       (let ((r (corpus-recortar (ly:music-property m 'element) pos desde hasta est)))
         (ly:music-set-property! m 'element (if (= (length r) 1) (car r) (make-sequential-music r)))
         (list m)))
      (cero
       (cond
        ((and (not (ly:moment<? pos desde)) (ly:moment<? pos hasta))
         (vector-set! est 1 (rc:sin-nombre (vector-ref est 1) nombre))
         (list m))
        ((not (ly:moment<? pos hasta)) '())
        ((memq nombre rc:unicos)
         (vector-set! est 1 (append (rc:sin-nombre (vector-ref est 1) nombre) (list m)))
         '())
        ((memq nombre rc:ajustes) (list m))
        (else '())))
      ((not (ly:moment<? desde fin))
       (let ((d (rc:dinamica m))) (if d (vector-set! est 0 d)))
       ;; una hoja con contenido (un \tuplet) puede llevar dentro un \change Staff: se conserva,
       ;; o la voz se queda en el otro pentagrama el resto del tramo (K. 379, tema)
       (corpus-cambios-dentro m))
      ((not (ly:moment<? pos hasta)) '())
      (else
       (let ((hoja (cond
                    ((ly:moment<? pos desde)
                     (let ((d (rc:dinamica m)))
                       (if d (vector-set! est 0 d))
                       (rc:silencio (ly:moment-sub (rc:min fin hasta) desde))))
                    ;; empieza en el tramo y acaba después (un s1*40 de una voz de marcas): se
                    ;; queda con lo que cabe (recortar.ly la dejaba entera y alargaba el tramo)
                    ((ly:moment<? hasta fin) (corpus-acortar m (ly:moment-sub hasta pos)))
                    (else m)))
             (d (vector-ref est 0))
             (pendientes (vector-ref est 1)))
         (if (and d (not (rc:dinamica hoja)))
             (rc:poner-dinamica! hoja (ly:music-deep-copy d)))
         (vector-set! est 0 #f)
         (vector-set! est 1 '())
         (append pendientes
                 (if (ly:moment<? pos desde) (corpus-cambios-dentro m) '())
                 (list hoja)))))))

#(define (corpus-cambios-dentro m)
   ;; los \change Staff que hay dentro de m, en orden (copias)
   (let recoge ((x m))
     (cond
      ((eq? (ly:music-property x 'name) 'ContextChange) (list (ly:music-deep-copy x)))
      (else
       (append
        (let ((e (ly:music-property x 'element #f))) (if (ly:music? e) (recoge e) '()))
        (append-map recoge (ly:music-property x 'elements '())))))))

#(define (corpus-acortar m largo)
   (let ((n (ly:music-property m 'name))
         (dur (ly:make-duration 0 0 (ly:moment-main largo))))
     (cond ((memq n '(NoteEvent RestEvent SkipEvent))
            (ly:music-set-property! m 'duration dur)
            m)
           ((eq? n 'EventChord)
            (for-each (lambda (x) (if (ly:duration? (ly:music-property x 'duration #f))
                                      (ly:music-set-property! x 'duration dur)))
                      (ly:music-property m 'elements '()))
            m)
           (else (rc:silencio largo)))))

#(define (corpus-tramos-en-pistas m tramos dentro)
   ;; Sustituye el contenido de cada pista por sus tramos seguidos.
   (let ((nombre (ly:music-property m 'name)))
     (cond
      ((and (eq? nombre 'ContextSpeccedMusic) (not dentro)
            (not (memq (ly:music-property m 'context-type) corpus-grupos)))
       (let ((e (ly:music-property m 'element)))
         (ly:music-set-property!
          m 'element
          (make-sequential-music
           (map (lambda (t) (corpus-tramo-pista e (ly:make-moment (car t)) (ly:make-moment (cdr t))))
                tramos)))
         m))
      (else
       (let ((e (ly:music-property m 'element #f)))
         (if (ly:music? e) (ly:music-set-property! m 'element (corpus-tramos-en-pistas e tramos dentro))))
       (let ((es (ly:music-property m 'elements '())))
         (if (and (pair? es) (not (eq? nombre 'EventChord)))
             (ly:music-set-property! m 'elements (map (lambda (x) (corpus-tramos-en-pistas x tramos dentro)) es))))
       m))))

desplegarTramos =
#(define-music-function (tramos musica) (list? ly:music?)
   (let ((plegada (corpus-sin-largos!
                   (corpus-plegar (corpus-sin-largos! musica) ZERO-MOMENT 0 (vector 0) (lambda args #f)))))
     (corpus-tramos-en-pistas plegada tramos #f)))

%% \ponerTempo #'(2 0 72) \musica
%%   Pone un \tempo de metrónomo (figura como ly:make-duration: 2 0 = negra, 2 1 = negra con
%%   puntillo; y la cuenta) al principio de la primera pista, para las fuentes que no lo traen
%%   en la música: sin él, el MIDI y los eventos van a negra = 60. Lo escribe tuberia.py con el
%%   campo `tempo_midi` del manifiesto.
ponerTempo =
#(define-music-function (tempo musica) (list? ly:music?)
   ;; Lo mismo que \tempo 4 = 72: el evento (para la partitura y los eventos) y la propiedad
   ;; tempoWholesPerMinute de Score (la que lee el MIDI). Va en paralelo y detrás de la música
   ;; de la pista para que el \time del principio ya se haya aplicado cuando suena el evento
   ;; (si no, el extractor ve el compás 1 con measureLength de 4/4).
   (let* ((hecho #f)
          (unidad (ly:make-duration (car tempo) (cadr tempo)))
          (tempo-ev (make-music 'TempoChangeEvent 'tempo-unit unidad 'metronome-count (caddr tempo)
                                'text '()))
          (ev (make-sequential-music
               (list tempo-ev
                     (make-music 'ContextSpeccedMusic 'context-type 'Score
                                 'element (make-music 'PropertySet 'symbol 'tempoWholesPerMinute
                                                      'value (ly:moment-mul (ly:make-moment (caddr tempo))
                                                                            (ly:duration-length unidad))))))))
     (define (pon m)
       (cond
        (hecho m)
        ((and (eq? (ly:music-property m 'name) 'ContextSpeccedMusic)
              (not (memq (ly:music-property m 'context-type) corpus-grupos)))
         (set! hecho #t)
         (ly:music-set-property! m 'element (make-simultaneous-music (list (ly:music-property m 'element) ev)))
         m)
        (else
         (let ((e (ly:music-property m 'element #f)))
           (if (ly:music? e) (ly:music-set-property! m 'element (pon e))))
         (let ((es (ly:music-property m 'elements '())))
           (if (and (pair? es) (not (eq? (ly:music-property m 'name) 'EventChord)))
               (ly:music-set-property! m 'elements (map pon es))))
         m)))
     (pon musica)))
