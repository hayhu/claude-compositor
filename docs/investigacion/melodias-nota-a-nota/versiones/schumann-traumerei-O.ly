\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% R. Schumann: Escenas de niños op. 15 n.º 7, «Träumerei».
% Origen: c. 1–8 con la anacrusa, voz superior (nota más aguda).
% Fuente: Mutopia, Kinderscenen – Träumerei: https://www.mutopiaproject.org/ftp/SchumannR/O15/SchumannOp15No07/SchumannOp15No07.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La anacrusa final del c. 8 se cambia por un silencio.

\header {
  title = "Escenas de niños op. 15 n.º 7, «Träumerei»"
  composer = "R. Schumann"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key f \major \time 4/4
    \partial 4 c4 | % anacrusa
    f2~ f8 e f a | % c. 1
    c'8 f' f'2 e'8 d' | % c. 2
    c'8 f' g a bes d' f g | % c. 3
    a8 c' g2 c4 | % c. 4
    f2~ f8 e f a | % c. 5
    c'8 a' a'4. g'8 f' e' | % c. 6
    f'8 a' d' f' e'4. ees'8 | % c. 7
    d'4 e' c'4 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
