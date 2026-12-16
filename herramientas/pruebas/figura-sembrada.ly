\version "2.24.4"
\include "compositor.ly"

% Prueba de la figura (16-12-2026): nota ajena corta que va por grado a una nota del acorde en
% su pulso (paso o bordadura, acentuada o no) no cuenta en [armonía] «notas ajenas en el 1.er tiempo».
% Plan (figura-sembrada.toml): I en todos los compases.
% c. 1: Re5 y Si4 en corcheas que van por grado a Do5 en el mismo pulso: figura, sin aviso.
% c. 2: Re5 y Si4 de un pulso entero: ajenas, aviso.
% c. 3: Re5 y Si4 en corcheas que saltan (a Sol4): ajenas, aviso.

global = {
  \key c \major
  \time 2/4
}

marcas = {
  \tempo "Allegro" 4 = 132
  s2*4
  \bar "|."
}

violin = \fixed c' { \global
  d'8\mf c'8 e'4 |                % c. 1
  d'4 e'4 |                       % c. 2
  d'8 g8 e'4 |                    % c. 3
  c'2 |                           % c. 4
}

pianoDer = \fixed c' { \clef treble \global
  b8 c'8 g4 |                     % c. 1
  b4 g4 |                         % c. 2
  b8 g8 g4 |                      % c. 3
  <e g>2 |                        % c. 4
}

pianoIzq = \fixed c { \clef bass \global
  c2 |                            % c. 1
  c2 |                            % c. 2
  c2 |                            % c. 3
  c2 |                            % c. 4
}

pianoDin = { s2\mf | s2*3 }

partitura = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff = "piano" <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>

\score { \partitura \layout { } }
\score { \partitura \midi { } }
