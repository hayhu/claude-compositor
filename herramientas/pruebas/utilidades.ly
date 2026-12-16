\version "2.24.4"
\include "compositor.ly"
% Prueba: las utilidades de compositor.ly compilan sin avisos.

marcas = {
  \tempo "Andante" 4 = 72
  s1 |                                                        % c. 1
  s2^\markup \italic "rit." \tempoOculto 60 s4 \tempoOculto 50 s4 |   % c. 2
  \bar "|."
}

cello = \fixed c {
  \clef bass
  \pizz d4^"pizz." a, d a, |      % c. 1
  \arco "cello" d1^"arco" |       % c. 2
}

\score {
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \layout { \numerosDeCompas }
}
\score {
  \articulate \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \midi { }
}
