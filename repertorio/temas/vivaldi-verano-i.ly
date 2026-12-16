\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: control.
% A. Vivaldi: El verano RV 315, I. Allegro non molto (comienzo).
% Origen: c. 1–20, violín 1.
% Fuente: Mutopia, Le quattro stagioni, L'estate, violín 1, copia del repositorio (repertorio/fuentes/vivaldi-verano/summer-lys/summer1a.ly)
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.

\header {
  title = "El verano RV 315, I. Allegro non molto (comienzo)"
  composer = "A. Vivaldi"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key g \minor \time 3/8
    r8 bes' a' | % c. 1
    r8 bes a | % c. 2
    r8 c'16 d' ees'8 | % c. 3
    r8 a16 bes c'8 | % c. 4
    bes'4 r8 | % c. 5
    c'8 bes a | % c. 6
    c''4 r8 | % c. 7
    d'8 c' bes | % c. 8
    d''4 r8 | % c. 9
    ees'8 d' c' | % c. 10
    fis4. | % c. 11
    bes'8 a' g' | % c. 12
    fis'8 ees' d' | % c. 13
    c'4.~ | % c. 14
    c'4. | % c. 15
    c''8 bes' a' | % c. 16
    g'8 fis' ees' | % c. 17
    d'4.~ | % c. 18
    d'4.~ | % c. 19
    d'4 r8 \bar "|." % c. 20
  }
  \layout { }
  \midi { }
}
