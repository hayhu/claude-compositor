\version "2.24.4"
\include "compositor.ly"

% «Campanas en la nieve»: gavota con musette para violín y piano (examen, neoclasico, m29).
% La anacrusa es un compás de 2/4 que se imprime como 4/4 (sin \partial: el analizador lee así el c. 0 con su
% inicio real); en el c. 1, el 4/4 sin imprimir. El c. 0 y el c. 1 se numeran a mano.

\header {
  title = "Campanas en la nieve"
  subtitle = "Gavota y musette, para violín y piano"
  composer = "m29"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \set Score.currentBarNumber = #0
  \once \override Staff.TimeSignature.stencil =
    #(lambda (grob) (grob-interpret-markup grob (markup #:compound-meter '(4 . 4))))
  \time 2/4
}

violinGavota = \fixed c' {
  a4-.\mf a-. |                                             % c. 0
  \once \omit Staff.TimeSignature \time 4/4 a'2-- g'4-. fis'-. |% c. 1
  e'2-- g4-. g-. |                                          % c. 2
  g'2-- fis'4-. e'-. |                                      % c. 3
  d'2-- b8-. b-. b'4-. |                                    % c. 4
  a8-. a-. a'4-. g'8( fis' e' d') |                         % c. 5
  d'4-. f'-. e'-. cis'-. |                                  % c. 6
  b4-. e'-. cis'-. d'-. |                                   % c. 7
  fis'4( e') a4-.\p a-. |                                   % c. 8
  a'2-- g'4-. fis'-. |                                      % c. 9
  e'2-- g4-. g-. |                                          % c. 10
  g'2-- fis'4-. e'-. |                                      % c. 11
  d'2-- b8-. b-. b'4-. |                                    % c. 12
  a8-. a-. a'4-. g'8( fis' e' d') |                         % c. 13
  d'4-. f'-. e'-. cis'-. |                                  % c. 14
  b4-. e'-. g'2-- |                                         % c. 15
  fis'2-- fis'8(\p^\markup \italic dolce e' d' fis') |      % c. 16
}

violinMusette = \fixed c' {
  \key g \major g'4.( fis'8) e'8( d' c' b) |                % c. 17
  c'4.( e'8) d'8( b g b) |                                  % c. 18
  c'8(\< e' a' g') f'8( e' d' c'\!) |                       % c. 19
  b2(\mp g4) r4 |                                           % c. 20
}

violinDialogo = \fixed c' {
  <g, d>4--\mp <g, d>4-. <g, d>4-- <g, d>4-. |              % c. 21
  <g, e>4-- <g, e>4-. <g, d>4-- r8 d'8(\< |                 % c. 22
  e'8 g' a' c'' e''4)\f d''8-. c''-. |                      % c. 23
  c''4( b') d4-.\p d-. |                                    % c. 24
}

violinRetrans = \fixed c' {
  \key d \major d'4-- r4 e4-. e-. |                         % c. 25
  e'4-- r4 a4-.\mf a-. |                                    % c. 26
}

violinRegreso = \fixed c' {
  a'2-- g'4-. fis'-. |                                      % c. 27
  e'2-- g4-. g-. |                                          % c. 28
  g'2-- fis'4-. e'-. |                                      % c. 29
  d'2-- b8-. b-. b'4-. |                                    % c. 30
  a8-. a-. a'4-. g'8( fis' e' d') |                         % c. 31
  b4-. e'-. g'2-- |                                         % c. 32
  fis'2--\p d'2~ |                                          % c. 33
  d'1                                                       % c. 34
}

