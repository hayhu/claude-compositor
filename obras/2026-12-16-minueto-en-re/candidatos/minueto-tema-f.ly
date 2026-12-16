\version "2.24.4"
\include "compositor.ly"
% Candidato de tema f (F5, tanda 2), como dúo: diálogo: el violín canta la célula (cuatro corcheas que bajan y una negra) y se queda; el violonchelo la imita debajo; la 2.ª frase sube en secuencia hacia la dominante
\header { title = "Tema f" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  fis''8\mf( e'' d'' cis'') d''4 |     % c. 1
  a'2. |                               % c. 2
  g''8( fis'' e'' d'') e''4 |          % c. 3
  cis''2. |                            % c. 4
  a''8( g'' fis'' e'') fis''4 |        % c. 5
  b''8( a'' gis'' fis'') gis''4 |      % c. 6
  a''4\mordent d'''4( cis'''8 b'') |   % c. 7
  a''2. |                              % c. 8
}
cello = \fixed c { \clef bass \global
  d2.\mf |                             % c. 1
  fis8( e d cis) d4 |                  % c. 2
  e2. |                                % c. 3
  g8( fis e d) e4 |                    % c. 4
  fis2. |                              % c. 5
  e2. |                                % c. 6
  d2 e4 |                              % c. 7
  a8( gis fis e) a,4 |                 % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
