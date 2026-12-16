\version "2.24.4"
\include "compositor.ly"

%% particella b

\header {
  title = "Particella"
  subtitle = ""
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key fis \minor
  \time 6/8
}
marcas = {
  \tempo "Lento cantabile" 4. = 52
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
  s2. |  % c. 17
  s2. |  % c. 18
  \bar "||"
  \mark \markup \box "B"
  \tempo "Poco più mosso" 4. = 56
  s2. |  % c. 19
  \tempoOculto 84 s2. |  % c. 20
  \tempoOculto 84 s2. |  % c. 21
  \tempoOculto 84 s2. |  % c. 22
  \tempoOculto 84 s2. |  % c. 23
  \tempoOculto 84 s2. |  % c. 24
  \tempoOculto 84 s2. |  % c. 25
  \tempoOculto 84 s2. |  % c. 26
  \tempoOculto 84 s2. |  % c. 27
  \tempoOculto 84 s2. |  % c. 28
  \tempoOculto 84 s2. |  % c. 29
  \tempoOculto 84 s2. |  % c. 30
  \tempoOculto 84 s2. |  % c. 31
  \bar "||"
  \mark \markup \box "A′"
  \tempo "Tempo I" 4. = 52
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
  \tempoOculto 72 s2. |  % c. 42
  \tempoOculto 74 s2. |  % c. 43
  \tempoOculto 72 s2. |  % c. 44
  \bar "||"
  \tempoOculto 60 s2. |  % c. 45
  \tempoOculto 66 s2. |  % c. 46
  \tempoOculto 56 s2. |  % c. 47
  \tempoOculto 60 s2. |  % c. 48
  \bar "||"
  \mark \markup \box "Coda"
  \tempoOculto 78 s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  \tempoOculto 72 s2. |  % c. 55
  \tempoOculto 70 s2. |  % c. 56
  \tempoOculto 66 s2. |  % c. 57
  \tempoOculto 60 s2. |  % c. 58
  \bar "|."
}

celloIntro = \fixed c {
  R2. |  % c. 1
  R2. |  % c. 2
}

celloAb = \fixed c {
  \clef tenor cis'4\p cis'8 fis'4( gis'8) |  % c. 3
  a'4.~ a'4 gis'8 |  % c. 4
  fis'4 fis'8 b'4( a'8) |  % c. 5
  a'4.~ a'4 gis'8 |  % c. 6
  fis'4(\< gis'8 a'4 b'8) |  % c. 7
  d''4(\mp cis''8 b'4 gis'8) |  % c. 8
  a'4.(\> gis'4.) |  % c. 9
  eis'4.~ eis'4\! r8 |  % c. 10
  cis'4\p cis'8 fis'4( gis'8) |  % c. 11
  a'4.~ a'4 gis'8 |  % c. 12
  fis'4 fis'8 b'4( a'8) |  % c. 13
  a'4.~ a'4 gis'8 |  % c. 14
  b'4(\< cis''8 d''4 e''8) |  % c. 15
  d''4.(\mp b'4 g'8) |  % c. 16
  fis'4(\> eis'8 gis'4 b'8) |  % c. 17
  a'4.~\pp a'4 r8 |  % c. 18
}

celloB = \fixed c {
  \key a \major
  e'4(\mp fis'4 gis'4~ |  % c. 19
  gis'4 e''4 d''4) |  % c. 20
  cis''4( b'4 a'4~ |  % c. 21
  a'4 gis'4) r4 |  % c. 22
  a'4( b'4 cis''4 |  % c. 23
  d''4 cis''4 b'4) |  % c. 24
  a'4( g'4 e'4~ |  % c. 25
  e'4 fis'4) r4 |  % c. 26
  fis'4(\< a'4 d''4~ |  % c. 27
  d''4 cis''4 b'4) |  % c. 28
  b'4( cis''4 d''4~\f |  % c. 29
  d''4\> cis''4 b'4~ |  % c. 30
  b'4 gis'2)\p\fermata |  % c. 31
}

