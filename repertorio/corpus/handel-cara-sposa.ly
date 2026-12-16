\version "2.24.0"
% Corpus H8: G. F. Händel, Rinaldo, «Cara sposa» (aria; Largo en mi menor, 3/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la fuente de Mutopia (sin copiarla,
% o de su copia convertida en fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
\include "corpus.ily"
% La fuente sigue con la sección central (Allegro, 4/4) y el da capo: el manifiesto mide solo el
% Largo (compases = "1-81"). La copia convertida no tiene el \score de la fuente.
\include "fuentes-convertidas/cara-sposa/CaraSposa.ly"
\score {
  <<
    \nombrar "violin1" \staffViolin
    \nombrar "violin2" \staffViolinII
    \nombrar "viola" \staffViola
    \nombrar "voz" \staffSoprano
    \nombrar "cello" \staffCello
  >>
  \layout { }
  \midi { }
}
