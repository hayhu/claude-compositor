\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% A. Dvořák: Sinfonía n.º 9 op. 95, III. Scherzo: frase en mi mayor de la flauta.
% Origen: primera frase de la sección en mi mayor, flauta 1 (c. 68–75 según la cuenta de la fuente).
% Fuente: Mutopia, Symphony No. 9, maderas del Scherzo, copia del repositorio (repertorio/fuentes/dvorak-sinf9/Sym9-lys/woods.notesS.ily)
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo. Episodio, no el tema del Scherzo.

\header {
  title = "Sinfonía n.º 9 op. 95, III. Scherzo: frase en mi mayor de la flauta"
  composer = "A. Dvořák"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key e \major \time 3/4
    gis8 b b2~ | % c. 1
    b2 \tuplet 3/2 { cis'8 b fis } | % c. 2
    e2 fis4 | % c. 3
    gis8 b b2~ | % c. 4
    b8 e' dis' cis' b4~ | % c. 5
    b8 cis' b gis b4~ | % c. 6
    b8 gis fis gis b gis | % c. 7
    fis8 gis e2 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
