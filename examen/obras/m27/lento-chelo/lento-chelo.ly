\version "2.24.4"
\include "compositor.ly"

\header {
  title = "Lento cantabile en re menor"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \minor
  \time 6/8
}

celloIntro = \fixed c {
  R2. |  % c. 1
  R2. |  % c. 2
}

pianoDerIntro = \fixed c' {
  <a, d f>4.( <a, d fis>4.) |  % c. 1
  <bes, d g>4.( <a, d f>4.) |  % c. 2
}

pianoIzqIntro = \fixed c {
  d,2. |  % c. 1
  d,2. |  % c. 2
}

marcasIntro = {
  \tempo "Lento cantabile" 4. = 50 s2. |  % c. 1
  s2. |  % c. 2
}

pianoDinIntro = {
  s2.\pp |  % c. 1
  s2. |  % c. 2
}

pianoPedalIntro = {
  s2.\sustainOn |  % c. 1
  s2.\sustainOff\sustainOn |  % c. 2
}

celloA = \fixed c {
  \clef tenor a'4.(\p bes'4 a'8~ |  % c. 3
  a'4 g'8~ g'4 f'8) |  % c. 4
  e'4.( f'4 e'8) |  % c. 5
  d'4.~ d'4 r8 |  % c. 6
  bes'4.(\< c''4 bes'8~ |  % c. 7
  bes'4\! a'8~ a'4 g'8) |  % c. 8
  f'8.(\> e'16 d'8 e'4.) |  % c. 9
  e'4.(\! cis'4) r8 |  % c. 10
  a'4.( bes'4 a'8~ |  % c. 11
  a'4 g'8~ g'4 f'8) |  % c. 12
  e'4.( f'4 e'8) |  % c. 13
  d'4.~ d'4 r8 |  % c. 14
  bes'4.(\< c''4 bes'8~ |  % c. 15
  bes'4\! a'8~ a'4 g'8) |  % c. 16
  f'4(\> d'8 e'4 cis'8) |  % c. 17
  d'4.~\! d'4 r8 |  % c. 18
}

pianoDerA = \fixed c' {
  \clef bass <a, f>4 e8 <a, e>4 f8 |  % c. 3
  <g, d>4 bes,8 <a, cis>4 b,8 |  % c. 4
  <a, cis>4. <bes, d>4 <a, cis>8 |  % c. 5
  <f, a,>4 bes,8 <f, a,>4 g,8 |  % c. 6
  <g, d>4 c8 <bes, d>4 e8 |  % c. 7
  <f, d>4 e8 <a, f>4 d8 |  % c. 8
  <d, bes,>4 a,8 <e, cis>4 b,8 |  % c. 9
  <e, cis>4 b,8 <e, a,>4 g,8 |  % c. 10
  % m27: en el consecuente, la m.d. sube por encima del vc: contracanto que se mueve cuando él se queda
  \clef treble f'4(^\markup \italic "dolce" e'8~ e'4. |  % c. 11
  d'4. cis'4.~ |  % c. 12
  cis'4 d'8~ d'4 cis'8) |  % c. 13
  d'4.( f'4 e'8 |  % c. 14
  d'4 g'8~ g'4. |  % c. 15
  d'4. f'4.~ |  % c. 16
  f'4. g'4. |  % c. 17
  f'4 e'8 <f d'>4.) |  % c. 18
}

pianoIzqA = \fixed c {
  d4. c4. |  % c. 3
  bes,4. a,4. |  % c. 4
  g,4. g,4. |  % c. 5
  f,4. f,4. |  % c. 6
  g,4. g,4. |  % c. 7
  f,4. d,4. |  % c. 8
  bes,4. a,4. |  % c. 9
  a,4. a,4. |  % c. 10
  % m27: el mismo bajo en el pulso, tenido; la armonía, en la mecedora de la m.i. (bajo y acorde a contratiempo)
  << {
    r8 <f a>4 r8 <e a>4 |  % c. 11
    r8 <d g>4 r8 <e a>4 |  % c. 12
    r8 <e a>4 r8 <bes, d>4 |  % c. 13
    r8 <d f>4 r8 <d f>4 |  % c. 14
    r8 <d g>4 r8 <bes, d>4 |  % c. 15
    r8 <d f>4 r8 <a, d>4 |  % c. 16
    r8 <d a>4 r8 <cis e>8 <e a>8 |  % c. 17
    r8 <f a>4 r8 <a, d>4 |  % c. 18
  } \\ {
    d4. c4. |  % c. 11
    bes,4. a,4. |  % c. 12
    g,4. g,4. |  % c. 13
    f,4. f,4. |  % c. 14
    g,4. g,4. |  % c. 15
    f,4. d,4. |  % c. 16
    a,4. a,4. |  % c. 17
    d4. d,4. |  % c. 18
  } >>
}

