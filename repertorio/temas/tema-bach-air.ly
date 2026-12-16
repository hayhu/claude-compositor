\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% J. S. Bach: Suite orquestal n.º 3 BWV 1068, Air (1.ª parte).
% Origen: c. 1–6, violín 1 (1.ª casilla).
% Fuente: Mutopia, Air BWV 1068, violín 1, copia del repositorio (repertorio/fuentes/air-bach/)
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sacado de los eventos del envoltorio del corpus (repertorio/corpus/bach-air.ly); sin acciaccaturas.
% OJO: esta pieza también está en repertorio/corpus.toml (corpus de entrenamiento).

\header {
  title = "Suite orquestal n.º 3 BWV 1068, Air (1.ª parte)"
  composer = "J. S. Bach"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 4/4
    fis'1~ | % c. 1
    fis'8 b'16 g'16 e'16 d'16 cis'16 d'16 cis'4 a4 | % c. 2
    a'2~ a'16 fis'16 c'16 b16 e'16 dis'16 a'16 g'16 | % c. 3
    g'2~ g'16 e'16 b16 a16 d'16 cis'16 g'16 fis'16 | % c. 4
    fis'4. gis'16 a'16 d'8 d'32 e'32 fis'16~ fis'16 e'16 e'16 d'16 | % c. 5
    cis'16 b16 b32 cis'32 d'16~ d'8 cis'16 b16 a2 \bar "|." % c. 6
  }
  \layout { }
  \midi { }
}
