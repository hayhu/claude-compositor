\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% J. S. Bach: Partita para violín n.º 3 BWV 1006, Loure (comienzo).
% Origen: anacrusa + c. 1–4 (la fuente numera la anacrusa como c. 1), voz superior.
% Fuente: Mutopia, BWV 1006 – Loure: https://www.mutopiaproject.org/ftp/BachJS/BWV1006/bwv-1006_2/bwv-1006_2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin trinos; la anacrusa final del c. 5 se cambia por un silencio.

\header {
  title = "Partita para violín n.º 3 BWV 1006, Loure (comienzo)"
  composer = "J. S. Bach"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key e \major \time 6/4
    \partial 4. b8 b'4 | % anacrusa
    gis'4. a'8 fis'4 gis' e' gis' | % c. 1
    fis'4. gis'8 a'4 a'8 fis' dis'4 e' | % c. 2
    cis'4. dis'8 e'4 a4. gis8 a4 | % c. 3
    a4 gis8. a16 fis4 a8 gis fis e r4 \bar "|." % c. 4
  }
  \layout { }
  \midi { }
}
