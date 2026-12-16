\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% R. Schumann: Escenas de niños op. 15 n.º 5, «Glückes genug».
% Origen: c. 1–8 con la anacrusa, voz superior.
% Fuente: Mutopia, Kinderscenen – Glückes genug: https://www.mutopiaproject.org/ftp/SchumannR/O15/SchumannOp15No05/SchumannOp15No05.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La anacrusa final del c. 8 se cambia por un silencio.

\header {
  title = "Escenas de niños op. 15 n.º 5, «Glückes genug»"
  composer = "R. Schumann"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 2/4
    \partial 8 gis8 | % anacrusa
    a8 cis' fis' e' | % c. 1
    d'8 a r8 a | % c. 2
    a16 e e fis g8 b | % c. 3
    a8 fis e gis | % c. 4
    a4 r8 cis8 | % c. 5
    d8 fis b a | % c. 6
    g8 b e' d' | % c. 7
    cis'8 b a r8 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