pianoDerGavota = \fixed c' {
  r2 |                                                      % c. 0
  \once \omit Staff.TimeSignature \time 4/4 fis4-. e-. d-. b,-. |% c. 1
  cis2-- a,4-. cis-. |                                      % c. 2
  a,4-. b,-. cis-. e-. |                                    % c. 3
  fis4-. e-. d2-- |                                         % c. 4
  d4-. fis-. b,2-- |                                        % c. 5
  d2-- e2-- |                                               % c. 6
  b,2-- e2-- |                                              % c. 7
  <a, cis>2-- r2 |                                          % c. 8
  fis4-. e-. d-. b,-. |                                     % c. 9
  cis2-- a,4-. cis-. |                                      % c. 10
  a,4-. b,-. cis-. e-. |                                    % c. 11
  fis4-. e-. d2-- |                                         % c. 12
  d4-. fis-. b,2-- |                                        % c. 13
  d2-- e2-- |                                               % c. 14
  <b, e>2-- <g, des>2-- |                                   % c. 15
  <a, d>2-- r2 |                                            % c. 16
}

pianoDerMusette = \fixed c' {
  \key g \major <b, d>2 <c e>2 |                            % c. 17
  <c e>2 <b, g>2 |                                          % c. 18
  <c e>2 <b, d>2 |                                          % c. 19
  d4-- c-- d2-- |                                           % c. 20
}

pianoDerDialogo = \fixed c' {
  <b g'>4.( fis'8) e'8( d' c' b) |                          % c. 21
  <e c'>4.( e'8) bes4( b4) |                                % c. 22
  <e a c'>2 <d fis a>2 |                                    % c. 23
  <g d'>2-- r2 |                                            % c. 24
}

pianoDerRetrans = \fixed c' {
  \key d \major <bes, d f>2-- <g, cis>2-- |                 % c. 25
  <cis e>2-- <cis g>2-- |                                   % c. 26
}

pianoDerRegreso = \fixed c' {
  fis4-. e-. b,2-- |                                        % c. 27
  cis4-. e-. d2-- |                                         % c. 28
  e2-- fis2-- |                                             % c. 29
  a2-- d2-- |                                               % c. 30
  d4-. e-. b,2-- |                                          % c. 31
  <b, e>2-- <g, des>2-- |                                   % c. 32
  <a, d>2-- <bes, d>2-- |                                   % c. 33
  <a, d fis>1                                               % c. 34
}

pianoIzqGavota = \fixed c {
  r2 |                                                      % c. 0
  \once \omit Staff.TimeSignature \time 4/4 d4-. cis-. b,-. g,-. |% c. 1
  a,2-- cis4-. e-. |                                        % c. 2
  cis2-- a,2-- |                                            % c. 3
  fis,2-- g,2-- |                                           % c. 4
  d2-- g,2-- |                                              % c. 5
  bes,4-. d-. a,2-- |                                       % c. 6
  g,2-- a,2-- |                                             % c. 7
  a,2-- r2 |                                                % c. 8
  d4-. cis-. b,-. g,-. |                                    % c. 9
  a,2-- cis4-. e-. |                                        % c. 10
  cis2-- a,2-- |                                            % c. 11
  fis,2-- g,2-- |                                           % c. 12
  d2-- g,2-- |                                              % c. 13
  bes,4-. d-. a,2-- |                                       % c. 14
  g,2-- ees,2-- |                                           % c. 15
  d,2-- r2 |                                                % c. 16
}

pianoIzqMusette = \fixed c {
  \key g \major <g, d>1~ |                                  % c. 17
  <g, d>1~ |                                                % c. 18
  <g, d>1~ |                                                % c. 19
  <g, d>1~ |                                                % c. 20
}

pianoIzqDialogo = \fixed c {
  <g, d>1~ |                                                % c. 21
  <g, d>1 |                                                 % c. 22
  <c, c>2 <d, d>2 |                                         % c. 23
  <g,, g,>2-- r2 |                                          % c. 24
}

pianoIzqRetrans = \fixed c {
  \key d \major <bes,, bes,>2-- <a,, a,>2-- |               % c. 25
  a,,2-- a,,2-- |                                           % c. 26
}

pianoIzqRegreso = \fixed c {
  fis,2-- g,2-- |                                           % c. 27
  a,2-- b,2-- |                                             % c. 28
  cis2-- d2-- |                                             % c. 29
  fis2-- g2-- |                                             % c. 30
  fis2-- e2-- |                                             % c. 31
  g,2-- ees,2-- |                                           % c. 32
  d,2-- g,2-- |                                             % c. 33
  d,1                                                       % c. 34
}

