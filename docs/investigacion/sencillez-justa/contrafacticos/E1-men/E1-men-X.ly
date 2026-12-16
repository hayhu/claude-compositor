\version "2.24.4"
% E1-men X (bajo-linea, m): el bajo por grados en décimas con el canto (G F♯ | E D | C … C♯ | D) se sustituye en c. 1–6 por fundamentales de I, V y ii en el mismo ritmo (G D | G | A | D | G D | G A)
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key g \major
  \time 2/4
}

violin = \fixed c' {
  \clef treble \global \tempo 4 = 80
  b4 a4 g4 fis4 e2 a4 d8 d8 b4 a4 g8. fis16 e16 fis16 g16 e16 g16 fis16 fis16 e16 e16 d16 d16 cis16 cis8 d8 d4
  \bar "|."
}

pianoDer = \fixed c' {
  \clef treble \global
  b8 b8 d'4 g8 g8 b4 a16 b16 a16 b16 c'16 b16 a16 g16 g16 fis16 a16 g16 g16 fis16 e16 d16 b8 b8 d'4 g8 g8 b4 b16 a16 a16 g16 g16 fis16 fis16 e16 e8 d8 d4
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  << { g,8 d8 d,8 c8 g,8 d8 g,8 d8 a,,4. a,,8 d,4. d,8 g,8 d8 d,8 c8 g,8 d8 a,,8 e,8 d,8 g,,8 a,,8 a,,8 d,8 a,,8 d,,4 } \\ { s2 s2 s8 e,8 a,4 s8 a,8 c4 s2 s2 s2 s2 } >>
  \bar "|."
}

\score {
  <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
