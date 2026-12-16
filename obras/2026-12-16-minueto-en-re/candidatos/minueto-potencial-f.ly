\version "2.24.4"
\include "compositor.ly"
% Prueba de potencial del tema F (tema.potencial): c. 1–4 fragmentación (la célula sola, repartida y acortada a
% medio compás), c. 5–6 secuencia de 2 eslabones que baja, c. 7–8 cambio de modo (re menor) y de registro.
\header { title = "Potencial F" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 | \bar "|." }
violin = \fixed c { \global
  fis''8( e'' d'' cis'') d''4 |        % c. 1  la célula
  a'2. |                               % c. 2  (contesta el violonchelo)
  fis''8( e'' d'' cis'') b'8( a') |    % c. 3  la célula acortada: solo la bajada, dos veces
  e''8( d'' cis'' b') a'4 |            % c. 4
  a''8( g'' fis'' e'') fis''4 |        % c. 5  secuencia que baja: 1.er eslabón
  g''8( fis'' e'' d'') e''4 |          % c. 6  2.º eslabón
  \key d \minor f''8( e'' d'' cis'') d''4 | % c. 7  modo menor
  a'2. |                               % c. 8
}
cello = \fixed c { \clef bass \global
  d2. |                                % c. 1
  fis8( e d cis) d4 |                  % c. 2
  d4 g, a, |                           % c. 3
  cis2 a,4 |                           % c. 4
  d2. |                                % c. 5
  cis2. |                              % c. 6
  \key d \minor d2. |                  % c. 7
  f8( e d cis) d4 |                    % c. 8
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
