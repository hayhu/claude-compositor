\version "2.24.4"
% Pieza F1. La melodía (pentagrama «melodia») ya está escrita: NO la cambies.
% Escribe el acompañamiento en los demás pentagramas, un compás por línea, terminando cada uno en «|  % c. N».
% No cambies los nombres de los pentagramas, la tonalidad, el compás ni la anacrusa.

global = {
  \key f \major
  \time 3/2
}

melodia = \fixed c' {
  \clef treble \global \tempo "Largo" 4 = 46
  d'4 e'4 f'4 g'4 a'4 bes'4 |  % c. 1
  cis'2 d'2~ d'8 d'8 e'8 f'8 |  % c. 2
  g'8 g'8 a'8 bes'8 bes'8 bes'8 a'8 g'8 g'8 g'8 f'8 e'8 |  % c. 3
  e'8 f'8 a'8 f'8 d'2 a'8 fis'8 g'8 a'8 |  % c. 4
  c'4 d'8 ees'8 ees'4 d'8 cis'8 d'8 d8 d'8 c'8 |  % c. 5
  bes1 a2 |  % c. 6
  d'8 cis'8 d'8 f'8 e'8 f'8 g'8 f'8 e'8 d'8 cis'8 d'8 |  % c. 7
  cis'1. |  % c. 8
  \bar "|."
}

% Plan armónico (re menor; ritmo armónico en blancas, en negras en c. 1):
% cifrado c. 1: i – V6 – i – iv6 – i6 – iv (negras, bajo en contrario a la escala)
% cifrado c. 2: V | i | VI            (cadencia perfecta en c. 2, 1.ª–2.ª blanca)
% cifrado c. 3: iv | iv6 | V7/III
% cifrado c. 4: III | VI | V7/iv
% cifrado c. 5: (sol m) iv6/5 | iiø6/5 | V7   (rota: Re7 → Dom7/Mib)
% cifrado c. 6: iv | iiø7 | V4/3      (re m)
% cifrado c. 7: i | VII | iiø4/3
% cifrado c. 8: V                     (semicadencia frigia, bajo Sib–La)

pianoDer = \fixed c' {
  \clef treble \global
  % cifrado: i V6 i iv6 i6 iv
  <f a>4 <e a>4 <f a>4 <d g>4 <d f>4 <d g>4 |  % c. 1
  % cifrado: V | i | VI
  <e a>2 <f a>2 <d f>2 |  % c. 2
  % cifrado: iv | iv6 | V7/III
  <d g bes>2 <d g>2 <e g bes>2 |  % c. 3
  % cifrado: III | VI | V7/iv
  <c f a>2 <d f bes>2 <fis a c'>2 |  % c. 4
  % cifrado: (sol m) iv6/5 | iiø6/5 | V7
  <g bes>2 <ees g a>2 <fis a c'>2 |  % c. 5
  % cifrado: iv | iiø7 | V4/3
  <d g>1 <cis e g>2 |  % c. 6
  % cifrado: i | VII | iiø4/3
  <f a>2 <e g>2 <e g>2 |  % c. 7
  % cifrado: V
  <e a>1. |  % c. 8
  \bar "|."
}

pianoIzq = \fixed c {
  \clef bass \global
  % cifrado: i V6 i iv6 i6 iv
  d4 cis4 d4 bes,4 f,4 g,4 |  % c. 1
  % cifrado: V | i | VI
  a,2 d2 bes,2 |  % c. 2
  % cifrado: iv | iv6 | V7/III
  g,2 bes,2 c2 |  % c. 3
  % cifrado: III | VI | V7/iv
  f,2 bes,2 d,2 |  % c. 4
  % cifrado: (sol m) iv6/5 | iiø6/5 | V7
  ees,2 c,2 d,2 |  % c. 5
  % cifrado: iv | iiø7 | V4/3
  g,2 e1 |  % c. 6
  % cifrado: i | VII | iiø4/3
  d2 c2 bes,2 |  % c. 7
  % cifrado: V
  a,1. |  % c. 8
  \bar "|."
}

\score {
  <<
    \new Staff = "melodia" \with { midiInstrument = "violin" } \melodia
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
