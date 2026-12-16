\version "2.24.4"
\include "compositor.ly"

%% Candidato de tema d (tanda 2 del ancla, m29)

\header {
  title = "Tema d"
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
  a4(\p d'8 f'4.~ |  % c. 1
  f'8 e' d' e'4.) |  % c. 2
  a4( cis'8 g'4.~ |  % c. 3
  g'8 f' e' f'4.) |  % c. 4
  f'8( g' a' g'4.) |  % c. 5
  g'8( a' bes' a'4.) |  % c. 6
  bes'4( a'8 g' f' d'~ |  % c. 7
  d'4 cis'8 e'4.) |  % c. 8
  a4( d'8 f'4.~ |  % c. 9
  f'8 e' d' e'4.) |  % c. 10
  a4( cis'8 g'4.~ |  % c. 11
  g'8 f' e' f'4.) |  % c. 12
  a'8( bes' c''~ c''4. |  % c. 13
  bes'4 a'8 g'4.~ |  % c. 14
  g'4 f' e') |  % c. 15
  d'4. r4. |  % c. 16
}

cello = { \clef bass \global \celloT }

pianoDerT = \fixed c' {
  <a d'>2. |  % c. 1
  <a d'>4. <a cis'>4. |  % c. 2
  <cis' e'>2. |  % c. 3
  <a d'>2. |  % c. 4
  <bes d'>2. |  % c. 5
  <cis' e'>2. |  % c. 6
  <d' f'>4. <bes d'>4. |  % c. 7
  a'4. <cis' e'>4. |  % c. 8
  <a d'>2. |  % c. 9
  <a d'>4. <a cis'>4. |  % c. 10
  <cis' e'>2. |  % c. 11
  <a d'>2. |  % c. 12
  <f' a'>4. <d' fis'>4. |  % c. 13
  <d' g'>4. <bes d'>4. |  % c. 14
  <bes d'>4 <a cis'> <a cis'> |  % c. 15
  <a d'>2. |  % c. 16
}

pianoDer = { \clef treble \global \pianoDerT }

pianoIzqT = \fixed c {
  d,8 a, f d,8 a, f |  % c. 1
  d,8 a, f cis,8 a, e |  % c. 2
  e,8 a, cis e,8 a, cis |  % c. 3
  f,8 a, d f,8 a, d |  % c. 4
  g,8 d f g,8 d bes |  % c. 5
  a,8 e cis a,8 e g |  % c. 6
  g,8 d bes g,8 d bes |  % c. 7
  a,,8 e, a, a,,8 e, cis |  % c. 8
  d,8 a, f d,8 a, f |  % c. 9
  d,8 a, f cis,8 a, e |  % c. 10
  e,8 a, cis e,8 a, cis |  % c. 11
  f,8 a, d f,8 a, d |  % c. 12
  f,8 c a fis,8 c a |  % c. 13
  g,8 d bes g,8 d bes |  % c. 14
  g,8 bes, a,8 e a,8 g |  % c. 15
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
