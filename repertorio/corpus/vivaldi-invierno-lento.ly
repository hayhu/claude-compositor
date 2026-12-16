\version "2.24.0"
% Corpus H8: A. Vivaldi, Le quattro stagioni, L'inverno RV 297, II. Largo (mi bemol mayor, 4/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Sin el bajo cifrado (no son notas) ni el soneto.
\include "fuentes-convertidas/vivaldi-invierno/winter-lys/winter2.ly"
\include "fuentes-convertidas/vivaldi-invierno/winter-lys/winter2a.ly"
\include "fuentes-convertidas/vivaldi-invierno/winter-lys/winter2b.ly"
\include "fuentes-convertidas/vivaldi-invierno/winter-lys/winter2c.ly"
\include "fuentes-convertidas/vivaldi-invierno/winter-lys/winter2d.ly"
\score {
  \unfoldRepeats <<
    \new Staff = "solo" \ViolinoPrincipaleWinterTwo
    \new Staff = "violin1" \ViolinoPrimoWinterTwo
    \new Staff = "violin2" \ViolinoSecondoWinterTwo
    \new Staff = "viola" \AltoViolaWinterTwo
    \new Staff = "cello" \VioloncelloWinterTwo
  >>
  \layout { }
  \midi { }
}
