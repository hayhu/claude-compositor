\version "2.24.4"
% E3-mae X (cromatismo-de-linea, M): un do♯ de paso en el bajo (c. 6, tercer pulso: sol – do♯ – re), que hace de la vuelta a la dominante una línea
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key g \major
  \time 3/4
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 112
  d'4 g8 a8 b8 c'8 d'4 g4 g4 e'4 c'8 d'8 e'8 fis'8 g'4 g4 g4 c'4 d'8 c'8 b8 a8 b4 c'8 b8 a8 g8 fis4 g8 a8 b8 g8 a2. d'4 g8 a8 b8 c'8 d'4 g4 g4 e'4 c'8 d'8 e'8 fis'8 g'4 g4 g4 c'4 d'8 c'8 b8 a8 b4 c'8 b8 a8 g8 a4 b8 a8 g8 fis8 g2.
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  <g, b, d>2 a,4 b,2. c2. b,2. a,2. g,2 cis4 d4 b,4 g,4 d4 d,8 c8 b,8 a,8 b,2 a,4 g,4 b,4 g,4 c2. b,4 c8 b,8 a,8 g,8 a,2 fis,4 g,2 b,4 c4 d4 d,4 g,2 g,,4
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
