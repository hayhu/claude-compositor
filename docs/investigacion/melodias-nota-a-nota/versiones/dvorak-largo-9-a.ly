\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% A. Dvořák: Sinfonía n.º 9 op. 95, II. Largo (tema del corno inglés).
% Origen: c. 7–18, corno inglés.
% Fuente: Mutopia, Symphony No. 9, copia del repositorio (repertorio/fuentes/dvorak-sinf9/), corno inglés en sonido real: https://www.mutopiaproject.org/ftp/DvorakA/O95/Sym9/Sym9-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sacado de los eventos del envoltorio del corpus (repertorio/corpus/dvorak-sinf9-largo.ly).
% OJO: esta pieza también está en repertorio/corpus.toml (corpus de entrenamiento).

\header {
  title = "Sinfonía n.º 9 op. 95, II. Largo (tema del corno inglés)"
  composer = "A. Dvořák"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key des \major \time 4/4
    f8. aes16 bes4 f8. ees16 des4 | % c. 1
    ees8. f16 aes8. f16 ees2 | % c. 2
    f8. aes16 aes4 f8. ees16 des4 | % c. 3
    ees8 f8 ees8. des16 des2 | % c. 4
    bes8. des'16 des'4 c'8 aes8 bes4 | % c. 5
    bes8 des'8 c'8 aes8 bes2 | % c. 6
    bes8. des'16 des'4 c'8 aes8 bes4 | % c. 7
    bes8 des'8 c'8 aes8 bes2 | % c. 8
    f8. aes16 aes4 f8 ees8 des4 | % c. 9
    ees8. f16 aes8. f16 ees2 | % c. 10
    f8. aes16 aes4 des'8. ees'16 f'4 | % c. 11
    ees'8. des'16 ees'8 bes8 des'2 \bar "|." % c. 12
  }
  \layout { }
  \midi { }
}
