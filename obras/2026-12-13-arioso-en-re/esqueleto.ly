\version "2.24.4"
\include "compositor.ly"

% Esqueleto de «Arioso en re» (H8): bajo y línea estructural, una nota por medio compás.
% Comprobar:  python herramientas/esqueleto.py comprobar obras/2026-12-13-arioso-en-re/esqueleto.ly --pulso 2 --tonalidad "re mayor"

\header { title = "Arioso en re — esqueleto" tagline = ##f }

global = { \key d \major \time 4/4 }

esqueleto = \fixed c' {
  \clef tenor \global
  % A1 (texto: Cae la tarde, y en tu mano / duerme el mundo sin temor)
  a2^"I" g2^"V65" |        % c. 1   5̂–4̂ sobre 1̂–7̂
  fis2^"I" b2^"IV" |       % c. 2
  a2^"V7" fis2^"I" |       % c. 3   CAI
  % A2 (Todo vuelve a su reposo, / todo encuentra su canción): cadena 10–7 por quintas
  fis2^"I" fis2^"IV7" |    % c. 4
  e2^"vii°" e2^"iii7" |    % c. 5
  d2^"vi" b,2^"V/V" |      % c. 6
  a,2^"V" a2^"V7" |        % c. 7   CAP en la; empieza B
  % B1 (Pero el alma, aún desvelada, / busca lejos tu fulgor): Monte cromático
  c'2^"V65/IV" b2^"IV" |   % c. 8
  d'2^"V65/V" cis'2^"V" |  % c. 9
  e'2^"V65/vi" d'2^"vi" |  % c. 10  clímax
  b2^"ii6" ais2^"V7/vi" |  % c. 11
  b2^"vi" a2^"V65/ii" |    % c. 12  CAP en si menor
  % B2 (ve la noche, teme el frío, / y te llama, mi Señor): Fonte y semicadencia
  g2^"ii" g2^"V65" |       % c. 13
  fis2^"I" fis2^"V42/IV" | % c. 14
  g2^"IV6" b2^"ii65" |     % c. 15
  fis2^"V (6)" e2^"(5)" |  % c. 16  SC 6–5; licencia: 5.as mi/la → la/re con la respiración del chelo entre ambas
  % A3 (Cae la tarde… / duerme el mundo… y duermo yo)
  a2 g2 |                  % c. 17
  fis2 b2 |                % c. 18
  cis'2^"V7" d'2^"vi (rota)" | % c. 19  la sensible sube a la 3.ª de vi
  c'2^"V7/IV" b2^"IV" |    % c. 20
  b2^"V65/V" e2^"V7" |     % c. 21
  d1^"I" \bar "|." |       % c. 22
}

bajo = \fixed c {
  \clef bass \global
  d2 cis2 |      % c. 1
  d2 g,2 |       % c. 2
  a,2 d2 |       % c. 3
  d2 g,2 |       % c. 4
  cis2 fis,2 |   % c. 5
  b,2 e2 |       % c. 6
  a,2 a,2 |      % c. 7
  fis,2 g,2 |    % c. 8
  gis,2 a,2 |    % c. 9
  ais,2 b,2 |    % c. 10
  g,2 fis,2 |    % c. 11
  b,,2 dis2 |    % c. 12
  e2 cis2 |      % c. 13
  d2 c2 |        % c. 14
  b,2 g,2 |      % c. 15
  a,1 |          % c. 16
  d2 cis2 |      % c. 17
  d2 g,2 |       % c. 18
  a,2 b,2 |      % c. 19
  d2 g,2 |       % c. 20
  gis,2 a,2 |    % c. 21
  d,1 |          % c. 22
}

\score {
  <<
    \new Staff = "esqueleto" \with { midiInstrument = "cello" } \esqueleto
    \new Staff = "bajo" \with { midiInstrument = "acoustic grand" } \bajo
  >>
  \layout { }
  \midi { \tempo 4 = 76 }
}
