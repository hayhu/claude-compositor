\version "2.24.4"
\include "compositor.ly"

% Repetición con notas de paso (plan: repeticion-con-paso.toml; 16 compases, ♩ = 60, lento): control de
% [repetición rearmonizada]. La frase de repeticion-rearmonizada.ly suena cuatro veces con el mismo bajo y la
% misma armonía (I – V – I – I); solo cambian las notas de paso a contratiempo:
%   c. 1–4    la m.d. con bordaduras superiores en corchea (Fa sobre Do, La sobre Sol);
%   c. 5–8    la m.d. con notas de paso inferiores (Re sobre Do, Mi sobre Sol);
%   c. 9–12   la m.d. mezcla las dos (Re en la 1.ª mitad, Fa en la 2.ª) y el bajo lleva notas de paso en corchea
%             (Si1, La1, Re3);
%   c. 13–16  literal de c. 1–4.
% Antes del 16-12-2026 (clases de altura por unidad estructural) daba [repetición rearmonizada] (2 de 3 pasajes, c. 5–7 y 9–11);
% con el bajo y las notas de acorde por pulso no debe darlo (docs/investigacion/fricciones-analizador.md).

global = { \key c \major \time 4/4 }

violin = \fixed c {
  \clef treble \global
  \tempo "Adagio" 4 = 60 e''4 d''4 c''2 |                   % c. 1
  d''4 e''4 f''4 d''4 |                                     % c. 2
  e''4 g''4 f''4 d''4 |                                     % c. 3
  c''1 |                                                    % c. 4
  e''4 d''4 c''2 |                                          % c. 5
  d''4 e''4 f''4 d''4 |                                     % c. 6
  e''4 g''4 f''4 d''4 |                                     % c. 7
  c''1 |                                                    % c. 8
  e''4 d''4 c''2 |                                          % c. 9
  d''4 e''4 f''4 d''4 |                                     % c. 10
  e''4 g''4 f''4 d''4 |                                     % c. 11
  c''1 |                                                    % c. 12
  e''4 d''4 c''2 |                                          % c. 13
  d''4 e''4 f''4 d''4 |                                     % c. 14
  e''4 g''4 f''4 d''4 |                                     % c. 15
  c''1 |                                                    % c. 16
  \bar "|."
}

pianoDer = \fixed c {
  \clef treble \global
  <g c' e'>4 <g c'>8 f'8 <g c' e'>4 <g c'>8 f'8 |          % c. 1
  <b d' g'>4 <b d'>8 a'8 <b d' g'>4 <b d'>8 a'8 |          % c. 2
  <g c' e'>4 <g c'>8 f'8 <g c' e'>4 <g c'>8 f'8 |          % c. 3
  <g c' e'>1 |                                              % c. 4
  <g c' e'>4 <g c'>8 d'8 <g c' e'>4 <g c'>8 d'8 |          % c. 5
  <b d' g'>4 <b d'>8 e'8 <b d' g'>4 <b d'>8 e'8 |          % c. 6
  <g c' e'>4 <g c'>8 d'8 <g c' e'>4 <g c'>8 d'8 |          % c. 7
  <g c' e'>1 |                                              % c. 8
  <g c' e'>4 <g c'>8 d'8 <g c' e'>4 <g c'>8 f'8 |          % c. 9
  <b d' g'>4 <b d'>8 e'8 <b d' g'>4 <b d'>8 a'8 |          % c. 10
  <g c' e'>4 <g c'>8 d'8 <g c' e'>4 <g c'>8 f'8 |          % c. 11
  <g c' e'>1 |                                              % c. 12
  <g c' e'>4 <g c'>8 f'8 <g c' e'>4 <g c'>8 f'8 |          % c. 13
  <b d' g'>4 <b d'>8 a'8 <b d' g'>4 <b d'>8 a'8 |          % c. 14
  <g c' e'>4 <g c'>8 f'8 <g c' e'>4 <g c'>8 f'8 |          % c. 15
  <g c' e'>1 |                                              % c. 16
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  c2 g,2 |                                                  % c. 1
  g,2 b,2 |                                                 % c. 2
  c2 e2 |                                                   % c. 3
  c2 g,2 |                                                  % c. 4
  c2 g,2 |                                                  % c. 5
  g,2 b,2 |                                                 % c. 6
  c2 e2 |                                                   % c. 7
  c2 g,2 |                                                  % c. 8
  c4. b,8 g,2 |                                             % c. 9
  g,4. a,8 b,2 |                                            % c. 10
  c4. d8 e2 |                                               % c. 11
  c2 g,2 |                                                  % c. 12
  c2 g,2 |                                                  % c. 13
  g,2 b,2 |                                                 % c. 14
  c2 e2 |                                                   % c. 15
  c2 g,2 |                                                  % c. 16
  \bar "|."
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
  \midi { }
}
