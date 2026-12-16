\version "2.24.0"
% Corpus H8: A. Dvořák, Cuarteto de cuerda n.º 12 op. 96 «Americano», II. Lento (re menor, 6/8).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/markup.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/globals.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/02_DvorakAmericanQuartet_Mvt2_Voix1.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/02_DvorakAmericanQuartet_Mvt2_Voix2.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/02_DvorakAmericanQuartet_Mvt2_Voix3.ily"
\include "fuentes-convertidas/dvorak-op96/dvorak-o96-lys/parts/02_DvorakAmericanQuartet_Mvt2_Voix4.ily"
\score {
  \unfoldRepeats <<
    \new Staff = "violin1" << \globalMvtDeux \MvtDeuxVoixUne >>
    \new Staff = "violin2" << \globalMvtDeux \MvtDeuxVoixDeux >>
    \new Staff = "viola" << \globalMvtDeux \MvtDeuxVoixTrois >>
    \new Staff = "cello" << \globalMvtDeux \MvtDeuxVoixQuatre >>
  >>
  \layout { }
  \midi { }
}
