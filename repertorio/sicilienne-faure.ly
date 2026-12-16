\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Gabriel Fauré, Sicilienne op. 78, para violonchelo y piano
% Fuente: edición J. Hamelle, París (J. 4288 H.), IMSLP #21224, dominio público.
% Transcripción para H7 (obra de referencia en la escucha a ciegas).
% ============================================================================

\header {
  title = "Sicilienne"
  subtitle = "pour violoncelle et piano"
  composer = "Gabriel Fauré"
  opus = "Op. 78"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
}

marcas = {
  \tempo "Andantino" 4. = 50
  s2.*43 \bar "||" \tag #'partitura \grace s8              % c. 1–43
  s2.*18 \bar "||"              % c. 44–61
  s2.*25 \bar "|."              % c. 62–86
}

celloA = \fixed c {
  r4 r8 r4 d8\p_\markup \italic "dolce" |      % c. 1
  g4( bes8 d'4 g'8) |             % c. 2
  \clef tenor
  bes'8.( a'16 g'8) a'4( d'8)~ |  % c. 3
  d'8.( c'16 e'8) d'8.( c'16 e'8) | % c. 4
  d'4.~ d'8 r8 \clef bass d8 |    % c. 5
  g4( bes8 d'4 f'8) |             % c. 6
  \clef tenor
  aes'8.( g'16 f'8) g'4( g8)~ |   % c. 7
  \clef bass
  g8.( fis16 a8) g8.( fis16 bes8) | % c. 8
  g4.~ g8 r8 r8 |                 % c. 9
  \pizz g,8^"pizz." r8 r8 f8 r8 r8 | % c. 10
  e8 r8 r8 f8 r8 \arco "cello" d'8~\p^"arco" | % c. 11
}

celloB = \fixed c {
  d'8.( c'16 e'8) d'8.( c'16 e'8) | % c. 12
  d'4.~ d'8 r8 d8 |               % c. 13
  g4( bes8 d'4 f'8) |             % c. 14
  \clef tenor
  aes'8.( g'16 f'8) g'4( f'8\pp) | % c. 15
  e'4( ees'8 d'4 fis8) |          % c. 16
  g4.~ g8 r8 r8 |                 % c. 17
  b8.(\mf g16 a8) bes8.( c'16 cis'8) | % c. 18
  d'8.( ees'16 f'8) g'4( d'8) |   % c. 19
  bes8.( g16 a8) bes8.( c'16 cis'8) | % c. 20
  d'8.( e'16 fis'8) g'4. |        % c. 21
  b8.(\pp g16 a8) bes8.( c'16 cis'8) | % c. 22
  d'8.( ees'16 f'8) g'4( d'8) |   % c. 23
  bes8.( g16 a8) bes8.( c'16 cis'8) | % c. 24
  d'8.( e'16 fis'8) g'4 r8 |      % c. 25
  g'4.\f\> d'4\! r8 |             % c. 26
}

celloC = \fixed c {
  bes'8.(\p a'16 bes'8) a'8.( g'16 fis'8) | % c. 27
  g'4.\f\> d'4\! r8 |             % c. 28
  c'8.(\p a16 bes8) a8 d16\<( fis a d'\!) | % c. 29
  g'4.\f\> d'4\! r8 |             % c. 30
  bes'8.(\p a'16 bes'8) a'8.( g'16 fis'8) | % c. 31
  g'4.\f\> d'4\! r8 |             % c. 32
  r4 r8 r4 \clef bass d8\p^\markup \italic "dolce" | % c. 33
  g4( bes8 d'4 g'8) |             % c. 34
  \clef tenor
  bes'8.( a'16 g'8) a'4( d'8)~ |  % c. 35
  d'8.( c'16 e'8) d'8.( c'16 e'8) | % c. 36
  d'4.~ d'8 r8 \clef bass d8 |    % c. 37
  g4( bes8 d'4 f'8) |             % c. 38
  \clef tenor
  aes'8.( g'16 f'8) g'4( g8)~ |   % c. 39
  \clef bass
  g8.( fis16 a8) g8.( fis16 bes8) | % c. 40
  g4.~ g8 r8 r8 |                 % c. 41
  R2. |                           % c. 42
  ees,2.~\p |                     % c. 43
}

celloD = \fixed c {
  \key ees \major \tag #'partitura \grace s8
  ees,4.~ ees,4 ees8\pp |         % c. 44
  des'4(_\markup \italic "sempre dolce" c'8 des'4 bes8) | % c. 45
  c'4( ees8 ces'4 aes8) |         % c. 46
  bes4( g8 ees4) ees,8 |          % c. 47
  bes,4. f4( g8) |                % c. 48
  aes4.( bes4 c'8 |               % c. 49
  d'4. bes4.) |                   % c. 50
  bes,4. f4( g8) |                % c. 51
  aes4.( bes4 c'8 |               % c. 52
  bes,2.) |                       % c. 53
  ees,4( bes,8 ees4) f8 |         % c. 54
  g4(\pp_\markup \italic "sempre dolce" aes8 bes4 c'8) | % c. 55
  des'4( c'8 des'4 bes8) |        % c. 56
  c'4( ees8 ces'4 aes8) |         % c. 57
  ees,2.~ |                       % c. 58
  ees,4.~ ees,4 bes,8 |           % c. 59
  ees,2.~ |                       % c. 60
  ees,4.~ ees,4 bes,8 |           % c. 61
}

celloE = \fixed c {
  \key g \minor
  \clef tenor g'4.\f\> d'4\! r8 | % c. 62
  bes'8.(\p a'16 bes'8) a'8.( g'16 fis'8) | % c. 63
  g'4.\f\> d'4\! r8 |             % c. 64
  c'8.(\p a16 bes8) a8 d16\<( fis a d'\!) | % c. 65
  g'4.\f\> d'4\! r8 \clef bass |  % c. 66
  \pizz a,16^"pizz." g a cis' e'8 d,16 a, d fis a8 | % c. 67
  R2. |                           % c. 68
  r4^\markup \italic "con sordina" r8 r8 r8 \arco "cello" d8^"arco"_\markup \italic "dolce" | % c. 69
  g4( bes8 d'4 g'8) \clef tenor | % c. 70
  bes'8.( a'16 g'8) a'4( d'8)~ |  % c. 71
  d'8.( c'16 e'8) d'8.( c'16 e'8) | % c. 72
  d'4.~ d'8 r8 d8 |               % c. 73
}

celloF = \fixed c {
  g4( bes8 d'4 f'8) |             % c. 74
  aes'8.( g'16 f'8) g'4( g8)~ \clef bass | % c. 75
  g8.( fis16 a8) g8.( fis16 bes8) | % c. 76
  g4.~ g8 r8 g,8\pp |             % c. 77
  bes,4( ees8 g4 bes8) \clef tenor | % c. 78
  ees'4( f'8 g'4 a'!8) |          % c. 79
  bes'4.~ bes'8.( gis'16 a'8 |    % c. 80
  g'4) \clef bass bes,8( g4 aes8) | % c. 81
  bes4( c'8 d'8. fis16 a8) |      % c. 82
  g2.~ |                          % c. 83
  g2.~ |                          % c. 84
  g4. \pizz <g, d bes>8\pp^"pizz." r8 r8 | % c. 85
  <g, d bes>8 r8 r8 r4 r8 |       % c. 86
}

cello = { \clef bass \global \celloA \celloB \celloC \celloD \celloE \celloF }

pianoDerA = \fixed c' {
  s8. bes,16 d8 s8. bes,16 d8 |   % c. 1
  s8. bes,16 d8 s16 g,16 bes, d g8 | % c. 2
  s16 bes,16 d g bes8 s16 a,16 d f a8 | % c. 3
  r8 <bes, f>8-. <c e>8-. r8 <bes, f>8-. <c e>8-. | % c. 4
  << { fis4. } \\ { s4 s16 d16 } >> fis8 r8 r8 | % c. 5
  s8. bes,16 d8 s16 d16 s16 bes,16 d8 | % c. 6
  s16 s16 s16 s16 f8 s16 s16 s16 s16 f8 | % c. 7
  << { e4( ees8 d4 fis8) } \\ { r8 bes,8 s8 r8 c8 s8 } >> | % c. 8
  g4.~ g8 r8 d8 |                 % c. 9
  << { \voiceOne g4( bes8 d'4 <g g'>8 } \new Voice { \voiceTwo s8. bes,16 d16 r16 s4. } >> \oneVoice | % c. 10
  <bes bes'>8. <a a'>16 <g g'>8 <a a'>4 d'8) | % c. 11
}

pianoDerB = \fixed c' {
  r8 f8-. e8-. r8 f8-. e8-. |     % c. 12
  << { fis4. } \\ { s4 s16 d16 } >> fis8 r8 r8 | % c. 13
  s8. bes,16 d8 s16 d16 s16 bes,16 d8 | % c. 14
  s8 c16 f16 aes8 s8. f16 g8->~ | % c. 15
  << { \voiceOne g8.( fis16 a!8 g8. fis16 bes8 } \new Voice { \voiceTwo r8 bes,8 s8 r8 c8 s8 } >> \oneVoice | % c. 16
  g4.) s4. |                      % c. 17
  << { \voiceOne g4.~( g4.) } \new Voice { \voiceTwo d4 des8 c4 bes,8 } >> \oneVoice | % c. 18
  << { \voiceOne f4( ees8 d4.-.) } \new Voice { \voiceTwo a,4. bes,8.( a,16 aes,8) } >> \oneVoice | % c. 19
  << { \voiceOne g4.~( g4. } \new Voice { \voiceTwo g,4 d8 c4 bes,8 } >> \oneVoice | % c. 20
  <a, fis>8. <bes, g>16 <c a>8 <bes, g>4.) | % c. 21
  << { \voiceOne g4.~( g4.) } \new Voice { \voiceTwo d4 des8 c4 bes,8 } >> \oneVoice | % c. 22
  \clef bass
  << { \voiceOne f4( ees8 d4.) } \new Voice { \voiceTwo a,4. bes,8.( a,16 bes,8) } >> \oneVoice | % c. 23
  \clef treble
  << { \voiceOne g4.~( g4. } \new Voice { \voiceTwo d4 des8 c4 bes,8 } >> \oneVoice | % c. 24
  <a, fis>8. <bes, g>16 <c a>8 <bes, g>4) r8 | % c. 25
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 26
}

pianoDerC = \fixed c' {
  << { \voiceOne g8.( fis16 g8 fis8. e16 d8) } \new Voice { \voiceTwo cis4. a,4. } >> \oneVoice | % c. 27
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 28
  << { \voiceOne a8.( fis16 g8 fis4) } \new Voice { \voiceTwo c4 cis8 a,4 } >> \oneVoice r8 | % c. 29
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 30
  << { \voiceOne g8.( fis16 g8 fis8. e16 d8) } \new Voice { \voiceTwo cis4. a,4. } >> \oneVoice | % c. 31
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 32
  << { \voiceOne <aes c'>8.( aes16 bes8 c'4 d'8) } \new Voice { \voiceTwo s4 g8 fis8. e16 fis8 } >> \oneVoice | % c. 33
  s8. bes,16 d8 s16 g,16 bes, d g8 | % c. 34
  s16 bes,16 d g bes8 s16 a,16 d f a8 | % c. 35
  r8 <bes, f>8-. <c e>8-. r8 <bes, f>8-. <c e>8-. | % c. 36
  << { fis4. } \\ { s4 s16 d16 } >> fis8 r8 r8 | % c. 37
  s8. bes,16 d8 s16 d16 s16 bes,16 d8 | % c. 38
  s4 f8 s4 f8 |                   % c. 39
  << { e4( ees8 d4 fis8) } \\ { r8 bes,8 s8 r8 c8 s8 } >> | % c. 40
  s4 d16 g16 s4 d16 g16 |         % c. 41
  <ees g>2. |                   % c. 42
  <ees g>2. |                   % c. 43
}

pianoDerD = \fixed c' {
  \key ees \major \tag #'partitura \grace s8
  ees''8.(_\markup \italic "dolce" d''16 c''8 bes'8. aes'16 g'8 | % c. 44
  << { \voiceOne f'8. g'16 e'8 f'8. des'16 d'8 } \new Voice { \voiceTwo g2. } >> \oneVoice | % c. 45
  << { \voiceOne ees'8. f'16 d'8 ees'8. ces'16 des'8 } \new Voice { \voiceTwo g4. f4. } >> \oneVoice | % c. 46
  << { \voiceOne ees'4. g4 aes!8) } \new Voice { \voiceTwo g4 bes,8 ees4. } >> \oneVoice | % c. 47
  <d f bes>2. |                   % c. 48
  f''8.(_\markup \italic "sempre dolce" ees''16 d''8 c''8. bes'16 aes'8 | % c. 49
  g'8. d'16 e'8 fis'8. g'16 bes'8 | % c. 50
  << { \voiceOne <bes e'>4. bes4.) } \new Voice { \voiceTwo f4.~ f4. } >> \oneVoice | % c. 51
  f''8.( ees''16 d''8 c''8. bes'16 aes'8 | % c. 52
  g'8. e'16 fis'8 g'8. aes'!16 bes'8 | % c. 53
  ees''4.) ees'4.~ |              % c. 54
  << { \voiceOne ees'8.( d''16 c''8 bes'8. aes'16 g'8 } \new Voice { \voiceTwo g2. } >> \oneVoice | % c. 55
  << { \voiceOne f'8. g'16 e'8 f'8. des'16 d'8 } \new Voice { \voiceTwo g2. } >> \oneVoice | % c. 56
  << { \voiceOne ees'8. f'16 d'8 ees'8. ces'16 ees'8) } \new Voice { \voiceTwo g4. f4. } >> \oneVoice | % c. 57
  << { \voiceOne g'4.->( bes8. ces'16 des'8 } \new Voice { \voiceTwo <g c'>4. <ges bes>4.~ } >> \oneVoice | % c. 58
  << { \voiceOne ees'8. des'16 ees'8 f'8. ees'16 f'8 } \new Voice { \voiceTwo <ges bes>4. <g bes>4. } >> \oneVoice | % c. 59
  << { \voiceOne g'4.-> bes8. ces'16 des'8 } \new Voice { \voiceTwo <g c'>4. <ges bes>4.~ } >> \oneVoice | % c. 60
  << { \voiceOne ees'8. des'16 ees'8 f'8. ees'16 f'8) } \new Voice { \voiceTwo <ges bes>4. <g bes>4. } >> \oneVoice | % c. 61
}

pianoDerE = \fixed c' {
  \key g \minor
  <g ees' g'>4.( <d bes d'>4) r8 | % c. 62
  << { \voiceOne g8.( fis16 g8 fis8. e16 d8) } \new Voice { \voiceTwo cis4. a,4. } >> \oneVoice | % c. 63
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 64
  << { \voiceOne a8.( fis16 g8 fis4) } \new Voice { \voiceTwo c4 cis8 a,4 } >> \oneVoice r8 | % c. 65
  <ees g ees'>4.( <bes, d bes>4) r8 | % c. 66
  << { \voiceOne <g' bes'>8.( <fis' a'>16 <g' bes'>8 <fis' a'>8. <e' g'>16 <d' f'>8) } \new Voice { \voiceTwo cis'4. d'8 r8 r8 } >> \oneVoice | % c. 67
  <ees g>4.( <bes, d>4) r8 |      % c. 68
  << { \voiceOne <aes c'>8.(_\markup \italic "dolce" aes16 bes8 c'4 d'8) } \new Voice { \voiceTwo s4 g8 fis8. e16 fis8 } >> \oneVoice | % c. 69
  s8. bes,16 d8 s16 g,16 bes, d g8 | % c. 70
  s16 bes,16 d g bes8 s16 a,16 d f a8 | % c. 71
  r8 <bes, f>8-. <c e>8-. r8 <bes, f>8-. <c e>8-. | % c. 72
  << { fis4. } \\ { s4 s16 d16 } >> fis8 r8 r8 | % c. 73
}

pianoDerF = \fixed c' {
  s8. bes,16 d8 s16 d16 s16 bes,16 d8 | % c. 74
  s4 f8 s4 f8 |                   % c. 75
  << { e4( ees8 d4 fis8) } \\ { r8 bes,8 s8 r8 c8 s8 } >> | % c. 76
  s8 bes,16 ees16 g8 s8 bes,16 ees16 g8 | % c. 77
  s8. bes,16 ees8 s4 g,8 |        % c. 78
  g4( aes8 bes4.~ |               % c. 79
  bes4 c'8 d'8. a!16 c'8 |        % c. 80
  bes4) bes,8( ees4 f8 |          % c. 81
  g4 a?8 bes8. a,16 c8) |         % c. 82
  << { bes,8.( c16 ees8 d8. g16 f!8 } \\ { s4 a,8 bes,4.~ } >> | % c. 83
  << { d8. c16 ees!8 d8. g16 f!8) } \\ { bes,4 a,8 bes,4.~ } >> | % c. 84
  << { d4. d4. } \\ { bes,4. bes,4. } >> | % c. 85
  <bes, d>2. |                    % c. 86
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC \pianoDerD \pianoDerE \pianoDerF }

pianoIzqA = \fixed c {
  << { s16 d g } \\ { g,8 } >> s8. << { s16 d g } \\ { g,8 } >> s8. | % c. 1
  << { s16 d g } \\ { g,8 } >> s8. f8 s4 | % c. 2
  e8 s4 f8 s4 |                   % c. 3
  << { s16 f16 f8 g8 } \\ { bes,4. } >> << { s16 f16 f8 g8 } \\ { bes,4. } >> | % c. 4
  << { <fis a>4. } \\ { d,16 a, d fis a s16 } >> r4 r8 | % c. 5
  << { s16 d g } \\ { g,8 } >> s8. f8 g16 s8. | % c. 6
  << { s16 f aes c' } \\ { ees8 } >> s8 << { s16 f g b } \\ { d8 } >> s8 | % c. 7
  c16 bes8. r8 d16 c'8. r8 |      % c. 8
  g,16 d g g bes d' g,16 d bes a s8 | % c. 9
  g,16 d g s8. f16 g bes d' r8 |  % c. 10
  e16 g bes d' r8 f16 a d' f' r8 | % c. 11
}

pianoIzqB = \fixed c {
  << { s16 f16 <f bes>8 <g c'>8 } \\ { bes,4. } >> << { s16 f16 <f bes>8 <g c'>8 } \\ { bes,4. } >> | % c. 12
  << { <fis a>4. } \\ { d,16 a, d fis a s16 } >> r4 r8 | % c. 13
  << { s16 d g } \\ { g,8 } >> s8. f8 g16 s8. | % c. 14
  << { s16 aes } \\ { ees8 } >> s4 << { s16 g b } \\ { d8 } >> s8. | % c. 15
  c16 bes8. r8 d16 c'8. r8 |      % c. 16
  g,16 d g g bes d' g,16 d g g b d' | % c. 17
  e4. ees4. |                     % c. 18
  f4. <bes, f>4. |                % c. 19
  e4. ees4. |                     % c. 20
  d4. <g, d>4. |                  % c. 21
  e4. ees4. |                     % c. 22
  f4. bes,4. |                    % c. 23
  e4. ees4. |                     % c. 24
  d4. <g, d>4 r8 |                % c. 25
  <f, c a>4.( <g, e>4) r8 |       % c. 26
}

pianoIzqC = \fixed c {
  r16 a,16 e16 r16 r8 r16 d,16 d16 r16 r8 | % c. 27
  <f, c a>4.( <g, e>4) r8 |       % c. 28
  r16 a,16 e16 r16 r8 r16 d,16 d16 r16 r8 | % c. 29
  <f, c a>4.( <g, e>4) r8 |       % c. 30
  r16 a,16 e16 r16 r8 r16 d,16 d16 r16 r8 | % c. 31
  <f, c a>4.( <g, e>4) r8 |       % c. 32
  <f d'>4 <ees c'>8 <d bes!>4 <a! c'>8 | % c. 33
  << { s16 d g } \\ { g,8 } >> s8. f8 s4 | % c. 34
  e8 s4 f8 s4 |                   % c. 35
  << { s16 f16 f8 g8 } \\ { bes,4. } >> << { s16 f16 f8 g8 } \\ { bes,4. } >> | % c. 36
  << { <fis a>4. } \\ { d,16 a, d fis a s16 } >> r4 r8 | % c. 37
  << { s16 d g } \\ { g,8 } >> s8. f!8 g16 s8. | % c. 38
  << { s16 f aes c' } \\ { ees8 } >> s8 << { s16 f g b } \\ { d8 } >> s8 | % c. 39
  c16 bes8. r8 d16 c'8. r8 |      % c. 40
  g,16 d bes g s8 bes,16 g bes g s8 | % c. 41
  <ees, bes, ees g bes>2. |       % c. 42
  <ees, bes, ees g bes>2. |       % c. 43
}

pianoIzqD = \fixed c {
  \key ees \major
  \tag #'partitura \acciaccatura ees,8 <g bes ees' g'>2. | % c. 44
  <ees bes>2. |                   % c. 45
  << { \voiceOne c'4. <aes ces'>4. } \new Voice { \voiceTwo ees2. } >> \oneVoice | % c. 46
  << { \voiceOne bes4 g8 c'4. } \new Voice { \voiceTwo ees4. g4. } >> \oneVoice | % c. 47
  <bes, aes>2. |                  % c. 48
  <aes, bes d'>2. |               % c. 49
  <bes, g d'>4. <g bes d'>4( g'8) | % c. 50
  \acciaccatura bes,8 <aes bes d'>4.~ <aes bes d'>4. | % c. 51
  <aes, bes d'>2. \clef treble |  % c. 52
  << { \voiceOne bes'4( a'8 g'4.) } \new Voice { \voiceTwo <bes d'>4.~ <bes d'>4 <aes d' f'>8 } >> \oneVoice | % c. 53
  \clef bass
  \tag #'partitura \acciaccatura ees,8 <g bes ees' g'>2. | % c. 54
  <ees, bes, ees>2. |             % c. 55
  <ees bes>2. |                   % c. 56
  << { \voiceOne c'4. <aes ces'>4. } \new Voice { \voiceTwo ees4.~ ees4. } >> \oneVoice | % c. 57
  << { \voiceOne \tag #'partitura \grace s8 ees'2.~ } \new Voice { \voiceTwo \tag #'partitura \acciaccatura ees,8 a8. g16 a8 ces'4.~ } >> \oneVoice | % c. 58
  << { \voiceOne ees'2. } \new Voice { \voiceTwo ces'4. bes4. } >> \oneVoice | % c. 59
  << { \voiceOne \tag #'partitura \grace s8 ees'2.~ } \new Voice { \voiceTwo \tag #'partitura \acciaccatura ees,8 a8. g16 a8 ces'4.~ } >> \oneVoice | % c. 60
  << { \voiceOne ees'2. } \new Voice { \voiceTwo ces'4. bes4. } >> \oneVoice | % c. 61
}

pianoIzqE = \fixed c {
  \key g \minor
  <f, c a>4.( <g, e>4) r8 |       % c. 62
  r16 a,16 e16 r16 r8 r16 d,16 d16 r16 r8 | % c. 63
  <f, c a>4.( <g, e>4) r8 |       % c. 64
  r16 a,16 e16 r16 r8 r16 d,16 d16 r16 r8 | % c. 65
  <f, c a>4.( <g, e>4) r8 \clef treble | % c. 66
  <g' bes'>8.( <fis' a'>16 <g' bes'>8 <fis' a'>8. <e' g'>16 <d' f'>8) \clef bass | % c. 67
  <f, c a>4.( <g, e>4) r8 |       % c. 68
  <f d'>4 <ees c'>8 <d bes>4 <a c'>8 | % c. 69
  << { s16 d g } \\ { g,8 } >> s8. f8 s4 | % c. 70
  e8 s4 f8 s4 |                   % c. 71
  << { s16 f16 f8 g8 } \\ { bes,4. } >> << { s16 f16 f8 g8 } \\ { bes,4. } >> | % c. 72
  << { <fis a>4. } \\ { d,16 a, d fis a s16 } >> r4 r8 | % c. 73
}

pianoIzqF = \fixed c {
  \mergeDifferentlyDottedOn
  << { s16 d g } \\ { g,8 } >> s8. f8 g16 s8. | % c. 74
  << { s16 f aes c' } \\ { ees8 } >> s8 << { s16 f g b } \\ { d8 } >> s8 | % c. 75
  c16 bes8. r8 d16 c'8. r8 |      % c. 76
  << { ees16 g16 s4 des16 g16 s4 } \\ { ees4. des4. } >> | % c. 77
  << { bes,16 ees16 g16 s8. aes,16 bes,16 ees16 bes16 s8 } \\ { bes,4. aes,4. } >> | % c. 78
  << { g,16 bes, ees bes r8 f,16 bes, ees bes r8 } \\ { g,4. f,4. } >> | % c. 79
  << { ees,16 bes, ees a r8 } \\ { ees,4. } >> d16 c' d'8 r8 | % c. 80
  g,16 bes, bes bes, aes,8 g,16 bes, bes bes, f,8 | % c. 81
  ees,16 bes, bes bes, ees,8 d,16 d fis s16 r8 | % c. 82
  g,16 d g8-. d8-. g,16 d g8-. d8-. | % c. 83
  g,16 d g8-. d8-. g,16 d g8-. d8-. | % c. 84
  g,4. <g, d g>4. |               % c. 85
  <g, d g>2. |                    % c. 86
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC \pianoIzqD \pianoIzqE \pianoIzqF }

pianoDin = {
  s2.\p_\markup \italic "sempre" | s2.*10 |   % c. 1–11
  s2.*6 |                        % c. 12–17
  s2.\mf | s2.*3 |               % c. 18–21
  s2.\pp | s2.*3 |               % c. 22–25
  s4.\f\> s4 s8\! |               % c. 26
  s2.\p |                         % c. 27
  s4.\f\> s4 s8\! |               % c. 28
  s2. |                           % c. 29
  s4.\f\> s4 s8\! |               % c. 30
  s2.\p |                         % c. 31
  s4.\f\> s4 s8\! |               % c. 32
  s2.\p | s2.*8 |                 % c. 33–41
  s2.\p | s2. |                   % c. 42–43
  s2.*10 |                        % c. 44–53
  \tag #'partitura \grace s8 s2.\p | s2.*2 |       % c. 54–56
  s4. s4.\< |                     % c. 57
  \tag #'partitura \grace s8 s4.\! s4.\> |         % c. 58
  s4.\! s4.\< |                   % c. 59
  \tag #'partitura \grace s8 s4.\mf\> s4. |        % c. 60
  s4.\! s4.\< |                   % c. 61
  s4.\f\> s4 s8\! |               % c. 62
  s2.\p |                         % c. 63
  s4.\f\> s4 s8\! |               % c. 64
  s2.\p |                         % c. 65
  s4.\f\> s4 s8\! |               % c. 66
  s2.\p | s2.*2 |                 % c. 67–69
  s2.\pp | s2.*6 |                % c. 70–76
  s2.\pp | s2.*5 |                % c. 77–82
  s2.\pp_\markup \italic "sempre" | s2.*3 | % c. 83–86
}

% Pedal: la única indicación de la fuente (Ped. … ✻ en el c. 54).
pianoPedal = {
  s2.*53 |                        % c. 1–53
  \tag #'partitura \grace s8 s4.\sustainOn s4 s8\sustainOff | % c. 54
}

partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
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
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \removeWithTag #'partitura \audio \midi { } }
