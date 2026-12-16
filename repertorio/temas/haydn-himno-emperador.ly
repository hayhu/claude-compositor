\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% F. J. Haydn: Cuarteto op. 76 n.º 3 «Emperador», II (himno «Gott erhalte»).
% Origen: c. 1–12 con la anacrusa, violín 1.
% Fuente: Mutopia, String Quartet op. 76 n.º 3, II, violín 1: https://www.mutopiaproject.org/ftp/HaydnFJ/O76/op76-n3/op76-n3-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin el grupeto del c. 3; la anacrusa del c. 12 se cambia por un silencio.

\header {
  title = "Cuarteto op. 76 n.º 3 «Emperador», II (himno «Gott erhalte»)"
  composer = "F. J. Haydn"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 2/2
    \partial 2 g4. a8 | % anacrusa
    b4 a c' b | % c. 1
    a8 fis g4 e' d' | % c. 2
    c'4 b a b8 g | % c. 3
    d'2 g4. a8 | % c. 4
    b4 a c' b | % c. 5
    a8 fis g4 e' d' | % c. 6
    c'4 b a b8 g | % c. 7
    d'2 a4 b | % c. 8
    a8 fis d4 c' b | % c. 9
    a8 fis d4 d' c' | % c. 10
    b4. b8 cis'4 cis'8 d' | % c. 11
    d'2 r2 \bar "|." % c. 12
  }
  \layout { }
  \midi { }
}
