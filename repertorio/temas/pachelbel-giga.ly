\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% J. Pachelbel: Giga para 3 violines y bajo (entrada del violín 1).
% Origen: c. 3–6, violín 1.
% Fuente: Mutopia, Gigue, violín 1: https://www.mutopiaproject.org/ftp/PachelbelJ/PachelbelGigue/PachelbelGigue-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% 4 compases de 12/8 (= 8 de 6/8). Los dos mi de los c. 5–6 van sin ligadura, como en la fuente.

\header {
  title = "Giga para 3 violines y bajo (entrada del violín 1)"
  composer = "J. Pachelbel"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 12/8
    r2. d''4 cis''8 b' cis'' a' | % c. 1
    g'8 a' fis' e' fis' d' cis'4. d'4 e'8 | % c. 2
    fis'8 g' e' d' e' cis' b a b e4. | % c. 3
    e4. r4. r2. \bar "|." % c. 4
  }
  \layout { }
  \midi { }
}
