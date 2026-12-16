\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% W. A. Mozart: Sonata K. 545, III. Rondo (tema).
% Origen: c. 1–8 con la anacrusa, mano derecha (nota más aguda).
% Fuente: Mutopia, Sonata Facile K 545, 3.er mov.: https://www.mutopiaproject.org/ftp/MozartWA/KV545/K545-3/K545-3.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Sonata K. 545, III. Rondo (tema)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key c \major \time 2/4
    \partial 4 g'8 g' | % anacrusa
    e'8 r f' f' | % c. 1
    d'8 r c'16 d' e' c' | % c. 2
    a16 b c' cis' d' e' f' d' | % c. 3
    c'16 b a g g'8 g' | % c. 4
    e'8 r a' a' | % c. 5
    d'8 r a'16 g' f' e' | % c. 6
    cis'16 d' e' f' a c' b d' | % c. 7
    c'8 r \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
