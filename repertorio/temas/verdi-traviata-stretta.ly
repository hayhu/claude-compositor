\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% G. Verdi: La traviata, n.º 4: Stretta dell'introduzione (comienzo).
% Origen: c. 3–10, voz superior.
% Fuente: Mutopia, La Traviata – N4 Stretta dell'introduzione, transcripción para piano: https://www.mutopiaproject.org/ftp/VerdiG/Traviata_04/Traviata_04.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª abajo. Sin trinos ni apoyaturas; las dos corcheas finales del c. 10 (paso al acompañamiento) se cambian por un silencio.

\header {
  title = "La traviata, n.º 4: Stretta dell'introduzione (comienzo)"
  composer = "G. Verdi"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key aes \major \time 4/4
    ees2. c'8 bes | % c. 1
    aes8 r c' f' ees' r aes'4 | % c. 2
    g'8 ees' f'4 ees'8 c' des'4 | % c. 3
    c'8 aes bes ees aes4 r | % c. 4
    ees2. c'8 bes | % c. 5
    aes8 r c' f' ees' r aes'4 | % c. 6
    g'8 ees' f'4 ees'8 c' des'4 | % c. 7
    c'8 ees' bes ees' aes8 r r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
