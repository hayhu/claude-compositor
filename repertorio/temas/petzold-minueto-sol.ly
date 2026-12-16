\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% C. Petzold (atrib. tradicional a J. S. Bach): Minueto en sol BWV Anh. 114 (Cuaderno de Anna Magdalena Bach).
% Origen: c. 1–8, mano derecha.
% Fuente: Mutopia, Menuet BWV Anh. 114: https://www.mutopiaproject.org/ftp/BachJS/BWVAnh114/anna-magdalena-04/anna-magdalena-04.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin mordentes ni la apoyatura del c. 8.

\header {
  title = "Minueto en sol BWV Anh. 114 (Cuaderno de Anna Magdalena Bach)"
  composer = "C. Petzold (atrib. tradicional a J. S. Bach)"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 3/4
    d'4 g8 a b c' | % c. 1
    d'4 g g | % c. 2
    e'4 c'8 d' e' fis' | % c. 3
    g'4 g g | % c. 4
    c'4 d'8 c' b a | % c. 5
    b4 c'8 b a g | % c. 6
    fis4 g8 a b g | % c. 7
    a2. \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
