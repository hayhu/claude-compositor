\version "2.24.0"
% Banco de discriminación: O. Rieding, Concierto en si menor op. 35, movimiento 2 (envoltorio como
% repertorio/corpus/rieding-op35-allegro.ly; la fuente no fija el metrónomo: 4. = 46, editorial).
\include "../../../repertorio/corpus/corpus.ily"
\include "recortar.ly"
\include "../../../repertorio/corpus/fuentes-convertidas/rieding-op35/rieding_opus_35-lys/rieding_opus_35_violin.ly"
\include "../../../repertorio/corpus/fuentes-convertidas/rieding-op35/rieding_opus_35-lys/rieding_opus_35_piano.ly"
fuente = \desplegar \renombrarPentagramas #'(("RHTwo" . "piano-der") ("LHTwo" . "piano-izq")) <<
  \new Staff = "violin" { \tempo 4. = 46 \quitarTempos \violinTwo }
  \new PianoStaff <<
    \new Staff = "RHTwo" \quitarTempos \pianoRHTwo
    \new Staff = "LHTwo" \pianoLHTwo
  >>
>>
\score { \fuente \layout { } \midi { } }
