\version "2.24.4"
\include "compositor.ly"
\header { title = "Tema" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \minor \time 6/8 }
marcas = { \tempo 4. = 50 s2.*16 \bar "|." }
celloA = \fixed c {
  d'4\p d'8 bes'8( a'4) |  % c. 1
  g'4.~ g'4 e'8 |          % c. 2
  d'4 d'8 c''8( bes'4) |   % c. 3
  a'4.~ a'4 r8 |           % c. 4
  bes'4.( a'4 g'8) |       % c. 5
  f'8.( g'16 f'8 e'4 d'8) | % c. 6
  cis'4( d'8 e'4 g'8) |    % c. 7
  f'4( e'8) e'4 r8 |       % c. 8
  d'4 d'8 bes'8( a'4) |    % c. 9
  g'4.~ g'4 e'8 |          % c. 10
  d'4 d'8 c''8( bes'4) |   % c. 11
  a'4.~ a'4 r8 |           % c. 12
  bes'4.( a'4 g'8) |       % c. 13
  f'8.( g'16 f'8 e'4 d'8) | % c. 14
  f'4( d'8 e'4 cis'8) |    % c. 15
  d'4.~ d'4 r8 |           % c. 16
}
pianoDerA = \fixed c' {
  a,4. a,4. | d4. cis4. | bes,4. bes,4. | d4. d4. |        % c. 1-4
  d4. cis4. | a,4. bes,4. | g,4. g,4. | cis4. a,4. |       % c. 5-8
  a,4. a,4. | d4. cis4. | bes,4. bes,4. | d4. d4. |        % c. 9-12
  d4. cis4. | a,4. bes,4. | a,4. g,4. | a,4. f,4. |        % c. 13-16
}
pianoIzqA = \fixed c {
  d4. d4. | bes,4. a,4. | bes,4. g,4. | f,4. f,4. |         % c. 1-4
  g,4. e,4. | f,4. g,4. | a,4. a,4. | a,4. a,4. |         % c. 5-8
  d4. d4. | bes,4. a,4. | bes,4. g,4. | f,4. f,4. |         % c. 9-12
  g,4. e,4. | f,4. g,4. | a,4. a,4. | d4. d,4. |          % c. 13-16
}
cello = { \clef bass \global \celloA }
pianoDer = { \clef treble \global \pianoDerA }
pianoIzq = { \clef bass \global \pianoIzqA }
pianoDin = { s2.\p s2.*15 }
partitura = <<
  \new Staff = "cello" \with { instrumentName = "Vc." midiInstrument = "cello" } << \marcas \cello >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
