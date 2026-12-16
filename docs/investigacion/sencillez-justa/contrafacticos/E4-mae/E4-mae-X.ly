\version "2.24.4"
% E4-mae X (cadencias-graduadas, M): la cadencia de c. 8 es la misma que la final (c. 16, V en estado fundamental); se debilita la primera (V6/5, fa♯2) y queda fuerte solo la última
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key g \major
  \time 4/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 80
  << { <d g b>4 <d g b>4 <d g b>4 <d g b>4 <e g d'>4 <e g c'>4 <d g b>2 <b, d g>4 <b, d g>4 <d g a>4 <d fis a>4 <d a c'>4 <d g b>4 <d fis a>2 <d g b>4 <d g b>4 <f g b>4 <f g b>4 <e g d'>4 <dis g c'>4 <d g b>2 <b, d g>4 <b, d g>4 <d g b>4 <c fis>4 <c fis a>2 <b, g>4 r4 <d fis a>4 <d fis a>4 <e g a>4 <d fis a>4 <d a c'>4 <d g ais>4 <d fis a>2 <d fis a>4 <fis a d'>8. <a d' fis'>16 <a d' fis'>4 <g cis'>4 <g cis' e'>2 <fis d'>4. c'8 <d g b>4 <d g b>4 <f g b>4 <f g b>4 <e g d'>4 <dis g c'>4 <d g b>2 <b, d g>4 <b, d g>4 <d g b>4 <c fis>4 <c fis a>2 <b, g>4 r4 } \\ { s1 s1 s1 s1 s1 s1 s2. a8. b16 s1 s1 s1 s2. e'8. fis'16 s1 s1 s1 s2. a8. b16 s1 } >>
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  g,,4 g,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 d,,4 d,4 d,,4 d,4 g,,4 g,,8. b,,16 d,4 d,,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 d,,4 d,4 d,,4 d,4 fis,,2 g,,4 r4 d,,4 d,4 cis,4 d,4 fis,4 g,8. ais,,16 d,4 d,,4 a,,4 a,2 a,,4 a,4 a,,4 d,4. r8 g,,4 g,4 g,,4 g,4 g,,4 g,4 g,,4 g,4 d,,4 d,4 d,,4 d,4 d,,4 d,4 g,,4 r4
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
