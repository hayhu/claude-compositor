\version "2.24.0"
% Corpus H8: A. Vivaldi, L'estro armonico op. 3 n.º 2 RV 578, III. Larghetto (sol menor, 3/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Sin \unfoldRepeats: `pMarkings` (compás, armadura y un compás de 1/16 para la anacrusa) no se
% repite y se desalinearía; se mide la repetición una sola vez.
% Sin el violone (dobla al violonchelo en la misma octava escrita, con el bajo cifrado).
\include "../fuentes/vivaldi-op3/2/notes3.ily"
\score {
  <<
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
