\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% J. Brahms: Vals op. 39 n.º 15.
% Origen: c. 1–8, mano derecha (nota más aguda).
% Fuente: Mutopia, Waltz No. 15 op. 39: https://www.mutopiaproject.org/ftp/BrahmsJ/O39/waltz-op39-15/waltz-op39-15.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Los c. 9–16 repiten la frase.

\header {
  title = "Vals op. 39 n.º 15"
  composer = "J. Brahms"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key aes \major \time 3/4
    c'4. aes8 aes c' | % c. 1
    c'4. aes8 aes c' | % c. 2
    des'8 ees'16 des' c'4 bes | % c. 3
    c'4. aes8 aes ees' | % c. 4
    f'4. c'8 c' ees' | % c. 5
    f'4. c'8 c' ees' | % c. 6
    g'8 f' ees'4 d' | % c. 7
    ees'4. g8 g c' \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
