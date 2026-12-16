\version "2.24.4"

\header {
  title = "Rondó brillante"
  subtitle = "para violín y piano"
  tagline = ##f
}

global = {
  \key a \major
  \time 2/4
  \tempo "Allegro brillante" 4 = 132
}

violin = \fixed c {
  \global
  \clef treble
  % Estribillo
  a'8-.\mf cis''-. e''-. a''-. |          % c. 1
  cis'''4( b''8) a''-. |                  % c. 2
  gis'8-. b'-. e''-. b''-. |              % c. 3
  d'''4( cis'''8) b''-. |                 % c. 4
  cis'''8( a'') e''-. cis''-. |           % c. 5
  d''8( fis'') a''-. d'''-. |             % c. 6
  cis'''8( a'') fis''( dis'') |           % c. 7
  e''4-> r4 |                             % c. 8
  a'8-.\f cis''-. e''-. a''-. |           % c. 9
  cis'''4( b''8) a''-. |                  % c. 10
  a'8-. d''-. fis''-. a''-. |             % c. 11
  d'''4( cis'''8) b''-. |                 % c. 12
  e'''8( cis''') a''-. e''-. |            % c. 13
  b''8( gis'') e''-. d''-. |              % c. 14
  cis''8-. e''-. a''-. cis'''-. |         % c. 15
  a''4-> r4 |                             % c. 16
  % Copla (mi mayor)
  b'16(\p^\markup { \italic "leggiero" } e'' gis'' e'' b' e'' gis'' e'') |   % c. 17
  a'16( e'' b' e'' dis'' e'' fis'' e'') | % c. 18
  b'16( e'' gis'' e'' b'' e'' gis'' e'') | % c. 19
  a''16( fis'' dis'' b' a' fis' dis' b) | % c. 20
  e'8-.\mf gis'-. b'-. e''-. |            % c. 21
  gis''4( fis''8) e''-. |                 % c. 22
  fis'8-. a'-. cis''-. fis''-. |           % c. 23
  a''4( gis''8) fis''-. |                 % c. 24
  e''16(\< fis'' gis'' a'' b'' cis''' dis''' e''') |   % c. 25
  e'''8-.\f cis'''-. gis''-. e''-. |      % c. 26
  a''16( gis'' fis'' e'' dis'' cis'' b' a') |   % c. 27
  b'8-. dis''-. fis''-. a''-. |           % c. 28
  gis''16( e'' b' e'' gis'' e'' b' e'') | % c. 29
  a''16( fis'' dis'' fis'' a'' fis'' dis'' fis'') |   % c. 30
  gis''8-. e''-. b'-. gis'-. |            % c. 31
  e''16(\> d'' cis'' b' a' gis' fis' e')\! |   % c. 32
  % Estribillo
  a'8-.\f cis''-. e''-. a''-. |           % c. 33
  cis'''4( b''8) a''-. |                  % c. 34
  gis'8-. b'-. e''-. b''-. |              % c. 35
  d'''4( cis'''8) b''-. |                 % c. 36
  cis'''8( a'') e''-. cis''-. |           % c. 37
  d''8( fis'') a''-. d'''-. |             % c. 38
  cis'''8( a'') fis''( dis'') |           % c. 39
  e''4-> r4 |                             % c. 40
  a'8-. cis''-. e''-. a''-. |             % c. 41
  cis'''4( b''8) a''-. |                  % c. 42
  a'8-. d''-. fis''-. a''-. |             % c. 43
  d'''4( cis'''8) b''-. |                 % c. 44
  cis'''8-.\< e'''-. cis'''-. a''-. |     % c. 45
  b''16( gis'' e'' gis'' d''' b'' gis'' b'') |   % c. 46
  a''16(\ff e'' cis'' e'' a'' cis''' e''' cis''') |   % c. 47
  a''8-. r8 <e' cis'' a''>4-> \bar "|."   % c. 48
}

pianoDer = \fixed c {
  \global
  \clef treble
  % Estribillo
  r8 <a cis' e'>-.\mf r q-. |             % c. 1
  r8 <a cis' e'>-. r q-. |                % c. 2
  r8 <gis b e'>-. r q-. |                 % c. 3
  r8 <gis b d'>-. r q-. |                 % c. 4
  r8 <a cis' e'>-. r q-. |                % c. 5
  r8 <a d' fis'>-. r q-. |                % c. 6
  r8 <a cis' e'>-. r <a b dis'>-. |       % c. 7
  r8 <gis b e'>-. gis'16( a' b' d'') |    % c. 8
  r8 <a cis' e'>-.\f r q-. |              % c. 9
  r8 <a cis' e'>-. r q-. |                % c. 10
  r8 <a d' fis'>-. r q-. |                % c. 11
  r8 <a b d'>-. r q-. |                   % c. 12
  r8 <a cis' e'>-. r q-. |                % c. 13
  r8 <gis b d'>-. r q-. |                 % c. 14
  r8 <a cis' e'>-. r q-. |                % c. 15
  <a cis' e'>8-. r e''16( dis'' cis'' b') |   % c. 16
  % Copla
  e'4(\p gis'8 b') |                      % c. 17
  a'4( fis'8 dis') |                      % c. 18
  e'4( gis'8 b') |                        % c. 19
  dis''4( b'8 a') |                       % c. 20
  r8 <gis b e'>-.\mf r q-. |              % c. 21
  r8 <gis b e'>-. r q-. |                 % c. 22
  r8 <a cis' fis'>-. r q-. |              % c. 23
  r8 <a dis' fis'>-. r q-. |              % c. 24
  r8 <gis b e'>-.\< r q-. |               % c. 25
  r8 <gis cis' e'>-.\f r q-. |            % c. 26
  r8 <a cis' e'>-. r q-. |                % c. 27
  r8 <a dis' fis'>-. r q-. |              % c. 28
  r8 <gis b e'>-. r q-. |                 % c. 29
  r8 <a dis' fis'>-. r q-. |              % c. 30
  r8 <gis b e'>-. r q-. |                 % c. 31
  r8 <gis b d'>-.\> r q-.\! |             % c. 32
  % Estribillo
  r8 <e' a' cis''>-.\f r q-. |            % c. 33
  r8 <e' a' cis''>-. r q-. |              % c. 34
  r8 <e' gis' b'>-. r q-. |               % c. 35
  r8 <d' gis' b'>-. r q-. |               % c. 36
  r8 <e' a' cis''>-. r q-. |              % c. 37
  r8 <d' fis' a'>-. r q-. |               % c. 38
  r8 <e' a' cis''>-. r <dis' fis' a'>-. | % c. 39
  r8 <gis b e'>-. gis'16( a' b' d'') |    % c. 40
  r8 <e' a' cis''>-. r q-. |              % c. 41
  r8 <e' a' cis''>-. r q-. |              % c. 42
  r8 <d' fis' a'>-. r q-. |               % c. 43
  r8 <d' fis' b'>-. r q-. |               % c. 44
  r8 <e' a' cis''>-.\< r q-. |            % c. 45
  r8 <d' gis' b'>-. r q-. |               % c. 46
  r8 <e' a' cis''>-.\ff r q-. |           % c. 47
  <e' a' cis''>8-. r8 <e' a' cis'' e''>4-> \bar "|."   % c. 48
}

pianoIzq = \fixed c {
  \global
  \clef bass
  % Estribillo
  a,8-. r e,-. r |                        % c. 1
  a,8-. r cis-. r |                       % c. 2
  e,8-. r b,,-. r |                       % c. 3
  e,8-. r b,,-. r |                       % c. 4
  a,8-. r e,-. r |                        % c. 5
  d,8-. r a,,-. r |                       % c. 6
  e,8-. r dis,-. r |                      % c. 7
  e,8-. r e,,-. r |                       % c. 8
  a,8-. r e,-. r |                        % c. 9
  a,8-. r cis-. r |                       % c. 10
  d,8-. r a,,-. r |                       % c. 11
  d,8-. r b,,-. r |                       % c. 12
  e,8-. r e,-. r |                        % c. 13
  e,8-. r e,,-. r |                       % c. 14
  a,8-. r e,-. r |                        % c. 15
  a,8-. r b,,4 |                          % c. 16
  % Copla
  e,8-. b,-. gis-. b,-. |                 % c. 17
  b,,8-. fis,-. a,-. fis,-. |             % c. 18
  e,8-. b,-. gis-. b,-. |                 % c. 19
  b,,8-. fis,-. a,-. fis,-. |             % c. 20
  e,8-. r b,,-. r |                       % c. 21
  e,8-. r b,,-. r |                       % c. 22
  fis,8-. r cis,-. r |                    % c. 23
  b,,8-. r fis,-. r |                     % c. 24
  e,8-. r b,,-. r |                       % c. 25
  cis,8-. r gis,,-. r |                   % c. 26
  fis,8-. r cis,-. r |                    % c. 27
  b,,8-. r fis,-. r |                     % c. 28
  b,,8-. r b,,-. r |                      % c. 29
  b,,8-. r fis,-. r |                     % c. 30
  e,8-. r b,,-. r |                       % c. 31
  e,8-. r d,-. r |                        % c. 32
  % Estribillo
  <a,, a,>8-. r <e,, e,>-. r |            % c. 33
  <a,, a,>8-. r <cis, cis>-. r |          % c. 34
  <e,, e,>8-. r <b,,, b,,>-. r |          % c. 35
  <e,, e,>8-. r <b,,, b,,>-. r |          % c. 36
  <a,, a,>8-. r <e,, e,>-. r |            % c. 37
  <d,, d,>8-. r <a,,, a,,>-. r |          % c. 38
  <e,, e,>8-. r <dis,, dis,>-. r |        % c. 39
  <e,, e,>8-. r e,,-. r |                 % c. 40
  <a,, a,>8-. r <e,, e,>-. r |            % c. 41
  <a,, a,>8-. r <cis, cis>-. r |          % c. 42
  <d,, d,>8-. r <a,,, a,,>-. r |          % c. 43
  <d,, d,>8-. r <b,,, b,,>-. r |          % c. 44
  <e,, e,>8-. r <e,, e,>-. r |            % c. 45
  <e,, e,>8-. r <e,, e,>-. r |            % c. 46
  <a,, a,>8-. r <e,, e,>-. r |            % c. 47
  <a,, a,>8-. r8 <a,,, a,,>4-> \bar "|."  % c. 48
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
