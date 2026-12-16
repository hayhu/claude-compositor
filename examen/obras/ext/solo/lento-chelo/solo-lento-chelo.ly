\version "2.24.4"

\header {
  title = "Romanza"
  subtitle = "para violonchelo y piano"
  tagline = ##f
}

global = {
  \key d \minor
  \time 6/8
  \tempo "Lento cantabile" 4. = 50
}

cello = \fixed c {
  \global
  \clef bass
  % Introducción
  R2. |                                   % c. 1
  R2. |                                   % c. 2
  % A
  a4.\p^\markup { \italic "espressivo" }( d'4 e'8 |   % c. 3
  f'4. e'8 d' cis' |                      % c. 4
  d'4. g'4 f'8 |                          % c. 5
  e'4 d'8 cis'4.) |                       % c. 6
  a'4.(\< g'8 f' e' |                     % c. 7
  f'4\! c'8 d'4 e'8 |                     % c. 8
  f'4 g'8 a'4\> e'8 |                     % c. 9
  d'4. cis'4)\! r8 |                      % c. 10
  a4.\mp( d'4 e'8 |                       % c. 11
  f'4. a'4 g'8) |                         % c. 12
  \clef tenor
  bes'4.(\< a'8 g' f' |                   % c. 13
  d'4 f'8 bes'4 d''8) |                   % c. 14
  d''4.\f( cis''8 bes' g') |              % c. 15
  f'4.(\> a'8 g' f' |                     % c. 16
  e'4. g'8 f' e' |                        % c. 17
  \clef bass
  d'4.)\p r4. |                           % c. 18
  % B
  f4\p^\markup { \italic "dolce" }( a8 c'4 f'8 |   % c. 19
  g'4. e'4.) |                            % c. 20
  f'4( e'8 d'4 c'8 |                      % c. 21
  bes4 d'8 c'4.) |                        % c. 22
  a4.\pp( c'4. |                          % c. 23
  bes4. g4. |                             % c. 24
  a4. c'4. |                              % c. 25
  bes4. a4.) |                            % c. 26
  e4\p\<( g8 bes4 cis'8 |                 % c. 27
  d'4 f'8 bes'4 a'8 |                     % c. 28
  g'4.\f f'8\> e' d' |                    % c. 29
  cis'4.~ cis'4)\! r8 |                   % c. 30
  % A'
  f4.\p( e8 f g |                         % c. 31
  a4. g4. |                               % c. 32
  f4. d4. |                               % c. 33
  cis4. e4) r8 |                          % c. 34
  a4.\mp( d'4 e'8 |                       % c. 35
  f'4. a'4 g'8) |                         % c. 36
  \clef tenor
  bes'4.(\< a'8 g' f' |                   % c. 37
  d'4 f'8 bes'4 d''8) |                   % c. 38
  f''4.\f( e''8 d'' cis'' |               % c. 39
  d''4. bes'8\> a' g' |                   % c. 40
  a'4. g'8 f' e' |                        % c. 41
  \clef bass
  d'4.)\p r4. |                           % c. 42
  % Coda
  d2.\pp~ |                               % c. 43
  d2.\fermata \bar "|."                   % c. 44
}

pianoDer = \fixed c {
  \global
  \clef treble
  % Introducción
  <d' f' a'>2.\p |                        % c. 1
  <d' g' bes'>4. <d' f' a'>4. |           % c. 2
  % A
  <a' d''>2.\pp |                         % c. 3
  <a' d''>4. <g' e''>4. |                 % c. 4
  <g' bes' d''>2. |                       % c. 5
  <g' cis'' e''>4. <a' cis'' e''>4. |     % c. 6
  <d'' f''>4. <bes' e''>4. |              % c. 7
  <c'' f''>4. <a' d''>4. |                % c. 8
  <bes' d''>4. <g' cis''>4. |             % c. 9
  <a' e''>4. e''8(\p d'' cis'') |         % c. 10
  <a' d''>2.\pp |                         % c. 11
  <d'' f''>4. <c'' f''>4. |               % c. 12
  <d'' g''>2.\< |                         % c. 13
  <d'' f''>2. |                           % c. 14
  <e'' g''>2.\mf |                        % c. 15
  <d'' f''>2.\> |                         % c. 16
  <cis'' g''>2. |                         % c. 17
  <d'' f''>4.\p g''8( f'' e'') |          % c. 18
  % B
  r8 <a' c''>\pp q r8 q q |               % c. 19
  r8 <bes' d''> q r8 <bes' e''> q |       % c. 20
  r8 <a' c''> q r8 <a' d''> q |           % c. 21
  r8 <bes' d''> q r8 <g' bes' e''> q |    % c. 22
  f'4\mp( a'8 c''4 f''8 |                 % c. 23
  g''4. e''4. |                           % c. 24
  f''4 e''8 d''4 c''8 |                   % c. 25
  d''4. cis''4.) |                        % c. 26
  r8 <g' bes' cis''>\p\< q r8 q q |       % c. 27
  r8 <f' a' d''> q r8 <g' bes' cis''> q | % c. 28
  r8 <cis'' e'' g''>\f q r8 <cis'' e''>\> q | % c. 29
  <cis'' e'' g''>4.\! r4. |               % c. 30
  % A'
  a'4.\mf( d''4 e''8 |                    % c. 31
  f''4. e''8 d'' cis'' |                  % c. 32
  d''4. g''4 f''8 |                       % c. 33
  e''4 d''8 cis''4.) |                    % c. 34
  r8 <d'' f''>\p q r8 q q |               % c. 35
  r8 <d'' f''> q r8 <c'' f''> q |         % c. 36
  r8 <d'' g''>\< q r8 q q |               % c. 37
  r8 <f'' bes''> q r8 q q |               % c. 38
  <bes' d''>4.\f <g' cis'' e''>4. |       % c. 39
  <f' a'>4. <e' g'>4.\> |                 % c. 40
  <d' f'>4. <cis' g'>4. |                 % c. 41
  <f' a'>2.\p |                           % c. 42
  % Coda
  a'4.\pp( d''4 e''8 |                    % c. 43
  <a' d'' f''>2.)\fermata \bar "|."       % c. 44
}

