\version "2.24.0"
% Corpus H8: A. Dvořák, Sinfonía n.º 9 op. 95 «Del Nuevo Mundo», II. Largo (re bemol mayor, 4/4).
% Envoltorio para perfil_estilo.py: incluye las variables de la copia convertida de la fuente de
% Mutopia (fuentes-convertidas/) y monta una partitura con pentagramas de nombre fijo.
% Los instrumentos transpositores (corno inglés/oboe 2, clarinetes, trompas, trompetas) se pasan
% a sonido real con \aSonido, y el contrabajo se baja una octava: el extractor lee la altura escrita.
% Sin timbales.
\include "corpus.ily"
\include "fuentes-convertidas/dvorak-sinf9/Sym9-lys/header.ily"
% La fuente define \trCueWhile con un argumento que 2.24 ya no acepta (pide una altura): se
% redefine sin la nota guía (aquí se quitan todas con \killCues), solo con la música propia.
trCueWhile = #(define-music-function (instrumento nombre dir altura musica)
                (string? string? ly:dir? ly:pitch? ly:music?) musica)
\include "fuentes-convertidas/dvorak-sinf9/Sym9-lys/woods.notesL.ily"
\include "fuentes-convertidas/dvorak-sinf9/Sym9-lys/brass.notesL.ily"
\include "fuentes-convertidas/dvorak-sinf9/Sym9-lys/strings.notesL.ily"
\include "fuentes-convertidas/dvorak-sinf9/Sym9-lys/percussion.notesL.ily"
\score {
  \keepWithTag #'score \killCues \unfoldRepeats <<
    \new Devnull \conductormL
    \new Staff = "flautas" << \fluteImL \fluteIImL >>
    \new Staff = "oboe" \oboeImL
    \new Staff = "corno-ingles" \aSonido \oboeIImL
    \new Staff = "clarinetes" \aSonido << \clarinetImL \clarinetIImL >>
    \new Staff = "fagotes" << \bassoonImL \bassoonIImL >>
    \new Staff = "trompas" \aSonido << \hornImL \hornIImL \hornIIImL \hornIVmL >>
    \new Staff = "trompetas" \aSonido << \trumpetImL \trumpetIImL >>
    \new Staff = "trombones" << \tromboneImL \tromboneIImL \bassTrombonemL \tubamL >>
    \new Staff = "violin1" \violinImL
    \new Staff = "violin2" \violinIImL
    \new Staff = "viola" \violamL
    \new Staff = "cello" \cellomL
    \new Staff = "contrabajo" \transpose c c, \bassmL
  >>
  \layout { }
  \midi { }
}
