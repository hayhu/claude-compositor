\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% G. F. Händel: Gavota en sol (piezas Aylesford).
% Origen: c. 1–8 con la anacrusa, voz superior.
% Fuente: Mutopia, Gavotte (Aylesford Pieces): https://www.mutopiaproject.org/ftp/HandelGF/Aylesford/03-gavotte/03-gavotte.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Gavota en sol (piezas Aylesford)"
  composer = "G. F. Händel"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 4/4
    \partial 4 g8 a | % anacrusa
    b4 a8 g d'4 e'8 fis' | % c. 1
    g'2. g'8 fis' | % c. 2
    fis'8 e' e' d' d' c' c' b | % c. 3
    a2. g8 a | % c. 4
    b4 a8 g d'4 e'8 fis' | % c. 5
    g'2. a'8 g' | % c. 6
    fis'4 e'8 d' fis'4 e'8 d' | % c. 7
    d'2. \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
