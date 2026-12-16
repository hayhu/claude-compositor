\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Particella cx"
  subtitle = "dúo de toda la obra (F6)"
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

violinB = \fixed c' {
  cis'2~\p |                                                % c. 17
  cis'4 d'8( cis') |                                        % c. 18
  b2~ |                                                     % c. 19
  b4 cis'8( b) |                                            % c. 20
  a4( gis4) |                                               % c. 21
  fis4( eis4) |                                             % c. 22
  cis'2~\mf |                                               % c. 23
  cis'4 d'8( cis') |                                        % c. 24
  b2~ |                                                     % c. 25
  b4 cis'8( b) |                                            % c. 26
  b4( a8 gis8) |                                            % c. 27
  fis2 |                                                    % c. 28
}

violinRT = \fixed c' {
  cis'8-.\p cis'16( d') cis'8-. fis'8-. |                   % c. 29
  dis'8-. dis'16( e') dis'8-. fis'8-. |                     % c. 30
  e'16( fis' e' d') b16( cis' d' b) |                       % c. 31
  d'8-. d'16( e') d'8-. e'8-. |                             % c. 32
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
  cis'8-.\p cis'16( d') cis'8-. e'8-. |                     % c. 41
  e'16( d' cis' b) cis'4 |                                  % c. 42
  cis'16(\< d' e' fis') g'16( a' b' cis'') |                % c. 43
  d''16( e'' fis'' e'') dis''4\fermata\f |                  % c. 44
  r2\fermata |                                              % c. 45
  a''4~\ff a''16( gis'' fis'' e'') |                        % c. 46
  d''16( cis'' b' a') gis'16( fis' e' gis') |               % c. 47
  a'4 r4 |                                                  % c. 48
}

violin = { \global \violinA \violinB \violinRT \violinAdos }

pianoDerA = \fixed c' {
  r2 |                                                      % c. 1
  r2 |                                                      % c. 2
  r2 |                                                      % c. 3
  r2 |                                                      % c. 4
  r2 |                                                      % c. 5
  r2 |                                                      % c. 6
  r2 |                                                      % c. 7
  r2 |                                                      % c. 8
  r2 |                                                      % c. 9
  r2 |                                                      % c. 10
  r2 |                                                      % c. 11
  r2 |                                                      % c. 12
  r2 |                                                      % c. 13
  r2 |                                                      % c. 14
  r2 |                                                      % c. 15
  r2 |                                                      % c. 16
  r2 |                                                      % c. 17
  r2 |                                                      % c. 18
  r2 |                                                      % c. 19
  r2 |                                                      % c. 20
  r2 |                                                      % c. 21
  r2 |                                                      % c. 22
  r2 |                                                      % c. 23
  r2 |                                                      % c. 24
  r2 |                                                      % c. 25
  r2 |                                                      % c. 26
  r2 |                                                      % c. 27
  r2 |                                                      % c. 28
  r2 |                                                      % c. 29
  r2 |                                                      % c. 30
  r2 |                                                      % c. 31
  r2 |                                                      % c. 32
  r2 |                                                      % c. 33
  r2 |                                                      % c. 34
  r2 |                                                      % c. 35
  r2 |                                                      % c. 36
  r2 |                                                      % c. 37
  r2 |                                                      % c. 38
  r2 |                                                      % c. 39
  r2 |                                                      % c. 40
  r2 |                                                      % c. 41
  r2 |                                                      % c. 42
  r2 |                                                      % c. 43
  r2 |                                                      % c. 44
  r2 |                                                      % c. 45
  r2 |                                                      % c. 46
  r2 |                                                      % c. 47
  r2 |                                                      % c. 48
}

pianoDer = { \clef treble \global \pianoDerA }

pianoIzqA = \fixed c {
  a,4 a,4 |                                                 % c. 1
  gis,4 a,4 |                                               % c. 2
  d4 d4 |                                                   % c. 3
  e4 e4 |                                                   % c. 4
  a,4 g,4 |                                                 % c. 5
  fis,4 fis,4 |                                             % c. 6
  d,4 dis,4 |                                               % c. 7
  e,4 r4 |                                                  % c. 8
  a,4 a,4 |                                                 % c. 9
  gis,4 a,4 |                                               % c. 10
  d4 d4 |                                                   % c. 11
  e4 e4 |                                                   % c. 12
  a,4 g,4 |                                                 % c. 13
  fis,4 fis,4 |                                             % c. 14
  d,4 e,4 |                                                 % c. 15
  a,4 r4 |                                                  % c. 16
}

pianoIzqB = \fixed c {
  fis,4 fis,4 |                                             % c. 17
  fis,4 fis,4 |                                             % c. 18
  b,,4 b,,4 |                                               % c. 19
  b,,4 b,,4 |                                               % c. 20
  d,4 cis,4 |                                               % c. 21
  cis,2 |                                                   % c. 22
  fis,4 fis,4 |                                             % c. 23
  fis,4 fis,4 |                                             % c. 24
  b,,4 b,,4 |                                               % c. 25
  b,,4 b,,4 |                                               % c. 26
  b,,4 cis,4 |                                              % c. 27
  fis,2 |                                                   % c. 28
}

pianoIzqRT = \fixed c {
  fis,2 |                                                   % c. 29
  r2 |                                                      % c. 30
  r2 |                                                      % c. 31
  r2 |                                                      % c. 32
}

pianoIzqAdos = \fixed c {
  a,4 a,4 |                                                 % c. 33
  gis,4 a,4 |                                               % c. 34
  d4 d4 |                                                   % c. 35
  e4 e4 |                                                   % c. 36
  cis4 cis4 |                                               % c. 37
  d4 d4 |                                                   % c. 38
  d,4 dis,4 |                                               % c. 39
  e,4 r4 |                                                  % c. 40
  a,4 a,4 |                                                 % c. 41
  gis,4 a,4 |                                               % c. 42
  a,4 g,4 |                                                 % c. 43
  fis,4 f,4\fermata |                                       % c. 44
  r2\fermata |                                              % c. 45
  e,2 |                                                     % c. 46
  e,2 |                                                     % c. 47
  a,,4 r4 |                                                 % c. 48
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqRT \pianoIzqAdos }

pianoDin = {
  s2\p |                                                    % c. 1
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
  s2 |                                                      % c. 17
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
  s2 |                                                      % c. 43
  s2 |                                                      % c. 44
  s2 |                                                      % c. 45
  s2 |                                                      % c. 46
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
  s2 |                                                      % c. 17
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
  s2 |                                                      % c. 43
  s2 |                                                      % c. 44
  s2 |                                                      % c. 45
  s2 |                                                      % c. 46
  s2 |                                                      % c. 47
  s2 |                                                      % c. 48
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
