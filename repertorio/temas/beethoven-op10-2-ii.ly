\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% L. van Beethoven: Sonata op. 10 n.º 2, II. Allegretto (comienzo).
% Origen: c. 1–8 con la anacrusa, voz superior.
% Fuente: Mutopia, Sonata n.º 6 op. 10 n.º 2, 2.º mov.: https://www.mutopiaproject.org/ftp/BeethovenLv/O10/lvb_sonate_10no2_2/lvb_sonate_10no2_2.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Una 8.ª arriba (empieza en el registro grave). Sin la acciaccatura del c. 6.

\header {
  title = "Sonata op. 10 n.º 2, II. Allegretto (comienzo)"
  composer = "L. van Beethoven"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key f \minor \time 3/4
    \partial 4 c4 | % anacrusa
    f4 aes e | % c. 1
    f4 aes c' | % c. 2
    des'4 bes e' | % c. 3
    f'4 c' g' | % c. 4
    aes'2 bes'4 | % c. 5
    c''2 des''4 | % c. 6
    c''2 bes'4 | % c. 7
    aes'4 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
