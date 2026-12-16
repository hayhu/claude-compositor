\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Minueto en sol, BWV Anh. 114 (Cuaderno de Anna Magdalena Bach, 1725; hoy
% atribuido a C. Petzold), dominio público. Primera parte (c. 1–16), arreglada
% para violín y violonchelo: el violín toma la mano derecha y el violonchelo la
% izquierda. Notas de la versión de memoria, con el c. 8 del bajo y los adornos
% corregidos según la edición Bach-Gesellschaft (Mutopia) del corpus.
% No es obra nuestra ni material de la skill.
% ============================================================================

\header {
  title = "Minueto en sol"
  subtitle = "BWV Anh. 114 · primera parte, para violín y violonchelo"
  composer = "Cuaderno de Anna Magdalena Bach (C. Petzold)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 3/4
}

marcas = {
  \tempo "Tempo di minuetto" 4 = 104
  s2.*16 |                        % c. 1–16
  \bar "|."
}

violin = \fixed c' {
  \global
  d'4\mf g8( a b c') |            % c. 1
  d'4 g-. g-. |                   % c. 2
  e'4\mordent c'8( d' e' fis') |  % c. 3
  g'4 g-. g-. |                   % c. 4
  c'4\mordent d'8( c' b a) |      % c. 5
  b4 c'8( b a g) |                % c. 6
  fis4 g8( a b g) |               % c. 7
  \grace b8 a2. |                 % c. 8
  d'4 g8( a b c') |               % c. 9
  d'4 g-. g-. |                   % c. 10
  e'4\mordent c'8( d' e' fis') |  % c. 11
  g'4 g-. g-. |                   % c. 12
  c'4\mordent d'8( c' b a) |      % c. 13
  b4 c'8( b a g) |                % c. 14
  a4 b8( a g fis) |               % c. 15
  g2. |                           % c. 16
}

cello = \fixed c {
  \clef bass \global
  <g d'>2\mf a4 |                 % c. 1
  b2. |                           % c. 2
  c'2. |                          % c. 3
  b2. |                           % c. 4
  a2. |                           % c. 5
  g2. |                           % c. 6
  d'4 b g |                       % c. 7
  d'4 d8( c' b a) |               % c. 8
  b2 a4 |                         % c. 9
  g4 b g |                        % c. 10
  c'2. |                          % c. 11
  b4 c'8( b a g) |                % c. 12
  a2 fis4 |                       % c. 13
  g2 b4 |                         % c. 14
  c'4 d' d |                      % c. 15
  g2 g,4 |                        % c. 16
}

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
