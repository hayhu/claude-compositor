\version "2.24.4"
\include "compositor.ly"

%% m31b · encargo lento-chelo · la melodía de m31 (cabeza literal, continuación recompuesta, ecos de compás)
%% con el piano de m29 (tenor sincopado en A2; dúo y bajo nuevo del regreso); ver notas.md

\header {
  title = "Nocturno en re menor"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor, m31b)"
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
  \mark \markup \box "A"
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
  \tempoOculto 68 s2. |  % c. 17
  \tempoOculto 72 s2. |  % c. 18
  \bar "||"
  \mark \markup \box "B"
  \tempoOculto 75 s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  \tempoOculto 70 s2. |  % c. 26
  \tempoOculto 72 s2. |  % c. 27
  \bar "||"
  \tempoOculto 70 s2. |  % c. 28
  \tempoOculto 72 s2. |  % c. 29
  \tempoOculto 66 s2. |  % c. 30
  \mark \markup \box "A′"
  \tempoOculto 75 s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  \tempoOculto 64 s2. |  % c. 38
  \tempoOculto 70 s2. |  % c. 39
  \tempoOculto 72 s2. |  % c. 40
  \bar "||"
  \mark \markup \box "Coda"
  \tempoOculto 70 s2. |  % c. 41
  s2. |  % c. 42
  \tempoOculto 64 s2. |  % c. 43
  \tempoOculto 54 s2. |  % c. 44
  \bar "|."
}

celloIntro = \fixed c {
  R2. |  % c. 1
  R2. |  % c. 2
}

celloAb = \fixed c {
  \clef tenor
  a4\p( d'8 f'4.~ |  % c. 3
  f'8 e' d' e'4.) |  % c. 4
  a4( cis'8 g'4.~ |  % c. 5
  g'8 f' e' f'4.) |  % c. 6
  f'8.(\< g'16 a'8 g'4.) |  % c. 7
  g'8.( a'16 bes'8 a'4.)\mf |  % c. 8
  bes'4(\> a'8 g' f' d'~ |  % c. 9
  d'4 cis'8 e'4.)\p |  % c. 10
}

celloAc = \fixed c {
  a4( d'8 f'4.~ |  % c. 11
  f'8 e' d' e'4.) |  % c. 12
  a4( cis'8 g'4.~ |  % c. 13
  g'8 f' e' f'4.) |  % c. 14
  a'8(\< bes' c''~ c''4.\mf |  % c. 15
  g'8\> a' bes'~ bes'4. |  % c. 16
  g'4\p f' e') |  % c. 17
  d'4. r4. |  % c. 18
}

celloB = \fixed c {
  \key f \major
  \clef bass
  R2. |  % c. 19
  R2. |  % c. 20
  d'4\mp( e'8 f'4.~ |  % c. 21
  f'8 e' d' c'4.) |  % c. 22
  a8.\mf( bes16 c'8 f'4.) |  % c. 23
  e'8.( f'16 g'8 c'4.) |  % c. 24
  d'4.~( d'8 c' bes) |  % c. 25
  g4( c' bes) |  % c. 26
  a4.( aes4.)\p |  % c. 27
}

celloRT = \fixed c {
  \key d \minor
  gis2.( |  % c. 28
  a4) d'8(\< e'4.) |  % c. 29
  a4( d'8 cis' d' e')\! |  % c. 30
}

celloAd = \fixed c {
  \clef tenor
  a4\p( d'8 f'4.~ |  % c. 31
  f'8 e' d' e'4.) |  % c. 32
  d'4(\< g'8 bes'4.~ |  % c. 33
  bes'8 a' g' a'4.) |  % c. 34
  c''8( bes' a' bes'4.)\f |  % c. 35
  a'8( bes' c'' bes'4.) |  % c. 36
  bes'8(\ff c'' es''~ es''4. |  % c. 37
  d''4\f a' cis'') |  % c. 38
  d''2.\> |  % c. 39
  d''4\p r8 r4. |  % c. 40
}

celloCoda = \fixed c {
  \clef bass
  a4\p( d'8 f'4.~ |  % c. 41
  f'8 e' d' e'4.) |  % c. 42
  a4(\> d'8 g'4 e'8 |  % c. 43
  d'2.)\pp |  % c. 44
}

cello = { \clef bass \global \celloIntro \celloAb \celloAc \celloB \celloRT \celloAd \celloCoda }

pianoDerIntro = \fixed c' {
  <d f a>2. |  % c. 1
  <d g bes>4. <d gis b>4. |  % c. 2
}

