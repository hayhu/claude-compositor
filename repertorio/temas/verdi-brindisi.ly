\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% G. Verdi: La traviata, «Libiamo ne' lieti calici» (Brindisi).
% Origen: c. 23 (anacrusa)–32, entrada de Alfredo (voz superior).
% Fuente: Mutopia, La Traviata – N2 Brindisi, transcripción para piano: https://www.mutopiaproject.org/ftp/VerdiG/Traviata_02/Traviata_02.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª arriba (la fuente da la altura del tenor). Sin apoyaturas.

\header {
  title = "La traviata, «Libiamo ne' lieti calici» (Brindisi)"
  composer = "G. Verdi"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key bes \major \time 3/8
    \partial 8 f8 | % anacrusa
    d'4.~ | % c. 1
    d'8 f d' | % c. 2
    d'8 f d' | % c. 3
    d'8 cis' d' | % c. 4
    f'4.~ | % c. 5
    f'8 ees' d' | % c. 6
    c'8 c'16 b c' d' | % c. 7
    c'8 c'16 b c' d' | % c. 8
    c'4 bes8 \bar "|." % c. 9
  }
  \layout { }
  \midi { }
}
