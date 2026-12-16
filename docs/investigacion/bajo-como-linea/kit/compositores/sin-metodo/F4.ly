\version "2.24.4"
% Pieza F4. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

% cifrado: c. 1 I
% cifrado: c. 2 I6
% cifrado: c. 3 vi
% cifrado: c. 4 V65/ii (E7/sol#)
% cifrado: c. 5 ii
% cifrado: c. 6 V65 (D7/fa#)
% cifrado: c. 7 I (cadencia autentica imperfecta)
% cifrado: c. 8 I - IV64 - I (bordadura sobre pedal de tonica)

global = {
  \key g \major
  \time 3/4
}

melodia = \fixed c' {
  \clef treble \global \tempo "Allegretto" 4 = 132
  g'4 d'4 r4 |  % c. 1
  d'4 b4 r4 |  % c. 2
  b4 c'4 cis'4 |  % c. 3
  d'4 dis'4 e'4 |  % c. 4
  a4 ais4 b4 |  % c. 5
  c'4 cis'4 d'4 |  % c. 6
  g2.~ |  % c. 7
  g4 c'4 b4 |  % c. 8
  \bar "|."
}

violinDos = \fixed c' {
  \clef treble \global
  b2.  |  % c. 1
  g2.  |  % c. 2
  g2.  |  % c. 3
  e2.  |  % c. 4
  e2.  |  % c. 5
  d2.  |  % c. 6
  d2.  |  % c. 7
  d4 e4 d4  |  % c. 8
  \bar "|."
}

viola = \fixed c {
  \clef alto \global
  d'2.  |  % c. 1
  d'2.  |  % c. 2
  e'2.  |  % c. 3
  b2.  |  % c. 4
  c'2.  |  % c. 5
  a2.  |  % c. 6
  b2.  |  % c. 7
  g2.  |  % c. 8
  \bar "|."
}

cello = \fixed c {
  \clef bass \global
  g,2.  |  % c. 1
  b,2.  |  % c. 2
  e,2.  |  % c. 3
  gis,2.  |  % c. 4
  a,2.  |  % c. 5
  fis,2.  |  % c. 6
  g,2.  |  % c. 7
  g,2.  |  % c. 8
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "violin2" \with { midiInstrument = "violin" } \violinDos
    \new Staff = "viola" \with { midiInstrument = "viola" } \viola
    \new Staff = "cello" \with { midiInstrument = "cello" } \cello
  >>
  \layout { }
  \midi { }
}
