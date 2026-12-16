\version "2.24.4"
\include "compositor.ly"
% Candidato de tema D (F5), como dúo: célula fija (cuatro corcheas que giran y se posan en una negra) con alturas que cambian; 10.as en el c. 3
\header { title = "Tema D" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  d''8\mf( cis'' d'' e'') fis''4 |     % c. 1
  e''8( d'' e'' fis'') g''4 |          % c. 2
  fis''4\mordent a''8( g'' fis'' e'') |% c. 3
  \appoggiatura fis''8 e''2. |         % c. 4
  d''8( cis'' d'' e'') fis''4 |        % c. 5
  e''8( d'' e'' fis'') g''4 |          % c. 6
  b''8( a'' g'' fis'') e''4 |          % c. 7
  d''2. |                              % c. 8
}
cello = \fixed c { \clef bass \global
  d'2.\mf |                            % c. 1
  cis'2. |                             % c. 2
  d'4 b g |                            % c. 3
  a8( b cis' d' e' cis') |             % c. 4
  d'2. |                               % c. 5
  cis'2. |                             % c. 6
  g2 a4 |                              % c. 7
  d'4 a d |                            % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
