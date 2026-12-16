\version "2.24.0"
% Corpus H8: J. S. Bach, Concierto de Brandeburgo n.º 1 BWV 1046, II. Adagio (re menor, 3/4, 39 compases).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Melodía: el diálogo del oboe 1 y el violino piccolo (este, ya en sonido real en la fuente).
% Sin trompas (tacet).
\include "fuentes-convertidas/brandenburgo1-adagio/Brandenburg1-2-lys/notes.ly"
\score {
  <<
    \new Staff = "oboe1" \OboeOneNotes
    \new Staff = "oboe2" \OboeTwoNotes
    \new Staff = "oboe3" \OboeThreeNotes
    \new Staff = "fagotto" \FagottoNotes
    \new Staff = "violino-piccolo" \ViolinoPiccoloNotes
    \new Staff = "violin1" \ViolinoOneNotes
    \new Staff = "violin2" \ViolinoTwoNotes
    \new Staff = "viola" \ViolaNotes
    \new Staff = "violoncello" \VioloncelloNotes
    \new Staff = "continuo" \ContinuoNotes
  >>
  \layout { }
  \midi { }
}
