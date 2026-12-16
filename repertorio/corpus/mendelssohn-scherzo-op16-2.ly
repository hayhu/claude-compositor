\version "2.24.0"
% Corpus (tempo rápido): F. Mendelssohn, 3 Fantasías o caprichos op. 16, n.º 2, Scherzo: Presto (mi menor, 4/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: negra = 168 (la fuente no lo fija).
\include "corpus.ily"
\include "recortar.ly"
\include "fuentes-convertidas/mendelssohn-scherzo-op16-2/mendelssohn-scherzo-eminor.ly"
fuente = \desplegar \new PianoStaff <<
  \new Staff = "piano-der" { \tempo "Presto" 4 = 168 \quitarTempos \upper }
  \new Staff = "piano-izq" \lower
>>
\score { \fuente \layout { } \midi { } }
