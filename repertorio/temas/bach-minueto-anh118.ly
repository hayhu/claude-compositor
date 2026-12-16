\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% Anónimo (atrib. J. S. Bach): Minueto en si bemol BWV Anh. 118 (Cuaderno de Anna Magdalena Bach).
% Origen: c. 1–8 (1.ª casilla), mano derecha.
% Fuente: Mutopia, Minuet in B-flat major BWV Anh. 118: https://www.mutopiaproject.org/ftp/BachJS/BWVAnh118/BWV-118/BWV-118.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin las apoyaturas.

\header {
  title = "Minueto en si bemol BWV Anh. 118 (Cuaderno de Anna Magdalena Bach)"
  composer = "Anónimo (atrib. J. S. Bach)"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key bes \major \time 3/4
    bes4 bes f8. g16 | % c. 1
    ees2 d4 | % c. 2
    c4 c'4. d'16 ees' | % c. 3
    a2 bes4 | % c. 4
    c'4 f ees' | % c. 5
    d'8 c' bes a bes4 | % c. 6
    ees'16 f' g'8 f' ees' d' ees' | % c. 7
    c'2. \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
