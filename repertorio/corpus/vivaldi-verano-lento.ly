\version "2.24.0"
% Corpus H8: A. Vivaldi, Le quattro stagioni, L'estate RV 315, II. Adagio e piano – Presto e forte (sol menor, 4/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Sin el bajo cifrado (no son notas) ni el soneto.
\include "fuentes-convertidas/vivaldi-verano/summer-lys/summer2.ly"
\include "fuentes-convertidas/vivaldi-verano/summer-lys/summer2a.ly"
\include "fuentes-convertidas/vivaldi-verano/summer-lys/summer2b.ly"
\include "fuentes-convertidas/vivaldi-verano/summer-lys/summer2c.ly"
\include "fuentes-convertidas/vivaldi-verano/summer-lys/summer2d.ly"
\score {
  \unfoldRepeats <<
    \new Staff = "solo" \ViolinoPrincipaleSummerTwo
    \new Staff = "violin1" \ViolinoPrimoSummerTwo
    \new Staff = "violin2" \ViolinoSecondoSummerTwo
    \new Staff = "viola" \AltoViolaSummerTwo
    \new Staff = "cello" \VioloncelloSummerTwo
  >>
  \layout { }
  \midi { }
}
