\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% J. Brahms: Vals op. 39 n.º 10.
% Origen: c. 1–8, mano derecha (nota más aguda).
% Fuente: Mutopia, Waltz No. 10 op. 39: https://www.mutopiaproject.org/ftp/BrahmsJ/O39/waltz-op39-10/waltz-op39-10.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Vals op. 39 n.º 10"
  composer = "J. Brahms"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 3/4
    e8 fis e fis g a | % c. 1
    b4 a g | % c. 2
    fis8 g a b c' d' | % c. 3
    e'4 d' c' | % c. 4
    b8 d' f' a' f' d' | % c. 5
    b8 c' e' g' e' c' | % c. 6
    ais8 b d' g' d' b | % c. 7
    gis8 a c' a g fis \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
