\version "2.24.0"
% Corpus H8: A. Vivaldi, Le quattro stagioni, La primavera RV 269, II. Largo e pianissimo sempre (do sostenido menor, 3/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% Sin el bajo cifrado (no son notas) ni el soneto.
\include "fuentes-convertidas/vivaldi-primavera/spring-lys/spring2.ly"
\include "fuentes-convertidas/vivaldi-primavera/spring-lys/spring2a.ly"
\include "fuentes-convertidas/vivaldi-primavera/spring-lys/spring2b.ly"
\include "fuentes-convertidas/vivaldi-primavera/spring-lys/spring2c.ly"
\include "fuentes-convertidas/vivaldi-primavera/spring-lys/spring2d.ly"
\score {
  \unfoldRepeats <<
    \new Staff = "solo" \ViolinoPrincipaleSpringTwo
    \new Staff = "violin1" \ViolinoPrimoSpringTwo
    \new Staff = "violin2" \ViolinoSecondoSpringTwo
    \new Staff = "viola" \AltoViolaSpringTwo
    \new Staff = "cello" \VioloncelloSpringTwo
  >>
  \layout { }
  \midi { }
}
