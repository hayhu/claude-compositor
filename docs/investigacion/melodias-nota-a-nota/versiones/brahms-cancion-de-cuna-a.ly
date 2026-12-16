\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% J. Brahms: Wiegenlied op. 49 n.º 4 («Canción de cuna»).
% Origen: c. 2 (anacrusa)–18, la voz.
% Fuente: Mutopia, Wiegenlied op. 49 n.º 4, voz y piano: https://www.mutopiaproject.org/ftp/BrahmsJ/O49/Wiegenlied/Wiegenlied-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin la acciaccatura de los c. 12 y 15.

\header {
  title = "Wiegenlied op. 49 n.º 4 («Canción de cuna»)"
  composer = "J. Brahms"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key ees \major \time 3/4
    \partial 4 g8 g | % anacrusa
    bes4. g8 aes4 | % c. 1
    bes4 r4 g8 bes | % c. 2
    ees'4 d'4. c'8 | % c. 3
    c'4 bes f8 g | % c. 4
    aes4 f f8 g | % c. 5
    aes4 r4 f8 aes | % c. 6
    d'8 c' bes4 d' | % c. 7
    ees'4 r4 ees8 ees | % c. 8
    ees'2 c'8 aes | % c. 9
    bes2 g8 ees | % c. 10
    aes4 bes c' | % c. 11
    bes2 ees8 ees | % c. 12
    ees'2 c'8 aes | % c. 13
    bes2 g8 ees | % c. 14
    aes4 g f | % c. 15
    ees2 r4 \bar "|." % c. 16
  }
  \layout { }
  \midi { }
}
