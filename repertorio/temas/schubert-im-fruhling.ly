\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% F. Schubert: Im Frühling D 882 (primera estrofa).
% Origen: c. 4 (anacrusa)–10, la voz.
% Fuente: Mutopia, Im Frühling D 882: https://www.mutopiaproject.org/ftp/SchubertF/D882/SchubertF-D882_ImFruehling/SchubertF-D882_ImFruehling.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La anacrusa final del c. 10 se cambia por un silencio.

\header {
  title = "Im Frühling D 882 (primera estrofa)"
  composer = "F. Schubert"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 4/4
    \partial 8 d'8 | % anacrusa
    d'8 b a g g8. e16 e8. e16 | % c. 1
    e8 c' e'16 d' c' b c'4 r8 d' | % c. 2
    e'16 d' c' b a g fis g g8. e16 e8. e16 | % c. 3
    e8 cis' d' b cis'8. a16 e8 e' | % c. 4
    f'16 e' c' d' e'8. gis16 a8 b16 c' d'8. fis16 | % c. 5
    g4 r2. \bar "|." % c. 6
  }
  \layout { }
  \midi { }
}
