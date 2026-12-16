\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Allegro brillante"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

marcas = {
  \tempo "Allegro brillante" 4 = 132 \mark \default s2 |    % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2 |                                                      % c. 5
  s2 |                                                      % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2 |                                                      % c. 13
  s2 |                                                      % c. 14
  s2 |                                                      % c. 15
  s2 |                                                      % c. 16
  \mark \default s2 |                                       % c. 17
  s2 |                                                      % c. 18
  s2 |                                                      % c. 19
  s2 |                                                      % c. 20
  s2 |                                                      % c. 21
  s2 |                                                      % c. 22
  s2 |                                                      % c. 23
  s2 |                                                      % c. 24
  s2 |                                                      % c. 25
  s2 |                                                      % c. 26
  s2 |                                                      % c. 27
  s2 |                                                      % c. 28
  \mark \default s2 |                                       % c. 29
  s2 |                                                      % c. 30
  s2 |                                                      % c. 31
  s2 |                                                      % c. 32
  \mark \default s2 |                                       % c. 33
  s2 |                                                      % c. 34
  s2 |                                                      % c. 35
  s2 |                                                      % c. 36
  s2 |                                                      % c. 37
  s2 |                                                      % c. 38
  s2 |                                                      % c. 39
  s2 |                                                      % c. 40
  s2 |                                                      % c. 41
  s2 |                                                      % c. 42
  s2 |                                                      % c. 43
  s2 |                                                      % c. 44
  s2 |                                                      % c. 45
  s2 |                                                      % c. 46
  s2 |                                                      % c. 47
  s2 \bar "|." |                                            % c. 48
}

violinA = \fixed c' {
  cis'8-.\p cis'16( d') cis'8-. e'8-. |                     % c. 1
  e'16( d' cis' b) cis'4 |                                  % c. 2
  b8-. b16( cis') b8-. d'8-. |                              % c. 3
  d'16( cis' b a) b4 |                                      % c. 4
  cis'16(\< d' e' fis') a'4~ |                              % c. 5
  a'16( fis') e'8-. fis'16( e') d'8-.\! |                   % c. 6
  d'16( cis' b cis') a16( b c' a) |                         % c. 7
  b4 r4 |                                                   % c. 8
  cis'8-. cis'16( d') cis'8-. e'8-. |                       % c. 9
  e'16( d' cis' b) cis'4 |                                  % c. 10
  b8-. b16( cis') b8-. d'8-. |                              % c. 11
  d'16( cis' b a) b4 |                                      % c. 12
  cis'16(\< d' e' fis') a'4~ |                              % c. 13
  a'16( fis') e'8-. a'8-. fis'8-.\f |                       % c. 14
  fis'16( e' d' b) d'16( cis' b gis) |                      % c. 15
  a4 r4 |                                                   % c. 16
}

violinBuno = \fixed c' {
  cis'2~\p |                                                % c. 17
  cis'4 d'8( cis') |                                        % c. 18
  b2~ |                                                     % c. 19
  b4 cis'8( b) |                                            % c. 20
  b4( gis4) |                                               % c. 21
  fis4( eis4) |                                             % c. 22
}

violinBdos = \fixed c' {
  fis16(\p a cis' fis') a16( fis' cis' fis') |              % c. 23
  a16( fis' cis' fis') b16( fis' d' fis') |                 % c. 24
  d'16( fis' b fis') b16( fis' d' fis') |                   % c. 25
  b16( gis' d' gis') b16( gis' d' gis') |                   % c. 26
  b16(\< g' d' g') b16( cis' b eis'\!) |                    % c. 27
  fis'16( cis' a cis') fis4 |                               % c. 28
}

