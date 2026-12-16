\version "2.24.4"
\include "compositor.ly"

%% 

\header {
  title = "Tarantela"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \minor
  \time 6/8
  \partial 8
}
marcas = {
  \tempo "Presto" 4. = 112
  s8 |  % c. 1 (anacrusa)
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
  s2. |  % c. 15
  s2. |  % c. 16
  \bar "||"
  \mark \markup \box "True"
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  \bar "||"
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  \bar "||"
  s2. |  % c. 29
  s2. |  % c. 30
  \bar "||"
  \mark \markup \box "True"
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  \bar "||"
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
  \bar "|."
}

violinA = \fixed c' {
  d'8\p |  % c. 1 (anacrusa)
  d'8-. d'-. d'-. d'8( c') d'-. |  % c. 1
  c'4.~ c'8( bes) c'-. |  % c. 2
  bes8-. bes-. bes-. bes8( a) bes-. |  % c. 3
  a4.~ a8 g-. fis-. |  % c. 4
  g8-.\< a-. bes-. c'-. d'-. es'-. |  % c. 5
  es'4(\mf d'8) c'4( bes8) |  % c. 6
  a8-. bes-. c'-. d'-. es'-. fis'-. |  % c. 7
  g'4.~ g'8( fis') d'-.\p |  % c. 8
  d'8-.\p d'-. d'-. d'8( c') d'-. |  % c. 9
  c'4.~ c'8( bes) c'-. |  % c. 10
  bes8-. bes-. bes-. bes8( a) bes-. |  % c. 11
  a4.~ a8 g-. fis-. |  % c. 12
  g8-.\< a-. bes-. c'-. d'-. es'-. |  % c. 13
  f'4.~\f f'8( es') d'-. |  % c. 14
  es'8( d') c'-. a4( fis8) |  % c. 15
  g4. r4. |  % c. 16
}

violinBi = \fixed c' {
  \key bes \major
  R2. |  % c. 17
  R2. |  % c. 18
  R2. |  % c. 19
  R2. |  % c. 20
  d'4.~\p d'4 c'8 |  % c. 21
  bes4. c'4 es'8 |  % c. 22
  es'4( d'8) c'4( a8) |  % c. 23
  bes4. r4. |  % c. 24
}

violinBii = \fixed c' {
  f'4.~\mf f'4 es'8 |  % c. 25
  d'4. es'4( c'8) |  % c. 26
  es'4.(\< d'4) c'8 |  % c. 27
  bes4.( a4.)\! |  % c. 28
}

violinRT = \fixed c' {
  \key g \minor
  d'16\p d' c' d' d' c' d'\< es' d' c' d' es' |  % c. 29
  es'16 d' c' bes a g fis8 a d'\f |  % c. 30
}

violinAp = \fixed c' {
  d'8-. d'-. d'-. d'8( c') d'-. |  % c. 31
  c'4.~ c'8( bes) c'-. |  % c. 32
  bes8-. bes-. bes-. bes8( a) bes-. |  % c. 33
  a4.~ a8 g-. fis-. |  % c. 34
  g8-. a-. bes-. c'-. d'-. es'-. |  % c. 35
  f'4.~ f'8( es') d'-. |  % c. 36
  es'8( d') c'-. a4( fis8) |  % c. 37
  g8\p bes d'\< g' a' bes' |  % c. 38
}

violinCoda = \fixed c' {
  c''2\ff bes'4 |  % c. 39
  as'4 g' c' |  % c. 40
  d'8-.\f d'-. d'-. d'( c') fis |  % c. 41
  g4.->\ff r4. |  % c. 42
}

violin = { \global \violinA \violinBi \violinBii \violinRT \violinAp \violinCoda }

pianoDerA = \fixed c' {
  r8 |  % c. 1 (anacrusa)
  bes,4( a,8) bes,4( c8) |  % c. 1
  fis,4.( a,4) d8 |  % c. 2
  d4.( es4) d8 |  % c. 3
  fis,4.( a,4) c8 |  % c. 4
  bes,4. d4. |  % c. 5
  <a, c>4. <fis, a,>4. |  % c. 6
  c4( bes,8) a,4( fis,8) |  % c. 7
  <a, c>4. r4. |  % c. 8
  bes,4( a,8) bes,4( c8) |  % c. 9
  fis,4.( a,4) d8 |  % c. 10
  d4.( es4) d8 |  % c. 11
  fis,4.( a,4) c8 |  % c. 12
  <g, bes,>4. <c es>4. |  % c. 13
  a,4( es8) d4. |  % c. 14
  <g, c>4. <a, c>4. |  % c. 15
  <g, bes,>4. r4. |  % c. 16
}

pianoDerBi = \fixed c' {
  \key bes \major
  f'4.~\mp f'4 es'8 |  % c. 17
  d'4. es'4( c'8) |  % c. 18
  c'4. bes4 d'8 |  % c. 19
  es'4( d'8) c'4. |  % c. 20
  f4.~ f4 es8 |  % c. 21
  d4.( es4) g8 |  % c. 22
  g4( f8) es4( c8) |  % c. 23
  d4( c8) bes,4. |  % c. 24
}

