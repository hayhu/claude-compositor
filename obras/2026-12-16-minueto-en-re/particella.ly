\version "2.24.4"
\include "compositor.ly"
% ============================================================================
% PARTICELLA (F6) del Minueto en re: el dúo de toda la obra (la obra entera es el dúo).
% Mapa: qué vuelve y qué capa cambia
%   c. 1–4   A1  la célula (♪♪♪♪♩) en diálogo: violín (c. 1, 3) / violonchelo bajo la nota larga (c. 2, 4); SC
%   c. 5–8   A2  la célula en secuencia una 3.ª arriba (no literal: rep.inmediata a escala de 2 c.), el violín
%                dos compases seguidos, la cima Re6 (c. 7), CAP en la mayor; el violonchelo contesta (c. 8)
%   c. 9–12  B   la cabeza entera en la dominante, en el violín grave (c. 9 = c. 1 una 4.ª abajo: ritornello);
%                la célula en el violonchelo hacia si menor (c. 10); clímax Mi6 (c. 11); el Sol♮ (c. 12)
%   c. 13–16 A3  la cabeza LITERAL en el violín (c. 13–14 = c. 1–2); debajo cambia el bajo: una 8.ª arriba
%                (bassetto, rep.regreso / bajo.regreso); la célula liquidada (c. 15); CAP y caída al grave
% ============================================================================
\header { title = "Minueto en re — particella" tagline = ##f }
\paper { #(set-paper-size "a4") }
global = { \key d \major \time 3/4 }
marcas = { \tempo 4 = 104 s2.*8 \bar "||" s2.*8 \bar "|." }
violin = \fixed c' { \global
  fis'8( e' d' cis') d'4 |   % c. 1
  a2. |                      % c. 2
  g'8( fis' e' d') e'4 |     % c. 3
  cis'2. |                   % c. 4
  a'8( g' fis' e') fis'4 |   % c. 5
  b'8( a' gis' fis') gis'4 | % c. 6
  a'4 d''4( cis''8 b') |     % c. 7
  a'2. |                     % c. 8
  cis'8( b a gis) a4 |       % c. 9
  fis'2. |                   % c. 10
  b'4 e''4( d''8 cis'') |    % c. 11
  a'2. |                     % c. 12
  fis'8( e' d' cis') d'4 |   % c. 13
  a2. |                      % c. 14
  g'8( fis' e' d') cis'4 |   % c. 15
  d'2. |                     % c. 16
}
cello = \fixed c { \clef bass \global
  d2. |                      % c. 1
  fis8( e d cis) d4 |        % c. 2
  e2. |                      % c. 3
  g8( fis e d) e4 |          % c. 4
  fis2. |                    % c. 5
  e2. |                      % c. 6
  d2 e4 |                    % c. 7
  a8( gis fis e) a,4 |       % c. 8
  a4 cis' e' |               % c. 9
  d'8( cis' b ais) b4 |      % c. 10
  g2 a4 |                    % c. 11
  a'8( g' fis' e' d' cis') | % c. 12
  d'2. |                     % c. 13
  fis'8( e' d' cis') d'4 |   % c. 14
  g2 a4 |                    % c. 15
  d4 a, d, |                 % c. 16
}
partitura = \new StaffGroup = "duo" <<
  \new Staff = "violin" \with { instrumentName = "Violín" midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \partitura \midi { } }
