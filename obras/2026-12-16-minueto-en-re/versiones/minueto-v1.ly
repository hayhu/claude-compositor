\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Minueto en re, para violín y violonchelo (a la manera del Minueto en sol BWV Anh. 114)
% Partitura de la plantilla cuarteto-cuerda, con solo dos pentagramas: violin y cello.
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Mapa (particella.ly): A1 c. 1–4 · A2 c. 5–8 (a la mayor) · B c. 9–12 · A3 c. 13–16 (regreso)
% ============================================================================

\header {
  title = "Minueto en re"
  subtitle = "para violín y violonchelo"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Tempo di minuetto" 4 = 104
  s2.*4 |                         % c. 1   A1 (c. 1–4)
  s2.*4 \bar "||"                 % c. 5   A2 (c. 5–8)
  s2.*4 |                         % c. 9   B (c. 9–12)
  s2.*2 |                         % c. 13  A3 (c. 13–16)
  s2 \tempoOculto 98 s4^\markup \italic "poco rit." |   % c. 15
  \tempoOculto 90 s2 \tempoOculto 80 s4 |               % c. 16
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinA = \fixed c' {
  fis'8\mp( e' d' cis') d'4 |       % c. 1
  a2. |                             % c. 2
  g'8\<( fis' e' d') e'4 |          % c. 3
  cis'2.\> |                        % c. 4
}
violinAdos = \fixed c' {
  a'8\mf( g' fis' e') fis'4 |       % c. 5
  b'8\<( a' gis' fis') gis'4 |      % c. 6
  a'4\mordent d''4( cis''8\! b') |  % c. 7
  \appoggiatura b'8 a'2.\mf |       % c. 8
}
violinB = \fixed c' {
  cis'8\mf( b a gis) a4 |           % c. 9
  b2.\< |                           % c. 10
  b'4\f\mordent e''4( d''8 cis'') | % c. 11
  a'2.\> |                          % c. 12
}
violinAtres = \fixed c' {
  fis'8\mp( e' d' cis') d'4 |       % c. 13
  a2. |                             % c. 14
  g'8\>( fis' e' d') cis'4 |        % c. 15
  d'2.\p |                          % c. 16
}
violin = { \global \violinA \violinAdos \violinB \violinAtres }

% --- Violonchelo --------------------------------------------------------------
celloA = \fixed c {
  d2.\mp |                          % c. 1
  fis8( e d cis) d4 |               % c. 2
  e2.\< |                           % c. 3
  g8\>( fis e d) a,4 |              % c. 4
}
celloAdos = \fixed c {
  fis2.\mf |                        % c. 5
  e2.\< |                           % c. 6
  d4 fis e\! |                      % c. 7
  a8\mf( gis fis e) a,4 |           % c. 8
}
celloB = \fixed c {
  a4\mf-. cis'-. e'-. |             % c. 9
  d'8\<( cis' b ais) b4 |           % c. 10
  g2\f a4 |                         % c. 11
  a'8\>( g' fis' e' d' cis') |      % c. 12
}
celloAtres = \fixed c {
  d'2.\mp |                         % c. 13
  fis'8( e' d' cis') d'4 |          % c. 14
  b,4\> e a, |                      % c. 15
  d4\p a, d, |                      % c. 16
}
cello = { \clef bass \global \celloA \celloAdos \celloB \celloAtres }

% --- Ensamblaje -----------------------------------------------------------------
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with {
    instrumentName = "Violín" shortInstrumentName = "Vl." midiInstrument = "violin"
  } << \marcas \violin >>
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo" shortInstrumentName = "Vc." midiInstrument = "cello"
  } \cello
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
