\version "2.24.0"
% Corpus (tempo rápido): W. A. Mozart, Sonata para piano K. 331, III. Rondo alla turca: Allegretto (la menor – la mayor, 2/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: negra = 126 (la fuente no lo fija).
\include "corpus.ily"
\include "recortar.ly"
% La fuente comprueba el número de compás (\barNumberCheck #98), que con las repeticiones
% desplegadas ya no cuadra: aquí no comprueba nada.
barNumberCheck = #(define-music-function (n) (integer?) (make-music 'SequentialMusic 'elements '()))
% La fuente pone las notas en alemán (\language "deutsch"): sigue así tras el \include.
\include "fuentes-convertidas/mozart-alla-turca/KV331_3_RondoAllaTurca-lys/KV331_3_RondoAllaTurcaNotes.ly"
fuente = \desplegar \new PianoStaff <<
  \new Staff = "piano-der" { \time 2/4 \tempo "Allegretto" 4 = 126 \quitarTempos \right }
  \new Dynamics \dynamics
  \new Staff = "piano-izq" \left
>>
\score { \fuente \layout { } \midi { } }