celloAprima = \fixed c {
  \key fis \minor
  \clef tenor cis'4\p cis'8 fis'4( gis'8) |  % c. 32
  a'4.~ a'4 gis'8 |  % c. 33
  fis'4 fis'8 b'4( a'8) |  % c. 34
  a'4.~ a'4 gis'8 |  % c. 35
  fis'4(\< gis'8 a'4 b'8) |  % c. 36
  d''4( cis''8 b'4 gis'8) |  % c. 37
  a'4.(\mf gis'4.) |  % c. 38
  eis'4.(\< fis'4 gis'8) |  % c. 39
  \clef treble cis''4\f cis''8 fis''4( gis''8) |  % c. 40
  a''4.~\< a''4 gis''8 |  % c. 41
  g''4.~\ff g''4 fis''8 |  % c. 42
  fis''4.(\> eis''4.) |  % c. 43
  \clef tenor cis''4.(\> gis'4.) |  % c. 44
}

celloRecit = \fixed c {
  \clef tenor cis''4.\fermata\p^\markup \italic "Recitativo, senza misura" cis'8( b a) |  % c. 45
  \clef bass gis4(\> fis8 eis4 cis8) |  % c. 46
  cis,4.\fermata\pp g,8(\< fis, eis,) |  % c. 47
  fis,8( cis eis b4.\fermata\p) |  % c. 48
}

celloCoda = \fixed c {
  cis'4(\p dis'4 eis'4~ |  % c. 49
  eis'4 fis'4 gis'4) |  % c. 50
  ais'4( gis'4 fis'4~ |  % c. 51
  fis'4 eis'4) r4 |  % c. 52
  cis'4.(\p^\markup \italic espress. b4 a8) |  % c. 53
  g4.( fis4.) |  % c. 54
  eis4( fis8 gis4.) |  % c. 55
  \clef bass fis2.~ |  % c. 56
  fis2.~ |  % c. 57
  fis2.\fermata |  % c. 58
}

cello = { \clef bass \global \celloIntro \celloAb \celloB \celloAprima \celloRecit \celloCoda }

pianoDerIntro = \fixed c' {
  R2. |  % c. 1
  R2. |  % c. 2
}

pianoDerAb = \fixed c' {
  R2. |  % c. 3
  R2. |  % c. 4
  R2. |  % c. 5
  R2. |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
  R2. |  % c. 9
  R2. |  % c. 10
  R2. |  % c. 11
  R2. |  % c. 12
  R2. |  % c. 13
  R2. |  % c. 14
  R2. |  % c. 15
  R2. |  % c. 16
  R2. |  % c. 17
  R2. |  % c. 18
}

pianoDerB = \fixed c' {
  \key a \major
  R2. |  % c. 19
  R2. |  % c. 20
  R2. |  % c. 21
  R2. |  % c. 22
  R2. |  % c. 23
  R2. |  % c. 24
  R2. |  % c. 25
  R2. |  % c. 26
  R2. |  % c. 27
  R2. |  % c. 28
  R2. |  % c. 29
  R2. |  % c. 30
  R2. |  % c. 31
}

pianoDerAprima = \fixed c' {
  \key fis \minor
  R2. |  % c. 32
  r8 cis'8(\p cis' fis'4 gis'8) |  % c. 33
  d'4.~ d'4 r8 |  % c. 34
  r8 cis'8( cis' fis'4 gis'8) |  % c. 35
  d'4.~ d'4 r8 |  % c. 36
  R2. |  % c. 37
  R2. |  % c. 38
  R2. |  % c. 39
  <fis a>4. <e a>4. |  % c. 40
  <d fis a>4. <d fis a>4. |  % c. 41
  <b d' b'>4. <b d' b'>4. |  % c. 42
  <fis a cis'>4. <gis b cis'>4. |  % c. 43
  <gis b>2. |  % c. 44
}

pianoDerRecit = \fixed c' {
  R2. |  % c. 45
  R2. |  % c. 46
  R2. |  % c. 47
  r4. <cis eis gis>4.\fermata |  % c. 48
}

