\version "2.24.4"
\include "compositor.ly"
% Candidato de tema B (F5), como dúo: nota repetida con ritmo (negra, dos corcheas, negra) y salto de 8.ª a contratiempo que vuelve
\header { title = "Tema B" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  a''4\mf a''8( g'') fis''4 |          % c. 1
  e''8 e'-. e''( d'') cis''4 |         % c. 2
  b'4\mordent b'8( a') g'4 |           % c. 3
  \appoggiatura b'8 a'2. |             % c. 4
  a''4 a''8( g'') fis''4 |             % c. 5
  e''8 e'-. e''( d'') cis''4 |         % c. 6
  d''4 g''8( fis'') e''4 |             % c. 7
  d''2. |                              % c. 8
}
cello = \fixed c { \clef bass \global
  d'2.\mf |                            % c. 1
  a2. |                                % c. 2
  e2. |                                % c. 3
  a8( b cis' d' e' cis') |             % c. 4
  d'2. |                               % c. 5
  a2. |                                % c. 6
  g2 a4 |                              % c. 7
  d'4 a d |                            % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