pianoDerAb = \fixed c' {
  << { d'4. d'8( e' f') } \\ { a2. } >> |  % c. 3
  <a d'>4. <g a>4. |  % c. 4
  << { e'4. a'8( bes' a') } \\ { a4. r4. } >> |  % c. 5
  << { d'4. c'8 d' e' } \\ { a2. } >> |  % c. 6
  <bes g'>2. |  % c. 7
  <cis' e'>4. <e' g'>4. |  % c. 8
  <d' f'>4. <d' g'>4. |  % c. 9
  a'4. <e' a'>4. |  % c. 10
}

pianoDerAc = \fixed c' {
  r4. a8( d' f') |  % c. 11
  f'4. <e' a'>4. |  % c. 12
  e'4. g'8( f' e') |  % c. 13
  d'4. a8( d' f') |  % c. 14
  <f' c''>4. <es' a'>4. |  % c. 15
  << { g'4. a'8 g' f' } \\ { d'2. } >> |  % c. 16
  <d' g'>4 <d' a'> <a cis'> |  % c. 17
  <f a d'>4. <bes c' g'>4. |  % c. 18
}

pianoDerB = \fixed c' {
  \key f \major
  << { a8. bes16 c'8 f'4. } \\ { f4. <a c'>4. } >> |  % c. 19
  << { e'8. f'16 g'8 c'4. } \\ { <g bes>4. a4. } >> |  % c. 20
  <a d'>4. <bes d'>4. |  % c. 21
  <bes d'>4. <g e'>4. |  % c. 22
  << { <c' f'>4. a'8( g' a') } \\ { a2. } >> |  % c. 23
  <bes c'>4. <f a>4. |  % c. 24
  << { d'4 e'8 f'4. } \\ { <f a>4. <f bes>4. } >> |  % c. 25
  <d' f'>4 <c' e'> <c' e' g'> |  % c. 26
  <a c' f'>4. <c' f'>4. |  % c. 27
}

pianoDerRT = \fixed c' {
  \key d \minor
  <b d' f'>2. |  % c. 28
  << { e'4. a'8( g' e') } \\ { a2. } >> |  % c. 29
  << { e'4. g'8( f' e') } \\ { a2. } >> |  % c. 30
}

pianoDerAd = \fixed c' {
  << { d'4. e'8 f' e' } \\ { a2. } >> |  % c. 31
  << { a'4. g'4. } \\ { <d' f'>4. e'4. } >> |  % c. 32
  << { g'4. d'4. } \\ { bes4. r4. } >> |  % c. 33  iv64 de m31 con la figura de m29 (c. 33)
  << { d'4. f'8 e' d' } \\ { f2. } >> |  % c. 34  ritmo de m29; Fa4 por La4 abajo (apoyatura) y Fa–Mi–Re arriba (5.as con el violonchelo, 8.as con el bajo)
  << { g'4. g'4. } \\ { d'4. r4. } >> |  % c. 35  m29 con Re5 por Si♭4–Re5 y sin el Do5 (los canta el violonchelo)
  <f f'>4. <f' bes'>4. |  % c. 36
  <g bes g'>4. <bes g'>4. |  % c. 37
  <a f'>4 <cis' e' a'> <a e' g'> |  % c. 38
  <f a f'>2. |  % c. 39
  << { f'8( e' d' e'4.) } \\ { a4. <a cis'>4. } >> |  % c. 40
}

pianoDerCoda = \fixed c' {
  << { d'2. } \\ { a4 gis8( a4.) } >> |  % c. 41
  << { d'4. cis'4. } \\ { a2. } >> |  % c. 42
  << { d'4. bes4. } \\ { a4. g4. } >> |  % c. 43
  <g bes>4. <f a>4. |  % c. 44
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerAc \pianoDerB \pianoDerRT \pianoDerAd \pianoDerCoda }

pianoIzqIntro = \fixed c {
  d,8 a, f a f a, |  % c. 1
  d,8 bes, g d,8 b, f |  % c. 2
}

pianoIzqAb = \fixed c {
  d,8 a, f a f a, |  % c. 3
  d,8 a, f cis,8 a, e |  % c. 4
  e,8 a, e a, e a, |  % c. 5
  f,8 d a d a d |  % c. 6
  g,8 d bes d bes d |  % c. 7
  a,8 e a, cis,8 a, e |  % c. 8
  d,8 f bes bes,,8 g, d |  % c. 9
  a,,8 e, a, a,,8 cis e |  % c. 10
}

pianoIzqAc = \fixed c {
  << { r8 f4 a8( f d) } \\ { d,8 s4 s4. } >> |  % c. 11  m29; el bajo, corchea que sostiene el pedal (antes blanca con puntillo: abertura > 9.ª)
  << { r8 f4 r8 g4 } \\ { d,8 s4 cis,8 s4 } >> |  % c. 12
  << { r8 e4 e8( g a) } \\ { e,8 s4 s4. } >> |  % c. 13
  << { r8 a4 a8( g f) } \\ { f,8 s4 s4. } >> |  % c. 14
  << { r8 f4 r8 a4 } \\ { f,8 s4 fis,8 s4 } >> |  % c. 15
  << { r8 d4 bes,8( c d) } \\ { g,2. } >> |  % c. 16
  bes,8 d a,8 d a,8 e |  % c. 17
  d,8 a, f c,8 e g |  % c. 18
}

pianoIzqB = \fixed c {
  \key f \major
  f,16 c f a f c f, c f a f c |  % c. 19
  c,16 g, c g c g, f,16 c f a f c |  % c. 20
  d,16 a, d f d a, bes,,16 f, d f d f, |  % c. 21
  g,16 d f bes f d c,16 g, c g c g, |  % c. 22
  f,16 c f a f c f, c f a f c |  % c. 23
  c,16 g, c g c g, f,16 c f a f c |  % c. 24
  d,16 a, d f d a, bes,,16 f, d f d f, |  % c. 25
  bes,,8 f, c,8 g, c,8 g, |  % c. 26
  f,8 c f f,8 c f |  % c. 27
}

pianoIzqRT = \fixed c {
  \key d \minor
  d,8 b, f b, f b, |  % c. 28
  a,,8 e, a, cis e cis |  % c. 29
  a,,8 e, a, e a, e, |  % c. 30
}

pianoIzqAd = \fixed c {
  a,,8 a, d f d a, |  % c. 31
  a,,8 a, f a,,8 e, cis |  % c. 32
  d,8 g, d g, d g, |  % c. 33
  f,8 d a d a d |  % c. 34
  g,8 d bes c,8 bes, e |  % c. 35
  f,8 c a d,8 bes, f |  % c. 36
  <g,, g,>8 bes, es g es bes, |  % c. 37
  <a,, a,>8 f <a,, a,>8 e <a,, a,>8 e |  % c. 38
  d,8 a, f a f a, |  % c. 39
  d,8 a, f a,,8 e, g |  % c. 40
}

pianoIzqCoda = \fixed c {
  d,8 a, f a f a, |  % c. 41
  d,8 a, f a,,8 g, e |  % c. 42
  d,8 a, f cis,8 bes, g |  % c. 43
  d,8 bes, g <d, a,>4. |  % c. 44
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqAc \pianoIzqB \pianoIzqRT \pianoIzqAd \pianoIzqCoda }

pianoDin = {
  s2.\pp |  % c. 1
  s2. |  % c. 2
  s2.\p |  % c. 3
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
  s2. |  % c. 18
  s2.\mp |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2.\mf |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s4. s4.\p |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2.\p |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2.\f |  % c. 35
  s2. |  % c. 36
  s2.\ff |  % c. 37
  s2.\f |  % c. 38
  s2. |  % c. 39
  s2.\p |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  s2. |  % c. 43
  s2.\pp |  % c. 44
}

pianoPedal = {
  s2.\sustainOn |  % c. 1
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 2
  s2.\sustainOff\sustainOn |  % c. 3
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 4
  s2.\sustainOff\sustainOn |  % c. 5
  s2.\sustainOff\sustainOn |  % c. 6
  s2.\sustainOff\sustainOn |  % c. 7
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 8
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 9
  s2.\sustainOff\sustainOn |  % c. 10
  s2.\sustainOff\sustainOn |  % c. 11
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 12
  s2.\sustainOff\sustainOn |  % c. 13
  s2.\sustainOff\sustainOn |  % c. 14
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 15
  s2.\sustainOff\sustainOn |  % c. 16
  s2.\sustainOff\sustainOn |  % c. 17
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 18
  s2.\sustainOff\sustainOn |  % c. 19
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 20
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 21
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 22
  s2.\sustainOff\sustainOn |  % c. 23
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 24
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 25
  s2.\sustainOff\sustainOn |  % c. 26
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 27
  s2.\sustainOn |  % c. 28
  s2.\sustainOff\sustainOn |  % c. 29
  s2.\sustainOff\sustainOn |  % c. 30
  s2.\sustainOff\sustainOn |  % c. 31
  s2.\sustainOff\sustainOn |  % c. 32
  s2.\sustainOff\sustainOn |  % c. 33
  s2.\sustainOff\sustainOn |  % c. 34
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 35
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 36
  s2.\sustainOff\sustainOn |  % c. 37
  s2.\sustainOff\sustainOn |  % c. 38
  s2.\sustainOff\sustainOn |  % c. 39
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 40
  s2.\sustainOff\sustainOn |  % c. 41
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 42
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 43
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 44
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