marcasA = {
  \mark \default s2. |  % c. 3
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
  s2. |  % c. 17
  s4. \tempoOculto 66 s4.^\markup \italic "poco rit." |  % c. 18
}

pianoDinA = {
  s2.\p |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2. |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2. |  % c. 9
  s2. |  % c. 10
  s2.\pp |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2. |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
}

pianoPedalA = {
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 3
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 4
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 5
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 6
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 7
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 8
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 9
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 10
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 11
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 12
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 13
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 14
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 15
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 16
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 17
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 18
}

celloB = \fixed c {
  % m27: el vc canta un contracanto propio en tres olas, cada una más alta (Do4, Si♭4, Re5):
  % se mueve cuando el canto del piano se queda
  \clef bass f4.(\mp_\markup \italic "espress." g8 a c' |  % c. 19
  bes4. a8 c' a) |  % c. 20
  d'4.( ees'4 d'8~ |  % c. 21
  \clef tenor d'8 g' bes' g'4 e'8) |  % c. 22
  f'4.(\< bes'4 a'8~ |  % c. 23
  a'4. c''4 cis''8) |  % c. 24
}

pianoDerB = \fixed c' {
  \clef treble <f a>4( c'8 <a f'>4.) |  % c. 19
  <g e'>4( d'8) <f c'>4. |  % c. 20
  <bes d'>4( f'8) <a fis'>4. |  % c. 21
  <d' g'>4.( <c' g'>4.) |  % c. 22
  <c' a'>4( g'8 <d' f'>4 d'8) |  % c. 23
  <c' f'>4.( <g bes>4.) |  % c. 24
}

pianoIzqB = \fixed c {
  f,8 c a, f,8 c a, |  % c. 19
  g,8 c g, a,8 f c |  % c. 20
  bes,8 f d c8 a d |  % c. 21
  bes,8 g d c8 g c |  % c. 22
  a,8 f c bes,8 f d |  % c. 23
  c8 a f c8 g e |  % c. 24
}

marcasB = {
  \mark \default \tempoOculto 75 s2.^\markup \italic "a tempo" |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  \tempoOculto 68 s2.^\markup \italic "allargando" |  % c. 24
}

pianoDinB = {
  s2.\mp |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2.\< |  % c. 23
  s2. |  % c. 24
}

pianoPedalB = {
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 19
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 20
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 21
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 22
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 23
  s4.\sustainOff\sustainOn s4\sustainOff\sustainOn s8\sustainOff\sustainOn |  % c. 24
}

celloClim = \fixed c {
  d''2\ff( bes'8 a'8) |  % c. 25
  d''4.(\> gis'4.) |  % c. 26
}

pianoDerClim = \fixed c' {
  <a, d f a>4.( <bes, d g>4 <a, d f>8) |  % c. 25
  <d f gis>4. <f, d>4. |  % c. 26
}

pianoIzqClim = \fixed c {
  <d, d>4. <d, d>4. |  % c. 25
  <bes,, bes,>2. |  % c. 26
}

marcasClim = {
  \mark \default \tempoOculto 70 s2. |  % c. 25
  s4. \tempoOculto 62 s4.^\markup \italic "rit." |  % c. 26
}

pianoDinClim = {
  s2.\ff |  % c. 25
  s2.\> |  % c. 26
}

pianoPedalClim = {
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 25
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 26
}

celloRT = \fixed c {
  a'4.(\mf bes'4 a'8) |  % c. 27
  g'2.~\> |  % c. 28
  g'4.\!( f'8 e'4) |  % c. 29
  r2. |  % c. 30
}

pianoDerRT = \fixed c' {
  <a, d f>4.( <a, cis e>4.) |  % c. 27
  <a, cis e>4.( <a, d e>4 <a, cis e>8) |  % c. 28
  <a, cis e>4.( <a, d>8 <a, cis>4) |  % c. 29
  <a, cis>4.( <bes, d>4 <g, e>8) |  % c. 30
}

pianoIzqRT = \fixed c {
  a,,2. |  % c. 27
  a,,2. |  % c. 28
  a,,2. |  % c. 29
  a,,4. a,4. |  % c. 30
}

marcasRT = {
  \tempoOculto 75 s2.^\markup \italic "a tempo" |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s4. \tempoOculto 64 s4.^\markup \italic "rit." |  % c. 30
}

