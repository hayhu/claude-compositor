%% Extractor de marcas de fraseo (frases-y-sentido).
%%
%% Se inyecta con -dinclude-settings=<este fichero>. Incluye el extractor normal
%% (herramientas/eventos.ly, que escribe <salida>.eventos.tsv) y, además, escribe
%% <salida>.fraseo.tsv con una línea por marca:
%%
%%   pentagrama  voz  compas  pos_compas  long_compas  momento  tipo  valor
%%
%%   fraseo    -1 | 1     ligadura de fraseo \( (inicio) o \) (fin)
%%   ligadura  -1 | 1     ligadura de expresión ( )
%%   respira   -          \breathe
%%   calderon  dur        \fermata sobre una nota o silencio (valor: duración en redondas)
%%   barra     "||"       barra especial (whichBar distinta de "|" y de "")
%%
%% Los momentos van en redondas, como en eventos.ly.

\include "../../../herramientas/eventos.ly"

#(define (fraseo-linea ctx tipo valor)
   (let* ((ahora (ly:context-current-moment ctx))
          (puerto (open-file (string-append (ly:parser-output-name) ".fraseo.tsv") "a")))
     (if (zero? (ly:moment-grace-numerator ahora))
         (begin
           (display
            (string-join
             (map eventos-limpiar
                  (list (eventos-id-contexto ctx)
                        (eventos-id-voz ctx)
                        (ly:context-property ctx 'currentBarNumber)
                        (eventos-num (ly:context-property ctx 'measurePosition))
                        (eventos-num (ly:context-property ctx 'measureLength))
                        (eventos-num ahora)
                        tipo
                        valor))
             "\t")
            puerto)
           (newline puerto)))
     (close-port puerto)))

#(define (fraseo-fraseo engraver event)
   (fraseo-linea (ly:translator-context engraver) "fraseo" (ly:event-property event 'span-direction)))

#(define (fraseo-ligadura engraver event)
   (fraseo-linea (ly:translator-context engraver) "ligadura" (ly:event-property event 'span-direction)))

#(define (fraseo-respira engraver event)
   (fraseo-linea (ly:translator-context engraver) "respira" "-"))

#(define (fraseo-calderon engraver event)
   (if (equal? (ly:format "~a" (ly:event-property event 'articulation-type)) "fermata")
       (fraseo-linea (ly:translator-context engraver) "calderon" "-")))

#(define fraseo-engraver
   (make-engraver
    (listeners
     (phrasing-slur-event . fraseo-fraseo)
     (slur-event . fraseo-ligadura)
     (breathing-event . fraseo-respira)
     (articulation-event . fraseo-calderon)
     (multi-measure-articulation-event . fraseo-calderon))))

#(define fraseo-barras
   (make-engraver
    ((process-music engraver)
     (let* ((ctx (ly:translator-context engraver))
            (b (ly:context-property ctx 'whichBar)))
       (if (and (string? b) (not (member b '("" "|"))))
           (fraseo-linea ctx "barra" b))))))

\layout {
  \context { \Voice \consists #fraseo-engraver }
  \context { \Staff \consists #fraseo-barras }
}
