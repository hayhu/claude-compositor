\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% Ch. Gounod: Ave Maria (Meditación sobre el Preludio I de Bach).
% Origen: c. 5–12, violín.
% Fuente: Mutopia, Ave Maria, violín y piano: https://www.mutopiaproject.org/ftp/GounodC/AveMaria-PianoViolin/AveMaria-PianoViolin.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "Ave Maria (Meditación sobre el Preludio I de Bach)"
  composer = "Ch. Gounod"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key c \major \time 4/4
    e'1 | % c. 1
    f'1 | % c. 2
    g'2. d'4 | % c. 3
    e'2. r4 | % c. 4
    a'2~ a'8 a b c' | % c. 5
    d'4.. e'16 d'4 r4 | % c. 6
    f'2~ f'8 g a b | % c. 7
    c'4.. d'16 c'4 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
