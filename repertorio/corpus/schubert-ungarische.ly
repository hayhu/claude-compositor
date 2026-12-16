\version "2.24.0"
% Corpus (tempo rápido): F. Schubert, Ungarische Melodie D 817 (si menor, 2/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: negra = 76, el de la fuente.
\include "corpus.ily"
\include "recortar.ly"
% La fuente pone las notas en alemán (\language "deutsch"): sigue así tras el \include.
\include "fuentes-convertidas/schubert-ungarische/Ungarische.ly"
% Corregido (docs/investigacion/correccion-corpus.md): la fuente escribe la repetición de los
% c. 1-24 con una barra (\bar ":|."), sin \repeat, y \desplegar no la veía: \desplegarTramos
% (tramos de repertorio/corpus/auditar.py --tramos schubert-ungarische).
tramos = #'((0 . 12) (0 . 103/2))
fuente = \desplegarTramos \tramos \new PianoStaff <<
  \new Staff = "piano-der" << \global \clef treble { \tempo "Allegretto" 4 = 76 \quitarTempos \melody } >>
  \new Dynamics \dynamics
  \new Staff = "piano-izq" << \global \clef bass \accompaniment >>
>>
\score { \fuente \layout { } \midi { } }
