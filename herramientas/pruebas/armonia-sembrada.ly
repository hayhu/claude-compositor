\version "2.24.4"
\include "compositor.ly"

% Errores sembrados para las comprobaciones musicales de H5 (plan: armonia-sembrada.toml).
%   c. 1→2  la sensible Si4 (voz superior) baja a Sol4
%   c. 3    5.as paralelas voz superior–bajo: Do5/Fa2 → Re5/Sol2
%   c. 4    la 7.ª Fa5 del V7 (voz superior) sube a Sol5
%   c. 5    sensible duplicada: Si2 (m.i.) y Si4 (m.d.)
%   c. 6    apoyatura Fa5→Mi5 mientras el Mi3 de la m.i. ya da la resolución
%   c. 7    el plan pide ii6 (bajo Fa) y suena Re en el bajo, sin la 3.ª (Fa)

global = { \key c \major \time 4/4 }

pianoDer = \fixed c' {
  \clef treble \global
  <e g c'>2 <d g b>2 |                        % c. 1  I V
  <c e g>1 |                                  % c. 2  I
  <f a c'>2 <g b d'>2 |                       % c. 3  IV V
  <g b f'>2 <c' e' g'>2 |                     % c. 4  V7 I
  <b d' g'>2 <c' e' g'>2 |                    % c. 5  V I
  << { f'4 e'2. } \\ { <g c'>1 } >> |         % c. 6  I (apoyatura)
  <a d'>1 |                                   % c. 7  ii6 (mal)
  <c' e' g'>1 |                               % c. 8  I
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 g,2 |                                    % c. 1
  c1 |                                        % c. 2
  f,2 g,2 |                                   % c. 3
  g,2 c2 |                                    % c. 4
  <g, b,>2 <c, c>2 |                          % c. 5
  <c e>1 |                                    % c. 6
  d,1 |                                       % c. 7
  <c, c>1 |                                   % c. 8
}

\score {
  \new PianoStaff <<
    \new Staff = "piano-der" \pianoDer
    \new Staff = "piano-izq" \pianoIzq
  >>
  \layout { }
}