pianoDerCoda = \fixed c' {
  ais4( b4 cis'4~ |  % c. 49
  cis'4 dis'4 eis'4) |  % c. 50
  fis'4( eis'4 dis'4~ |  % c. 51
  dis'4 cis'4) r4 |  % c. 52
  a4.( gis4 fis8) |  % c. 53
  b4.( a4.) |  % c. 54
  gis4( a8 b4.) |  % c. 55
  ais2. |  % c. 56
  cis'4(\ppp cis'8 fis'4.~ |  % c. 57
  fis'2.)\fermata |  % c. 58
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerB \pianoDerAprima \pianoDerRecit \pianoDerCoda }

pianoIzqIntro = \fixed c {
  \clef bass
  fis,2. |  % c. 1
  fis,2. |  % c. 2
}

pianoIzqAb = \fixed c {
  fis,2. |  % c. 3
  fis,4. e,4. |  % c. 4
  d,2. |  % c. 5
  cis,2. |  % c. 6
  d,4. a,,4. |  % c. 7
  gis,,2. |  % c. 8
  cis,2. |  % c. 9
  cis,2. |  % c. 10
  fis,2. |  % c. 11
  fis,4. e,4. |  % c. 12
  d,2. |  % c. 13
  cis,2. |  % c. 14
  d,4. b,,4. |  % c. 15
  d,2. |  % c. 16
  cis,2. |  % c. 17
  fis,2. |  % c. 18
}

pianoIzqB = \fixed c {
  \key a \major
  a,2. |  % c. 19
  b,4. cis4. |  % c. 20
  d2. |  % c. 21
  e2. |  % c. 22
  a,4. g,4. |  % c. 23
  fis,2. |  % c. 24
  a,2. |  % c. 25
  d,2. |  % c. 26
  d,4. b,,4. |  % c. 27
  b,,4. gis,,4. |  % c. 28
  cis,2. |  % c. 29
  eis,2. |  % c. 30
  cis,2. |  % c. 31
}

pianoIzqAprima = \fixed c {
  \key fis \minor
  cis,2. |  % c. 32
  cis,2. |  % c. 33
  cis,2. |  % c. 34
  cis,2. |  % c. 35
  d,2. |  % c. 36
  b,,4. gis,,4. |  % c. 37
  cis,2. |  % c. 38
  cis,4. gis,,4. |  % c. 39
  fis,4. e,4. |  % c. 40
  d,2. |  % c. 41
  b,,2. |  % c. 42
  cis,2. |  % c. 43
  cis,2. |  % c. 44
}

pianoIzqRecit = \fixed c {
  R2. |  % c. 45
  R2. |  % c. 46
  R2. |  % c. 47
  r4. cis,4.\fermata |  % c. 48
}

pianoIzqCoda = \fixed c {
  fis,2. |  % c. 49
  fis,2. |  % c. 50
  fis,2. |  % c. 51
  fis,2. |  % c. 52
  fis,4. d,4. |  % c. 53
  d,4. cis,4. |  % c. 54
  cis,2. |  % c. 55
  fis,2. |  % c. 56
  fis,2. |  % c. 57
  fis,2. |  % c. 58
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqB \pianoIzqAprima \pianoIzqRecit \pianoIzqCoda }

pianoDin = {
  s2.\mp |  % c. 1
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
  s2.\p |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2. |  % c. 25
  s2. |  % c. 26
  s2.\< |  % c. 27
  s2. |  % c. 28
  s2.\f |  % c. 29
  s2.\> |  % c. 30
  s2.\p |  % c. 31
  s2.\pp |  % c. 32
  s2. |  % c. 33
  s2. |  % c. 34
  s2. |  % c. 35
  s2.\< |  % c. 36
  s2. |  % c. 37
  s2.\mf |  % c. 38
  s2. |  % c. 39
  s2.\f |  % c. 40
  s2. |  % c. 41
  s2.\ff |  % c. 42
  s2.\> |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s4. s4.\pp |  % c. 48
  s2.\p |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2.\pp |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
}

pianoPedal = {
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
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2. |  % c. 46
  s2. |  % c. 47
  s2. |  % c. 48
  s2. |  % c. 49
  s2. |  % c. 50
  s2. |  % c. 51
  s2. |  % c. 52
  s2. |  % c. 53
  s2. |  % c. 54
  s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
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
