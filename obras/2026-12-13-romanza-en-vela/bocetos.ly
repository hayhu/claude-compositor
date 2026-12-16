\version "2.24.4"
\include "compositor.ly"

% Bocetos de F5: tres candidatos de tema (violín) sobre la armonía de A (c. 3–10 del plan):
%   i | iv6 | ii/o65 | SC:V | i | VI | iio6 V7 | CAI:i
% Cada candidato ocupa 8 compases, con su marca de ensayo (A, B, C).

\header {
  title = "Bocetos: Romanza «En vela»"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}

marcas = {
  \tempo "Andante" 4 = 72
  \mark \default
  s2.*8 |                         % c. 1   candidato 1: el giro
  \mark \default
  s2.*8 |                         % c. 9   candidato 2: arpegio que sube
  \mark \default
  s2.*8 |                         % c. 17  candidato 3: puntillos
  \bar "|."
}

violinUno = \fixed c' {
  e'4\p f'8( e'8 dis'8 e'8) |     % c. 1
  f'2( a'4) |                     % c. 2
  d'4 e'8( d'8 cis'8 d'8) |       % c. 3
  b2( e'4) |                      % c. 4
  e'4 f'8( e'8 dis'8 e'8) |       % c. 5
  c''2( a'4) |                    % c. 6
  f'4( d'4 b4) |                  % c. 7
  c'2. |                          % c. 8
}

violinDos = \fixed c' {
  a4\p( c'4 e'4) |                % c. 9
  f'2( d'4) |                     % c. 10
  d'4( f'4 a'4) |                 % c. 11
  gis'2. |                        % c. 12
  a4( c'4 e'4) |                  % c. 13
  a'2( f'4) |                     % c. 14
  d'4( b4 e'4) |                  % c. 15
  c'2. |                          % c. 16
}

violinTres = \fixed c' {
  e'4.\p( d'8 c'4) |              % c. 17
  f'4.( e'8 d'4) |                % c. 18
  d'4.( c'8 b4) |                 % c. 19
  b2. |                           % c. 20
  e'4.( d'8 c'4) |                % c. 21
  c''4.( b'8 a'4) |               % c. 22
  f'4.( d'8 b4) |                 % c. 23
  c'2. |                          % c. 24
}

violin = { \global \violinUno \violinDos \violinTres }

acordes = \fixed c' {
  <a, c e>2. | <a, d f>2. | <b, d f>2. | <gis, b, e>2. |
  <a, c e>2. | <a, c f>2. | <b, d f>4 q <gis, d>4 | <a, c e>2. |
}
bajos = \fixed c {
  a,2. | f,2. | d,2. | e,2. | a,2. | f,2. | d,2 e,4 | a,2. |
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
