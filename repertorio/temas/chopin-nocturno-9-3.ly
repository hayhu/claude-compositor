\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% F. Chopin: Nocturno op. 9 n.º 3 (comienzo).
% Origen: c. 1–8 con la anacrusa, mano derecha.
% Fuente: Mutopia, Nocturne No. 3 op. 9: https://www.mutopiaproject.org/ftp/ChopinFF/O9/chopin_nocturne_op9_n3/chopin_nocturne_op9_n3.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% 8 compases de 6/8 (= 4 de 12/8, como el op. 9 n.º 2).

\header {
  title = "Nocturno op. 9 n.º 3 (comienzo)"
  composer = "F. Chopin"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key b \major \time 6/8
    \partial 8 fis'8 | % anacrusa
    dis'8 r16 cisis'16 dis'8 d'8 r16 cis'16 d'8 | % c. 1
    cis'4.~ cis'8 dis' e' | % c. 2
    fis'8 gis'8. fis'16 eis'8 fis'8. eis'16 | % c. 3
    e'4.~ e'4 dis'8 | % c. 4
    cis'8. b16 cis'8 dis'8 r16 cis'16 d'8 | % c. 5
    fis'8 e'2 e'8~ | % c. 6
    e'8 gis ais \tuplet 3/2 { b16 cis' b } ais16 b dis'16. cis'32 | % c. 7
    ais2~ \tuplet 3/2 { ais16 eis fis } gis32 ais b cis' \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
