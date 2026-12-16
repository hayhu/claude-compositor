\version "2.24.4"
\include "compositor.ly"

%% generado por candidatos/gen_v2_obra.py (v2, método 2.3: textura Q, elegida con J2)

\header {
  title = "Nocturno de las dos orillas"
  subtitle = "para violonchelo y piano (v2)"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key fis \minor
  \time 6/8
}

%% Material de las particellas de la v2 (método 2.3): c. 1–37 (Intro, A1, TR, B).
%% Dos texturas del piano, con técnicas distintas (piano.md §8):
%%   P: A1 con el halo arriba y la nota que canta (Schumann op. 28/2, el halo; Mozart K. 379, la nota de la figura);
%%      B con el tema en el piano y el violonchelo en contrapunto (Fauré, Sicilienne op. 78, c. 51–53).
%%   Q: A1 con el contracanto en los huecos del violonchelo (Dvořák op. 75 n.º 4, c. 8 y 14);
%%      B con el violonchelo que canta y la m.d. en contracanto (la segunda línea, por grados).
%% Las dos B tienen las mismas tres líneas (M, K y el bajo en 8.as): solo cambia quién canta qué.
%% Todo en \fixed c (c' = do central).

marcasHasta = {
  \tempo "Lento cantabile" 4. = 52
  s2.*2 |  % c. 1–2
  \mark \markup \box "A"
  s2.*22 |  % c. 3–24
  \bar "||"
  \mark \markup \box "B"
  \tempo "Poco più mosso" 4. = 56
  s2. |  % c. 25
  \tempoOculto 84 s2.*12 |  % c. 26–37
  \bar "|."
}

% ---------------------------------------------------------------- violonchelo
celloIntro = \fixed c { R2. | R2. | }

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
  gis'4(\> a'8 b'4 gis'8) |  % c. 17
  a'4.~\pp a'4 r8 |  % c. 18
}

celloTR = \fixed c {
  \clef bass cis'4.(\pp d'4.) |  % c. 19
  cis'4.~ cis'4 b8 |  % c. 20
  \clef tenor b'4.(\p a'4.) |  % c. 21
  cis''4.( b'4.) |  % c. 22
  d''4.(\< cis''4 b'8~ |  % c. 23
  b'4.)\mp e'4 r8 |  % c. 24
}

% B: la melodía M y el contracanto K
bM = \fixed c {
  e'4.(\mp a'4 gis'8) |  % c. 25
  a'4.( d''4.) |  % c. 26
  b'4.( a'4 gis'8) |  % c. 27
  a'4.( gis'4.) |  % c. 28
  e'4.( a'4 cis''8) |  % c. 29
  d''4.( cis''4 b'8) |  % c. 30
  b'4.( a'4 g'8) |  % c. 31
  fis'2. |  % c. 32
  fis'4.(\< a'4 d''8~ |  % c. 33
  d''4.~ d''4 cis''8) |  % c. 34
  b'4( cis''4 d''4~\f |  % c. 35
  d''4\> cis''8 b'4 a'8) |  % c. 36
  gis'2.\p\fermata |  % c. 37
}

bK = \fixed c {
  a8( b8 cis'8 d'4.) |  % c. 25
  e'4.( d'8 e'8 fis'8) |  % c. 26
  fis'8( e'8 dis'8 cis'4.) |  % c. 27
  b4.~ b8( cis'8 d'8) |  % c. 28
  cis'4( b8 a4.) |  % c. 29
  a8( b8 cis'8 d'4.) |  % c. 30
  e'4( d'8 cis'4.) |  % c. 31
  d'4( cis'8 b4 a8) |  % c. 32
  a4( g8 fis4.) |  % c. 33
  fis4( e8 d4.) |  % c. 34
  eis4.( fis4 gis8) |  % c. 35
  gis4.( a4 gis8) |  % c. 36
  eis2.\fermata |  % c. 37
}

% ---------------------------------------------------------------- piano, m.i.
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
  d,8 b, fis b,,8 d fis |  % c. 7
  b,,8 b, gis b,,8 d gis |  % c. 8
  cis,8 fis a cis,8 eis gis |  % c. 9
  <cis, gis,>4. <cis, gis, b,>4. |  % c. 10
  fis,8 cis a fis,8 cis a |  % c. 11
  fis,8 cis a e,8 cis a |  % c. 12
  d,8 a, fis d,8 b, a |  % c. 13
  cis,8 e a cis,8 e a |  % c. 14
  d,8 b, fis b,,8 fis, d |  % c. 15
  d,8 b, fis fis,8 b, d |  % c. 16
  cis,8 gis b cis,8 eis gis |  % c. 17
  fis,8 cis a fis,8 cis a |  % c. 18
}

