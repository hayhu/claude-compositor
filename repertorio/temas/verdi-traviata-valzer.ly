\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% G. Verdi: La traviata, n.º 3: vals de la banda (comienzo).
% Origen: c. 17–32, voz superior.
% Fuente: Mutopia, La Traviata – N3 Valzer e duetto, transcripción para piano: https://www.mutopiaproject.org/ftp/VerdiG/Traviata_03/Traviata_03.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo. Sin acciaccaturas ni trinos.

\header {
  title = "La traviata, n.º 3: vals de la banda (comienzo)"
  composer = "G. Verdi"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key ees \major \time 3/4
    g4 r r | % c. 1
    aes4 r r | % c. 2
    bes4 r r | % c. 3
    ees'8 r d' r c' r | % c. 4
    bes4 r c' | % c. 5
    c'8 bes bes r c'4 | % c. 6
    c'8 bes bes r c'4 | % c. 7
    c'4 bes8 aes g f | % c. 8
    g4 r r | % c. 9
    aes4 r r | % c. 10
    bes4 r r | % c. 11
    ees'8 r d' r c' r | % c. 12
    bes4 r g' | % c. 13
    g'8 f' f' r g'4 | % c. 14
    g'8 f' f' r g'4 | % c. 15
    g'4 f'8 ees' d' c' \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
