\version "2.24.0"
% Corpus (tempo rápido): O. Rieding, Concierto en si menor op. 35 para violín y piano, III. Allegro moderato (si menor, 4/4).
% Envoltorio: incluye las variables de la fuente de Mutopia (su copia convertida en fuentes-convertidas/,
% que rehace preparar_fuentes.py) y monta una partitura con pentagramas de nombre canónico.
% Tempo: negra = 120 (la fuente no lo fija).
\include "corpus.ily"
\include "recortar.ly"
% La fuente da el concierto en tres \score (Allegro moderato – Andante – Allegro moderato); este es el tercero.
\include "fuentes-convertidas/rieding-op35/rieding_opus_35-lys/rieding_opus_35_violin.ly"
\include "fuentes-convertidas/rieding-op35/rieding_opus_35-lys/rieding_opus_35_piano.ly"
fuente = \desplegar \renombrarPentagramas #'(("RHThree" . "piano-der") ("LHThree" . "piano-izq")) <<
  \new Staff = "violin" { \tempo "Allegro moderato" 4 = 120 \quitarTempos \violinThree }
  \new PianoStaff <<
    \new Staff = "RHThree" \quitarTempos \pianoRHThree
    \new Staff = "LHThree" \pianoLHThree
  >>
>>
\score { \fuente \layout { } \midi { } }
