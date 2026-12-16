\version "2.24.4"
\include "compositor.ly"

%% generado por candidatos/gen_v2.py (q)

\header { tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key fis \minor \time 6/8 }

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
  fis'4(\> eis'8 gis'4 b'8) |  % c. 17
  a'4.~\pp a'4 r8 |  % c. 18
}

celloTR = \fixed c {
  \clef bass a2.\pp |  % c. 19
  a4.( cis'4.) |  % c. 20
  \clef tenor fis'4\p fis'8 b'4( a'8) |  % c. 21
  gis'4 gis'8 cis''4( b'8) |  % c. 22
  a'4\< b'8 d''4( cis''8) |  % c. 23
  b'4.\mp e'4 r8 |  % c. 24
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
  d''4\> cis''8 b'4.) |  % c. 36
  gis'2.\p\fermata |  % c. 37
}

bK = \fixed c {
  a8(\p b8 cis'8 d'4.) |  % c. 25
  e'4.( d'8 e'8 fis'8) |  % c. 26
  fis'8( e'8 dis'8 cis'4.) |  % c. 27
  b4.~ b8( cis'8 d'8) |  % c. 28
  cis'4( b8 a4.) |  % c. 29
  a8( b8 cis'8 d'4.) |  % c. 30
  e'4( d'8 cis'4.) |  % c. 31
  d'4( cis'8 b4 a8) |  % c. 32
  a4(\< g8 fis4.) |  % c. 33
  fis4( e8 d4.) |  % c. 34
  eis4.(\f fis4 gis8) |  % c. 35
  gis4.(\> a4 gis8) |  % c. 36
  eis2.\p\fermata |  % c. 37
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
  d,8 b, fis a,,8 d fis |  % c. 7
  gis,,8 d b gis,,8 d b |  % c. 8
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
  d,8 a, d d,8 b, a |  % c. 21
  e,8 b, e e,8 cis b |  % c. 22
  fis,8 cis a d,8 a, fis |  % c. 23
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
  cis''4\mp cis''8 fis''4( gis''8) |  % c. 19
  a''4.~ a''4 gis''8 |  % c. 20
  R2. |  % c. 21
  R2. |  % c. 22
  R2. |  % c. 23
  r8 d''8(\p cis''8 b'4.) |  % c. 24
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
  R2. |  % c. 3
  r8 e''8(\pp d''8 cis''4.) |  % c. 4
  R2. |  % c. 5
  r8 e''8( fis''8 e''4.) |  % c. 6
  R2. |  % c. 7
  R2. |  % c. 8
  r4. r8 d''8( cis''8) |  % c. 9
  r8 gis'8( a'8 b'4 cis''8) |  % c. 10
  R2. |  % c. 11
  r8 e''8( d''8 cis''4.) |  % c. 12
  R2. |  % c. 13
  r8 e''8( fis''8 e''4.) |  % c. 14
  R2. |  % c. 15
  r8 d''8( e''8 fis''4.~ |  % c. 16
  fis''4. eis''4.) |  % c. 17
  fis''4.( e''8 d''8 cis''8) |  % c. 18
}


cello = { \clef bass \global \celloIntro \celloAb \celloTR
  \key a \major \clef tenor \bM }
pianoDer = { \clef treble \global \pianoDerIntroQ \pianoDerAbQ \pianoDerTR
  \key a \major \clef bass \bK }

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqTR \pianoIzqB }

partitura = <<
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } << \marcasHasta \cello >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate << \marcasHasta \partitura >> \midi { } }
