\version "2.24.4"
\include "compositor.ly"

%% generado por candidatos/gen_obra.py (mapa a, clímax x)

\header {
  title = "Nocturno de las dos orillas"
  subtitle = "para violonchelo y piano"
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
  s2. |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  \bar "||"
  \mark \markup \box "B"
  \tempo "Poco più mosso" 4. = 56
  s2. |  % c. 25
  \tempoOculto 84 s2. |  % c. 26
  \tempoOculto 84 s2. |  % c. 27
  \tempoOculto 84 s2. |  % c. 28
  \tempoOculto 84 s2. |  % c. 29
  \tempoOculto 84 s2. |  % c. 30
  \tempoOculto 84 s2. |  % c. 31
  \tempoOculto 84 s2. |  % c. 32
  \tempoOculto 84 s2. |  % c. 33
  \tempoOculto 84 s2. |  % c. 34
  \tempoOculto 84 s2. |  % c. 35
  \tempoOculto 84 s2. |  % c. 36
  \tempoOculto 84 s2. |  % c. 37
  \bar "||"
  \tempoOculto 60 s2. |  % c. 38
  \tempoOculto 66 s2. |  % c. 39
  \tempoOculto 56 s2. |  % c. 40
  \tempoOculto 60 s2. |  % c. 41
  \bar "||"
  \mark \markup \box "A′"
  \tempo "Tempo I" 4. = 52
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
  \tempoOculto 72 s2. |  % c. 52
  \tempoOculto 74 s2. |  % c. 53
  \tempoOculto 72 s2. |  % c. 54
  \bar "||"
  \mark \markup \box "Coda"
  \tempoOculto 78 s2. |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  \tempoOculto 72 s2. |  % c. 61
  \tempoOculto 70 s2. |  % c. 62
  \tempoOculto 66 s2. |  % c. 63
  \tempoOculto 60 s2. |  % c. 64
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

celloTR = \fixed c {
  \clef bass a2.\pp |  % c. 19
  a4.( cis'4.) |  % c. 20
  \clef tenor fis'4\p fis'8 b'4( a'8) |  % c. 21
  gis'4 gis'8 cis''4( b'8) |  % c. 22
  a'4\< a'8 d''4( cis''8) |  % c. 23
  b'4.~\mp b'4 r8 |  % c. 24
}

celloB = \fixed c {
  \key a \major
  e'4(\mp fis'4 gis'4~ |  % c. 25
  gis'4 e''4 d''4) |  % c. 26
  cis''4( b'4 a'4~ |  % c. 27
  a'4 gis'4) r4 |  % c. 28
  a'4( b'4 cis''4 |  % c. 29
  d''4 cis''4 b'4) |  % c. 30
  a'4( g'4 e'4~ |  % c. 31
  e'4 fis'4) r4 |  % c. 32
  fis'4(\< a'4 d''4~ |  % c. 33
  d''4 cis''4 b'4) |  % c. 34
  b'4( cis''4 d''4~\f |  % c. 35
  d''4\> cis''4 b'4~ |  % c. 36
  b'4 gis'2)\p\fermata |  % c. 37
}

celloRecit = \fixed c {
  \key fis \minor
  \clef tenor cis''4.\fermata\p^\markup \italic "Recitativo, senza misura" cis'8( b a) |  % c. 38
  \clef bass gis4(\> fis8 eis4 cis8) |  % c. 39
  cis,4.\fermata\pp g,8(\< fis, eis,) |  % c. 40
  fis,8( cis eis b4.\fermata\p) |  % c. 41
}

celloAprima = \fixed c {
  \clef tenor cis'4\p cis'8 fis'4( gis'8) |  % c. 42
  a'4.~ a'4 gis'8 |  % c. 43
  fis'4 fis'8 b'4( a'8) |  % c. 44
  a'4.~ a'4 gis'8 |  % c. 45
  fis'4(\< gis'8 a'4 b'8) |  % c. 46
  d''4( cis''8 b'4 gis'8) |  % c. 47
  a'4.(\mf gis'4.) |  % c. 48
  eis'4.(\< fis'4 gis'8) |  % c. 49
  \clef treble cis''4\f cis''8 fis''4( gis''8) |  % c. 50
  a''4.~\< a''4 gis''8 |  % c. 51
  g''4.~\ff g''4 fis''8 |  % c. 52
  fis''4.(\> eis''4.) |  % c. 53
  \clef tenor cis''4.(\> gis'4.) |  % c. 54
}