violinRT = \fixed c' {
  cis'8-.\p cis'16( d') cis'8-. fis'8-. |                   % c. 29
  dis'8-.\< dis'16( e') dis'8-. fis'8-. |                   % c. 30
  e'16( fis' e' d') b16( cis' d' b\!) |                     % c. 31
  d'8-.\> d'16( e') d'8-. e'8-.\! |                         % c. 32
}

violinAdos = \fixed c' {
  cis'8-.\p cis'16( d') cis'8-. e'8-. |                     % c. 33
  e'16( d' cis' b) cis'4 |                                  % c. 34
  b8-. b16( cis') b8-. d'8-. |                              % c. 35
  d'16( cis' b a) b4 |                                      % c. 36
  cis'16(\< d' e' fis') g'4~ |                              % c. 37
  g'16( fis') e'8-. fis'16( e') d'8-.\! |                   % c. 38
  d'16( cis' b cis') a16( b c' a) |                         % c. 39
  b4 r4 |                                                   % c. 40
  cis'8-.\mf\< cis'16( d') cis'8-. e'8-. |                  % c. 41
  e'16( d' cis' b) cis'4 |                                  % c. 42
  cis'16( d' e' fis') g'16( a' b' cis'') |                  % c. 43
  d''16( e'' fis'' e'') dis''4\fermata\f |                  % c. 44
  r2\fermata |                                              % c. 45
  e''8-.\ff e''16( fis'') e''8-. gis''8-. |                 % c. 46
  a''4( gis''16) fis''( e'' d'') |                          % c. 47
  cis''8-. e'8-. a'4-. |                                    % c. 48
}

violin = { \global \violinA \violinBuno \violinBdos \violinRT \violinAdos }

pianoDerA = \fixed c' {
  <e a>4( <e gis>8 <e a>8) |                                % c. 1
  <d e>4( <cis e>4) |                                       % c. 2
  <d fis>4( <fis b>4) |                                     % c. 3
  <e gis>4( <d gis>4) |                                     % c. 4
  <cis a>4( <cis e>4) |                                     % c. 5
  <d a>4( <d fis>4) |                                       % c. 6
  <d fis>4( <c fis>4) |                                     % c. 7
  <b, gis>4 e'16( d' cis' b) |                              % c. 8
  <cis a>4 cis8-. cis16( d) |                               % c. 9
  <d e>4( <cis e>4) |                                       % c. 10
  <d fis>4( <fis b>4) |                                     % c. 11
  <e gis>4 d16( cis b, a,) |                                % c. 12
  <cis a>4( <cis e>4) |                                     % c. 13
  <d a>4( <d fis>4) |                                       % c. 14
  <d fis>4( <d e>4) |                                       % c. 15
  <cis e>4 r4 |                                             % c. 16
}

pianoDerBuno = \fixed c' {
  <fis a>4 a16(\< gis fis gis) |                            % c. 17
  <cis fis a>4 b16( a b d'\!) |                             % c. 18
  <d fis>4 fis16( e d e) |                                  % c. 19
  <d gis b>4 gis16( b d' b) |                               % c. 20
  <fis, b,>4( <gis, cis eis>4) |                            % c. 21
  <gis, cis>2 |                                             % c. 22
}

pianoDerBdos = \fixed c' {
  <cis cis'>2~ |                                            % c. 23
  <cis cis'>4 <d d'>8( <cis cis'>8) |                       % c. 24
  <b, b>2~ |                                                % c. 25
  <b, b>4 <cis cis'>8( <b, b>8) |                           % c. 26
  <b, d g b>4( <a, a>8 <gis, gis>8) |                       % c. 27
  <fis, a, cis fis>2 |                                      % c. 28
}

pianoDerRT = \fixed c' {
  <fis a>4 cis8-. cis16( d) |                               % c. 29
  <fis a>4 a8-. a16( b) |                                   % c. 30
  <e gis d'>4 gis16( a gis e) |                             % c. 31
  <e gis>4 r4 |                                             % c. 32
}

