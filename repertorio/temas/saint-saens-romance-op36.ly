\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% C. Saint-Saëns: Romance op. 36 para trompa y piano (comienzo).
% Origen: c. 3–10, trompa.
% Fuente: Mutopia, Romance op. 36, parte de trompa en fa: https://www.mutopiaproject.org/ftp/Saint-SaensC/O36/SaintSaensRomance/SaintSaensRomance-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% En sonido real (la trompa en fa suena una 5.ª abajo) y una 8.ª arriba.

\header {
  title = "Romance op. 36 para trompa y piano (comienzo)"
  composer = "C. Saint-Saëns"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key f \major \time 3/4
    c'8 f' g' a' f' c' | % c. 1
    d'8. e'16 d'2 | % c. 2
    c'4 d'4. e'8 | % c. 3
    f'2. | % c. 4
    a4 bes c' | % c. 5
    d'2 e'8 d' | % c. 6
    c'2. | % c. 7
    a2 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
