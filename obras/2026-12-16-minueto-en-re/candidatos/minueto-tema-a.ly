\version "2.24.4"
\include "compositor.ly"
% Candidato de tema A (F5), como dúo: giro sobre 3.ª (negra + corcheas que giran), melodía compuesta con salto de 8.ª a contratiempo
\header { title = "Tema A" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  fis''4\mf g''8( fis'' e'' fis'') |   % c. 1
  d''4 a'-. a''-. |                    % c. 2
  g''4\mordent a''8( g'' fis'' g'') |  % c. 3
  \appoggiatura fis''8 e''2. |         % c. 4
  fis''4 g''8( fis'' e'' fis'') |      % c. 5
  d''4 a'-. a''-. |                    % c. 6
  e''4 a''8( g'' fis'' e'') |          % c. 7
  d''2. |                              % c. 8
}
cello = \fixed c { \clef bass \global
  d'2.\mf |                            % c. 1
  fis2 a4 |                            % c. 2
  b2. |                                % c. 3
  a8( b cis' d' e' cis') |             % c. 4
  d'2. |                               % c. 5
  fis2 a4 |                            % c. 6
  g2 a4 |                              % c. 7
  d'4 a d |                            % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
