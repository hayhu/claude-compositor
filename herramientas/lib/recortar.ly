%% \recortarCompases: un tramo de la música, entre dos momentos, como si empezara en el c. 1.
%%
%% Lo usa herramientas/cuaderno.py para sacar de bocetos.ly cada candidato de tema en su propio
%% .ly (para analizarlo y para el kit de escucha a ciegas) sin copiar el texto de sus compases:
%%
%%   \include "recortar.ly"
%%   partitura = \recortarCompases #(ly:make-moment 2) #(ly:make-moment 4) \partitura
%%   audio = \recortarCompases #(ly:make-moment 2) #(ly:make-moment 4) \audio
%%
%% Los momentos van en redondas desde el comienzo (en 4/4, el c. 9 empieza en 8). Qué hace:
%%   - las notas, silencios y acordes que empiezan en [desde, hasta) se quedan; los de antes y
%%     los de después se quitan; los que empiezan antes y entran en el tramo se cambian por un
%%     silencio invisible (s) de lo que queda dentro;
%%   - los ajustes sin duración (\key, \time, \clef, \set…) se quedan siempre, en su orden;
%%     del \tempo y del cambio de tonalidad anteriores al tramo, solo el último;
%%   - las marcas de ensayo, las barras y las notas de adorno, solo dentro del tramo;
%%   - cada voz arrastra la última dinámica que sonó antes del tramo a su primera nota (o
%%     silencio), si esta no trae la suya: así un candidato que no repite su «p» suena igual
%%     que si se tocara dentro de los bocetos.
%% Los tresillos (\tuplet) cuentan como una sola nota. Las ligaduras de expresión o de pedal
%% cortadas por el borde pueden dar avisos de LilyPond: cuaderno.py no los cuenta.

\version "2.24.0"

#(define (rc:nombre m) (ly:music-property m 'name))

#(define rc:ajustes
   '(ContextSpeccedMusic PropertySet PropertyUnset OverrideProperty RevertProperty
     TimeSignatureMusic ApplyContext ContextChange))

#(define rc:unicos '(TempoChangeEvent KeyChangeEvent))

#(define (rc:posteventos m)
   (if (eq? (rc:nombre m) 'EventChord)
       (ly:music-property m 'elements '())
       (ly:music-property m 'articulations '())))

#(define (rc:dinamica m)
   (let ((ds (filter (lambda (x) (eq? (rc:nombre x) 'AbsoluteDynamicEvent)) (rc:posteventos m))))
     (if (null? ds) #f (car (last-pair ds)))))

#(define (rc:poner-dinamica! m d)
   (if (eq? (rc:nombre m) 'EventChord)
       (set! (ly:music-property m 'elements) (append (ly:music-property m 'elements '()) (list d)))
       (set! (ly:music-property m 'articulations) (append (ly:music-property m 'articulations '()) (list d)))))

#(define (rc:silencio largo)
   (make-music 'SkipEvent 'duration (ly:make-duration 0 0 (ly:moment-main largo))))

#(define (rc:min x y) (if (ly:moment<? x y) x y))

#(define (rc:sin-nombre lista nombre)
   (filter (lambda (x) (not (eq? (rc:nombre x) nombre))) lista))

%% est: (vector dinámica-pendiente eventos-pendientes). Devuelve la lista de músicas que
%% sustituyen a m (vacía si se quita).
#(define (rc:recortar m pos desde hasta est)
   (let* ((nombre (rc:nombre m))
          (largo (ly:music-length m))
          (fin (ly:moment-add pos largo))
          (cero (equal? largo ZERO-MOMENT)))
     (cond
      ((eq? nombre 'SequentialMusic)
       (let bucle ((es (ly:music-property m 'elements '())) (p pos) (acc '()))
         (if (null? es)
             (begin (set! (ly:music-property m 'elements) (reverse acc)) (list m))
             (let ((e (car es)))
               (bucle (cdr es) (ly:moment-add p (ly:music-length e))
                      (append (reverse (rc:recortar e p desde hasta est)) acc))))))
      ((eq? nombre 'SimultaneousMusic)
       (set! (ly:music-property m 'elements)
             (append-map (lambda (e)
                           (rc:recortar e pos desde hasta (vector (vector-ref est 0) (vector-ref est 1))))
                         (ly:music-property m 'elements '())))
       (list m))
      ((and (not cero) (ly:music? (ly:music-property m 'element #f)) (not (eq? nombre 'TimeScaledMusic)))
       (let ((r (rc:recortar (ly:music-property m 'element) pos desde hasta est)))
         (set! (ly:music-property m 'element)
               (if (= (length r) 1) (car r) (make-sequential-music r)))
         (list m)))
      (cero
       (cond
        ((and (not (ly:moment<? pos desde)) (ly:moment<? pos hasta))
         (vector-set! est 1 (rc:sin-nombre (vector-ref est 1) nombre))
         (list m))
        ((memq nombre rc:unicos)
         (if (ly:moment<? pos desde)
             (vector-set! est 1 (append (rc:sin-nombre (vector-ref est 1) nombre) (list m))))
         '())
        ((memq nombre rc:ajustes) (list m))
        (else '())))
      ((not (ly:moment<? desde fin))          ; termina antes del tramo
       (let ((d (rc:dinamica m))) (if d (vector-set! est 0 d)))
       '())
      ((not (ly:moment<? pos hasta)) '())     ; empieza después
      (else
       (let ((hoja (if (ly:moment<? pos desde)
                       (let ((d (rc:dinamica m)))
                         (if d (vector-set! est 0 d))
                         (rc:silencio (ly:moment-sub (rc:min fin hasta) desde)))
                       m))
             (d (vector-ref est 0))
             (pendientes (vector-ref est 1)))
         (if (and d (not (rc:dinamica hoja)))
             (rc:poner-dinamica! hoja (ly:music-deep-copy d)))
         (vector-set! est 0 #f)
         (vector-set! est 1 '())
         (append pendientes (list hoja)))))))

recortarCompases =
#(define-music-function (desde hasta musica) (ly:moment? ly:moment? ly:music?)
   (let ((m (ly:music-deep-copy musica)))
     (expand-repeat-chords! (list 'rhythmic-event) m)
     (let ((r (rc:recortar m ZERO-MOMENT desde hasta (vector #f '()))))
       (if (= (length r) 1) (car r) (make-sequential-music r)))))
