\version "2.24.4"
\include "compositor.ly"

% [piano socio] sembrado (violín y piano, 2/4, ♩ = 132: obra rápida; 24 compases).
%   c. 1–8    «oom-pah»: la m.d. en acordes a contratiempo y la m.i. en el pulso.
%   c. 9–12   doblaje: la m.d. dobla al violín a la 8.ª baja, nota a nota y en su ritmo.
%   c. 13–16  enmascaramiento: la m.d., f, repite acordes en el registro del violín (p).
%   c. 17–24  acordes tenidos por debajo del violín: ni fórmula ni socio.
% El piano no lleva nunca una línea propia: socio 0 %.

global = { \key c \major \time 2/4 }

violin = \fixed c {
  \clef treble \global \tempo "Allegro" 4 = 132
  e''8\mf f'' g'' a'' |                       % c. 1
  g''4 e'' |                                  % c. 2
  f''8 g'' a'' b'' |                          % c. 3
  c'''4 g'' |                                 % c. 4
  a''8 g'' f'' e'' |                          % c. 5
  d''8 e'' f'' d'' |                          % c. 6
  e''8 g'' c''' b'' |                         % c. 7
  c'''2 |                                     % c. 8
  g'8 a' b' c'' |                             % c. 9
  d''4 b' |                                   % c. 10
  c''8 b' a' g' |                             % c. 11
  f'4 d' |                                    % c. 12
  e''2\p |                                    % c. 13
  f''2 |                                      % c. 14
  g''2 |                                      % c. 15
  e''2 |                                      % c. 16
  a''8\mf b'' c''' d''' |                     % c. 17
  e'''4 c''' |                                % c. 18
  d'''8 c''' b'' a'' |                        % c. 19
  g''4 e'' |                                  % c. 20
  f''8 a'' g'' f'' |                          % c. 21
  e''8 d'' c'' d'' |                          % c. 22
  e''4 d'' |                                  % c. 23
  c''2 |                                      % c. 24
}

pianoDer = \fixed c {
  \clef treble \global
  r8\mf <e' g'>8 r8 <e' g'>8 |                % c. 1
  r8 <e' g'>8 r8 <e' g'>8 |                   % c. 2
  r8 <d' f'>8 r8 <d' f'>8 |                   % c. 3
  r8 <e' g'>8 r8 <e' g'>8 |                   % c. 4
  r8 <f' a'>8 r8 <f' a'>8 |                   % c. 5
  r8 <f' a'>8 r8 <d' f'>8 |                   % c. 6
  r8 <e' g'>8 r8 <d' f'>8 |                   % c. 7
  r8 <e' g'>8 r8 <e' g'>8 |                   % c. 8
  g8 a b c' |                                 % c. 9
  d'4 b |                                     % c. 10
  c'8 b a g |                                 % c. 11
  f4 d |                                      % c. 12
  <c'' e'' g''>8\f <c'' e'' g''> <c'' e'' g''> <c'' e'' g''> |   % c. 13
  <c'' f'' a''>8 <c'' f'' a''> <c'' f'' a''> <c'' f'' a''> |     % c. 14
  <b' d'' g''>8 <b' d'' g''> <b' d'' g''> <b' d'' g''> |         % c. 15
  <c'' e'' g''>8 <c'' e'' g''> <c'' e'' g''> <c'' e'' g''> |     % c. 16
  <f' a'>2\mf |                               % c. 17
  <e' g'>2 |                                  % c. 18
  <f' a'>2 |                                  % c. 19
  <e' g'>2 |                                  % c. 20
  <d' f'>2 |                                  % c. 21
  <c' e'>2 |                                  % c. 22
  <b d'>2 |                                   % c. 23
  <c' e'>2 |                                  % c. 24
}

pianoIzq = \fixed c {
  \clef bass \global
  c4 g, |                                     % c. 1
  c4 g, |                                     % c. 2
  g,4 d |                                     % c. 3
  c4 g, |                                     % c. 4
  f,4 c |                                     % c. 5
  d4 g, |                                     % c. 6
  c4 g, |                                     % c. 7
  c4 c, |                                     % c. 8
  c2 |                                        % c. 9
  g,2 |                                       % c. 10
  a,2 |                                       % c. 11
  d2 |                                        % c. 12
  c2 |                                        % c. 13
  f,2 |                                       % c. 14
  g,2 |                                       % c. 15
  c2 |                                        % c. 16
  f,2 |                                       % c. 17
  c2 |                                        % c. 18
  d2 |                                        % c. 19
  c2 |                                        % c. 20
  g,2 |                                       % c. 21
  a,2 |                                       % c. 22
  g,2 |                                       % c. 23
  c2 |                                        % c. 24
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
}
