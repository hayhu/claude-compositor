\version "2.24.4"
\include "compositor.ly"

% Defectos globales sembrados (plan: global-sembrado.toml; ♩ = 60, 24 compases, 1,6 min).
%   [cima reservada]  la cima del clímax (Do6, c. 20) ya suena o se roza (Si5) sin el tema en los c. 12,
%                     13, 14 y 16 (B). En los c. 2 y 6 suena con el tema (A): eso no cuenta.
%   [fórmulas]        10 fórmulas en 1,6 min: Cad64 en los c. 3, 7, 11, 15 y 23; Alberti en la m.d.
%                     de los c. 1–8 (2 episodios); 7.ª disminuida en trémolo sobre el pedal de Do
%                     (c. 18); 6.ª alemana → V (c. 21–22); secuencia de 3 eslabones (c. 9–11).
%   [línea larga]     las frases de los c. 1–4, 5–8, 9–12 y 13–16 van en corcheas hasta la cadencia
%                     (sin cambio de figura; la de los c. 9–12, además, con la secuencia). Las de
%                     los c. 17–20 y 21–24 cambian de blancas a negras: no cuentan.

global = { \key c \major \time 4/4 }

violin = \fixed c' {
  \clef treble \global
  e'8\p d' c' d' e' f' g' e' |                % c. 1
  a'8 b' c'' b' a' g' f' a' |                 % c. 2
  g'8 e' c' e' d' f' g' b |                   % c. 3
  c'1 |                                       % c. 4
  e'8 d' c' d' e' f' g' e' |                  % c. 5
  a'8 b' c'' b' a' g' f' a' |                 % c. 6
  g'8 e' c' e' d' f' g' b |                   % c. 7
  c'1 |                                       % c. 8
  a8\mf b cis' a e' cis' b a |                % c. 9
  b8 cis' dis' b fis' dis' cis' b |           % c. 10
  cis'8 dis' eis' cis' gis' eis' dis' cis' |  % c. 11
  c''1 |                                      % c. 12
  c''8 b' a' g' f' e' d' c' |                 % c. 13
  b'8 a' g' f' e' d' c' b |                   % c. 14
  g'8 e' c' e' d' f' g' b |                   % c. 15
  c''1 |                                      % c. 16
  e'2\f g'2 |                                 % c. 17
  a'2 aes'2 |                                 % c. 18
  g'4 a' g' f' |                              % c. 19
  c''2\ff g'2 |                               % c. 20
  fis'2\f ees'2 |                             % c. 21
  g'4 f' e' d' |                              % c. 22
  e'2 d'2 |                                   % c. 23
  c'1 |                                       % c. 24
}

pianoDer = \fixed c' {
  \clef treble \global
  c8 g e g c g e g |                          % c. 1
  c8 a f a c a f a |                          % c. 2
  e8 c' g c' d b f b |                        % c. 3
  c8 g e g c g e g |                          % c. 4
  c8 g e g c g e g |                          % c. 5
  c8 a f a c a f a |                          % c. 6
  e8 c' g c' d b f b |                        % c. 7
  c8 g e g c g e g |                          % c. 8
  <c e a>1 |                                  % c. 9
  <d f a>1 |                                  % c. 10
  <e g c'>2 <d f b>2 |                        % c. 11
  <e g c'>1 |                                 % c. 12
  <c f a>1 |                                  % c. 13
  <d f a>1 |                                  % c. 14
  <e g c'>2 <d f b>2 |                        % c. 15
  <e g c'>1 |                                 % c. 16
  <e g c'>1 |                                 % c. 17
  <b d'>16 <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> <b d'> <f' aes'> |  % c. 18
  <d f b>1 |                                  % c. 19
  <e g c'>1 |                                 % c. 20
  <c' ees' fis'>1 |                           % c. 21
  <b d' g'>1 |                                % c. 22
  <c' e'>2 <b d' f'>2 |                       % c. 23
  <c' e' g'>1 |                               % c. 24
}

pianoIzq = \fixed c {
  \clef bass \global
  c1 |                                        % c. 1
  f,1 |                                       % c. 2
  g,1 |                                       % c. 3
  c1 |                                        % c. 4
  c1 |                                        % c. 5
  f,1 |                                       % c. 6
  g,1 |                                       % c. 7
  c1 |                                        % c. 8
  a,1 |                                       % c. 9
  d1 |                                        % c. 10
  g,1 |                                       % c. 11
  c1 |                                        % c. 12
  f,1 |                                       % c. 13
  d1 |                                        % c. 14
  g,1 |                                       % c. 15
  c1 |                                        % c. 16
  c1~ |                                       % c. 17
  c1~ |                                       % c. 18
  c1 |                                        % c. 19
  c1 |                                        % c. 20
  aes,1 |                                     % c. 21
  g,1 |                                       % c. 22
  g,1 |                                       % c. 23
  c1 |                                        % c. 24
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
