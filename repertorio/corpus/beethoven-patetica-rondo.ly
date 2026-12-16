\version "2.24.0"
% Corpus (tempo rápido): L. van Beethoven, Sonata para piano n.º 8 op. 13 «Patética», III. Rondo: Allegro (do menor, 2/2).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: blanca = 108, el del \midi de la fuente.
\include "corpus.ily"
\include "recortar.ly"
% La copia convertida no tiene el \score de la fuente.
\include "fuentes-convertidas/beethoven-patetica-rondo/pathetique-3.ly"
fuente = \desplegar \new PianoStaff <<
  \new Staff = "piano-der" { \tempo "Allegro" 2 = 108 \quitarTempos \top }
  \new Staff = "piano-izq" \bottom
>>
\score { \fuente \layout { } \midi { } }
