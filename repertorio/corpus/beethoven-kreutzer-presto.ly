\version "2.24.0"
% Corpus (tempo rápido): L. van Beethoven, Sonata para violín y piano n.º 9 op. 47 «Kreutzer», III. Presto (la mayor, 6/8).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: negra con puntillo = 160 (la fuente: negra = 252, es decir, negra con puntillo = 168); los compases Adagio de la exposición no llevan tempo propio en la fuente y suenan al del Presto.
% Fragmento: la exposición, c. 1–174 (sin la 1.ª casilla ni la repetición).
\include "corpus.ily"
\include "recortar.ly"
\include "fuentes-convertidas/kreutzer-presto/violin.ly"
\include "fuentes-convertidas/kreutzer-presto/pianoone.ly"
\include "fuentes-convertidas/kreutzer-presto/pianotwo.ly"
fuente = \desplegar <<
  \new Staff = "violin" { \tempo "Presto" 4. = 160 \quitarTempos \violin }
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoone
    \new Staff = "piano-izq" \pianotwo
  >>
>>
musica = \recortarCompases #(ly:make-moment 0) #(ly:make-moment 251/2) \fuente
\score { \musica \layout { } \midi { } }