celloCoda = \fixed c {
  cis'4(\p dis'4 eis'4~ |  % c. 55
  eis'4 fis'4 gis'4) |  % c. 56
  ais'4( gis'4 fis'4~ |  % c. 57
  fis'4 eis'4) r4 |  % c. 58
  cis'4.(\p^\markup \italic espress. b4 a8) |  % c. 59
  g4.( fis4.) |  % c. 60
  eis4( fis8 gis4.) |  % c. 61
  \clef bass fis2.~ |  % c. 62
  fis2.~ |  % c. 63
  fis2.\fermata |  % c. 64
}

cello = { \clef bass \global \celloIntro \celloAb \celloTR \celloB \celloRecit \celloAprima \celloCoda }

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

pianoDerTR = \fixed c' {
  cis'4\mp cis'8 fis'4( gis'8) |  % c. 19
  a'4.~ a'4 gis'8 |  % c. 20
  R2. |  % c. 21
  R2. |  % c. 22
  R2. |  % c. 23
  R2. |  % c. 24
}

pianoDerB = \fixed c' {
  \key a \major
  R2. |  % c. 25
  R2. |  % c. 26
  R2. |  % c. 27
  r2 a'8( gis'8) |  % c. 28
  R2. |  % c. 29
  R2. |  % c. 30
  R2. |  % c. 31
  r2 e'8( fis'8) |  % c. 32
  R2. |  % c. 33
  R2. |  % c. 34
  R2. |  % c. 35
  R2. |  % c. 36
  <gis, cis eis>2.\fermata |  % c. 37
}

pianoDerRecit = \fixed c' {
  \key fis \minor
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. <cis eis gis>4.\fermata |  % c. 41
}

pianoDerAprima = \fixed c' {
  R2. |  % c. 42
  r8 cis'8(\p cis' fis'4 gis'8) |  % c. 43
  d'4.~ d'4 r8 |  % c. 44
  r8 cis'8( cis' fis'4 gis'8) |  % c. 45
  d'4.~ d'4 r8 |  % c. 46
  R2. |  % c. 47
  R2. |  % c. 48
  R2. |  % c. 49
  <fis a>4. <e a>4. |  % c. 50
  <d fis a>4. <d fis a>4. |  % c. 51
  <b d' b'>4. <b d' b'>4. |  % c. 52
  <fis a cis'>4. <gis b cis'>4. |  % c. 53
  <gis b>2. |  % c. 54
}

pianoDerCoda = \fixed c' {
  ais4( b4 cis'4~ |  % c. 55
  cis'4 dis'4 eis'4) |  % c. 56
  fis'4( eis'4 dis'4~ |  % c. 57
  dis'4 cis'4) r4 |  % c. 58
  a4.( gis4 fis8) |  % c. 59
  b4.( a4.) |  % c. 60
  gis4( a8 b4.) |  % c. 61
  ais2. |  % c. 62
  cis'4(\ppp cis'8 fis'4.~ |  % c. 63
  fis'2.)\fermata |  % c. 64
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerAb \pianoDerTR \pianoDerB \pianoDerRecit \pianoDerAprima \pianoDerCoda }

pianoIzqIntro = \fixed c {
  \clef bass
  fis,8 cis a fis,8 cis a |  % c. 1
  fis,8 cis a fis,8 d b |  % c. 2
}

