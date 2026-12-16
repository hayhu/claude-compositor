\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Andante cantabile en mi bemol"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

violinA = \fixed c' {
  bes4(\p c'8 d') ees'2 |  % c. 1
  f'4.( ees'8) d'2 |  % c. 2
  ees'4( f'8 g') aes'2 |  % c. 3
  c''2( bes'4. f'8) |  % c. 4
  bes4( c'8 d') ees'2 |  % c. 5
  aes'4.( g'8) f'2 |  % c. 6
  g'4( f'8 ees') d'4( f') |  % c. 7
  g'2 r2 |  % c. 8
}

pianoDerA = \fixed c' {
  <g, ees>4 d4 <bes, g>4 bes4 |  % c. 1
  <c aes>4 bes4 <bes, aes>4 <f aes>4 |  % c. 2
  <c g>4 <c ees>4 <f c'>4 aes4 |  % c. 3
  <d f>4 ees4 <d f>4 <d aes>4 |  % c. 4
  <ees g>4 <ees f>4 <g bes>2 |  % c. 5
  <aes c'>4 bes4 <f ces'>4 bes4 |  % c. 6
  <bes, ees>2 <bes, f>4 <bes, d>4 |  % c. 7
  <bes, ees>2 <bes, d>4^\markup \italic "cantabile" ees8 f8 |  % c. 8  I6 | V: la cabeza, anacrusa de a′
}

pianoIzqA = \fixed c {
  ees2 g,2 |  % c. 1
  aes,2 bes,2 |  % c. 2
  c2 f,2 |  % c. 3
  bes,2 bes,2 |  % c. 4
  ees2 des2 |  % c. 5
  c2 aes,2 |  % c. 6
  bes,2 aes,2 |  % c. 7
  g,2 bes,2 |  % c. 8
}

marcasA = {
  \mark \default \tempo "Andante cantabile" 4 = 66 s1 |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
}

pianoDinA = {
  s1\p |  % c. 1
  s1 |  % c. 2
  s1 |  % c. 3
  s1 |  % c. 4
  s1 |  % c. 5
  s1 |  % c. 6
  s1 |  % c. 7
  s1 |  % c. 8
}

pianoPedalA = {
  s2\sustainOn s2\sustainOff\sustainOn |  % c. 1
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 2
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 3
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 4
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 5
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 6
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 7
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 8
}

violinAdos = \fixed c' {
  bes4( c'8 d') ees'2 |  % c. 9
  f'4.( ees'8) d'2 |  % c. 10
  ees'4( f'8 g') aes'2 |  % c. 11
  c''2( bes'4. f'8) |  % c. 12
  bes4( c'8 d') ees'2 |  % c. 13
  aes'4( bes'8 aes' g' f'4.) |  % c. 14
  ees'4(\< d'8 c'~ c'4 ees') |  % c. 15
  d'2\mf f2\> |  % c. 16  sin cesura: baja al Fa4, 7.ª del V7/vi, que resuelve en el Mi♭4 de la b
}

pianoDerAdos = \fixed c' {
  g2~ g4( aes8 bes8 |  % c. 9   la cabeza del violín, media parte después, sincopada
  c'2) bes4.( aes8 |  % c. 10  la respuesta (puntillo) del violín
  g2) c'4( bes4 |  % c. 11  sube a Do5 en la nota larga del violín
  aes4.) g8( f4 aes4) |  % c. 12  la respuesta con puntillo bajo el Do6 del violín (V9); la 7.ª La♭ baja a Sol
  g2~ g4( aes8 bes8 |  % c. 13  la cabeza, sincopada
  c'2) ces'2 |  % c. 14  el Do♭ de la promesa
  bes2 a2 |  % c. 15
  bes2 aes2 |  % c. 16
}