pianoDinRT = {
  s2.\mf |  % c. 27
  s2.\> |  % c. 28
  s2. |  % c. 29
  s2.\p |  % c. 30
}

pianoPedalRT = {
  s2.\sustainOff\sustainOn |  % c. 27
  s2.\sustainOff\sustainOn |  % c. 28
  s2.\sustainOff\sustainOn |  % c. 29
  s2.\sustainOff\sustainOn |  % c. 30
}

celloAdos = \fixed c {
  a'4.(\p bes'4 a'8~ |  % c. 31
  a'4 g'8~ g'4 f'8) |  % c. 32
  e'4.( f'4 e'8) |  % c. 33
  d'4.~ d'4 r8 |  % c. 34
  bes'4.(\< c''4 bes'8~ |  % c. 35
  bes'4\! a'8~ a'4 g'8) |  % c. 36
  f'4(\> d'8 e'4 cis'8) |  % c. 37
  d'4.~\! d'4 r8 |  % c. 38
}

pianoDerAdos = \fixed c' {
  \clef bass <f, d>4 e8 <f, d>4 e8 |  % c. 31
  <e, a,>4 b,8 <e, a,>4 b,8 |  % c. 32
  <e, g,>4 a,8 <f, a,>4 g,8 |  % c. 33
  <g, b,>4 a,8 g,4 <f, d>8 |  % c. 34
  <bes, d>4 c8 <bes, d>4 e8 |  % c. 35
  <d f>4. <d f>4 <d e>8 |  % c. 36
  <a, d>4. <g, cis>4 <g, a,>8 |  % c. 37
  <f, a,>4 bes,8 <f, a,>4. |  % c. 38
}

pianoIzqAdos = \fixed c {
  <d, d>4. d4. |  % c. 31
  cis4. cis4. |  % c. 32
  c4. c4. |  % c. 33
  b,4. bes,4. |  % c. 34
  g,4. g,4. |  % c. 35
  bes,4. bes,4. |  % c. 36
  a,4. a,4. |  % c. 37
  d4. d,4. |  % c. 38
}

marcasAdos = {
  \mark \default \tempoOculto 75 s2.^\markup \italic "a tempo" |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
}

pianoDinAdos = {
  s2.\p |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
}

pianoPedalAdos = {
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 31
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 32
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 33
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 34
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 35
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 36
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 37
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 38
}

celloCoda = \fixed c {
  \clef bass a4.(\pp bes4 a8) |  % c. 39
  bes4.( a4.) |  % c. 40
  g4.( f4.) |  % c. 41
  d2.\fermata |  % c. 42
}

pianoDerCoda = \fixed c' {
  \clef treble <d f>4.(~ <d f>4 <d fis>8) |  % c. 39
  <d g>4.( <d f>4.) |  % c. 40
  <d bes>4.( <d a>4.) |  % c. 41
  <d fis a>2.\fermata |  % c. 42
}

pianoIzqCoda = \fixed c {
  d,2. |  % c. 39
  d,2. |  % c. 40
  d,2. |  % c. 41
  d,2.\fermata |  % c. 42
}

marcasCoda = {
  \mark \default s2. |  % c. 39
  s2. |  % c. 40
  \tempoOculto 66 s2.^\markup \italic "rit." |  % c. 41
  \tempoOculto 56 s2. |  % c. 42
}

pianoDinCoda = {
  s2.\pp |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
}

pianoPedalCoda = {
  s2.\sustainOff\sustainOn |  % c. 39
  s2.\sustainOff\sustainOn |  % c. 40
  s2.\sustainOff\sustainOn |  % c. 41
  s4.\sustainOff\sustainOn s4.\sustainOff |  % c. 42
}

cello = { \clef bass \global \celloIntro \celloA \celloB \celloClim \celloRT \celloAdos \celloCoda }
pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerB \pianoDerClim \pianoDerRT \pianoDerAdos \pianoDerCoda }
pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqB \pianoIzqClim \pianoIzqRT \pianoIzqAdos \pianoIzqCoda }
marcas = { \marcasIntro \marcasA \marcasB \marcasClim \marcasRT \marcasAdos \marcasCoda \bar "|." }
pianoDin = { \pianoDinIntro \pianoDinA \pianoDinB \pianoDinClim \pianoDinRT \pianoDinAdos \pianoDinCoda }
pianoPedal = { \pianoPedalIntro \pianoPedalA \pianoPedalB \pianoPedalClim \pianoPedalRT \pianoPedalAdos \pianoPedalCoda }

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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
