\version "2.24.4"

\header {
  title = "Vals"
  subtitle = "para violín y piano"
  tagline = ##f
}

global = {
  \key a \minor
  \time 3/4
  \tempo "Tempo di valse" 4 = 144
}

violin = \fixed c {
  \global
  \clef treble
  % A
  r4 e''(\mp a'' |                        % c. 1
  c'''2 b''4 |                            % c. 2
  a''4 f'' d'' |                          % c. 3
  b'2.) |                                 % c. 4
  r4 d''( f'' |                           % c. 5
  b''2 a''4 |                             % c. 6
  a''4 e'' c'' |                          % c. 7
  b'2.) |                                 % c. 8
  r4 e''(\< a'' |                         % c. 9
  c'''2 b''4) |                           % c. 10
  r4 f''( a'' |                           % c. 11
  d'''2\mf b''4 |                         % c. 12
  c'''4\> b'' a'' |                       % c. 13
  f''4 e'' d'' |                          % c. 14
  c''4 b' gis' |                          % c. 15
  a'2.)\p |                               % c. 16
  % B
  \key c \major
  g'2(^\markup { \italic "dolce" } c''4 |   % c. 17
  e''2 d''4 |                             % c. 18
  c''4 a' f'' |                           % c. 19
  e''2 d''4) |                            % c. 20
  g'2( c''4 |                             % c. 21
  e''2\< a''4 |                           % c. 22
  g''4 fis'' e'' |                        % c. 23
  d''2.)\! |                              % c. 24
  c''2(\mf bes''4 |                       % c. 25
  a''2 f''4) |                            % c. 26
  aes''2(\> d''4 |                        % c. 27
  g''2 e''4)\! |                          % c. 28
  d''2(\p f''4~ |                         % c. 29
  f''4 b'2) |                             % c. 30
  c''2( b'4 |                             % c. 31
  gis'4\< b' d'')\! |                     % c. 32
  % A'
  \key a \minor
  r4 e''(\mf a'' |                        % c. 33
  c'''4. d'''8 c''' b'' |                 % c. 34
  a''4 f'' d'' |                          % c. 35
  b'2.) |                                 % c. 36
  r4 d''( f'' |                           % c. 37
  b''4. c'''8 b'' a'' |                   % c. 38
  a''4 e'' c'' |                          % c. 39
  b'2.) |                                 % c. 40
  r4 e''(\< a'' |                         % c. 41
  c'''4. d'''8 c''' b'') |                % c. 42
  r4 f''( a'' |                           % c. 43
  d'''2\f f'''4) |                        % c. 44
  e'''4( c''' a'' |                       % c. 45
  b''4 gis'' e'' |                        % c. 46
  d''4 c'' b' |                           % c. 47
  a'4) r4 <e' c'' a''>4\ff \bar "|."      % c. 48
}

pianoDer = \fixed c {
  \global
  \clef treble
  % A
  r2. |                                   % c. 1
  r2. |                                   % c. 2
  r2. |                                   % c. 3
  r4 b'8(\p a' gis' f' |                  % c. 4
  e'4) r4 r4 |                            % c. 5
  r2. |                                   % c. 6
  r2. |                                   % c. 7
  r4 e'8( gis' b' d'' |                   % c. 8
  e''4) r4 r4 |                           % c. 9
  r2. |                                   % c. 10
  r2. |                                   % c. 11
  r4 <a' d''>\pp q |                      % c. 12
  r4 <a' c''> q |                         % c. 13
  r4 <a' d''> q |                         % c. 14
  r4 <gis' d''> q |                       % c. 15
  r4 g'8(\p b' d'' f'' |                  % c. 16
  % B
  \key c \major
  r4 <e' g'>) q |                         % c. 17
  r4 <e' g'> q |                          % c. 18
  r4 <d' f'> q |                          % c. 19
  r4 <f' b'> q |                          % c. 20
  r4 <e' g'> q |                          % c. 21
  r4 <e' a'> q |                          % c. 22
  r4 <fis' c''> q |                       % c. 23
  r4 <g' b'> q |                          % c. 24
  r4 <e' bes'> q |                        % c. 25
  r4 <a' c''> q |                         % c. 26
  r4 <aes' c''> q |                       % c. 27
  r4 <g' c''> q |                         % c. 28
  <a' c''>2 <g' b'>4~ |                   % c. 29
  q4 <f' g' b'>2 |                        % c. 30
  r4 <e' g'> <d' gis'> |                  % c. 31
  r4 <d' gis'> q |                        % c. 32
  % A'
  \key a \minor
  r2. |                                   % c. 33
  r2. |                                   % c. 34
  r2. |                                   % c. 35
  r4 d''8(\mp c'' b' a' |                 % c. 36
  gis'4) r4 r4 |                          % c. 37
  r2. |                                   % c. 38
  r2. |                                   % c. 39
  r4 e''8( d'' c'' b' |                   % c. 40
  a'4) r4 r4 |                            % c. 41
  r4 <c'' e''>\< q |                      % c. 42
  r4 <d'' f''> q |                        % c. 43
  r4 <d'' f'' a''>\f q |                  % c. 44
  r4 <c'' e'' a''> q |                    % c. 45
  r4 <d'' e'' gis''> q |                  % c. 46
  r4 <gis' d''> q |                       % c. 47
  <a' c'' e''>4 r4 <a' c'' e'' a''>4\ff \bar "|."   % c. 48
}

pianoIzq = \fixed c {
  \global
  \clef bass
  % A
  a,4\p <e a c'> q |                      % c. 1
  e,4 <e a c'> q |                        % c. 2
  d,4 <f a d'> q |                        % c. 3
  e,4 <d gis b> q |                       % c. 4
  e,4 <d gis b> q |                       % c. 5
  b,,4 <d gis b> q |                      % c. 6
  a,4 <e a c'> q |                        % c. 7
  e,4 <e gis b> q |                       % c. 8
  a,4 <e a c'> q |                        % c. 9
  e,4 <e a c'> q |                        % c. 10
  d,4 <f a d'> q |                        % c. 11
  a,,4 <f a d'> q |                       % c. 12
  c,4 <e a c'> q |                        % c. 13
  f,4 <f a d'> q |                        % c. 14
  e,4 <d gis b> q |                       % c. 15
  a,2 g,4 |                               % c. 16
  % B
  \key c \major
  c,4 g, e |                              % c. 17
  e,4 g, c |                              % c. 18
  f,4 a, d |                              % c. 19
  g,4 d f |                               % c. 20
  c,4 g, e |                              % c. 21
  a,4 e c' |                              % c. 22
  d,4 a, c |                              % c. 23
  g,4 d b |                               % c. 24
  c,4 g, bes, |                           % c. 25
  f,4 c f |                               % c. 26
  f,4 c aes |                             % c. 27
  g,4 c e |                               % c. 28
  f,2 g,4~ |                              % c. 29
  g,4 g,,2 |                              % c. 30
  c,2 b,,4 |                              % c. 31
  e,4 gis, d |                            % c. 32
  % A'
  \key a \minor
  a,4 <e a c'> q |                        % c. 33
  e,4 <e a c'> q |                        % c. 34
  d,4 <f a d'> q |                        % c. 35
  e,4 <d gis b> q |                       % c. 36
  e,4 <d gis b> q |                       % c. 37
  b,,4 <d gis b> q |                      % c. 38
  a,4 <e a c'> q |                        % c. 39
  e,4 <e gis b> q |                       % c. 40
  a,4 <e a c'> q |                        % c. 41
  e,4 <e a c'> q |                        % c. 42
  d,4 <f a d'> q |                        % c. 43
  d,4 <f a d'> q |                        % c. 44
  e,4 <e a c'> q |                        % c. 45
  e,4 <d gis b> q |                       % c. 46
  e,4 <d gis b> q |                       % c. 47
  a,4 r4 <a,, a,>4 \bar "|."              % c. 48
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
}

\score {
  <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \midi { }
}
