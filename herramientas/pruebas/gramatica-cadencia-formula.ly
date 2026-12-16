\version "2.24.4"
\include "compositor.ly"

% Cadencia de fórmula (plan: gramatica-cadencia-formula.toml): el control con las ocho frases cadenciando igual,
% V7/V | Cad64–V7 | I, como las seis llegadas del Vals del último baile. Debe dar [cadencia de fórmula], y solo
% ese aviso de gramática local.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 c''8 g''8 g''4 e''4 |         % c. 1
  e''4 g''4 fis''4 a''4 |                                   % c. 2
  f''4 e''4 f''4 d''4 |                                     % c. 3
  c''2 r2 |                                                 % c. 4
  e''4 g''4 c'''4 b''8 a''8 |                               % c. 5
  f''4 a''4 a''4 fis''4 |                                   % c. 6
  a''4 g''4 d''4 f''4 |                                     % c. 7
  e''2 r2 |                                                 % c. 8
  g''4 e''4 gis''4 b''4 |                                   % c. 9
  e''4 g''4 fis''4 a''4 |                                   % c. 10
  d'''4 c'''4 f''4 b'4 |                                    % c. 11
  c''1 |                                                    % c. 12
  c''4 e''8 g''8 a''4 c'''4 |                               % c. 13
  f''4 a''4 a''4 fis''4 |                                   % c. 14
  f''4 e''4 b''4 g''4 |                                     % c. 15
  c'''2 r2 |                                                % c. 16
  e''4 g''4 bes''4 g''4 |                                   % c. 17
  e''4 g''4 fis''4 a''4 |                                   % c. 18
  a''4 g''4 b''4 d''4 |                                     % c. 19
  c''1 |                                                    % c. 20
  c'''4 g''4 e''4 g''4 |                                    % c. 21
  f''4 a''4 a''4 fis''4 |                                   % c. 22
  d'''4 c'''4 d''4 f''4 |                                   % c. 23
  e''1 |                                                    % c. 24
  g''4 e''4 f''4 a''4 |                                     % c. 25
  e''4 g''4 fis''4 a''4 |                                   % c. 26
  f''4 e''4 d''4 f''4 |                                     % c. 27
  e''2 r2 |                                                 % c. 28
  e''4 c''8 a''8 a''4 f''4 |                                % c. 29
  f''4 a''4 a''4 fis''4 |                                   % c. 30
  a''4 g''4 d''4 b'4 |                                      % c. 31
  c''1 |                                                    % c. 32
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 1
  <e' g' c''>4 q <c' fis' a'>4 q |                          % c. 2
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 3
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 4
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 5
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 6
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 7
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 8
  <e' g' c''>4 q <d' gis' b'>4 q |                          % c. 9
  <e' g' c''>4 q <c' fis' a'>4 q |                          % c. 10
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 11
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 12
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 13
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 14
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 15
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 16
  <e' g' c''>4 q <e' g' bes'>4 q |                          % c. 17
  <e' g' c''>4 q <c' fis' a'>4 q |                          % c. 18
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 19
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 20
  <e' g' c''>4 q <e' g' b'>4 q |                            % c. 21
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 22
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 23
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 24
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 25
  <e' g' c''>4 q <c' fis' a'>4 q |                          % c. 26
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 27
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 28
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 29
  <c' f' a'>4 q <c' fis' a'>4 q |                           % c. 30
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 31
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 32
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 c2 |                                                   % c. 1
  c2 d2 |                                                   % c. 2
  g,2 g,2 |                                                 % c. 3
  c2 c2 |                                                   % c. 4
  c2 c2 |                                                   % c. 5
  f,2 d2 |                                                  % c. 6
  g,2 g,2 |                                                 % c. 7
  c2 c2 |                                                   % c. 8
  c2 e2 |                                                   % c. 9
  c2 d2 |                                                   % c. 10
  g,2 g,2 |                                                 % c. 11
  c2 c2 |                                                   % c. 12
  c2 f,2 |                                                  % c. 13
  f,2 d2 |                                                  % c. 14
  g,2 g,2 |                                                 % c. 15
  c2 c2 |                                                   % c. 16
  c2 c2 |                                                   % c. 17
  c2 d2 |                                                   % c. 18
  g,2 g,2 |                                                 % c. 19
  c2 c2 |                                                   % c. 20
  c2 e2 |                                                   % c. 21
  f,2 d2 |                                                  % c. 22
  g,2 g,2 |                                                 % c. 23
  c2 c2 |                                                   % c. 24
  c2 f,2 |                                                  % c. 25
  c2 d2 |                                                   % c. 26
  g,2 g,2 |                                                 % c. 27
  c2 c2 |                                                   % c. 28
  c2 f,2 |                                                  % c. 29
  f,2 d2 |                                                  % c. 30
  g,2 g,2 |                                                 % c. 31
  c2 c2 |                                                   % c. 32
  \bar "|."
}

\score {
  <<
    \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } \violin
    \new PianoStaff \with { instrumentName = "Piano" } <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
  \midi { }
}
