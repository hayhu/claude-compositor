\version "2.24.4"
\include "compositor.ly"

% Control de [piano sin voz interior] (plan: voz-interior.toml; 16 compases, ♩ = 60, lento): la melodía de
% repeticion-rearmonizada.ly con una voz de alto en la m.d. que se mueve por grados en negras, sobre todo cuando
% el violín se queda o va al contrario; el bajo, en blancas. No debe dar [piano sin voz interior].
% repeticion-rearmonizada.ly (la m.d. en redondas) sí debe darlo.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 d''4 c''2 |                   % c. 1
  d''4 e''4 f''4 d''4 |                                     % c. 2
  e''4 g''4 f''4 d''4 |                                     % c. 3
  c''1 |                                                    % c. 4
  e''4 d''4 c''2 |                                          % c. 5
  d''4 e''4 f''4 d''4 |                                     % c. 6
  e''4 g''4 f''4 d''4 |                                     % c. 7
  c''1 |                                                    % c. 8
  e''4 d''4 c''2 |                                          % c. 9
  d''4 e''4 f''4 d''4 |                                     % c. 10
  e''4 g''4 f''4 d''4 |                                     % c. 11
  c''1 |                                                    % c. 12
  e''4 d''4 c''2 |                                          % c. 13
  d''4 e''4 f''4 d''4 |                                     % c. 14
  e''4 g''4 f''4 d''4 |                                     % c. 15
  c''1 |                                                    % c. 16
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  c'4 d'4 e'4 f'4 |                                         % c. 1
  g'4 f'4 e'4 f'4 |                                         % c. 2
  g'4 f'4 e'4 f'4 |                                         % c. 3
  e'4 d'4 e'4 f'4 |                                         % c. 4
  c'4 d'4 e'4 f'4 |                                         % c. 5
  g'4 f'4 e'4 f'4 |                                         % c. 6
  g'4 f'4 e'4 f'4 |                                         % c. 7
  e'4 d'4 e'4 f'4 |                                         % c. 8
  c'4 d'4 e'4 f'4 |                                         % c. 9
  g'4 f'4 e'4 f'4 |                                         % c. 10
  g'4 f'4 e'4 f'4 |                                         % c. 11
  e'4 d'4 e'4 f'4 |                                         % c. 12
  c'4 d'4 e'4 f'4 |                                         % c. 13
  g'4 f'4 e'4 f'4 |                                         % c. 14
  g'4 f'4 e'4 f'4 |                                         % c. 15
  e'4 d'4 c'2 |                                             % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 g,2 |                                                  % c. 1
  g,2 b,2 |                                                 % c. 2
  c2 g,2 |                                                  % c. 3
  c2 g,2 |                                                  % c. 4
  c2 g,2 |                                                  % c. 5
  g,2 b,2 |                                                 % c. 6
  c2 g,2 |                                                  % c. 7
  c2 g,2 |                                                  % c. 8
  c2 g,2 |                                                  % c. 9
  g,2 b,2 |                                                 % c. 10
  c2 g,2 |                                                  % c. 11
  c2 g,2 |                                                  % c. 12
  c2 g,2 |                                                  % c. 13
  g,2 b,2 |                                                 % c. 14
  c2 g,2 |                                                  % c. 15
  c1 |                                                      % c. 16
  \bar "|."
}

\score {
  <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
  \midi { }
}
