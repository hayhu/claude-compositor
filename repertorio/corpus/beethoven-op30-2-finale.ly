\version "2.24.0"
% Corpus (tempo rápido): L. van Beethoven, Sonata para violín y piano n.º 7 op. 30 n.º 2, IV. Finale: Allegro (do menor, 4/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: el de la fuente, blanca = 124 (su Presto final, blanca = 146, queda fuera del fragmento).
% Fragmento: c. 1–165: estribillo, primer episodio, vuelta del estribillo (c. 93) y episodio central, hasta la tercera entrada del estribillo (c. 166), que ya no se toma.
\include "corpus.ily"
\include "recortar.ly"
\include "fuentes-convertidas/beethoven-op30-2-finale/violin.ly"
\include "fuentes-convertidas/beethoven-op30-2-finale/pianoone.ly"
\include "fuentes-convertidas/beethoven-op30-2-finale/pianotwo.ly"
fuente = \desplegar <<
  \new Staff = "violin" \violin
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoone
    \new Staff = "piano-izq" \pianotwo
  >>
>>
musica = \recortarCompases #(ly:make-moment 0) #(ly:make-moment 331/2) \fuente
\score { \musica \layout { } \midi { } }
