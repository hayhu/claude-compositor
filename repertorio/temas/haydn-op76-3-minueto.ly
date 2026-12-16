\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% F. J. Haydn: Cuarteto op. 76 n.º 3, III. Menuetto (comienzo).
% Origen: c. 1–12 con la anacrusa, violín 1.
% Fuente: Mutopia, String Quartet op. 76 n.º 3, III, violín 1: https://www.mutopiaproject.org/ftp/HaydnFJ/O76/op76-n3/op76-n3-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin los adornos; la anacrusa final del c. 12 se cambia por un silencio.

\header {
  title = "Cuarteto op. 76 n.º 3, III. Menuetto (comienzo)"
  composer = "F. J. Haydn"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key c \major \time 3/4
    \partial 4 c'4 | % anacrusa
    b4 c' e' | % c. 1
    g2 c'4 | % c. 2
    d2 a4 | % c. 3
    g,4. a8 g f | % c. 4
    f4 e c' | % c. 5
    b4 c' e' | % c. 6
    f4 e a8 c' | % c. 7
    e'4 d' g' | % c. 8
    fis'4 g' a' | % c. 9
    gis'4 a' c''8 a' | % c. 10
    g'2 a'8 fis' | % c. 11
    g'4 r r \bar "|." % c. 12
  }
  \layout { }
  \midi { }
}
