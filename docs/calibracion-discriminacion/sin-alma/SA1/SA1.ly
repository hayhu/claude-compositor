\version "2.24.4"
\include "compositor.ly"

\header {
  title = "SA1"
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras -------------------------------------
marcas = {
  \tempo "Adagio" 8 = 63
  s1*3 |                          % c. 1   A1 (c. 1–3)
  s1*4 |                          % c. 4   A2 (c. 4–7)
  \mark \default
  s1*4 |                          % c. 8   B1 (c. 8–11)
  s1*2 |                          % c. 12  B2 (c. 12–15)
  s2 s2^\markup \italic "poco rit." |  % c. 14
  s2 s2^\markup \italic "a tempo" |    % c. 15
  \mark \default
  s1*3 |                          % c. 16  A3 (c. 16–20)
  s2 s2^\markup \italic "molto rit." | % c. 19
  s1 |                            % c. 20
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
celloAa = \fixed c {
  b4~(\mf b16 d' c' b) a8.( b32 c') d'4 |                 % c. 1
  g'4~(\< g'16 fis' e' d') a8.(\> c'16 b a g fis) |         % c. 2
  g4~\! g8 r8 e'4~(\p e'16 g' fis' e') |                    % c. 3
}

celloAb = \fixed c {
  g'8.(\< e'16 a'8 g') fis'4~(\> fis'16 a' g' fis')\! |     % c. 4
  fis'8.(\< d'16 g'8 fis') e'8.(\> g'16 fis'16 e' fis' g')\! |   % c. 5
  fis'4~(\< fis'16 a' dis' e' g'16 fis' e' g' fis'8\> e'8) |  % c. 6
  d'4~\! d'8 r8 \clef tenor a'4~(\mf a'16 c'' b' a') |      % c. 7
}

celloBa = \fixed c {
  gis'4~(\< gis'16 b' d'' c'') b'8.( d''16 c''16 b' c'' d'') |   % c. 8
  e''2~(\f e''8 d''16 c'' b'16 c'' d'' b') |                      % c. 9
  c''8(^\markup { \italic "molta espressione" } b'16 a' f'16 a' gis'16 b' c''8 b'16 gis' b'8. a'32 b') |  % c. 10
  a'4~\> a'8\! r8 e'4~(\mp e'16 g' a' g') |                       % c. 11
}

celloBb = \fixed c {
  b'8.(\< a'16 g'8 a'16 b' c''8. b'16 g'16 e' a' b') |      % c. 12
  c''4~(\> c''16 b' a' g') e'8.(\p\< fis'32 g') fis'16( g' a' b') |  % c. 13
  c''8.(\f\> b'32 c'' a'8 fis'16 a' b'8. d''16 c''16 b' c'' g'~) |  % c. 14
  g'4(\p fis'8) r8 \clef bass b4~(\pp b16 d' c' b) |              % c. 15
}

celloAc = \fixed c {
  a8.( b32 c') d'8.( c'32 d') g'4~( g'16 fis' e' c') |            % c. 16
  d'8.(\p\< c'16 a16 e d c) b,8( d16 g) f8.( e16) |                  % c. 17
  e8(\mf\< g16 f e16 a c' a b8. c'16 d'8. fis'16) |                  % c. 18
  g'4~(\f g'16 e' a'16 e' d'16 b e'16 d') c'4\fermata |              % c. 19
  b8(\p d'16 b g8 d) g,2\fermata |                          % c. 20
}

cello = { \clef bass \global \celloAa \celloAb \celloBa \celloBb \celloAc }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerAa = \fixed c' {
  r8 <b d' g'>8-.( q-.) r8 r8 <a d' a'>8-.( q-.) r8 |        % c. 1
  r8 <c' e' g'>8-.( q-.) r8 r8 <a d' fis'>8-.( q-.) r8 |    % c. 2
  r8 <b d' g'>8-.( q-.) r8 r8 <b e' g'>8-.( q-.) r8 |        % c. 3
}

pianoDerAb = \fixed c' {
  r8 <e' a'>8-.( q-.) r8 r8 <d' fis' a'>8-.( q-.) r8 |    % c. 4
  r8 <b d' g'>8-.( q-.) r8 r8 <a e' a'>8-.( q-.) r8 |     % c. 5
  <a d' fis'>8-.( q-. q-. <a a'>-. <b d' g'>-. <b e' g'>-. <g a cis'>-. q-.) |  % c. 6
  r8 <g a d'>8-.( <fis a d'>-.) r8 r8 <b, d f>8-.( q-.) r8 |  % c. 7
}

pianoDerBa = \fixed c' {
  r8 <d f>8-.( q-.) r8 r8 <b, d f>8-.( q-.) r8 |               % c. 8
  r8 <c e a>4( q4 q4 q8) |                                    % c. 9
  <a, c e>8-.( <b, d>-. q-. q-. <a, c e>-. <b, d f>-. <gis, d e>-. q-.) |  % c. 10
  <a, c e>4--( q8-. q-.) <a c'>8-.( q-. q-. <c' d'>-.) |                                % c. 11
}

