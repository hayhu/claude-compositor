\version "2.24.4"
% Pieza F3. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Andante" 4 = 60
  b4 b4. a8 |  % c. 1
  c'4 b2 |  % c. 2
  a4 g4 a4 |  % c. 3
  b2. |  % c. 4
  b4 e4. a8 |  % c. 5
  a4 d4. fis8 |  % c. 6
  g4 g4 e'8. a16 |  % c. 7
  a2. |  % c. 8
  \bar "|."
}

% Plan armónico (sol mayor; coral, ritmo armónico en negras):
% cifrado c. 1: I | vi | iii6 (7.ª de paso)
% cifrado c. 2: ii | I (blanca)
% cifrado c. 3: V6 | vi | V7
% cifrado c. 4: I                 (cadencia perfecta)
% cifrado c. 5: vi | IV | ii
% cifrado c. 6: V = I de re (pivote) | vi de re (blanca)
% cifrado c. 7: (re) IV | ii | V7
% cifrado c. 8: (re) I            (cadencia perfecta en la dominante)

pianoDer = \fixed c' {
  \clef treble \global
  % cifrado: I | vi | iii6
  <d g>4 <e g>4 <d fis>4 |  % c. 1
  % cifrado: ii | I
  <e a>4 <d g>2 |  % c. 2
  % cifrado: V6 | vi | V7
  <d fis>4 <b, e>4 <c fis>4 |  % c. 3
  % cifrado: I
  <d g>2. |  % c. 4
  % cifrado: vi | IV | ii
  <e g>4 <g, c>4 <a, c>4 |  % c. 5
  % cifrado: V (= I de re) | vi de re
  <d fis>4 <fis, b,>2 |  % c. 6
  % cifrado: (re) IV | ii | V7
  <b, d>4 <b, e>4 <cis e g>4 |  % c. 7
  % cifrado: (re) I
  <d fis>2. |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % cifrado: I | vi | iii6
  g,4 e,4 d,4 |  % c. 1
  % cifrado: ii | I
  a,4 g,2 |  % c. 2
  % cifrado: V6 | vi | V7
  fis,4 e,4 d,4 |  % c. 3
  % cifrado: I
  g,2. |  % c. 4
  % cifrado: vi | IV | ii
  e,4 c4 a,4 |  % c. 5
  % cifrado: V (= I de re) | vi de re
  d,4 b,,2 |  % c. 6
  % cifrado: (re) IV | ii | V7
  g,4 e,4 a,,4 |  % c. 7
  % cifrado: (re) I
  d,2. |  % c. 8
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "acoustic grand" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