pianoDerBii = \fixed c' {
  d8( f bes f d f) |  % c. 25
  bes,8( d g c es g) |  % c. 26
  a,8( c es a, d fis) |  % c. 27
  fis,8( d fis, a, d fis) |  % c. 28
}

pianoDerRT = \fixed c' {
  \key g \minor
  r8 <c es>( <a, d>) r8 <c fis>( <a, d>) |  % c. 29
  <a, c fis>4. r8 <c fis>( <a, d>) |  % c. 30
}

pianoDerAp = \fixed c' {
  g,8( bes, d g, bes, d) |  % c. 31
  f,8( a, c f, a, c) |  % c. 32
  g,8( bes, d g, bes, d) |  % c. 33
  a,8( c d a, c d) |  % c. 34
  g,8( c es g, c es) |  % c. 35
  f,8( a, es f, bes, d) |  % c. 36
  g,8( c es a, c d) |  % c. 37
  <g, bes,>4. <g, c>4. |  % c. 38
}

pianoDerCoda = \fixed c' {
  <e g c'>8 q q <e g c'>8 q q |  % c. 39
  <es as>8 q q <es g c'>8 q q |  % c. 40
  <fis a c'>8 q q <fis a c'>8 q q |  % c. 41
  <d g bes>4.->\ff r4. |  % c. 42
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerBi \pianoDerBii \pianoDerRT \pianoDerAp \pianoDerCoda }

pianoIzqA = \fixed c {
  r8 |  % c. 1 (anacrusa)
  g,4. bes,4 a,8 |  % c. 1
  a,4. d4 a,8 |  % c. 2
  bes,4. g,4 bes,8 |  % c. 3
  c4. a,4 c8 |  % c. 4
  bes,4. g,4 a,8 |  % c. 5
  c4. d4. |  % c. 6
  d,4 d8 d,4 d8 |  % c. 7
  d,4. r4. |  % c. 8
  g,4. bes,4 a,8 |  % c. 9
  a,4. d4 a,8 |  % c. 10
  bes,4. g,4 bes,8 |  % c. 11
  c4. a,4 c8 |  % c. 12
  c4. g,4 c8 |  % c. 13
  f,4. bes,4. |  % c. 14
  c4. d4. |  % c. 15
  g,4. r4. |  % c. 16
}

pianoIzqBi = \fixed c {
  \key bes \major
  bes,8( f bes d' bes f) |  % c. 17
  g,8( d bes es, bes, g) |  % c. 18
  f,8( c a bes, f d) |  % c. 19
  es,8( g c f, c a) |  % c. 20
  bes,8( f bes d f bes) |  % c. 21
  as,8( f bes g, es bes) |  % c. 22
  es,8( c g f, c es) |  % c. 23
  bes,8( f bes bes,4) r8 |  % c. 24
}

pianoIzqBii = \fixed c {
  bes,4. d4. |  % c. 25
  g,4. c4. |  % c. 26
  c4. d4. |  % c. 27
  d4. d,4. |  % c. 28
}

pianoIzqRT = \fixed c {
  \key g \minor
  d,4 d8 d,4 d8 |  % c. 29
  d,4 d8 d,4 d8 |  % c. 30
}

pianoIzqAp = \fixed c {
  bes,4. bes,4 a,8 |  % c. 31
  a,4. a,4 g,8 |  % c. 32
  g,4. g,4 fis,8 |  % c. 33
  fis,4. d,4. |  % c. 34
  es,4. c4. |  % c. 35
  a,4. bes,4. |  % c. 36
  es,4. d,4. |  % c. 37
  es,4. c4. |  % c. 38
}

pianoIzqCoda = \fixed c {
  e,8 e e, e e, e |  % c. 39
  es,8 es es, es es, es |  % c. 40
  d,8 d d, d d, d |  % c. 41
  <g,, g,>4.-> r4. |  % c. 42
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqBi \pianoIzqBii \pianoIzqRT \pianoIzqAp \pianoIzqCoda }

pianoDin = {
  s8 |  % c. 1 (anacrusa)
  s2.\p |  % c. 1
  s2. |  % c. 2
  s2. |  % c. 3
  s2. |  % c. 4
  s2. |  % c. 5
  s2.\mf |  % c. 6
  s2. |  % c. 7
  s2. |  % c. 8
  s2.\p |  % c. 9
  s2. |  % c. 10
  s2. |  % c. 11
  s2. |  % c. 12
  s2. |  % c. 13
  s2.\f |  % c. 14
  s2. |  % c. 15
  s2. |  % c. 16
  s2.\mp |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2.\mf |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  s2.\p |  % c. 29
  s2. |  % c. 30
  s2.\f |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2.\p |  % c. 38
  s2.\ff |  % c. 39
  s2. |  % c. 40
  s2.\f |  % c. 41
  s2.\ff |  % c. 42
}

pianoPedal = {
  s8 |  % c. 1 (anacrusa)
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
  s2. |  % c. 15
  s2. |  % c. 16
  s2. |  % c. 17
  s2. |  % c. 18
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2. |  % c. 36
  s2. |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s2. |  % c. 41
  s2. |  % c. 42
}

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
