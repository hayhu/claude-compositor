\version "2.24.0"
% Corpus (tempo rápido): L. van Beethoven, Sonata para violonchelo y piano n.º 3 op. 69, II. Scherzo: Allegro molto (la menor, 3/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: blanca con puntillo = 100 (la fuente: blanca = 150 en el \midi, lo mismo).
% Fragmento: Scherzo – Trio – Scherzo, c. 1–305 (la fuente lo escribe todo de corrido: A 1–109, Trio 110–196, A 197–305); se omiten la 2.ª vuelta del Trio y la coda (c. 306–519).
\include "corpus.ily"
\include "recortar.ly"
\include "fuentes-convertidas/beethoven-op69-scherzo/cello.ly"
\include "fuentes-convertidas/beethoven-op69-scherzo/pianoone.ly"
\include "fuentes-convertidas/beethoven-op69-scherzo/pianotwo.ly"
fuente = \desplegar <<
  \new Staff = "cello" { \tempo "Allegro molto" 2. = 100 \quitarTempos \cello }
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoone
    \new Staff = "piano-izq" \pianotwo
  >>
>>
musica = \recortarCompases #(ly:make-moment 0) #(ly:make-moment 229) \fuente
\score { \musica \layout { } \midi { } }