pianoIzqTR = \fixed c {
  fis,8 cis a fis,8 cis a |  % c. 19
  fis,8 cis a e,8 cis a |  % c. 20
  d,8 d fis d,8 a, fis |  % c. 21
  e,8 b, gis e,8 b, gis |  % c. 22
  fis,8 fis a fis,8 cis a |  % c. 23
  e,8 b, gis gis,4. |  % c. 24
}

pianoIzqB = \fixed c {
  \key a \major
  <a,, a,>4. <b,, b,>4. |  % c. 25
  <cis, cis>4. <d, d>4. |  % c. 26
  <dis, dis>4. <e, e>4. |  % c. 27
  <e,, e,>2. |  % c. 28
  <a,, a,>4. <g,, g,>4. |  % c. 29
  <fis,, fis,>4. <b,, b,>4. |  % c. 30
  <e,, e,>4. <a,, a,>4. |  % c. 31
  <d, d>2. |  % c. 32
  <d, d>2. |  % c. 33
  <b,, b,>4. <gis,, gis,>4. |  % c. 34
  <cis, cis>2. |  % c. 35
  <eis,, eis,>2. |  % c. 36
  <cis, cis>2.\fermata |  % c. 37
}

% ---------------------------------------------------------------- piano, m.d.
pianoDerTR = \fixed c {
  cis''4 cis''8 fis''4( gis''8) |  % c. 19
  a''4.~ a''4 gis''8 |  % c. 20
  r4. fis''8( e''8 d''8) |  % c. 21
  r4. e''8( fis''8 e''8) |  % c. 22
  r4. a''8( gis''8 fis''8) |  % c. 23
  r8 d''8( cis''8 b'4.) |  % c. 24
}

% P, A1: el halo arriba, a contratiempo, y su nota que canta (se mueve cuando el violonchelo se queda)
pianoDerIntroP = \fixed c { R2. | r8 cis''4\pp r8 d''4 | }
pianoDerAbP = \fixed c {
  r8 cis''4 r8 cis''4 |  % c. 3
  r8 d''8( cis''8) r8 cis''4 |  % c. 4
  r8 d''4 r8 d''4 |  % c. 5
  r8 e''8( d''8) r8 cis''4 |  % c. 6
  r8 fis''8( e''8) r8 d''4 |  % c. 7
  R2. |  % c. 8
  r8 cis''8( d''8) r8 cis''4 |  % c. 9
  r8 gis'8( a'8 b'4 cis''8) |  % c. 10
  r8 cis''4 r8 cis''4 |  % c. 11
  r8 d''8( cis''8) r8 cis''4 |  % c. 12
  r8 d''4 r8 d''4 |  % c. 13
  r8 e''8( d''8) r8 cis''4 |  % c. 14
  r8 fis''4 r8 fis''4 |  % c. 15
  r8 fis''8( e''8) r8 d''4 |  % c. 16
  r8 cis''4 r8 d''8( cis''8) |  % c. 17
  r8 cis''8( d''8) r8 cis''4 |  % c. 18
}

% Q, A1: el contracanto en los huecos (calla mientras el violonchelo canta; contesta cuando se queda)
pianoDerIntroQ = \fixed c { R2. | R2. | }
pianoDerAbQ = \fixed c {
  cis''2.~ |  % c. 3
  cis''8 e''8( d''8 cis''4.) |  % c. 4
  d''2. |  % c. 5
  r8 e''8( fis''8 e''4.) |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
  r4. r8 d''8( cis''8) |  % c. 9
  r8 gis'8( a'8 b'4 cis''8) |  % c. 10
  cis''2.~ |  % c. 11
  cis''8 e''8( d''8 cis''4.) |  % c. 12
  d''2. |  % c. 13
  r8 e''8( fis''8 e''4.) |  % c. 14
  R2. |  % c. 15
  r8 d''8( e''8 fis''4.~ |  % c. 16
  fis''4. eis''4.) |  % c. 17
  fis''4.( e''8 d''8 cis''8) |  % c. 18
}


% ---------------------------------------------------------------- recitativo (como en la v1)
celloRecit = \fixed c {
  \key fis \minor
  \clef tenor cis''4.\fermata\p^\markup \italic "Recitativo, senza misura" cis'8( b a) |  % c. 38
  \clef bass gis4(\> fis8 eis4 cis8) |  % c. 39
  cis,4.\fermata\pp g,8(\< fis, eis,) |  % c. 40
  fis,8( cis eis b4.\fermata\p) |  % c. 41
}
pianoDerRecit = \fixed c {
  \key fis \minor \clef treble
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. <cis' eis' gis'>4.\fermata |  % c. 41
}
pianoIzqRecit = \fixed c {
  \key fis \minor
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. cis,4.\fermata |  % c. 41
}

% ---------------------------------------------------------------- A′ (8 + 6): el pedal, el clímax y la descarga en tres compases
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
  d''4.( cis''4.) |  % c. 54
  \clef tenor b'4.(\p ais'4.) |  % c. 55
}
pianoDerAprima = \fixed c {
  R2. |  % c. 42
  r8 cis''8( cis''8 fis''4 gis''8) |  % c. 43
  d''4.~ d''4 r8 |  % c. 44
  r8 cis''8( cis''8 fis''4 gis''8) |  % c. 45
  d''4.~ d''4 r8 |  % c. 46
  R2. |  % c. 47
  r8 fis''8( e''8 eis''4.) |  % c. 48
  r8 b'8( a'8 gis'4.) |  % c. 49
  <cis' fis' a'>2. |  % c. 50
  << { a'4.( b'4 cis''8) } \\ { <d' fis'>2. } >> |  % c. 51
  << { d''4.( e''4 d''8) } \\ { <g' b'>2. } >> |  % c. 52
  <fis' a'>4.( <gis' b'>4.) |  % c. 53
  <gis' b'>4.( <eis' gis' b'>4.) |  % c. 54
  <eis' gis'>4.( fis'4.) |  % c. 55
}
pianoIzqAprima = \fixed c {
  cis,8 fis a cis' a fis |  % c. 42
  cis,8 fis a cis' b eis |  % c. 43
  cis,8 fis b d' b fis |  % c. 44
  cis,8 fis a cis' b eis |  % c. 45
  d,8 a, fis d,8 b, fis |  % c. 46
  b,,8 fis, d b,,8 d gis |  % c. 47
  cis,8 fis a cis,8 gis, cis |  % c. 48
  cis,8 gis, cis gis,,8 b, eis |  % c. 49
  fis,8 cis a e,8 cis a |  % c. 50
  d,8 a, fis d,8 a, fis |  % c. 51
  b,,8 g, d b,,8 g, d |  % c. 52
  cis,8 fis a cis,8 gis, b, |  % c. 53
  <cis, gis,>2. |  % c. 54
  cis,4. fis,8 cis ais |  % c. 55
}

% ---------------------------------------------------------------- coda: las dos orillas juntas
% El canto de B en Fa♯ mayor, por primera vez en el piano (arriba), con el violonchelo en su contracanto y la
% barcarola de A debajo; la cadencia del tema con la promesa (♭2̂), N6 → V7 sin el 6/4; la célula acaba en La♯.
celloCoda = \fixed c {
  \clef bass fis8(\mp gis8 ais8 b4.) |  % c. 56
  cis'4.( b8 cis'8 dis'8) |  % c. 57
  dis'8( cis'8 bis8 ais4.) |  % c. 58
  gis4.~ gis8( fis8 eis8) |  % c. 59
  \clef tenor cis'4.(\p^\markup \italic espress. b4 a8) |  % c. 60
  \clef bass g4.( eis4.) |  % c. 61
  fis2.~ |  % c. 62
  fis2.~ |  % c. 63
  fis2.~ |  % c. 64
  fis2.\fermata |  % c. 65
}
pianoDerCoda = \fixed c {
  cis''4.( fis''4 eis''8) |  % c. 56
  fis''4.( b''4.) |  % c. 57
  gis''4.( fis''4 eis''8) |  % c. 58
  fis''4.( eis''4 fis''8) |  % c. 59
  a'4.( gis'4 fis'8) |  % c. 60
  b'4.( gis'4.) |  % c. 61
  ais'2. |  % c. 62
  cis''4( cis''8 fis''4 gis''8) |  % c. 63
  ais''2.~ |  % c. 64
  ais''2.\fermata |  % c. 65
}
pianoIzqCoda = \fixed c {
  fis,8 cis fis gis,8 cis gis |  % c. 56
  ais,8 cis ais, b,8 fis, b, |  % c. 57
  bis,8 fis, bis, cis8 gis, cis |  % c. 58
  cis,8 gis, b, cis,8 gis, b, |  % c. 59
  fis,8 cis fis d,8 gis, b, |  % c. 60
  b,,8 g, d cis,8 gis, b, |  % c. 61
  fis,8 cis ais fis,8 cis ais |  % c. 62
  fis,8 cis ais fis,8 cis ais |  % c. 63
  fis,8 cis ais fis,4. |  % c. 64
  <fis, cis>2.\fermata |  % c. 65
}