pianoIzqAdos = \fixed c {
  \tuplet 3/2 4 { ees,8 bes, g ees g bes  g, ees bes g bes ees' } |  % c. 9
  \tuplet 3/2 4 { aes,8 f c' aes c' f'  bes, f bes f' bes f } |  % c. 10
  \tuplet 3/2 4 { c8 g c' ees' c' g  f, c aes f aes c' } |  % c. 11
  \tuplet 3/2 4 { bes,8 f d' bes d' f'  bes, f d' bes d' f' } |  % c. 12
  \tuplet 3/2 4 { ees8 g bes ees' bes g  des bes ees' bes ees bes } |  % c. 13
  \tuplet 3/2 4 { c8 aes c' ees' c' aes  aes, aes f' aes f aes } |  % c. 14
  \tuplet 3/2 4 { ees,8 bes, g ees g bes  f, c f c' f c } |  % c. 15
  \tuplet 3/2 4 { bes,8 f bes f' bes f  g, d b g b d' } |  % c. 16
}

marcasAdos = {
  s1 |  % c. 9
  s1 |  % c. 10
  s1 |  % c. 11
  s1 |  % c. 12
  s1 |  % c. 13
  s1 |  % c. 14
  s1 |  % c. 15
  s2 \tempoOculto 60 s2^\markup \italic "poco rit." |  % c. 16
}

pianoDinAdos = {
  s1 |  % c. 9
  s1 |  % c. 10
  s1 |  % c. 11
  s1 |  % c. 12
  s1\< |  % c. 13
  s1 |  % c. 14
  s1 |  % c. 15
  s2\mf s2\> |  % c. 16
}

pianoPedalAdos = {
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 9
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 10
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 11
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 12
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 13
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 14
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 15
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 16
}

violinB = \fixed c' {
  ees2~\mp ees8( f g aes) |  % c. 17
  g4( f8 ees) d2 |  % c. 18
  c2 r8 g8( c'8 d'8) |  % c. 19  respira y entra con la cabeza del tema en anacrusa, sobre el Si4 del piano
  ees'4(\< f'8 g') aes'2 |  % c. 20
  aes'4( bes'8 c''~ c''2) |  % c. 21
  des''4.\f( ees''8 f''4 d''4) |  % c. 22
}

pianoDerB = \fixed c' {
  g4( aes8 bes) c'2 |  % c. 17
  <b d'>4.( c'8) b2 |  % c. 18
  ees'4( d'8 c') b2 |  % c. 19
  <aes c'>2 <f aes c'>2 |  % c. 20
  <f aes d'>2 <f aes c'>2 |  % c. 21
  <des f aes>2 <b, d g>2 |  % c. 22
}

pianoIzqB = \fixed c {
  c4( g4 ees2) |  % c. 17
  g,4( d4) g,2 |  % c. 18
  aes,4( ees4) g,4( d4) |  % c. 19
  aes,8 ees c' ees f,8 c aes c |  % c. 20
  d8 f aes f aes,8 c f c |  % c. 21
  f,8 f aes f g,8 d g d |  % c. 22
}

marcasB = {
  \mark \default \tempoOculto 66 s1^\markup \italic "a tempo" |  % c. 17
  s1 |  % c. 18
  s1 |  % c. 19
  s1 |  % c. 20
  \tempoOculto 62 s1^\markup \italic "allargando" |  % c. 21
  s1 |  % c. 22
}

pianoDinB = {
  s1\mp |  % c. 17
  s1 |  % c. 18
  s1 |  % c. 19
  s1\< |  % c. 20
  s1 |  % c. 21
  s1\f |  % c. 22
}

pianoPedalB = {
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 17
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 18
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 19
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 20
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 21
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 22
}

violinRT = \fixed c' {
  ees''8(\> d'' c''4) bes'2~ |  % c. 23
  bes'2\p r2 |  % c. 24
}

pianoDerRT = \fixed c' {
  <c ees g>2 <g ees'>2 |  % c. 23
  <f aes c'>4( d'8 ees') <aes d'>4( <f aes>4) |  % c. 24
}

pianoIzqRT = \fixed c {
  c1 |  % c. 23
  bes,1 |  % c. 24
}

marcasRT = {
  \tempoOculto 66 s1^\markup \italic "a tempo" |  % c. 23
  s2 \tempoOculto 58 s2^\markup \italic "rit." |  % c. 24
}

pianoDinRT = {
  s1\> |  % c. 23
  s1\p |  % c. 24
}

