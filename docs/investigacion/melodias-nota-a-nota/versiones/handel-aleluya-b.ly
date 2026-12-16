\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% G. F. Händel: El Mesías HWV 56, coro «Hallelujah» (comienzo).
% Origen: c. 4–11, soprano.
% Fuente: Mutopia, Hallelujah Chorus, soprano: https://www.mutopiaproject.org/ftp/HandelGF/hallelujah/hallelujah-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "El Mesías HWV 56, coro «Hallelujah» (comienzo)"
  composer = "G. F. Händel"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 4/4
    d'4. a8 b a r4 | % c. 1
    d'4. a8 b a r8 d'16 d' | % c. 2
    d'8 d' r8 d'16 d' d'8 d' r8 d' | % c. 3
    cis'8 d'4 cis'8 d'4 r | % c. 4
    e'4. a8 fis' e' r4 | % c. 5
    e'4. a8 fis' e' r8 e'16 e' | % c. 6
    fis'8 e' r8 e'16 e' fis'8 e' r8 e' | % c. 7
    fis'8 fis' d'4 cis'4 r \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
