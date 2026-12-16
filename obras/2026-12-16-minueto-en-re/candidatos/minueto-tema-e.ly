\version "2.24.4"
\include "compositor.ly"
% Candidato de tema e (F5, tanda 2), como dúo: la célula (negra, dos corcheas, negra) insiste y sube: metas Re–Mi–(Si) | Fa♯–Sol♯–Re6; 1.ª parte abierta hacia la dominante; bajo que camina 1–(7)–1–4–3 y contesta en corcheas
\header { title = "Tema e" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  d''4\mf fis''8( e'') d''4 |          % c. 1
  e''4 g''8( fis'') e''4 |             % c. 2
  fis''4\mordent b''4 a''4 |           % c. 3
  \appoggiatura fis''8 e''2. |         % c. 4
  fis''4 a''8( g'') fis''4 |           % c. 5
  gis''4 b''8( a'') gis''4 |           % c. 6
  a''4 d'''4( cis'''8 b'') |           % c. 7
  a''4 e''8( cis'') a'4 |              % c. 8
}
cello = \fixed c { \clef bass \global
  d2.\mf |                             % c. 1
  cis2 a,4 |                           % c. 2
  d4 g fis |                           % c. 3
  a8( g fis e d cis) |                 % c. 4
  fis2. |                              % c. 5
  e2. |                                % c. 6
  d2 e4 |                              % c. 7
  a2 a,4 |                             % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
