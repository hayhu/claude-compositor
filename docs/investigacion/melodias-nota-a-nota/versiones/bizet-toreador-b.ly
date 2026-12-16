\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% G. Bizet: Carmen, preludio: estribillo del Toreador.
% Origen: primeros 8 compases de la sección del Toreador (sistemas 5-1b a 6-2b de la fuente), voz superior.
% Fuente: Mutopia, Carmen – Prelude, reducción para piano: https://www.mutopiaproject.org/ftp/BizetG/prelude/prelude.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin la acciaccatura del c. 3.

\header {
  title = "Carmen, preludio: estribillo del Toreador"
  composer = "G. Bizet"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key f \major \time 2/4
    c'4 d'8. c'16 | % c. 1
    a4 a4 | % c. 2
    a8. g16 a8. bes16 | % c. 3
    c'4~ c'8 r | % c. 4
    bes4 g8. c'16 | % c. 5
    a4~ a8 r | % c. 6
    f4 d8. g16 | % c. 7
    c4~ c8 r \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
