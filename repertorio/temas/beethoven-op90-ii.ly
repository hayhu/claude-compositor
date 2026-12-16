\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% L. van Beethoven: Sonata op. 90, II (comienzo).
% Origen: c. 1–16 con la anacrusa, voz superior (nota más aguda).
% Fuente: Mutopia, Sonata n.º 27 op. 90, 2.º mov.: https://www.mutopiaproject.org/ftp/BeethovenLv/O90/LVB_Sonate_90_2/LVB_Sonate_90_2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La anacrusa final del c. 16 se cambia por un silencio.

\header {
  title = "Sonata op. 90, II (comienzo)"
  composer = "L. van Beethoven"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key e \major \time 2/4
    \partial 8 e16 fis | % anacrusa
    gis4 b8 a | % c. 1
    gis8 fis fis gis | % c. 2
    a8 cis' b fis | % c. 3
    gis4 r8 e'16 fis' | % c. 4
    gis'4 b'8 a' | % c. 5
    gis'8 fis' fis' gis' | % c. 6
    a'8 cis'' b' dis'' | % c. 7
    e''4 r8 b8 | % c. 8
    ais4 e' | % c. 9
    dis'4. a8 | % c. 10
    gis4 d' | % c. 11
    cis'4. cis'8 | % c. 12
    bis8 cis' a gis | % c. 13
    gis8 fis4 fis8 | % c. 14
    fis8 b ais b | % c. 15
    e4 r4 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
