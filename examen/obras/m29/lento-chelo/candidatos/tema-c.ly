\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema c (m29, lento-chelo)

\header {
  title = "Tema c"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor, m29)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}
marcas = {
  \tempo "Lento cantabile" 4. = 50
  s2. |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  \tempoOculto 66 s2. |  % c. 15
  \tempoOculto 70 s2. |  % c. 16
  \bar "|."
}

celloT = \fixed c {
  a'4.~\p a'8 g'( f') |  % c. 1
  g'4.( f'4.) |  % c. 2
  f'4.~ f'8 e'( d') |  % c. 3
  e'4.( cis'4.) |  % c. 4
  d'8( g' bes') a'4( g'8) |  % c. 5
  c'8( f' a') g'4( f'8) |  % c. 6
  bes8( e' g') f'4( e'8) |  % c. 7
  cis'2. |  % c. 8
  a'4.~ a'8 g'( f') |  % c. 9
  g'4.( f'4.) |  % c. 10
  f'4.~ f'8 e'( d') |  % c. 11
  e'4.( cis'4.) |  % c. 12
  d'8( g' bes') a'4( g'8) |  % c. 13
  c'8( f' a') g'4( f'8) |  % c. 14
  g'4( f' e') |  % c. 15
  d'4. r4. |  % c. 16
}

cello = { \clef bass \global \celloT }

pianoDerT = \fixed c' {
  <d' f'>2. |  % c. 1
  <cis' e'>4. <d' a'>4. |  % c. 2
  <d' f'>2. |  % c. 3
  <g bes>4. <a e'>4. |  % c. 4
  <d' g'>2. |  % c. 5
  <c' f'>2. |  % c. 6
  <bes e'>4. <a cis'>4. |  % c. 7
  <e' a'>2. |  % c. 8
  <d' f'>2. |  % c. 9
  <cis' e'>4. <d' a'>4. |  % c. 10
  <d' f'>2. |  % c. 11
  <g bes>4. <a e'>4. |  % c. 12
  <d' g'>2. |  % c. 13
  <c' f'>2. |  % c. 14
  <bes d'>4 <a cis'> <a cis'> |  % c. 15
  <a d'>2. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerT }

pianoIzqT = \fixed c {
  d,8 a, f d,8 a, f |  % c. 1
  cis,8 a, e d,8 a, f |  % c. 2
  bes,,8 f, d bes,,8 f, d |  % c. 3
  g,,8 e, bes, a,,8 e, cis |  % c. 4
  g,8 d bes g,8 d bes |  % c. 5
  f,8 c a f,8 c a |  % c. 6
  g,,8 e, bes, a,,8 e, cis |  % c. 7
  a,,8 e, a, a,,8 e, cis |  % c. 8
  d,8 a, f d,8 a, f |  % c. 9
  cis,8 a, e d,8 a, f |  % c. 10
  bes,,8 f, d bes,,8 f, d |  % c. 11
  g,,8 e, bes, a,,8 e, cis |  % c. 12
  g,8 d bes g,8 d bes |  % c. 13
  f,8 c a f,8 c a |  % c. 14
  g,,8 bes, a,,8 e, a,,8 g, |  % c. 15
  d,8 a, f d,8 a, f |  % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqT }

pianoDin = {
  s2.\p |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
}

pianoPedal = {
  s2.\sustainOn |  % c. 1
  s2.\sustainOff\sustainOn |  % c. 2
  s2.\sustainOff\sustainOn |  % c. 3
  s2.\sustainOff\sustainOn |  % c. 4
  s2.\sustainOff\sustainOn |  % c. 5
  s2.\sustainOff\sustainOn |  % c. 6
  s2.\sustainOff\sustainOn |  % c. 7
  s2.\sustainOff\sustainOn |  % c. 8
  s2.\sustainOff\sustainOn |  % c. 9
  s2.\sustainOff\sustainOn |  % c. 10
  s2.\sustainOff\sustainOn |  % c. 11
  s2.\sustainOff\sustainOn |  % c. 12
  s2.\sustainOff\sustainOn |  % c. 13
  s2.\sustainOff\sustainOn |  % c. 14
  s2.\sustainOff\sustainOn |  % c. 15
  s2.\sustainOff\sustainOn |  % c. 16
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
\score { \articulate \audio \midi { } }
