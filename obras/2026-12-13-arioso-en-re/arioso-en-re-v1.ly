\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Arioso en re · violonchelo y piano (H8: composición desde modelo, «un nuevo arioso»)
% Esqueleto: esqueleto.ly (una nota estructural por medio compás) · Plan: plan.toml
% Texto escondido (no se canta): [texto] de plan.toml; cada sílaba tónica cae en una nota larga.
% ============================================================================

\header {
  title = "Arioso en re"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, agógica -----------------------------------
marcas = {
  % Agógica medida en la grabación del Arioso (herramientas/alinear_audio.py): los 2 últimos
  % pulsos de cada frase al ~86 %, la semicadencia al ~78 %, el calderón final al ~65 %.
  \tempo "Adagio" 4 = 32
  s1 | s1 |                                                     % c. 1–2    A
  s2 \tempoOculto 28 s2 \tempoOculto 32 |                       % c. 3      CAI
  s1 | s1 |                                                     % c. 4–5
  s2 \tempoOculto 28 s2 |                                       % c. 6
  \tempoOculto 30 s2 \tempoOculto 32 s2 |                       % c. 7      CAP en la
  \mark \default
  s1 | s1 |                                                     % c. 8–9    B
  \tempoOculto 31 s1 |                                          % c. 10     clímax: se ensancha
  s2 \tempoOculto 27 s2 |                                       % c. 11
  \tempoOculto 30 s2 \tempoOculto 32 s2 |                       % c. 12
  s1 | s1 |                                                     % c. 13–14
  s2^\markup \italic "poco rit." \tempoOculto 30 s2 |           % c. 15
  \tempoOculto 27 s2 \tempoOculto 24 s2 |                       % c. 16     SC
  \mark \default
  \tempoOculto 32 s1^\markup \italic "a tempo" |                % c. 17     A'
  s1 |                                                          % c. 18
  s2 \tempoOculto 29 s2 |                                       % c. 19     cadencia rota
  \tempoOculto 32 s1 |                                          % c. 20
  s2^\markup \italic "molto rit." \tempoOculto 28 s4 \tempoOculto 25 s4 |   % c. 21
  \tempoOculto 20 s1 |                                          % c. 22
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
% A (c. 1–7): «Cae la tarde, y en tu mano / duerme el mundo sin temor. /
%              Todo vuelve a su reposo, / todo encuentra su canción.»
celloA = \fixed c' {
  a4~^\markup \italic "con suono, molto espressivo" \mf a16 fis( a d') g4~ g16 b( a g) |       % c. 1
  fis4~ fis16 e( fis a) b8.(\< d'16) cis'( b a b)\! |              % c. 2
  a8(\> e'8~ e'16 cis' b g) fis8\! r8 r16 a,( d e) |                  % c. 3
  fis4~\p fis16 d'( cis' b) fis8.( g16) a( cis' b a) |               % c. 4
  e4~ e16 a( g fis) e8.( fis16) g( fis e cis) |                   % c. 5
  d4~ d16 fis( e cis) b,8.(\< d16) cis( b, a, gis,) |              % c. 6
  a,8\mf r8 r16 e( a cis') a4~ a16 e( a b) |                          % c. 7
}

% B (c. 8–16): «Pero el alma, aún desvelada, / busca lejos tu fulgor; /
%               ve la noche, teme el frío, / y te llama, mi Señor.»
celloB = \fixed c' {
  c'4~\< c'16 d'( c' a) b4~ b16 a( b c')\! |                       % c. 8
  d'4~\< d'16 e'( d' b) cis'8( b16 cis') e'8.( d'16)\! |           % c. 9
  e'4~\f e'16 fis'( e' cis') d'4~ d'16 cis'( b ais) |              % c. 10  clímax
  b4~\> b16 e'( d' cis') e'16( cis' ais g) fis8.( ais16)\! |       % c. 11
  b8\mf r8 r16 fis( g gis) a4~\> a16 b( a fis)\! |               % c. 12
  g4~\p g16 fis( e fis) g4~ g16 a( g e) |                            % c. 13
  fis4~ fis16 e( d e) fis8( g16 a) c'8.( a16) |                % c. 14
  g8.( fis16) e( fis g a) b4~\> b16 a( g e)\! |                          % c. 15
  fis2(\pp e8) r8 r16 cis( e g) |                                     % c. 16
}

% A' (c. 17–22): «Cae la tarde, y en tu mano / duerme el mundo… y duermo yo.»
celloC = \fixed c' {
  a4~\mf a16 fis( a d') g4~ g16 b( a g) |                          % c. 17
  fis4~ fis16 e( fis a) b8(\< d'32 cis' b cis') d'16( cis' b a)\! |  % c. 18
  cis'4~ cis'16 a( b cis') d'4~\p d'16 cis'( b a) |                 % c. 19  cadencia rota
  c'4~\< c'16 d'( c' a) b8.( a16) g( fis g a)\! |                  % c. 20
  b4~\f b16 d'( cis' a) \clef bass e8.( cis16) a,( g, fis, e,) |     % c. 21
  d,1\fermata |                                                    % c. 22
}

cello = { \clef tenor \global \celloA \celloB \celloC }

% --- Piano: mano derecha («pizzicato»: silencio, acorde, acorde, silencio) ----
pianoDerA = \fixed c' {
  r8 <d fis a>-.( <fis a d'>-.) r8 r8 <e g a>-.( <g a e'>-.) r8 |        % c. 1
  r8 <d fis a>-.( <fis a d'>-.) r8 r8 <d g b>-.( <g b d'>-.) r8 |        % c. 2
  r8 <cis e g>-.( <e g cis'>-.) r8 r8 <d fis a>-.( <fis a d'>-.) r8 |    % c. 3
  r8 <a, d fis>-.( <d fis a>-.) r8 r8 <b, d g>-.( <d g b>-.) r8 |        % c. 4
  r8 <e g a>-.( <g a e'>-.) r8 r8 <cis fis a>-.( <fis a cis'>-.) r8 |    % c. 5
  r8 <d fis b>-.( <fis b d'>-.) r8 r8 <d gis b>-.( <gis b d'>-.) r8 |    % c. 6
  r8 <cis e a>-.( <e a cis'>-.) r8 r8 <e g cis'>-.( <g cis' e'>-.) r8 |  % c. 7
}

pianoDerB = \fixed c' {
  r8 <d a>-.( <a d'>-.) r8 r8 <d g b>-.( <g b d'>-.) r8 |                % c. 8
  r8 <e b>-.( <b e'>-.) r8 r8 <e a>-.( <a e'>-.) r8 |                    % c. 9
  r8 <cis fis cis'>-.( <fis cis' fis'>-.) r8 r8 <d fis b>-.( <fis b d'>-.) r8 |  % c. 10
  r8 <e g b>-.( <g b e'>-.) r8 r8 <cis e fis>-.( <e fis cis'>-.) r8 |    % c. 11
  r8 <d fis b>-.( <fis b d'>-.) r8 r8 <fis b>-.( <b fis'>-.) r8 |        % c. 12
  r8 <b, e g>-.( <e g b>-.) r8 r8 <e a>-.( <a e'>-.) r8 |                % c. 13
  r8 <a, d fis>-.( <d fis a>-.) r8 r8 <d a>-.( <a d'>-.) r8 |            % c. 14
  r8 <d g>-.( <g d'>-.) r8 r8 <b, d e>-.( <d e b>-.) r8 |                % c. 15
  r8 <d a>-.( <a d'>-.) r8 r8 <cis e a>-.( <e a cis'>-.) r8 |            % c. 16  6/4 – 5/3
}

pianoDerC = \fixed c' {
  r8 <d fis a>-.( <fis a d'>-.) r8 r8 <e g a>-.( <g a e'>-.) r8 |        % c. 17
  r8 <d fis a>-.( <fis a d'>-.) r8 r8 <d g b>-.( <g b d'>-.) r8 |        % c. 18
  r8 <e g a>-.( <g a e'>-.) r8 r8 <d fis b>-.( <fis b d'>-.) r8 |        % c. 19
  r8 <d fis a>-.( <fis a d'>-.) r8 r8 <d g b>-.( <g b d'>-.) r8 |        % c. 20
  r8 <e b>-.( <b e'>-.) r8 r8 <e g a>-.( <g a e'>-.) r8 |               % c. 21
  r8 <fis a d'>-.( <a d' fis'>-.) r8 <d fis a d'>2\fermata |             % c. 22
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda (octavas: negra con puntillo + corchea) ------------
pianoIzqA = \fixed c {
  <d, d>4. <d, d>8-. <cis, cis>4. <cis, cis>8-. |      % c. 1
  <d, d>4. <d, d>8-. <g, g>4. <g, g>8-. |              % c. 2
  <a, a>4. <a, a>8-. <d, d>4. <d, d>8-. |              % c. 3
  <d, d>4. <d, d>8-. <g, g>4. <g, g>8-. |              % c. 4
  <cis, cis>4. <cis, cis>8-. <fis, fis>4. <fis, fis>8-. |  % c. 5
  <b,, b,>4. <b,, b,>8-. <e, e>4. <e, e>8-. |          % c. 6
  <a,, a,>4. <a,, a,>8-. <a,, a,>4. <g,, g,>8-. |      % c. 7
}

pianoIzqB = \fixed c {
  <fis,, fis,>4. <fis,, fis,>8-. <g,, g,>4. <g,, g,>8-. |  % c. 8
  <gis,, gis,>4. <gis,, gis,>8-. <a,, a,>4. <a,, a,>8-. |  % c. 9
  <ais,, ais,>4. <ais,, ais,>8-. <b,, b,>4. <b,, b,>8-. |  % c. 10
  <g,, g,>4. <g,, g,>8-. <fis,, fis,>4. <fis,, fis,>8-. |  % c. 11
  <b,, b,>4. <b,, b,>8-. <dis, dis>4. <dis, dis>8-. |      % c. 12
  <e, e>4. <e, e>8-. <cis, cis>4. <cis, cis>8-. |          % c. 13
  <d, d>4. <d, d>8-. <c, c>4. <c, c>8-. |                  % c. 14
  <b,, b,>4. <b,, b,>8-. <g,, g,>4. <g,, g,>8-. |          % c. 15
  <a,, a,>4. <a,, a,>8-. <a,, a,>4. <a,, a,>8-. |          % c. 16
}

pianoIzqC = \fixed c {
  <d, d>4. <d, d>8-. <cis, cis>4. <cis, cis>8-. |      % c. 17
  <d, d>4. <d, d>8-. <g, g>4. <g, g>8-. |              % c. 18
  <a, a>4. <a, a>8-. <b, b>4. <b, b>8-. |              % c. 19
  <d, d>4. <d, d>8-. <g, g>4. <g, g>8-. |              % c. 20
  <gis, gis>4. <gis, gis>8-. <a, a>4. <a,, a,>8-. |    % c. 21
  <d,, d,>1\fermata |                                  % c. 22
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\mp | s1 | s1 |                    % c. 1–3
  s1\p | s1 | s2 s2\< | s1\mp |        % c. 4–7
  s1\< | s1 | s1\mf | s1\> |           % c. 8–11
  s1\mp | s1\p | s1 | s1 | s1\pp |     % c. 12–16
  s1\mp | s1 | s2 s2\p | s1\< |        % c. 17–20
  s1\mf | s1 |                         % c. 21–22
}

% --- Piano: pedal (sin pedal: textura de cuerda pulsada) -----------------------
pianoPedal = {
  s1*22 |
}

% --- Ensamblaje -----------------------------------------------------------------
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