cello = { \clef bass \global \celloIntro \celloAb \celloTR
  \key a \major \clef tenor \bM \celloRecit \celloAprima \celloCoda }
pianoDer = { \clef treble \global \pianoDerIntroQ \pianoDerAbQ \pianoDerTR
  \key a \major \clef bass \bK \pianoDerRecit \pianoDerAprima \pianoDerCoda }
pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqTR \pianoIzqB \pianoIzqRecit \pianoIzqAprima \pianoIzqCoda }

marcas = {
  \tempo "Lento cantabile" 4. = 52 s2. |  % c. 1
  s2. |  % c. 2
  \mark \markup \box "A" s2. |  % c. 3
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
  \mark \markup \box "B" \tempo "Poco più mosso" 4. = 56 s2. |  % c. 25
  \tempoOculto 84 s2. |  % c. 26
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
  \bar "||"
  \tempoOculto 60 s2. |  % c. 38
  \tempoOculto 66 s2. |  % c. 39
  \tempoOculto 56 s2. |  % c. 40
  \tempoOculto 60 s2. |  % c. 41
  \bar "||"
  \mark \markup \box "A′" \tempo "Tempo I" 4. = 52 s2. |  % c. 42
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
  \tempoOculto 70 s2. |  % c. 53
  \tempoOculto 68 s2. |  % c. 54
  \tempoOculto 64 s2. |  % c. 55
  \bar "||"
  \mark \markup \box "Coda" \tempoOculto 78 s2. |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2. |  % c. 60
  \tempoOculto 74 s2. |  % c. 61
  \tempoOculto 70 s2. |  % c. 62
  \tempoOculto 66 s2. |  % c. 63
  \tempoOculto 62 s2. |  % c. 64
  \tempoOculto 58 s2. |  % c. 65
  \bar "|."
}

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
  s2.\p |  % c. 24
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
  s2.\pp |  % c. 56
  s2. |  % c. 57
  s2. |  % c. 58
  s2. |  % c. 59
  s2.\pp |  % c. 60
  s2. |  % c. 61
  s2. |  % c. 62
  s2.\ppp |  % c. 63
  s2. |  % c. 64
  s2. |  % c. 65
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
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 16
  s2.\sustainOff\sustainOn |  % c. 17
  s2.\sustainOff\sustainOn |  % c. 18
  s2.\sustainOff\sustainOn |  % c. 19
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 20
  s2.\sustainOff\sustainOn |  % c. 21
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 22
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 23
  s2.\sustainOff\sustainOn |  % c. 24
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 25
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 26
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 27
  s2.\sustainOff\sustainOn |  % c. 28
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 29
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 30
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 31
  s2.\sustainOff\sustainOn |  % c. 32
  s2.\sustainOff\sustainOn |  % c. 33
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
  s2.\sustainOff\sustainOn |  % c. 47
  s2.\sustainOff\sustainOn |  % c. 48
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 49
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 50
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 51
  s2.\sustainOff\sustainOn |  % c. 52
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 53
  s2.\sustainOff\sustainOn |  % c. 54
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 55
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 56
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 57
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 58
  s2.\sustainOff\sustainOn |  % c. 59
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 60
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |  % c. 61
  s2.\sustainOff\sustainOn |  % c. 62
  s2.\sustainOff\sustainOn |  % c. 63
  s2.\sustainOff\sustainOn |  % c. 64
  s2.\sustainOff\sustainOn |  % c. 65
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
