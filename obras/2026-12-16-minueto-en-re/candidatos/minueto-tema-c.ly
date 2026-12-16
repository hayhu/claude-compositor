\version "2.24.4"
\include "compositor.ly"
% Candidato de tema C (F5), como dúo: suspiro (blanca y negra) con la apoyatura 4–3 sobre V; el bajo que baja
\header { title = "Tema C" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  a''2\mf fis''4 |                     % c. 1
  g''2( fis''4) |                      % c. 2
  b''4\mordent a''8( g'' fis'' e'') |  % c. 3
  d''2( cis''4) |                      % c. 4
  a''2 fis''4 |                        % c. 5
  g''2( fis''4) |                      % c. 6
  g''4 e''4 cis''4 |                   % c. 7
  d''2. |                              % c. 8
}
cello = \fixed c { \clef bass \global
  d'2.\mf |                            % c. 1
  cis'2 d'4 |                          % c. 2
  b2 g4 |                              % c. 3
  a2. |                                % c. 4
  d'2. |                               % c. 5
  cis'2 d'4 |                          % c. 6
  e'2 a4 |                             % c. 7
  d'4 a d |                            % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