pianoDerAdos = \fixed c' {
  <e a>2 |                                                  % c. 33
  <d e>4( <cis e>4) |                                       % c. 34
  <d fis>4( <fis b>4) |                                     % c. 35
  <d e>2 |                                                  % c. 36
  <cis e>4( <e a>4) |                                       % c. 37
  <d a>4( <d fis>4) |                                       % c. 38
  <d fis>4( <c fis>4) |                                     % c. 39
  <b, gis>4 e'16( d' cis' b) |                              % c. 40
  a8-. a16( b) a8-. cis'8-. |                               % c. 41
  cis'16( b a b) a4 |                                       % c. 42
  <cis e a>4 <e a>4 |                                       % c. 43
  <d a d'>4 <a dis'>4\fermata |                             % c. 44
  r2\fermata |                                              % c. 45
  a16( cis' e' cis') a16( cis' e' cis') |                   % c. 46
  <b d' e'>4 <gis b d' e'>4 |                               % c. 47
  <cis' e' a'>4 <a cis' e'>4-. |                            % c. 48
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerBuno \pianoDerBdos \pianoDerRT \pianoDerAdos }

pianoIzqA = \fixed c {
  a,8-. r8 a,8-. r8 |                                       % c. 1
  gis,8-. r8 a,8-. r8 |                                     % c. 2
  d8-. r8 d8-. r8 |                                         % c. 3
  e4 e,4 |                                                  % c. 4
  a,4 g,4 |                                                 % c. 5
  fis,4 fis,8( e,8) |                                       % c. 6
  d,4 dis,4 |                                               % c. 7
  e,4 r4 |                                                  % c. 8
  a,8-. r8 a,8-. r8 |                                       % c. 9
  gis,8-. r8 a,8-. r8 |                                     % c. 10
  d8-. r8 d8-. r8 |                                         % c. 11
  e4 e,4 |                                                  % c. 12
  a,4 g,4 |                                                 % c. 13
  fis,4 fis,8( e,8) |                                       % c. 14
  d,4 e,4 |                                                 % c. 15
  a,4 r4 |                                                  % c. 16
}

pianoIzqBuno = \fixed c {
  fis,8 fis,8 fis,8 fis,8 |                                 % c. 17
  fis,8 fis,8 fis,8 fis,8 |                                 % c. 18
  b,,8 b,,8 b,,8 b,,8 |                                     % c. 19
  b,,8 b,,8 b,,8 b,,8 |                                     % c. 20
  d,8 d,8 cis,8 cis,8 |                                     % c. 21
  cis,8 cis,8 cis,8 cis,8 |                                 % c. 22
}

pianoIzqBdos = \fixed c {
  fis,8 fis,8 fis,8 fis,8 |                                 % c. 23
  fis,8 fis,8 fis,8 fis,8 |                                 % c. 24
  b,,8 b,,8 b,,8 b,,8 |                                     % c. 25
  b,,8 b,,8 b,,8 b,,8 |                                     % c. 26
  b,,8 b,,8 cis,8 cis,8 |                                   % c. 27
  fis,4 r4 |                                                % c. 28
}

pianoIzqRT = \fixed c {
  fis,4 r4 |                                                % c. 29
  r2 |                                                      % c. 30
  r2 |                                                      % c. 31
  r2 |                                                      % c. 32
}

pianoIzqAdos = \fixed c {
  a,16 e a cis' a,16 e a cis' |                             % c. 33
  gis,16 e b d' a,16 e a cis' |                             % c. 34
  d16 fis b d' d16 fis b d' |                               % c. 35
  e16 gis b e' e16 gis b e' |                               % c. 36
  cis16 e a cis' cis16 e a cis' |                           % c. 37
  d16 fis a d' d16 fis a d' |                               % c. 38
  d,16 b, d fis dis,16 a, c fis |                           % c. 39
  e,16 b, e b, e,4 |                                        % c. 40
  a,16 e a cis' a,16 e a cis' |                             % c. 41
  a,16 e a cis' a,16 e a cis' |                             % c. 42
  <a,, a,>4 <g,, g,>4 |                                     % c. 43
  <fis,, fis,>4 <f,, f,>4\fermata |                         % c. 44
  r2\fermata |                                              % c. 45
  e,16 a, cis e e,16 a, cis e |                             % c. 46
  e,16 b, d e e,16 b, d gis |                               % c. 47
  <a,, a,>4 <a,, a,>4-. |                                   % c. 48
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqBuno \pianoIzqBdos \pianoIzqRT \pianoIzqAdos }