pianoIzqAb = \fixed c {
  fis,8 cis a fis,8 cis a |  % c. 3
  fis,8 cis a e,8 cis a |  % c. 4
  d,8 a, fis d,8 b, a |  % c. 5
  cis,8 e a cis,8 e a |  % c. 6
  d,8 b, fis a,,8 d fis |  % c. 7
  gis,,8 d b gis,,8 d b |  % c. 8
  cis,8 fis a cis,8 eis gis |  % c. 9
  cis,8 gis, cis cis,8 gis, eis |  % c. 10
  fis,8 cis a fis,8 cis a |  % c. 11
  fis,8 cis a e,8 cis a |  % c. 12
  d,8 a, fis d,8 b, a |  % c. 13
  cis,8 e a cis,8 e a |  % c. 14
  d,8 b, fis b,,8 fis, d |  % c. 15
  d,8 b, fis d,8 b, fis |  % c. 16
  cis,8 gis b cis,8 eis gis |  % c. 17
  fis,8 cis a fis,8 cis a |  % c. 18
}

pianoIzqTR = \fixed c {
  fis,8 cis a fis,8 cis a |  % c. 19
  fis,8 cis a e,8 cis a |  % c. 20
  d,4 <b, fis>8 d,4 <b, fis>8 |  % c. 21
  e,4 <b, d>8 e,4 <b, d>8 |  % c. 22
  fis,4 <cis a>8 d,4 <a, fis>8 |  % c. 23
  e,4 <gis, b,>8 e,4. |  % c. 24
}

pianoIzqB = \fixed c {
  \key a \major
  a,8 <a cis' e'>8 q a,8 <a cis' e'>8 q |  % c. 25
  b,8 <b d' e'>8 q cis8 <a cis' e'>8 q |  % c. 26
  d8 <fis a d'>8 q d8 <f a d'>8 q |  % c. 27
  e8 <b d'>8 q e8 <b d'>8 q |  % c. 28
  a,8 <e a cis'>8 q g,8 <a e'>8 q |  % c. 29
  fis,8 <a cis' fis'>8 q fis,8 <a cis' fis'>8 q |  % c. 30
  a,8 <a cis' e'>8 q a,8 <a cis' e'>8 q |  % c. 31
  d,8 <a d'>8 q d,8 <a d'>8 q |  % c. 32
  d,8 <fis a d'>8 q b,,8 <fis b d'>8 q |  % c. 33
  b,,8 <fis b d'>8 q gis,,8 <b d'>8 q |  % c. 34
  cis,8 <gis eis'>8 q cis,8 <gis eis'>8 q |  % c. 35
  eis,8 <gis cis'>8 q eis,8 <gis cis'>8 q |  % c. 36
  cis,2.\fermata |  % c. 37
}

pianoIzqRecit = \fixed c {
  \key fis \minor
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. cis,4.\fermata |  % c. 41
}

pianoIzqAprima = \fixed c {
  cis,8 fis a cis' a fis |  % c. 42
  cis,8 fis a cis' b eis |  % c. 43
  cis,8 fis b d' b fis |  % c. 44
  cis,8 fis a cis' b eis |  % c. 45
  d,8 a, fis d,8 b, fis |  % c. 46
  b,,8 fis, d gis,,8 d b |  % c. 47
  cis,8 fis a cis,8 eis gis |  % c. 48
  cis,8 gis, cis gis,,8 b, eis |  % c. 49
  fis,8 cis a e,8 cis a |  % c. 50
  d,8 a, fis d,8 a, fis |  % c. 51
  b,,8 b, d b,,8 b, d |  % c. 52
  cis,8 fis a cis,8 gis, b, |  % c. 53
  cis,8 gis, b, cis,8 eis b |  % c. 54
}