pianoPedalRT = {
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 23
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 24
}

violinAtres = \fixed c' {
  bes4(\p c'8 d') ees'2 |  % c. 25
  f'4.( ees'8) d'2 |  % c. 26
  ees'4( f'8 g') aes'2 |  % c. 27
  c''2( bes'4 f'4) |  % c. 28
  bes4(\mf c'8 d') ees'4.( ges'8) |  % c. 29
  aes'4.( g'8) f'2 |  % c. 30
  g'4( f'8 ees'~ ees'4 d'4) |  % c. 31
  ees'2 r2 |  % c. 32
}

pianoDerAtres = \fixed c' {
  <ees g>4 <ees f>4 <g bes>2 |  % c. 25
  <aes c'>4 bes4 <f aes>4 f4 |  % c. 26
  <ees g>4 f4 <ees c'>2 |  % c. 27
  <ees g c'>2 <d f>2 |  % c. 28
  <bes, ees>4 d4 bes,2 |  % c. 29
  <ees c'>4 bes4 <ees aes>4 f4 |  % c. 30
  <bes, ees>2 <aes, f>2 |  % c. 31
  <g, ees>4 <aes, c>4 <g, bes,>2 |  % c. 32
}

pianoIzqAtres = \fixed c {
  ees2 des2 |  % c. 25
  c2 ces2 |  % c. 26
  bes,2 aes,2 |  % c. 27
  g,2 bes,4 aes,4 |  % c. 28
  g,2 ges,2 |  % c. 29
  <f, c>2 <aes, f>2 |  % c. 30
  bes,2 bes,2 |  % c. 31
  <ees, bes,>1 |  % c. 32
}

marcasAtres = {
  \mark \default \tempoOculto 66 s1^\markup \italic "a tempo" |  % c. 25
  s1 |  % c. 26
  s1 |  % c. 27
  s1 |  % c. 28
  s1 |  % c. 29
  s1 |  % c. 30
  s1 |  % c. 31
  s1 |  % c. 32
}

pianoDinAtres = {
  s1\p |  % c. 25
  s1 |  % c. 26
  s1 |  % c. 27
  s1 |  % c. 28
  s1\mf |  % c. 29
  s1\> |  % c. 30
  s1\! |  % c. 31
  s1 |  % c. 32
}

pianoPedalAtres = {
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 25
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 26
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 27
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 28
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 29
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 30
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 31
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 32
}

violinCoda = \fixed c' {
  bes,4(\pp c8 d) ees2 |  % c. 33
  ees1\fermata |  % c. 34
}

pianoDerCoda = \fixed c' {
  r2 <aes, ces>2 |  % c. 33
  <g, bes,>1\fermata |  % c. 34
}

pianoIzqCoda = \fixed c {
  ees,1 |  % c. 33
  ees,1\fermata |  % c. 34
}

marcasCoda = {
  \mark \default \tempoOculto 58 s1^\markup \italic "rit." |  % c. 33
  \tempoOculto 50 s1 |  % c. 34
}

pianoDinCoda = {
  s1\pp |  % c. 33
  s1 |  % c. 34
}

pianoPedalCoda = {
  s1\sustainOff\sustainOn |  % c. 33
  s2. s4\sustainOff |  % c. 34
}

violin = { \clef treble \global \violinA \violinAdos \violinB \violinRT \violinAtres \violinCoda }
pianoDer = { \clef treble \global \pianoDerA \pianoDerAdos \pianoDerB \pianoDerRT \pianoDerAtres \pianoDerCoda }
pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAdos \pianoIzqB \pianoIzqRT \pianoIzqAtres \pianoIzqCoda }
marcas = { \marcasA \marcasAdos \marcasB \marcasRT \marcasAtres \marcasCoda \bar "|." }
pianoDin = { \pianoDinA \pianoDinAdos \pianoDinB \pianoDinRT \pianoDinAtres \pianoDinCoda }
pianoPedal = { \pianoPedalA \pianoPedalAdos \pianoPedalB \pianoPedalRT \pianoPedalAtres \pianoPedalCoda }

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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
