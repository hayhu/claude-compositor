\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% J. Pachelbel: Canon en re (entrada del violín 1).
% Origen: c. 3–10, violín 1.
% Fuente: Mutopia, Canon per 3 Violini e Basso: https://www.mutopiaproject.org/ftp/PachelbelJ/Canon_per_3_Violini_e_Basso/Canon_per_3_Violini_e_Basso-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Canon en re (entrada del violín 1)"
  composer = "J. Pachelbel"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 4/4
    fis'4 e' d' cis' | % c. 1
    b4 a b cis' | % c. 2
    d'4 cis' b a | % c. 3
    g4 fis g e | % c. 4
    d8 fis a g fis d fis e | % c. 5
    d8 b, d a g b a g | % c. 6
    fis8 d e cis' d' fis' a' a | % c. 7
    b8 g a fis d d' d'8. cis'16 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
