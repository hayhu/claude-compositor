\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% W. A. Mozart: Pequeña serenata nocturna K. 525, I. Allegro (primer tema).
% Origen: c. 1–10, violín 1 (nota más aguda de los acordes).
% Fuente: Mutopia, Eine kleine Nachtmusik, 1.er mov., violín 1: https://www.mutopiaproject.org/ftp/MozartWA/KV525/eine-kleine-nachtmusik-mvt1/eine-kleine-nachtmusik-mvt1-lys.zip
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin trinos ni apoyaturas.

\header {
  title = "Pequeña serenata nocturna K. 525, I. Allegro (primer tema)"
  composer = "W. A. Mozart"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \major \time 4/4
    g'4 r8 d' g'4 r8 d' | % c. 1
    g'8 d' g' b' d''4 r | % c. 2
    c''4 r8 a' c''4 r8 a' | % c. 3
    c''8 a' fis' a' d'4 r | % c. 4
    g'8 r g'4. b'8 a' g' | % c. 5
    g'8 fis' fis'4. a'8 c'' fis' | % c. 6
    a'8 g' g'4. b'8 a' g' | % c. 7
    g'8 fis' fis'4. a'8 c'' fis' | % c. 8
    g'8 g' fis'8 e'16 fis' g'8 g' a'8 g'16 a' | % c. 9
    b'8 b' c''8 b'16 c'' d''4 r \bar "|." % c. 10
  }
  \layout { }
  \midi { }
}
