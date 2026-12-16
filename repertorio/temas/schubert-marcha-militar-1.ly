\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% F. Schubert: Marcha militar D 733 n.º 1 (tema).
% Origen: c. 7–22, primo, mano derecha (nota más aguda; 1.ª casilla).
% Fuente: Mutopia, Trois Marches militaires D 733 n.º 1, piano a 4 manos: https://www.mutopiaproject.org/ftp/SchubertF/D733/SchubertF-D733-1-TroisMarches/SchubertF-D733-1-TroisMarches.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo.

\header {
  title = "Marcha militar D 733 n.º 1 (tema)"
  composer = "F. Schubert"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 2/4
    a4 g8 fis | % c. 1
    e4 fis8 e | % c. 2
    d4 e8 fis | % c. 3
    a,8. b,16 a,8 r8 | % c. 4
    a4 g8 fis | % c. 5
    b4 a8 fis | % c. 6
    g8 a16 g fis8 g16 fis | % c. 7
    e16 e fis g a b cis' d' | % c. 8
    e'8 e'16 e' d'8 e' | % c. 9
    fis'8 g' a'4 | % c. 10
    e'8 fis' g'4 | % c. 11
    fis'8 e' d'4 | % c. 12
    e'8 e'16 e' d'8 e' | % c. 13
    fis'8 g' a'4 | % c. 14
    gis'8 a' b'8. cis''16 | % c. 15
    a'4 r4 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
