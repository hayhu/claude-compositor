\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% W. A. Mozart: Sonata K. 331, III. Rondo alla turca (tema).
% Origen: c. 1–8 con la anacrusa, mano derecha (nota más aguda).
% Fuente: Mutopia, Sonate KV 331 – Rondo alla Turca: https://www.mutopiaproject.org/ftp/MozartWA/KV331/KV331_3_RondoAllaTurca/KV331_3_RondoAllaTurca-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin las notas de adorno.

\header {
  title = "Sonata K. 331, III. Rondo alla turca (tema)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key a \minor \time 2/4
    \partial 4 b16 a gis a | % anacrusa
    c'8 r d'16 c' b c' | % c. 1
    e'8 r f'16 e' dis' e' | % c. 2
    b'16 a' gis' a' b' a' gis' a' | % c. 3
    c''4 a'8 c'' | % c. 4
    b'8 a' g' a' | % c. 5
    b'8 a' g' a' | % c. 6
    b'8 a' g' fis' | % c. 7
    e'4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
