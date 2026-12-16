\version "2.24.4"
\include "compositor.ly"

% Cromatismo de catálogo (plan: gramatica-cromatismo-catalogo.toml): el control con un acorde cromático en casi
% cada medio compás (napolitana, 6.ª alemana, dominantes secundarias, ♭VI, iv, ♭III…), y las cadencias del
% control. Debe dar [cromatismo de catálogo], y solo ese aviso de gramática local.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 c''8 g''8 g''4 bes''4 |       % c. 1
  a''4 ees''4 a''4 fis''4 |                                 % c. 2
  g''4 ees''4 d''4 b'4 |                                    % c. 3
  d''1 |                                                    % c. 4
  e''4 g''4 cis'''4 a''4 |                                  % c. 5
  aes''4 f''4 f''4 d''4 |                                   % c. 6
  f''4 e''8 dis''8 d''4 f''4 |                              % c. 7
  e''2 r2 |                                                 % c. 8
  gis''4 e''4 aes''4 c'''4 |                                % c. 9
  aes''4 c'''4 fis''4 a''4 |                                % c. 10
  a''4 gis''8 g''8 g''2 |                                   % c. 11
  d''2 r2 |                                                 % c. 12
  dis''4 b'4 gis''4 b''4 |                                  % c. 13
  cis'''4 a''4 fis''4 a''4 |                                % c. 14
  g''4 fis''8 f''8 d''4 b'4 |                               % c. 15
  c''1 |                                                    % c. 16
  bes''4 g''4 a''4 ees''4 |                                 % c. 17
  g''4 bes''4 aes''4 f''4 |                                 % c. 18
  b''4 ais''8 b''8 d''4 f''4 |                              % c. 19
  e''2 r2 |                                                 % c. 20
  c'''4 aes''4 des'''4 aes''4 |                             % c. 21
  fis''4 c'''4 fis''4 a''4 |                                % c. 22
  g''4 cis''8 d''8 aes''4 f''4 |                            % c. 23
  e''1 |                                                    % c. 24
  cis'''4 a''4 aes''4 f''4 |                                % c. 25
  gis''4 b''4 dis''4 fis''4 |                               % c. 26
  d'''4 cis'''8 c'''8 a''4 f''4 |                           % c. 27
  g''1 |                                                    % c. 28
  bes''4 c''8 g''8 aes''4 c'''4 |                           % c. 29
  e''4 d''4 fis''4 fis''4 |                                 % c. 30
  a''4 gis''8 g''8 f''4 d''4 |                              % c. 31
  e''1 |                                                    % c. 32
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <e' g' c''>4 q <e' g' bes'>4 q |                          % c. 1
  <c' ees' a'>4 q <c' fis' a'>4 q |                         % c. 2
  <ees' g' bes'>4 q <d' g' b'>4 q |                         % c. 3
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 4
  <e' g' c''>4 q <cis' e' g'>4 q |                          % c. 5
  <des' f' aes'>4 q <d' f' a'>4 q |                         % c. 6
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 7
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 8
  <d' gis' b'>4 q <c' ees' aes'>4 q |                       % c. 9
  <c' f' aes'>4 q <c' ees' fis'>4 q |                       % c. 10
  <c' d' a'>4 q <d' g' b'>4 q |                             % c. 11
  <d' g' b'>4 q <d' g' b'>4 q |                             % c. 12
  <dis' fis' a'>4 q <d' gis' b'>4 q |                       % c. 13
  <cis' e' g'>4 q <c' fis' a'>4 q |                         % c. 14
  <d' f' a'>4 q <d' f' b'>4 q |                             % c. 15
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 16
  <e' g' bes'>4 q <c' ees' a'>4 q |                         % c. 17
  <ees' g' bes'>4 q <c' f' aes'>4 q |                       % c. 18
  <d' g' b'>4 q <d' f' b'>4 q |                             % c. 19
  <c' e' a'>4 q <c' e' a'>4 q |                             % c. 20
  <c' ees' aes'>4 q <des' f' aes'>4 q |                     % c. 21
  <c' ees' fis'>4 q <c' fis' a'>4 q |                       % c. 22
  <d' g' b'>4 q <d' f' aes'>4 q |                           % c. 23
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 24
  <cis' e' g'>4 q <c' f' aes'>4 q |                         % c. 25
  <d' gis' b'>4 q <dis' fis' a'>4 q |                       % c. 26
  <c' f' a'>4 q <c' f' a'>4 q |                             % c. 27
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 28
  <e' g' bes'>4 q <c' ees' aes'>4 q |                       % c. 29
  <d' f' a'>4 q <c' ees' fis'>4 q |                         % c. 30
  <e' g' c''>4 q <d' f' b'>4 q |                            % c. 31
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 32
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 c2 |                                                   % c. 1
  f,2 d2 |                                                  % c. 2
  ees2 g,2 |                                                % c. 3
  g,2 g,2 |                                                 % c. 4
  c2 a,2 |                                                  % c. 5
  f,2 f,2 |                                                 % c. 6
  g,2 g,2 |                                                 % c. 7
  c2 c2 |                                                   % c. 8
  e2 aes,2 |                                                % c. 9
  f,2 aes,2 |                                               % c. 10
  fis,2 g,2 |                                               % c. 11
  g,2 g,2 |                                                 % c. 12
  b,2 e2 |                                                  % c. 13
  a,2 d2 |                                                  % c. 14
  f,2 g,2 |                                                 % c. 15
  c2 c2 |                                                   % c. 16
  c2 f,2 |                                                  % c. 17
  ees2 f,2 |                                                % c. 18
  g,2 g,2 |                                                 % c. 19
  a,2 a,2 |                                                 % c. 20
  aes,2 f,2 |                                               % c. 21
  aes,2 d2 |                                                % c. 22
  g,2 b,2 |                                                 % c. 23
  c2 c2 |                                                   % c. 24
  a,2 f,2 |                                                 % c. 25
  e2 b,2 |                                                  % c. 26
  f,2 f,2 |                                                 % c. 27
  c2 c2 |                                                   % c. 28
  c2 aes,2 |                                                % c. 29
  f,2 aes,2 |                                               % c. 30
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