pianoDerBb = \fixed c' {
  \clef bass
  r8 <g, b, d>8-.( q-.) r8 r8 <e, g, c>8-.( q-.) r8 |        % c. 12
  r8 <e, g, c>8-.( q-.) r8 r8 <e, a, c>8-.( <a, c d>-.) r8 |  % c. 13
  <a, d>8-.( <a, c e>-. <d, a, d>-. <a, c d>-. <g, b, d>-. <g, d g>-. <e, g, c>-. q-.) |  % c. 14
  r8 <a, d>8-.( q-.) r8 \clef treble r8 <b d' g'>8-.( q-.) r8 |  % c. 15
}

pianoDerAc = \fixed c' {
  r8 <a d' a'>8-.( q-.) r8 r8 <c' e' g'>8-.( q-.) r8 |       % c. 16
  r8 <d fis a>8-.( q-.) r8 r8 <d g b>8-.( q-.) r8 |           % c. 17
  r8 <g c' e'>8-.( <a c' e'>-.) r8 r8 <g b d'>8-.( <fis a c'>-.) r8 |  % c. 18
  <b d' e'>8-.( q-. q-. <cis' e' g'>-. <d' g'>-. <e' g' c''>-.) <a d' g'>8( <a d' fis'>8\fermata) |  % c. 19
  <b d' g'>4 <b d'>16( <a c'> <b d'> <c' e'>) <g b d'>2\fermata |  % c. 20
}

pianoDer = { \clef treble \global \pianoDerAa \pianoDerAb \pianoDerBa \pianoDerBb \pianoDerAc }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAa = \fixed c {
  <g, g>4. q8 <fis, fis>4. q8 |                    % c. 1
  <e, e>4. q8 <d, d>4. q8 |                        % c. 2
  <g, g>4. <fis, fis>8 <e, e>4. <d, d>8 |          % c. 3
}

pianoIzqAb = \fixed c {
  <cis, cis>4. q8 <d, d>4. <cis, cis>8 |           % c. 4
  <b,, b,>4. q8 <cis, cis>4. q8 |                  % c. 5
  <d, d>4. <fis, fis>8 <g, g>8 <e, e> <a, a> q |   % c. 6
  <d, d>4. <c, c>8 <b,, b,>4. q8 |                 % c. 7
}

pianoIzqBa = \fixed c {
  <e, e>4. <f, f>8 <gis, gis>4. <e, e>8 |   % c. 8
  << { r8 <c e>8-.( q-.) r8 r8 <c e>8-.( q-.) r8 } \\ { a,4. a,8 g,4. g,8 } >> |                                 % c. 9
  <f, f>4. q8 <e, e>8 <d, d> <e, e> q |                     % c. 10
  <a, a>4. <g, g>8 <fis, fis>4. <d, d>8 |  % c. 11
}

pianoIzqBb = \fixed c {
  <g,, g,>4. <f,, f,>8 <e,, e,>4. <g,, g,>8 |      % c. 12
  <c, c>4. <b,, b,>8 <a,, a,>4. <g,, g,>8 |        % c. 13
  <fis,, fis,>4. <d, d>8 <g,, g,>8 <b,, b,> <e,, e,> <c, c> |  % c. 14
  <d, d>4. <fis, fis>8 <g, g>4. q8 |               % c. 15
}

pianoIzqAc = \fixed c {
  <fis, fis>4. q8 <e, e>4. q8 |                    % c. 16
  <d, d>4. q8 <g, g>4. <g,, g,>8 |                 % c. 17
  <c, c>4. <a,, a,>8 <d, d>4. q8 |                 % c. 18
  <e, e>4. <a,, a,>8 <b,, b,>8 <c, c> <d, d>4\fermata |  % c. 19
  <g,, g,>1\fermata |                              % c. 20
}

pianoIzq = { \clef bass \global \pianoIzqAa \pianoIzqAb \pianoIzqBa \pianoIzqBb \pianoIzqAc }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\mp | s2\< s2\> | s2\! s2\p |                         % c. 1–3
  s4\< s4\> s4\< s4\> | s4\< s4\> s4\< s4\> |             % c. 4–5
  s2\< s4. s8\> | s2\p s2\mf |                            % c. 6–7
  s1\< | s1\f | s1 | s4\> s4 s2\p |                       % c. 8–11
  s1\< | s2\> s2\p\< | s2\f s2\> | s2\p s2\pp |           % c. 12–15
  s1 | s2\p\< s2 | s2\mf\< s2 | s1\f | s1\p |                          % c. 16–20
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s1*20 |                         % c. 1–20 (sin pedal: textura picada)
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
