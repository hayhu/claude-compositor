\version "2.24.4"
\include "compositor.ly"

% Piano cambiante (plan: gramatica-piano-cambiante.toml): el control con la m.d. del piano cambiando de figura
% en cada compás (negras, corcheas, síncopa, blancas, puntillo, contratiempo, tresillos, blanca con puntillo),
% como la matriz de contraste leída fila a fila. Debe dar [piano cambiante], y solo ese aviso de gramática local.

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 c''8 g''8 g''4 e''4 |         % c. 1
  f''4 a''4 a''4 fis''4 |                                   % c. 2
  g''4 e''4 d''4 b'4 |                                      % c. 3
  d''1 |                                                    % c. 4
  e''4 g''4 c'''4 b''8 a''8 |                               % c. 5
  c'''4 a''4 f''4 d''4 |                                    % c. 6
  f''4 e''4 d''4 f''4 |                                     % c. 7
  e''2 r2 |                                                 % c. 8
  g''4 e''4 gis''4 b''4 |                                   % c. 9
  c'''4 a''4 a''4 f''4 |                                    % c. 10
  a''4 fis''4 g''2 |                                        % c. 11
  d''2 r2 |                                                 % c. 12
  c''4 e''8 g''8 a''4 c'''4 |                               % c. 13
  aes''4 f''4 e''4 g''4 |                                   % c. 14
  g''4 f''4 d''4 b'4 |                                      % c. 15
  c''1 |                                                    % c. 16
  e''4 g''4 bes''4 g''4 |                                   % c. 17
  a''4 c'''4 f''4 a''4 |                                    % c. 18
  b''4 g''4 d''4 f''4 |                                     % c. 19
  e''2 r2 |                                                 % c. 20
  c'''4 g''4 e''4 g''4 |                                    % c. 21
  a''4 f''4 fis''4 a''4 |                                   % c. 22
  g''4 d''4 aes''4 f''4 |                                   % c. 23
  e''1 |                                                    % c. 24
  g''4 e''4 f''4 a''4 |                                     % c. 25
  g''4 c'''4 c'''4 a''4 |                                   % c. 26
  d'''4 c'''4 a''4 f''4 |                                   % c. 27
  g''1 |                                                    % c. 28
  e''4 c''8 a''8 a''4 f''4 |                                % c. 29
  e''4 d''4 fis''4 fis''4 |                                 % c. 30
  a''4 g''4 f''4 d''4 |                                     % c. 31
  e''1 |                                                    % c. 32
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <e' g' c''>4 q <e' g' c''>4 q |                           % c. 1
  c'8 f'8 a'8 f'8 c'8 fis'8 a'8 fis'8 |                     % c. 2
  r8 <e' g' c''>4 <e' g' c''>8 r8 <d' g' b'>4 <d' g' b'>8 | % c. 3
  <d' g' b'>2 <d' g' b'>2 |                                 % c. 4
  <e' g' c''>4. <e' g' c''>8 <e' g' c''>4. <e' g' c''>8 |   % c. 5
  r4 <c' e' a'>4 r4 <d' f' a'>4 |                           % c. 6
  \tuplet 3/2 { e'8 g'8 c''8 } \tuplet 3/2 { g'8 e'8 g'8 } \tuplet 3/2 { d'8 f'8 b'8 } \tuplet 3/2 { f'8 d'8 f'8 } |% c. 7
  <e' g' c''>2. <e' g' c''>4 |                              % c. 8
  <e' g' c''>4 q <d' gis' b'>4 q |                          % c. 9
  c'8 e'8 a'8 e'8 c'8 f'8 a'8 f'8 |                         % c. 10
  r8 <c' d' a'>4 <c' d' a'>8 r8 <d' g' b'>4 <d' g' b'>8 |   % c. 11
  <d' g' b'>2 <d' g' b'>2 |                                 % c. 12
  <e' g' c''>4. <e' g' c''>8 <c' f' a'>4. <c' f' a'>8 |     % c. 13
  r4 <c' f' aes'>4 r4 <e' g' c''>4 |                        % c. 14
  \tuplet 3/2 { d'8 f'8 a'8 } \tuplet 3/2 { f'8 d'8 f'8 } \tuplet 3/2 { d'8 f'8 b'8 } \tuplet 3/2 { f'8 d'8 f'8 } |% c. 15
  <e' g' c''>2. <e' g' c''>4 |                              % c. 16
  <e' g' c''>4 q <e' g' bes'>4 q |                          % c. 17
  c'8 f'8 a'8 f'8 d'8 f'8 a'8 f'8 |                         % c. 18
  r8 <d' g' b'>4 <d' g' b'>8 r8 <d' f' b'>4 <d' f' b'>8 |   % c. 19
  <c' e' a'>2 <c' e' a'>2 |                                 % c. 20
  <e' g' c''>4. <e' g' c''>8 <e' g' b'>4. <e' g' b'>8 |     % c. 21
  r4 <c' f' a'>4 r4 <c' fis' a'>4 |                         % c. 22
  \tuplet 3/2 { d'8 g'8 b'8 } \tuplet 3/2 { g'8 d'8 g'8 } \tuplet 3/2 { d'8 f'8 aes'8 } \tuplet 3/2 { f'8 d'8 f'8 } |% c. 23
  <e' g' c''>2. <e' g' c''>4 |                              % c. 24
  <e' g' c''>4 q <c' f' a'>4 q |                            % c. 25
  e'8 g'8 c''8 g'8 c'8 e'8 a'8 e'8 |                        % c. 26
  r8 <c' f' a'>4 <c' f' a'>8 r8 <c' f' a'>4 <c' f' a'>8 |   % c. 27
  <e' g' c''>2 <e' g' c''>2 |                               % c. 28
  <e' g' c''>4. <e' g' c''>8 <c' f' a'>4. <c' f' a'>8 |     % c. 29
  r4 <d' f' a'>4 r4 <c' ees' fis'>4 |                       % c. 30
  \tuplet 3/2 { e'8 g'8 c''8 } \tuplet 3/2 { g'8 e'8 g'8 } \tuplet 3/2 { d'8 f'8 b'8 } \tuplet 3/2 { f'8 d'8 f'8 } |% c. 31
  <e' g' c''>2. <e' g' c''>4 |                              % c. 32
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 c2 |                                                   % c. 1
  f,2 d2 |                                                  % c. 2
  g,2 g,2 |                                                 % c. 3
  g,2 g,2 |                                                 % c. 4
  c2 c2 |                                                   % c. 5
  a,2 f,2 |                                                 % c. 6
  g,2 g,2 |                                                 % c. 7
  c2 c2 |                                                   % c. 8
  c2 e2 |                                                   % c. 9
  a,2 f,2 |                                                 % c. 10
  fis,2 g,2 |                                               % c. 11
  g,2 g,2 |                                                 % c. 12
  c2 f,2 |                                                  % c. 13
  f,2 c2 |                                                  % c. 14
  f,2 g,2 |                                                 % c. 15
  c2 c2 |                                                   % c. 16
  c2 c2 |                                                   % c. 17
  f,2 d2 |                                                  % c. 18
  g,2 g,2 |                                                 % c. 19
  a,2 a,2 |                                                 % c. 20
  c2 e2 |                                                   % c. 21
  f,2 d2 |                                                  % c. 22
  g,2 b,2 |                                                 % c. 23
  c2 c2 |                                                   % c. 24
  c2 f,2 |                                                  % c. 25
  c2 a,2 |                                                  % c. 26
  f,2 f,2 |                                                 % c. 27
  c2 c2 |                                                   % c. 28
  c2 f,2 |                                                  % c. 29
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
