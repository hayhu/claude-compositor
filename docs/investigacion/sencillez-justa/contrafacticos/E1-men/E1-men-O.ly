\version "2.24.4"
% E1-men O: mozart-k379-tema, c. 1–8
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
  << { g,8 d8 fis,8 d8 e,8 b,8 d,8 b,8 c,4. cis,8 d,4. fis,8 g,8 d8 fis,8 d8 e,8 b,8 cis,8 e,8 d,8 g,,8 a,,8 a,,8 d,8 a,,8 d,,4 } \\ { s2 s2 s8 e,8 a,4 s8 a,8 c4 s2 s2 s2 s2 } >>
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
