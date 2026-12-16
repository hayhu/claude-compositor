\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% W. A. Mozart: Sinfonía n.º 25 K. 183, II. Andante (comienzo).
% Origen: c. 1–8 con la anacrusa, violín 1.
% Fuente: Mutopia, Symphony No. 25 KV 183, 2.º mov., violín 1: https://www.mutopiaproject.org/ftp/MozartWA/KV183/Symphony25_2/Symphony25_2-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% La anacrusa final del c. 8 se cambia por un silencio.

\header {
  title = "Sinfonía n.º 25 K. 183, II. Andante (comienzo)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key ees \major \time 2/4
    \partial 8 bes8 | % anacrusa
    aes8 g r c' | % c. 1
    bes8 aes r aes | % c. 2
    g8 f r bes | % c. 3
    aes8 g r ees' | % c. 4
    ees'8 f r bes | % c. 5
    aes8 g r c' | % c. 6
    c'8 bes r d | % c. 7
    ees4 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
