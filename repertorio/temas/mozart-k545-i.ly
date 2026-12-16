\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% W. A. Mozart: Sonata K. 545, I. Allegro (primer tema).
% Origen: c. 1–12, mano derecha.
% Fuente: Mutopia, Sonata Facile K 545, 1.er mov.: https://www.mutopiaproject.org/ftp/MozartWA/KV545/K545-1/K545-1.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin el trino del c. 4.

\header {
  title = "Sonata K. 545, I. Allegro (primer tema)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key c \major \time 4/4
    c'2 e'4 g' | % c. 1
    b4. c'16 d' c'4 r4 | % c. 2
    a'2 g'4 c'' | % c. 3
    g'4 f'8 e'16 f' e'4 r4 | % c. 4
    a8 b16 c' d' e' f' g' a' g' f' e' d' c' b a | % c. 5
    g8 a16 b c' d' e' f' g' f' e' d' c' b a g | % c. 6
    f8 g16 a b c' d' e' f' e' d' c' b a g f | % c. 7
    e8 f16 g a b c' d' e' d' c' b a g f e | % c. 8
    d8 e16 f g a b cis' d' a b cis' d' e' f' g' | % c. 9
    a'16 b' c'' b' a' g' f' e' f' g' a' g' f' e' d' c' | % c. 10
    b8 g' e' c' d' g' e' c' | % c. 11
    d'4 g' g r4 \bar "|." % c. 12
  }
  \layout { }
  \midi { }
}
