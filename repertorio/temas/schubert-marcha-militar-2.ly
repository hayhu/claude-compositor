\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% F. Schubert: Marcha militar D 733 n.º 2 (comienzo).
% Origen: c. 1–8, primo, mano derecha (nota más aguda).
% Fuente: Mutopia, Trois Marches militaires D 733 n.º 2: https://www.mutopiaproject.org/ftp/SchubertF/D733/SchubertF-D733-2-TroisMarches/SchubertF-D733-2-TroisMarches.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo. Sin trinos.

\header {
  title = "Marcha militar D 733 n.º 2 (comienzo)"
  composer = "F. Schubert"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 4/4
    d'8 d'16 d' d'8 e' d'4 b4 | % c. 1
    c'8 b16 c' d'8 c' b8 g a8 g32 a b c' | % c. 2
    d'8 d'16 d' d'8 e' d'4 g'4 | % c. 3
    fis'8 e'16 fis' b'8 dis' e'4 r4 | % c. 4
    e8 e16 e e8 e e8 fis16 r16 d4 | % c. 5
    d16 cis b, a, b,8 cis cis4 d8 r8 | % c. 6
    a8 a16 a a8 a a2 | % c. 7
    a4 b8 cis' d'2 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
