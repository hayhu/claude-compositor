\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% E. Satie: Gymnopédie n.º 2.
% Origen: c. 5–12, voz superior.
% Fuente: Mutopia, Gymnopédie No. 2: https://www.mutopiaproject.org/ftp/SatieE/gymnopedie_2/gymnopedie_2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Armadura sin alteraciones (la fuente la escribe como la menor); armonía modal, la frase cierra en do.

\header {
  title = "Gymnopédie n.º 2"
  composer = "E. Satie"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key c \major \time 3/4
    g'2. | % c. 1
    a'4 g' f' | % c. 2
    e'4 f' g' | % c. 3
    d'2. | % c. 4
    g'2. | % c. 5
    a'4 g' f' | % c. 6
    e'4 f' g' | % c. 7
    d'4 c'2 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