pianoIzqCoda = \fixed c {
  fis,8 cis ais cis' b gis |  % c. 55
  fis,8 gis b cis' b gis |  % c. 56
  fis,8 cis ais dis' b fis |  % c. 57
  fis,8 gis b cis' b gis |  % c. 58
  fis,8 cis fis d,8 a, d |  % c. 59
  d,8 a, d cis,8 gis, cis |  % c. 60
  cis,8 gis, cis cis,8 gis, cis |  % c. 61
  fis,8 cis ais fis,8 cis ais |  % c. 62
  fis,8 cis ais fis,8 cis ais |  % c. 63
  fis,8 cis ais fis,8 cis ais |  % c. 64
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqTR \pianoIzqB \pianoIzqRecit \pianoIzqAprima \pianoIzqCoda }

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
  s2.\mp |  % c. 19
  s2. |  % c. 20
  s2. |  % c. 21
  s2. |  % c. 22
  s2. |  % c. 23
  s2. |  % c. 24
  s2.\p |  % c. 25
  s2. |  % c. 26
  s2. |  % c. 27
  s2. |  % c. 28
  s2. |  % c. 29
  s2. |  % c. 30
  s2. |  % c. 31
  s2. |  % c. 32
  s2.\< |  % c. 33
  s2. |  % c. 34
  s2.\f |  % c. 35
  s2.\> |  % c. 36
  s2.\p |  % c. 37
  s2. |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s4. s4.\pp |  % c. 41
  s2.\pp |  % c. 42
  s2. |  % c. 43
  s2. |  % c. 44
  s2. |  % c. 45
  s2.\< |  % c. 46
  s2. |  % c. 47
  s2.\mf |  % c. 48
  s2. |  % c. 49
  s2.\f |  % c. 50
  s2. |  % c. 51
  s2.\ff |  % c. 52
  s2.\> |  % c. 53
  s2. |  % c. 54
  s2.\p |  % c. 55
  s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2.\pp |  % c. 59
  s2. |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2. |  % c. 63
  s2. |  % c. 64
}

pianoPedal = {
  s2.\sustainOn |  % c. 1
  s2.\sustainOff\sustainOn |  % c. 2
  s2.\sustainOff\sustainOn |  % c. 3
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 4
  s2.\sustainOff\sustainOn |  % c. 5
  s2.\sustainOff\sustainOn |  % c. 6
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 7
  s2.\sustainOff\sustainOn |  % c. 8
  s2.\sustainOff\sustainOn |  % c. 9
  s2.\sustainOff\sustainOn |  % c. 10
  s2.\sustainOff\sustainOn |  % c. 11
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 12
  s2.\sustainOff\sustainOn |  % c. 13
  s2.\sustainOff\sustainOn |  % c. 14
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 15
  s2.\sustainOff\sustainOn |  % c. 16
  s2.\sustainOff\sustainOn |  % c. 17
  s2.\sustainOff\sustainOn |  % c. 18
  s2.\sustainOff\sustainOn |  % c. 19
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 20
  s2.\sustainOff\sustainOn |  % c. 21
  s2.\sustainOff\sustainOn |  % c. 22
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 23
  s2.\sustainOff\sustainOn |  % c. 24
  s2.\sustainOff\sustainOn |  % c. 25
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 26
  s2.\sustainOff\sustainOn |  % c. 27
  s2.\sustainOff\sustainOn |  % c. 28
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 29
  s2.\sustainOff\sustainOn |  % c. 30
  s2.\sustainOff\sustainOn |  % c. 31
  s2.\sustainOff\sustainOn |  % c. 32
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 33
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 34
  s2.\sustainOff\sustainOn |  % c. 35
  s2.\sustainOff\sustainOn |  % c. 36
  s2.\sustainOff\sustainOn |  % c. 37
  s2.\sustainOff |  % c. 38
  s2. |  % c. 39
  s2. |  % c. 40
  s4. s4.\sustainOn |  % c. 41
  s2.\sustainOff\sustainOn |  % c. 42
  s2.\sustainOff\sustainOn |  % c. 43
  s2.\sustainOff\sustainOn |  % c. 44
  s2.\sustainOff\sustainOn |  % c. 45
  s2.\sustainOff\sustainOn |  % c. 46
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 47
  s2.\sustainOff\sustainOn |  % c. 48
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 49
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 50
  s2.\sustainOff\sustainOn |  % c. 51
  s2.\sustainOff\sustainOn |  % c. 52
  s2.\sustainOff\sustainOn |  % c. 53
  s2.\sustainOff\sustainOn |  % c. 54
  s2.\sustainOff\sustainOn |  % c. 55
  s2.\sustainOff\sustainOn |  % c. 56
  s2.\sustainOff\sustainOn |  % c. 57
  s2.\sustainOff\sustainOn |  % c. 58
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 59
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 60
  s2.\sustainOff\sustainOn |  % c. 61
  s2.\sustainOff\sustainOn |  % c. 62
  s2.\sustainOff\sustainOn |  % c. 63
  s2.\sustainOff\sustainOn |  % c. 64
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
