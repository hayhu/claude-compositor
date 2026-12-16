\version "2.24.4"
\include "compositor.ly"

% Defectos de oficio sembrados, tanda 2 (H9; plan: oficio-sembrado-2.toml).
%   c. 1      5.as paralelas Do4/Sol4 → Re4/La4 en la m.d. (Do4, voz interior):     [paralelas]
%   c. 2      la 7.ª Fa4 (voz interior de la m.d.) sube a Sol4:                     [séptima]
%   c. 3–6    el mismo compás de melodía transportado un tono, 4 veces:             [escalera]
%   c. 7–11   napolitana, sexta aumentada, ♭VI y 7.ª disminuida en 8 compases:      [catálogo]
%   c. 4–16   cadencia perfecta cada 4 compases:                                     [forma]
%   c. 16     el bajo baja a Do1:                                                    [registro]

global = { \key c \major \time 4/4 }

violin = \fixed c' {
  \clef treble \global
  e'1\p |                                     % c. 1
  d'2 c'2 |                                   % c. 2
  c'4 d'4 e'4 c'4 |                           % c. 3
  d'4 e'4 fis'4 d'4 |                         % c. 4
  e'4 fis'4 gis'4 e'4 |                       % c. 5
  fis'4 gis'4 ais'4 fis'4 |                   % c. 6
  f'1 |                                       % c. 7
  c'1 |                                       % c. 8
  c'1 |                                       % c. 9
  ees'1 |                                     % c. 10
  f'1 |                                       % c. 11
  e'1 |                                       % c. 12
  g'1 |                                       % c. 13
  a'1 |                                       % c. 14
  g'1 |                                       % c. 15
  c'1 |                                       % c. 16
}

pianoDer = \fixed c' {
  \clef treble \global
  <c g>2 <d a>2 |                             % c. 1
  <f b>2 <g c'>2 |                            % c. 2
  <e g>1 |                                    % c. 3
  <fis a>1 |                                  % c. 4
  <gis b>1 |                                  % c. 5
  <ais cis'>1 |                               % c. 6
  <des aes>1 |                                % c. 7
  <e g>1 |                                    % c. 8
  <c fis>1 |                                  % c. 9
  <c ees>1 |                                  % c. 10
  <d f aes>1 |                                % c. 11
  <e g>1 |                                    % c. 12
  <e g>1 |                                    % c. 13
  <f a>1 |                                    % c. 14
  <b, d f>1 |                                 % c. 15
  <e g>1 |                                    % c. 16
}

pianoIzq = \fixed c {
  \clef bass \global
  c1 |                                        % c. 1
  g,2 c2 |                                    % c. 2
  c1 |                                        % c. 3
  d1 |                                        % c. 4
  e1 |                                        % c. 5
  fis1 |                                      % c. 6
  f,1 |                                       % c. 7
  c1 |                                        % c. 8
  aes,1 |                                     % c. 9
  aes,1 |                                     % c. 10
  b,1 |                                       % c. 11
  c1 |                                        % c. 12
  c1 |                                        % c. 13
  f,1 |                                       % c. 14
  g,1 |                                       % c. 15
  c,,1 |                                      % c. 16
}

\score {
  <<
    \new Staff = "violin" \with { midiInstrument = "violin" } \violin
    \new PianoStaff <<
      \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
      \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    >>
  >>
  \layout { }
}
