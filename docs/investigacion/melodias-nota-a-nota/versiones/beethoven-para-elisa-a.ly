\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% L. van Beethoven: Para Elisa WoO 59, tema (c. 1–8).
% Origen: c. 1–8 con la anacrusa (1.ª casilla).
% Fuente: Mutopia, Für Elise WoO 59: https://www.mutopiaproject.org/ftp/BeethovenLv/WoO59/fur_Elise_WoO59/fur_Elise_WoO59.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Mano derecha completa (la melodía incluye el arpegio).

\header {
  title = "Para Elisa WoO 59, tema (c. 1–8)"
  composer = "L. van Beethoven"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key a \minor \time 3/8
    \partial 8 e'16 dis' | % anacrusa
    e'16 dis' e' b d' c' | % c. 1
    a8 r16 c e a | % c. 2
    b8 r16 e gis b | % c. 3
    c'8 r16 e e' dis' | % c. 4
    e'16 dis' e' b d' c' | % c. 5
    a8 r16 c e a | % c. 6
    b8 r16 e gis b | % c. 7
    a4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