pianoDin = {
  s2\p |                                                    % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2\< |                                                    % c. 5
  s2\! |                                                    % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2\< |                                                    % c. 13
  s2\f |                                                    % c. 14
  s2 |                                                      % c. 15
  s2 |                                                      % c. 16
  s2\p |                                                    % c. 17
  s2 |                                                      % c. 18
  s2 |                                                      % c. 19
  s2 |                                                      % c. 20
  s2 |                                                      % c. 21
  s2 |                                                      % c. 22
  s2\mf |                                                   % c. 23
  s2 |                                                      % c. 24
  s2 |                                                      % c. 25
  s2 |                                                      % c. 26
  s2\< |                                                    % c. 27
  s2\! |                                                    % c. 28
  s2\p |                                                    % c. 29
  s2\< |                                                    % c. 30
  s2\! |                                                    % c. 31
  s4\> s4\! |                                               % c. 32
  s2\p |                                                    % c. 33
  s2 |                                                      % c. 34
  s2 |                                                      % c. 35
  s2 |                                                      % c. 36
  s2 |                                                      % c. 37
  s2 |                                                      % c. 38
  s2 |                                                      % c. 39
  s2 |                                                      % c. 40
  s2\mf\< |                                                 % c. 41
  s2 |                                                      % c. 42
  s2 |                                                      % c. 43
  s4 s4\f |                                                 % c. 44
  s2 |                                                      % c. 45
  s2\ff |                                                   % c. 46
  s2 |                                                      % c. 47
  s2 |                                                      % c. 48
}

pianoPedal = {
  s2 |                                                      % c. 1
  s2 |                                                      % c. 2
  s2 |                                                      % c. 3
  s2 |                                                      % c. 4
  s2 |                                                      % c. 5
  s2 |                                                      % c. 6
  s2 |                                                      % c. 7
  s2 |                                                      % c. 8
  s2 |                                                      % c. 9
  s2 |                                                      % c. 10
  s2 |                                                      % c. 11
  s2 |                                                      % c. 12
  s2 |                                                      % c. 13
  s2 |                                                      % c. 14
  s2 |                                                      % c. 15
  s2 |                                                      % c. 16
  s2\sustainOn |                                            % c. 17
  s2\sustainOff\sustainOn |                                 % c. 18
  s2\sustainOff\sustainOn |                                 % c. 19
  s2\sustainOff\sustainOn |                                 % c. 20
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |         % c. 21
  s2\sustainOff |                                           % c. 22
  s2\sustainOn |                                            % c. 23
  s2\sustainOff\sustainOn |                                 % c. 24
  s2\sustainOff\sustainOn |                                 % c. 25
  s2\sustainOff\sustainOn |                                 % c. 26
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |         % c. 27
  s2\sustainOff |                                           % c. 28
  s2 |                                                      % c. 29
  s2 |                                                      % c. 30
  s2 |                                                      % c. 31
  s2 |                                                      % c. 32
  s2 |                                                      % c. 33
  s2 |                                                      % c. 34
  s2 |                                                      % c. 35
  s2 |                                                      % c. 36
  s2 |                                                      % c. 37
  s2 |                                                      % c. 38
  s2 |                                                      % c. 39
  s2 |                                                      % c. 40
  s2 |                                                      % c. 41
  s2 |                                                      % c. 42
  s4\sustainOn s4\sustainOff\sustainOn |                    % c. 43
  s4\sustainOff\sustainOn s4\sustainOff |                   % c. 44
  s2 |                                                      % c. 45
  s2\sustainOn |                                            % c. 46
  s2\sustainOff\sustainOn |                                 % c. 47
  s4\sustainOff\sustainOn s4\sustainOff |                   % c. 48
}

partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