pianoDinGavota = \fixed c' {
  s2\mf |                                                   % c. 0
  \once \omit Staff.TimeSignature \time 4/4 s1 |            % c. 1
  s1 |                                                      % c. 2
  s1 |                                                      % c. 3
  s1 |                                                      % c. 4
  s1 |                                                      % c. 5
  s1 |                                                      % c. 6
  s1 |                                                      % c. 7
  s2 s2\p |                                                 % c. 8
  s1 |                                                      % c. 9
  s1 |                                                      % c. 10
  s1 |                                                      % c. 11
  s1 |                                                      % c. 12
  s1 |                                                      % c. 13
  s1 |                                                      % c. 14
  s1 |                                                      % c. 15
  s2 s2\p |                                                 % c. 16
}

pianoDinMusette = \fixed c' {
  s1 |                                                      % c. 17
  s1 |                                                      % c. 18
  s1\< |                                                    % c. 19
  s2\mp s2 |                                                % c. 20
}

pianoDinDialogo = \fixed c' {
  s1\mp |                                                   % c. 21
  s2 s2\< |                                                 % c. 22
  s1\f |                                                    % c. 23
  s2 s2\p |                                                 % c. 24
}

pianoDinRetrans = \fixed c' {
  s1 |                                                      % c. 25
  s2 s2\mf |                                                % c. 26
}

pianoDinRegreso = \fixed c' {
  s1 |                                                      % c. 27
  s1 |                                                      % c. 28
  s1 |                                                      % c. 29
  s1 |                                                      % c. 30
  s1 |                                                      % c. 31
  s1 |                                                      % c. 32
  s1\p |                                                    % c. 33
  s2 s2\pp                                                  % c. 34
}

marcas = \fixed c' {
  \set Score.currentBarNumber = #0 \tempo "Allegretto" 4 = 104 s2 |% c. 0
  \once \omit Staff.TimeSignature \time 4/4 s1 |            % c. 1
  s1 |                                                      % c. 2
  s1 |                                                      % c. 3
  s1 |                                                      % c. 4
  s1 |                                                      % c. 5
  s1 |                                                      % c. 6
  s1 |                                                      % c. 7
  s1 |                                                      % c. 8
  s1 |                                                      % c. 9
  s1 |                                                      % c. 10
  s1 |                                                      % c. 11
  s1 |                                                      % c. 12
  s1 |                                                      % c. 13
  s1 |                                                      % c. 14
  s1 |                                                      % c. 15
  s2 s2^\markup \bold "Musette" |                           % c. 16
  s1 |                                                      % c. 17
  s1 |                                                      % c. 18
  s1 |                                                      % c. 19
  s1 |                                                      % c. 20
  s1 |                                                      % c. 21
  s1 |                                                      % c. 22
  s1 |                                                      % c. 23
  s1 |                                                      % c. 24
  s1 |                                                      % c. 25
  s2 s2^\markup \bold "Gavotte" |                           % c. 26
  s1 |                                                      % c. 27
  s1 |                                                      % c. 28
  s1 |                                                      % c. 29
  s1 |                                                      % c. 30
  s1 |                                                      % c. 31
  s1 |                                                      % c. 32
  \tempoOculto 98 s2^\markup \italic "rit." \tempoOculto 94 s2 |% c. 33
  \tempoOculto 88 s2 \tempoOculto 80 s2                     % c. 34
}

violin = { \global \violinGavota \violinMusette \violinDialogo \violinRetrans \violinRegreso \bar "|." }

pianoDer = { \clef treble \global \pianoDerGavota \pianoDerMusette \pianoDerDialogo \pianoDerRetrans \pianoDerRegreso }

pianoIzq = { \clef bass \global \pianoIzqGavota \pianoIzqMusette \pianoIzqDialogo \pianoIzqRetrans \pianoIzqRegreso }

pianoDin = { \pianoDinGavota \pianoDinMusette \pianoDinDialogo \pianoDinRetrans \pianoDinRegreso }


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
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
