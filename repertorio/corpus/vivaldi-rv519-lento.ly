\version "2.24.0"
% Corpus H8: A. Vivaldi, L'estro armonico op. 3 n.º 5 RV 519, II. Largo (la mayor, 4/4; empieza en fa sostenido menor).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Sin el violone (dobla al violonchelo en la misma octava escrita, con el bajo cifrado).
\include "../fuentes/vivaldi-op3/5/notes2.ily"
\score {
  \unfoldRepeats <<
    \new Staff = "violin1" << \pMarkings \violinI >>
    \new Staff = "violin2" << \pMarkings \violinII >>
    \new Staff = "violin3" << \pMarkings \violinIII >>
    \new Staff = "violin4" << \pMarkings \violinIV >>
    \new Staff = "viola1" << \pMarkings \violaI >>
    \new Staff = "viola2" << \pMarkings \violaII >>
    \new Staff = "cello" << \pMarkings \clef bass \cello >>
  >>
  \layout { }
  \midi { }
}
