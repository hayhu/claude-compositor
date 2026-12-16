\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% F. Ries: Wiegenlied (canción de cuna) para voz y piano.
% Origen: c. 1–12 con la anacrusa, la voz.
% Fuente: Mutopia, Wiegenlied de F. Ries: https://www.mutopiaproject.org/ftp/RiesF/ries-wiegenlied/ries-wiegenlied.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin las acciaccaturas.

\header {
  title = "Wiegenlied (canción de cuna) para voz y piano"
  composer = "F. Ries"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key f \major \time 4/4
    \partial 4 c4 | % anacrusa
    a4 a c' c' | % c. 1
    bes8 a bes d' g4. c'8 | % c. 2
    f'4. f8 a4. g8 | % c. 3
    g2 r4 c4 | % c. 4
    a4 a c' c' | % c. 5
    bes8 a bes d' g2 | % c. 6
    a4 a8 a a4. a8 | % c. 7
    a2. a4 | % c. 8
    g4. g8 d'4. d'8 | % c. 9
    c'2. a4 | % c. 10
    g4. g8 c'4. c'8 | % c. 11
    f2 r2 \bar "|." % c. 12
  }
  \layout { }
  \midi { }
}
