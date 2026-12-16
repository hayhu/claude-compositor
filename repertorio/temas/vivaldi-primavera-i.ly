\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% A. Vivaldi: La primavera RV 269, I. Allegro (ritornello).
% Origen: c. 1–13 con la anacrusa, violín 1.
% Fuente: Mutopia, Le quattro stagioni, La primavera, violín 1, copia del repositorio (repertorio/fuentes/vivaldi-primavera/spring-lys/spring1a.ly)
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo. Sin trinos.

\header {
  title = "La primavera RV 269, I. Allegro (ritornello)"
  composer = "A. Vivaldi"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key e \major \time 4/4
    \partial 8 e8 | % anacrusa
    gis8 gis gis fis16 e b4. b16 a | % c. 1
    gis8 gis gis fis16 e b4. b16 a | % c. 2
    gis8 a16 b a8 gis fis dis b, e | % c. 3
    gis8 gis gis fis16 e b4. b16 a | % c. 4
    gis8 gis gis fis16 e b4. b16 a | % c. 5
    gis8 a16 b a8 gis fis4 r8 e | % c. 6
    b8 a16 gis a8 b cis' b4 e8 | % c. 7
    b8 a16 gis a8 b cis' b4 e8 | % c. 8
    cis'8 b4 a8 gis fis16 e fis4 | % c. 9
    e4 r8 e b8 a16 gis a8 b | % c. 10
    cis'8 b4 e8 b8 a16 gis a8 b | % c. 11
    cis'8 b4 e8 cis'8 b4 a8 | % c. 12
    gis8 fis16 e fis4 e4 r4 \bar "|." % c. 13
  }
  \layout { }
  \midi { }
}
