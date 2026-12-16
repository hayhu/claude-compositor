\version "2.24.4"
\include "compositor.ly"

% [piano socio], control: el piano es socio y no debe saltar ningún aviso (violín y piano, 2/4,
% ♩ = 132; 16 compases). La m.d. imita un compás después, una 8.ª abajo, la célula del violín
% (c. 1–8) y luego le lleva un contracanto por grados (c. 9–16), con un ritmo distinto del suyo.

global = { \key c \major \time 2/4 }

violin = \fixed c {
  \clef treble \global \tempo "Allegro" 4 = 132
  e''8\mf g'' f'' d'' |                       % c. 1
  e''4 c'' |                                  % c. 2
  d''8 f'' e'' c'' |                          % c. 3
  d''4 b' |                                   % c. 4
  c''8 e'' d'' b' |                           % c. 5
  c''4 a' |                                   % c. 6
  b'8 d'' c'' a' |                            % c. 7
  b'2 |                                       % c. 8
  g''4 f''8 e'' |                             % c. 9
  f''4 e''8 d'' |                             % c. 10
  e''4 d''8 c'' |                             % c. 11
  d''2 |                                      % c. 12
  e''8 g'' f'' d'' |                          % c. 13
  e''4 c'' |                                  % c. 14
  d''8 b' c'' d'' |                           % c. 15
  c''2 |                                      % c. 16
}

pianoDer = \fixed c {
  \clef treble \global
  c'4\mp d' |                                 % c. 1
  e'8 g' f' d' |                              % c. 2
  e'4 c' |                                    % c. 3
  d'8 f' e' c' |                              % c. 4
  d'4 b |                                     % c. 5
  c'8 e' d' b |                               % c. 6
  c'4 a |                                     % c. 7
  b8 d' c' a |                                % c. 8
  c'2 |                                       % c. 9
  d'4 b |                                     % c. 10
  c'4 e' |                                    % c. 11
  f'4 g' |                                    % c. 12
  c'4 d' |                                    % c. 13
  e'8 g' f' d' |                              % c. 14
  f'4 e' |                                    % c. 15
  e'2 |                                       % c. 16
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 |                                        % c. 1
  c2 |                                        % c. 2
  g,2 |                                       % c. 3
  g,2 |                                       % c. 4
  a,2 |                                       % c. 5
  a,2 |                                       % c. 6
  e,2 |                                       % c. 7
  e,2 |                                       % c. 8
  c2 |                                        % c. 9
  g,2 |                                       % c. 10
  a,2 |                                       % c. 11
  g,2 |                                       % c. 12
  c2 |                                        % c. 13
  a,2 |                                       % c. 14
  g,2 |                                       % c. 15
  c2 |                                        % c. 16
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
