\version "2.24.4"
\include "compositor.ly"

% Defectos de oficio sembrados (H9, plan: oficio-sembrado.toml).
%   c. 1–16   la m.d. repite la misma figura (corcheas en acorde repetido) 16 compases: [acompañamiento]
%   c. 1–16   el bajo, en blancas, el mismo ritmo 16 compases; todo en fundamental:  [bajo]
%   c. 9–12   el bajo calca nota a nota el de c. 1–4 bajo otra melodía:              [regreso]
%   c. 5      la 7.ª Fa del V7 en el violín (Fa5) y en la m.d. (Fa4):                [duplicación]
%   c. 6      V7 sin la 7.ª:                                                          [armonía]
%   c. 13–16  el violín por debajo de la m.d.:                                        [registro relativo]
%   c. 1–8    melodía de arpegio (3.as):                                              [melodía]
%   c. 18     la cima (Sol6) es una corchea de paso, y el ff está en el c. 10:        [clímax]

global = { \key c \major \time 4/4 }

violin = \fixed c' {
  \clef treble \global
  c'4\mf e'4 f'4 a'4 |                        % c. 1  I IV
  g'4 b4 c'4 e'4 |                            % c. 2  V I
  a4 c'4 a'4 f'4 |                            % c. 3  vi IV
  d'4 b4 c'2 |                                % c. 4  V I
  f'2 e'2 |                                   % c. 5  V7 I (7.ª duplicada)
  d'2 c'2 |                                   % c. 6  V7 I (sin 7.ª)
  c'4 a4 b4 d'4 |                             % c. 7  IV V
  c'1 |                                       % c. 8  I
  e'2 g'2 |                                   % c. 9  I IV (otra melodía, mismo bajo)
  d'2\ff e'2 |                                % c. 10 V I
  e'2 f'2 |                                   % c. 11 vi IV
  d'2 c'2 |                                   % c. 12 V I
  c4\mf e4 f4 a4 |                            % c. 13 I IV (violín por debajo de la m.d.)
  d4 b,4 c2 |                                 % c. 14 V I
  c4 e4 d4 f4 |                               % c. 15 vi ii
  d4 b,4 c2 |                                 % c. 16 V I
  c''2\f a'2 |                                % c. 17 I IV
  d''4 g''8 f''8 e''2 |                       % c. 18 V I (cima de paso)
  a'2 b'2 |                                   % c. 19 IV V
  c''1 |                                      % c. 20 I
}

pianoDer = \fixed c' {
  \clef treble \global
  <e g>8 q q q <f a>8 q q q |                 % c. 1
  <b, d>8 q q q <e g>8 q q q |                % c. 2
  <c e>8 q q q <f a>8 q q q |                 % c. 3
  <b, d>8 q q q <e g>8 q q q |                % c. 4
  <b, f>8 q q q <e g>8 q q q |                % c. 5
  <b, d>8 q q q <e g>8 q q q |                % c. 6
  <f a>8 q q q <b, d>8 q q q |                % c. 7
  <e g>8 q q q <e g>8 q q q |                 % c. 8
  <e g>8 q q q <f a>8 q q q |                 % c. 9
  <b, d>8 q q q <e g>8 q q q |                % c. 10
  <c e>8 q q q <f a>8 q q q |                 % c. 11
  <b, d>8 q q q <e g>8 q q q |                % c. 12
  <e g>8 q q q <f a>8 q q q |                 % c. 13
  <b, d>8 q q q <e g>8 q q q |                % c. 14
  <c e>8 q q q <d f>8 q q q |                 % c. 15
  <b, d>8 q q q <e g>8 q q q |                % c. 16
  <e g>2 <f a>2 |                             % c. 17
  <b, d>2 <e g>2 |                            % c. 18
  <f a>2 <b, d>2 |                            % c. 19
  <e g>1 |                                    % c. 20
}

pianoIzq = \fixed c {
  \clef bass \global
  <c, c>2 <f, f>2 |                           % c. 1
  <g, g>2 <c, c>2 |                           % c. 2
  <a, a>2 <f, f>2 |                           % c. 3
  <g, g>2 <c, c>2 |                           % c. 4
  <g, g>2 <c, c>2 |                           % c. 5
  <g, g>2 <c, c>2 |                           % c. 6
  <f, f>2 <g, g>2 |                           % c. 7
  <c, c>2 <c, c>2 |                           % c. 8
  <c, c>2 <f, f>2 |                           % c. 9
  <g, g>2 <c, c>2 |                           % c. 10
  <a, a>2 <f, f>2 |                           % c. 11
  <g, g>2 <c, c>2 |                           % c. 12
  <c, c>2 <f, f>2 |                           % c. 13
  <g, g>2 <c, c>2 |                           % c. 14
  <a, a>2 <d, d>2 |                           % c. 15
  <g, g>2 <c, c>2 |                           % c. 16
  c2 f,2 |                                    % c. 17
  g,2 c2 |                                    % c. 18
  f,2 g,2 |                                   % c. 19
  c1 |                                        % c. 20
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
