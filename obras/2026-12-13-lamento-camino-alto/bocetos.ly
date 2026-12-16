\version "2.24.4"
\include "compositor.ly"

% Bocetos de F5: tres candidatos de tema (violín) sobre la armonía de a (c. 3–10 del plan):
%   i | v6 | iv6 | SC:V | i | VI | iio6 V7 | CAI:i
% Cada candidato ocupa 8 compases, con su marca de ensayo (A, B, C).

\header {
  title = "Bocetos: Lamento «El camino alto»"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

marcas = {
  \tempo "Lento" 4. = 46
  \mark \default
  s2.*8 |                         % c. 1   candidato 1: arco largo
  \mark \default
  s2.*8 |                         % c. 9   candidato 2: siciliana que intenta subir
  \mark \default
  s2.*8 |                         % c. 17  candidato 3: anacrusa y apoyaturas
  \bar "|."
}

violinUno = \fixed c' {
  d4.\p( f4.) |                   % c. 1
  e4.( a4.) |                     % c. 2
  d'4.( bes4.) |                  % c. 3
  a2. |                           % c. 4
  d'4.( f'4.) |                   % c. 5
  f'8.( e'16 d'8 bes4.) |         % c. 6
  g4.( e'4.) |                    % c. 7
  f'2. |                          % c. 8
}

violinDos = \fixed c' {
  f8.\p( e16 d8 a4.) |            % c. 9
  a8.( g16 e8 c'4.) |             % c. 10
  bes8.( a16 g8 d'4.) |           % c. 11
  e'8.( d'16 cis'8 e'4.) |        % c. 12
  f'8.( e'16 d'8 a4.) |           % c. 13
  bes8.( a16 g8 f'4.) |           % c. 14
  e'8.( d'16 bes8 a8 cis'8 e'8) | % c. 15
  d'8.( e'16 f'8~ f'4.) |         % c. 16
}

violinTres = \fixed c' {
  r4 a8 f'4( e'8) |               % c. 17
  e'8.( d'16 c'8 c'4 bes8) |      % c. 18
  bes4( a8 d'4.) |                % c. 19
  cis'4.~ cis'4 r8 |              % c. 20
  r4 a8 a'4( g'8) |               % c. 21
  f'8.( e'16 d'8 d'4 c'8) |       % c. 22
  bes8( g8 e'8 e'8 d'8 cis'8) |   % c. 23
  d'4.( f'4.) |                   % c. 24
}

violin = { \global \violinUno \violinDos \violinTres }

acordes = \fixed c {
  <f a d'>2. | <e a c'>2. | <d g bes>2. | <e a cis'>2. |
  <f a d'>2. | <f bes d'>2. | <e g bes>4. <e g cis'>4. | <f a d'>2. |
}
bajos = \fixed c {
  d,2. | c,2. | bes,,2. | a,,2. | d,2. | bes,,2. | g,,4. a,,4. | d,2. |
}

pianoDer = { \clef treble \global \acordes \acordes \acordes }
pianoIzq = { \clef bass \global \bajos \bajos \bajos }

pianoDin = { s2.*24\pp }

partitura = <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" } <<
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
