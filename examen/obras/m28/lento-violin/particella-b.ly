\version "2.24.4"
\include "compositor.ly"
% PARTICELLA b de «Tras la tormenta» (F6, proc.particellas): el dúo de toda la obra (violín, la línea
% del piano cuando canta y el bajo). Regreso a″ con el bajo de a y el tema en el piano (c. 25–28), el violín en contracanto.
\header { title = "Particella b" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key ees \major \time 4/4 }
marcas = {
  \tempo "Andante cantabile" 4 = 66
  s1*8 | s1*8 | s1*6 | s1*2 | s1*8 | s1*4 | \bar "|."
}
violinTodo = \fixed c' {
  g'2.\p( f'8 g'8 |               % c. 1
  f'4. bes8 ees'2) |              % c. 2
  ees'2.( d'8 ees'8 |             % c. 3
  f'4. c'8 d'2) |                 % c. 4
  ees'4.( f'8 g'4. aes'8 |        % c. 5
  aes'2. g'8 f'8 |                % c. 6
  ees'2 d'4. c'8 |                % c. 7
  d'2.) r4 |                      % c. 8
  g'2.( f'8 g'8 |                 % c. 9
  f'4. bes8 ees'2) |              % c. 10
  ees'2.( d'8 ees'8 |             % c. 11
  f'4. c'8 d'2) |                 % c. 12
  ees'4.( f'8 g'4. aes'8 |        % c. 13
  g'2 f'4 ees'4 |                 % c. 14
  d'4. bes8 ees'2 |               % c. 15
  c'4 a4 bes2) |                  % c. 16
  \key c \minor b,2\mp( c2 |      % c. 17
  c2 b,4 d4 |                     % c. 18
  ees1) |                         % c. 19
  c4( d4 ees2 |                   % c. 20
  f2 bes2 |                       % c. 21
  a2\f c'2) |                     % c. 22
  \key ees \major f'2.\p( ees'8 d'8 |   % c. 23
  bes4 ces'4 bes4) r4 |           % c. 24
  bes2\mf( c'2 |                  % c. 25
  d'2 ees'4 bes4 |                % c. 26
  c'2 aes4 c'4 |                  % c. 27
  c'2 bes2) |                     % c. 28
  ees'4.(\< f'8 g'4. aes'8 |      % c. 29
  aes'4\ff bes'4 ces''2 |         % c. 30
  bes'4.\> ees'8 aes'2) |         % c. 31
  g'2.\p( f'8 g'8 |               % c. 32
  f'4. c'8 d'2 |                  % c. 33
  ees'1) |                        % c. 34
  aes'1( |                        % c. 35
  g'4 f'4 ees'2) |                % c. 36
}
derTodo = \fixed c {
  R1*16 |  % c. 1
  \key c \minor d'2.\mp( ees'8 d'8 |  % c. 17
  c'4. g'8 f'2) |              % c. 18
  ees'2.( d'8 c'8) |           % c. 19
  ees'2.( f'8 ees'8 |          % c. 20
  c'4. aes'8 g'2 |             % c. 21
  ges'2\f f'4 ees'4) |         % c. 22
  \key ees \major R1*2 |          % c. 23
  g'2.( f'8 g'8 |              % c. 25
  f'4. bes8 ees'2) |           % c. 26
  ees'2.( d'8 ees'8 |          % c. 27
  f'4. c'8 d'2) |              % c. 28
  R1*8 |                          % c. 29
}
izqTodo = \fixed c {
  ees1 | d2 ees2 | c1 | aes,2 bes,2 | g,2 c2 | aes,2 ces2 | bes,1 | bes,1 |   % c. 1
  ees1 | d2 ees2 | c1 | aes,2 bes,2 | g,2 c2 | a,1 | bes,2 ees,2 | f,2 bes,4 b,4 |   % c. 9
  \key c \minor g,1 | g,1 | c1 | aes,,1 | f,2 g,2 | a,1 |   % c. 17
  \key ees \major bes,,1 | bes,,1 |   % c. 23
  ees1 | d2 ees2 | c1 | aes,2 bes,2 | c1 | ces2 ees2 | bes,1 | c1 |   % c. 25
  aes,2 bes,2 | ees,1 | ees,1 | ees,1 |   % c. 33
}

violin = { \global \violinTodo }
pianoDer = { \clef treble \global \derTodo }
pianoIzq = { \clef bass \global \izqTodo }
pianoDin = { s1*36 | }
pianoPedal = { s1*36 | }
partitura = <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" } <<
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
