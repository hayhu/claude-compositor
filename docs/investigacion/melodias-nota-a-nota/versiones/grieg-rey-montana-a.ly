\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% E. Grieg: Peer Gynt op. 46 n.º 4, «En la gruta del rey de la montaña» (tema).
% Origen: c. 2–9, mano derecha (nota más aguda).
% Fuente: Mutopia, In the Hall of the Mountain King, versión para piano de Grieg: https://www.mutopiaproject.org/ftp/GriegE/O46/Dans_l_antre_du_roi_de_la_montagne/Dans_l_antre_du_roi_de_la_montagne.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Dos 8.as arriba (la fuente lo escribe en el registro grave).

\header {
  title = "Peer Gynt op. 46 n.º 4, «En la gruta del rey de la montaña» (tema)"
  composer = "E. Grieg"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key b \minor \time 4/4
    b,8 cis d e fis d fis4 | % c. 1
    eis8 cis eis4 e8 cis e4 | % c. 2
    b,8 cis d e fis d fis b | % c. 3
    a8 fis d fis a2 | % c. 4
    b8 cis' d' e' fis' d' fis'4 | % c. 5
    eis'8 cis' eis'4 e'8 c' e'4 | % c. 6
    b8 cis' d' e' fis' d' fis' b' | % c. 7
    a'8 fis' d' fis' a'2 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
