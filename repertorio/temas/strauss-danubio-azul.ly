\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% J. Strauss (hijo): El Danubio azul op. 314, vals n.º 1 (tema).
% Origen: anacrusa + c. 1–16 del arreglo (vals n.º 1).
% Fuente: Mutopia, The Blue Danube Waltz (main theme), arreglo de N. Kouremenos sobre la reducción a 4 manos de Ch. Mondrup, transportado a do: https://www.mutopiaproject.org/ftp/StraussJJ/O314/blue_danube/blue_danube.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Devuelto a re mayor (la tonalidad original); la fuente es un arreglo simplificado, pero la línea de la melodía coincide con el tema.

\header {
  title = "El Danubio azul op. 314, vals n.º 1 (tema)"
  composer = "J. Strauss (hijo)"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 3/4
    \partial 4 d4 | % anacrusa
    d4 fis a | % c. 1
    a2 a'4 | % c. 2
    a'2 fis'4 | % c. 3
    fis'2 d4 | % c. 4
    d4 fis a | % c. 5
    a2 a'4 | % c. 6
    a'2 g'4 | % c. 7
    g'2 cis4 | % c. 8
    cis4 e b | % c. 9
    b2 b'4 | % c. 10
    b'2 g'4 | % c. 11
    g'2 cis4 | % c. 12
    cis4 e b | % c. 13
    b2 b'4 | % c. 14
    b'2 fis'4 | % c. 15
    fis'2 r4 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
