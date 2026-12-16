\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% E. Satie: Gymnopédie n.º 1.
% Origen: c. 5–12, voz superior.
% Fuente: Mutopia, Gymnopédie No. 1: https://www.mutopiaproject.org/ftp/SatieE/gymnopedie_1/gymnopedie_1.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La armadura de la fuente es la de si menor; la frase está en re mayor.

\header {
  title = "Gymnopédie n.º 1"
  composer = "E. Satie"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 3/4
    r4 fis' a' | % c. 1
    g'4 fis' cis' | % c. 2
    b4 cis' d' | % c. 3
    a2. | % c. 4
    fis2.~ | % c. 5
    fis2.~ | % c. 6
    fis2.~ | % c. 7
    fis2. \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