pianoIzq = \fixed c {
  \global
  \clef bass
  % Introducción
  d,8 a, f a f a, |                       % c. 1
  d,8 bes, g d, a, f |                    % c. 2
  % A
  d,8 a, f a f a, |                       % c. 3
  d,8 a, f cis,8 g, e |                   % c. 4
  bes,,8 g, d g d g, |                    % c. 5
  a,,8 e, cis g cis e, |                  % c. 6
  d,8 a, f c,8 g, e |                     % c. 7
  f,8 c f d,8 a, f |                      % c. 8
  bes,,8 f, d a,,8 g, cis |               % c. 9
  a,,8 e, a, e a, e, |                    % c. 10
  d,8 a, f a f a, |                       % c. 11
  d,8 a, f c,8 a, f |                     % c. 12
  bes,,8 g, d g d g, |                    % c. 13
  g,,8 d, bes, f bes, d, |                % c. 14
  e,8 bes, g a,,8 g, cis |                % c. 15
  a,,8 a, d f d a, |                      % c. 16
  a,,8 e, cis g cis e, |                  % c. 17
  d,8 a, f c,8 g, bes, |                  % c. 18
  % B
  f,4. c4. |                              % c. 19
  g,4. c,4. |                             % c. 20
  f,4. d,4. |                             % c. 21
  bes,,4. c,4. |                          % c. 22
  f,8 c f a f c |                         % c. 23
  g,8 d f c,8 g, e |                      % c. 24
  f,8 c a, fis,8 d c |                    % c. 25
  g,8 d bes, a,,8 e, cis |                % c. 26
  a,,8 e, a, e a, e, |                    % c. 27
  a,,8 e, a, f a, e, |                    % c. 28
  a,,8 e, g e a, e, |                     % c. 29
  a,,4.~ a,,4. |                          % c. 30
  % A'
  d,8 a, d a d a, |                       % c. 31
  d,8 a, f cis,8 g, e |                   % c. 32
  bes,,8 f, d g,,8 d, bes, |              % c. 33
  a,,8 e, g a,,8 e, a, |                  % c. 34
  d,8 a, f a f a, |                       % c. 35
  d,8 a, f c,8 a, f |                     % c. 36
  g,,8 d, bes, d bes, d, |                % c. 37
  bes,,8 f, d f d f, |                    % c. 38
  bes,,8 f, d a,,8 e, g |                 % c. 39
  d,8 a, f g,8 bes, e |                   % c. 40
  a,,8 f, d a,,8 e, g |                   % c. 41
  d,8 a, f a f a, |                       % c. 42
  % Coda
  d,8 bes, g bes g bes, |                 % c. 43
  <d, a,>2.\fermata \bar "|."             % c. 44
}

\score {
  <<
    \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
    \new PianoStaff \with { instrumentName = "Piano" } <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
}

\score {
  <<
    \new Staff = "cello" \with { midiInstrument = "cello" } \cello
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \midi { }
}
