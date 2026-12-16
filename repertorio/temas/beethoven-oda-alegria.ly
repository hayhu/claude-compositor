\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% L. van Beethoven: Sinfonía n.º 9 op. 125, IV, «Oda a la alegría» (tema).
% Origen: los 16 primeros compases del tema (sin la repetición de la segunda mitad).
% Fuente: Wikipedia (en), «Ode to Joy», partitura LilyPond del artículo (en sol; aquí en re, la tonalidad de la sinfonía); contrastada con Mutopia, «Ode to Joy» (himno SATB): https://www.mutopiaproject.org/ftp/BeethovenLv/ode/ode.ly (igual salvo el c. 12, que el himno simplifica sin la síncopa)
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Transportado de sol a re y una 8.ª arriba (como lo tocan los violines).

\header {
  title = "Sinfonía n.º 9 op. 125, IV, «Oda a la alegría» (tema)"
  composer = "L. van Beethoven"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 4/4
    fis'4 fis' g' a' | % c. 1
    a' g' fis' e' | % c. 2
    d' d' e' fis' | % c. 3
    fis'4. e'8 e'2 | % c. 4
    fis'4 fis' g' a' | % c. 5
    a' g' fis' e' | % c. 6
    d' d' e' fis' | % c. 7
    e'4. d'8 d'2 | % c. 8
    e'4 e' fis' d' | % c. 9
    e' fis'8 g' fis'4 d' | % c. 10
    e' fis'8 g' fis'4 e' | % c. 11
    d' e' a fis'~ | % c. 12
    fis' fis' g' a' | % c. 13
    a' g' fis' e' | % c. 14
    d' d' e' fis' | % c. 15
    e'4. d'8 d'2 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
