\version "2.24.4"
% Pieza F2. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key d \major
  \time 2/4
}

melodia = \fixed c' {
  \clef treble \global \tempo 4 = 69
  b8 g'8 fis'8 e'8 |  % c. 1
  d'8 b8 cis'4 |  % c. 2
  b8 g'8 fis'8 e'8 |  % c. 3
  d'8 b8 cis'4 |  % c. 4
  c'8 a8 b8 fis8 |  % c. 5
  g8 e8 fis4 |  % c. 6
  c'8 a8 b8 fis8 |  % c. 7
  g8 e8 fis4 |  % c. 8
  \bar "|."
}

% Plan armónico (re mayor; ritmo armónico en negras):
% cifrado c. 1: ii | I6
% cifrado c. 2: IV | V            (semicadencia)
% cifrado c. 3: vi | I
% cifrado c. 4: IV | V/vi         (semicadencia en si menor)
% cifrado c. 5: V6/5/IV | IV
% cifrado c. 6: ii | vi6
% cifrado c. 7: viiø4/3/IV | IV6
% cifrado c. 8: V6/5 | I          (cadencia perfecta, 3.ª arriba)
% Bajo: Mi Fa# Sol La | Si Re Sol Fa# | Fa# Sol Mi Re | Do Si Do# Re

pianoDer = \fixed c' {
  \clef treble \global
  % cifrado: ii | I6
  <e g>4 <a d'>4 |  % c. 1
  % cifrado: IV | V
  <d g>4 <e a>4 |  % c. 2
  % cifrado: vi | I
  <d fis>4 <fis a>4 |  % c. 3
  % cifrado: IV | V/vi
  <d g>4 <fis ais>4 |  % c. 4
  % cifrado: V6/5/IV | IV
  <a, d>4 <b, d>4 |  % c. 5
  % cifrado: ii | vi6
  <g, b,>4 <fis, b,>4 |  % c. 6
  % cifrado: viiø4/3/IV | IV6
  <e fis>4 <g, d>4 |  % c. 7
  % cifrado: V6/5 | I
  <e, a,>4 <a, d>4 |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % cifrado: ii | I6
  e,4 fis,4 |  % c. 1
  % cifrado: IV | V
  g,4 a,4 |  % c. 2
  % cifrado: vi | I
  b,4 d4 |  % c. 3
  % cifrado: IV | V/vi
  g,4 fis,4 |  % c. 4
  % cifrado: V6/5/IV | IV
  fis,4 g,4 |  % c. 5
  % cifrado: ii | vi6
  e,4 d,4 |  % c. 6
  % cifrado: viiø4/3/IV | IV6
  c,4 b,,4 |  % c. 7
  % cifrado: V6/5 | I
  cis,4 d,4 |  % c. 8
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
