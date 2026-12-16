\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% E. Grieg: Piezas líricas op. 54 n.º 3, «Troldtog»: sección central.
% Origen: c. 71–86, voz superior.
% Fuente: Mutopia, Troldtog op. 54 n.º 3: https://www.mutopiaproject.org/ftp/GriegE/O54/Troldtog/Troldtog.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Episodio central (la frase se repite una 8.ª abajo). Sin las notas de adorno.

\header {
  title = "Piezas líricas op. 54 n.º 3, «Troldtog»: sección central"
  composer = "E. Grieg"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key d \major \time 2/4
    a'4 b'8 cis'' | % c. 1
    d''4 cis''8 b' | % c. 2
    cis''8 a'4 cis''8 | % c. 3
    fis'2 | % c. 4
    a'4 b'8 cis'' | % c. 5
    d''4 cis''8 b' | % c. 6
    cis''8 fis'4 cis''8 | % c. 7
    a'2 | % c. 8
    a4 b8 cis' | % c. 9
    d'4 cis'8 b | % c. 10
    cis'8 a4 cis'8 | % c. 11
    fis2 | % c. 12
    a4 b8 cis' | % c. 13
    d'4 cis'8 b | % c. 14
    cis'8 fis4 cis'8 | % c. 15
    a2 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
