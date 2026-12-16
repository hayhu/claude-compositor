\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% W. A. Mozart: Sonata K. 545, II. Andante (comienzo).
% Origen: c. 1–8, mano derecha.
% Fuente: Mutopia, Sonata Facile K 545, 2.º mov.: https://www.mutopiaproject.org/ftp/MozartWA/KV545/K545-2/K545-2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Sonata K. 545, II. Andante (comienzo)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 3/4
    b2 d'16 c' b c' | % c. 1
    d'8. b16 g4 r4 | % c. 2
    g'4. a'16 g' fis' e' d' cis' | % c. 3
    d'8. b16 g4 r4 | % c. 4
    c'8. a16 fis8 a b c' | % c. 5
    d'8. b16 g'4 r4 | % c. 6
    a'16 g' fis' g' fis' e' dis' e' d' c' b c' | % c. 7
    b8. c'32 b a8 d' cis' c' \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
