\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% F. Chopin: Nocturno op. 9 n.º 2 (tema).
% Origen: c. 1–4 con la anacrusa, mano derecha.
% Fuente: Mutopia, Nocturne op. 9 n.º 2: https://www.mutopiaproject.org/ftp/ChopinFF/O9/chopin_nocturne_op9_n2/chopin_nocturne_op9_n2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% 4 compases de 12/8 (= 8 de 6/8). Sin el grupeto del c. 2; la anacrusa final se cambia por un silencio.

\header {
  title = "Nocturno op. 9 n.º 2 (tema)"
  composer = "F. Chopin"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key ees \major \time 12/8
    \partial 8 bes8 | % anacrusa
    g'4.~ g'8 f' g' f'4. ees'4 bes8 | % c. 1
    g'4 c'8 c''4 g'8 bes'4. aes'4 g'8 | % c. 2
    ees'4. g'4 d'8 ees'4. c'4. | % c. 3
    bes8 d'' c'' bes'16 aes' g' aes' c' d' ees'4. r4. \bar "|." % c. 4
  }
  \layout { }
  \midi { }
}
