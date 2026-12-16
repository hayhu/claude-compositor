\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% G. Bizet: Carmen, entreacto del acto II («Les dragons d'Alcala»).
% Origen: c. 1–8, voz superior.
% Fuente: Mutopia, Carmen – Entr'acte, reducción para piano: https://www.mutopiaproject.org/ftp/BizetG/actii/actii.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª arriba (la fuente lo escribe en clave de fa, como el fagot).

\header {
  title = "Carmen, entreacto del acto II («Les dragons d'Alcala»)"
  composer = "G. Bizet"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \minor \time 2/4
    g8. d'16 d'8 r | % c. 1
    g8. d'16 d'8 r | % c. 2
    g8 d' c' ees' | % c. 3
    d'4~ d'8 r | % c. 4
    g4 d'8 d' | % c. 5
    g8 d' d' r | % c. 6
    g8 \tuplet 3/2 { d'16 ees' d' } c'8 ees' | % c. 7
    d'4~ d'8 r \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
