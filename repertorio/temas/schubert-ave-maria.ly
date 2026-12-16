\version "2.24.4"
% Conjunto «temas» (prueba del modelo de expectativa melódica). Grupo: célebre.
% F. Schubert: Ellens dritter Gesang D 839 («Ave Maria»).
% Origen: c. 3–10, la voz.
% Fuente: Mutopia, Ave Maria D 839: https://www.mutopiaproject.org/ftp/SchubertF/D839/SchubertF-D839_AveMaria/SchubertF-D839_AveMaria.ly
% Solo la melodía (la nota más aguda), sin notas de adorno; tonalidad y compás originales.
% Sin adornos; la anacrusa final del c. 10 (r8 si♭) se cambia por un silencio.

\header {
  title = "Ellens dritter Gesang D 839 («Ave Maria»)"
  composer = "F. Schubert"
  tagline = ##f
}

\score {
  \new Staff = "violin" \with { midiInstrument = "violin" } \fixed c' {
    \key bes \major \time 4/4
    bes4. a16 bes d'4.. c'16 | % c. 1
    bes4 r c' bes16 a g a | % c. 2
    bes4 r8 d' d'8. c'32 bes a16 g d' e' | % c. 3
    d'4 cis'8. a16 c'8. bes16 \tuplet 3/2 { a16 c' d' } \tuplet 3/2 { ees' c' a } | % c. 4
    bes4. d'16 c' c'8. a16 \tuplet 3/2 { g16 b d' } \tuplet 3/2 { f' d' b } | % c. 5
    c'4~ \tuplet 6/4 { c'16 g a bes a g } f4 r8 f | % c. 6
    c'8. c'16 c'16. b32 c'16. d'32 c'16. d'32 bes8 r8 bes | % c. 7
    c'8. c'16 \tuplet 3/2 { c'16 b c' } \tuplet 3/2 { ees' d' c' } bes4 r4 \bar "|." % c. 8
  }
  \layout { }
  \midi { }
}
