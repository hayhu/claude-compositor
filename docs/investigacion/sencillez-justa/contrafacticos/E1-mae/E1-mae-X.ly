\version "2.24.4"
% E1-mae X (bajo-linea, M): bajo que bombea G2 G3 en c. 1–2 → bajo que baja por grados (G F♯ E D | C B) bajo el si4 repetido del canto, con el alto D D E D (receta de la ficha N1)
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key g \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 80
  << { <d g b>4 <d g b>4 <e g b>4 <d g b>4 <e g d'>4 <e g c'>4 <d g b>2 <b, d g>4 <b, d g>4 <d g a>4 <d fis a>4 <d a c'>4 <d g b>4 <d fis a>2 <d g b>4 <d g b>4 <f g b>4 <f g b>4 <e g d'>4 <dis g c'>4 <d g b>2 <b, d g>4 <b, d g>4 <d g b>4 <c fis>4 <c fis a>2 <b, g>4 r4 } \\ { s1 s1 s1 s1 s1 s1 s2. a8. b16 s1 } >>
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  g,,4 fis,,4 e,,4 d,,4 c,2 b,,2 d,,4 d,4 d,,4 d,4 g,,4 g,,8. b,,16 d,4 d,,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 d,,4 d,4 d,,4 d,4 d,,4 d,4 g,,4 r4
  \bar "|."
}

\score {
  <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
