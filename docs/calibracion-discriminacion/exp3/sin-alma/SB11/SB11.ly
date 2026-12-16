\version "2.24.4"
\include "compositor.ly"

\header {
  title = "SB11"
}

\paper { #(set-paper-size "a4") }

global = {
  \key bes \major
  \time 12/8
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Andante" 4. = 50
  \mark \default
  s1.*4 |                         % c. 1   A1 (c. 1–4)
  \mark \default
  s1.*4 |                         % c. 5   A2 (c. 5–8)
  \mark \default
  s1.*4 |                         % c. 9   A3 (c. 9–12)
  \mark \default
  s1.*6 |                         % c. 13  A4 (c. 13–18)
  \mark \default
  s1.*4 |                         % c. 19  Codetta (c. 19–22)
  \bar "|."
}

% --- Mano derecha -------------------------------------------------------------
pianoDerA = \fixed c' {
  f4.(^\markup \italic "cantabile" d'8. es'16 d'8 des'4. c'4 bes8 |   % c. 1
  f'4. es'8 d' c' d'4.) r4. |                                          % c. 2
  bes4.( f'8. g'16 f'8 es'4 d'8 c'4 es'8 |                             % c. 3
  d'4. es'8. d'16 c'8 d'4.) r4. |                                      % c. 4
}

pianoDerAb = \fixed c' {
  bes8( c' d' es'4 d'8 cis'4. d'8 e' g' |                                % c. 5
  f'4 g'8 a'4. as'4. g'8 f' as') |                                 % c. 6
  g'4.( f'8 e' f' d'2 c'8 bes |                                      % c. 7
  a4.) r8 c''8.->( f'16) r8 f8.->( d16) r8 es'8.->( c'16) |            % c. 8
}

pianoDerAc = \fixed c' {
  << { f4.( d'8. es'16 d'8 des'4. c'4 bes8) } \\ { r4. bes2. g4. } >> |   % c. 9
  << { f'4.( es'8 d' c' d'4.) r4. } \\ { bes2.~ bes4. r4. } >> |         % c. 10
  bes4.( f'8. g'16 f'8 es'4 d'8 c'4 es'8 |                             % c. 11
  d'4. es'8. d'16 c'8 d'4.) r4 f8 |                                    % c. 12
}

pianoDerAd = \fixed c' {
  bes4.( g'8. as'16 g'8 d'4 es'8 f'4 e'8 |                                 % c. 13
  g'4. bes'8. a'16 g' a' g'4. f'4 c'8) |                                    % c. 14
  d'4( es'8 g'4. es'4 d'8 c'4 es'8 |                                    % c. 15
  des'2.~ des'8 c' bes c'4.) |                                         % c. 16
  f'4( d'8 c'4 es'8 d'4. es'8. d'16 c' a |                           % c. 17
  bes4.) <bes, d>8-. <c es>-. <bes, d>-. <a, c>-. <bes, d>-. <b, d>-. <c es>-. <b, d>-. <bes, d>-. |   % c. 18
}

pianoDerCodetta = \fixed c' {
  <<
    { f1. | f1. | f1. | }                                              % c. 19
    \\
    { <a, c>8-. <c es>-. <a, c>-. <bes, des>-. <a, c>-. <c es>-. <cis e>-. <c es>-. <a, c es>-. <gis, b,>-. <a, c>-. <a, c>-. |   % c. 19
      <bes, d>8-. <bes, es>-. <bes, d>-. <b, d>-. <c es>-. <cis e>-. <bes, d>-. <a, c>-. <bes, d>-. <c es>-. <bes, d>-. <a, c>-. |   % c. 20
      <a, c>8-. <a, es>-. <a, c>-. <c es>-. <b, d>-. <c es>-. <a, c>-. <gis, b,>-. <a, c>-. <a, es>-. <gis, b,>-. <a, c>-. |   % c. 21
    }
  >>
  <d f bes>8-.-> r r <bes, d f>8-.-> r r r4. <bes, d f bes>4.\fermata |   % c. 22
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerAb \pianoDerAc \pianoDerAd \pianoDerCodetta }

% --- Mano izquierda -----------------------------------------------------------
pianoIzqA = \fixed c {
  bes,,8 f, d f bes f g,,8 bes, e g bes g |                            % c. 1
  bes,,8 f, d f bes f f,,8 f, d f bes f |                              % c. 2
  bes,,8 f, d f bes f ges,,8 es, c es a es |                           % c. 3
  bes,,8 f, d f bes f f,,8 f, d f bes f |                              % c. 4
}

pianoIzqAb = \fixed c {
  bes,,8 f, d f bes f a,,8 e, a, e g e |                               % c. 5
  d,8 a, d f a f b,,8 f, d f d' f |                                    % c. 6
  c,8 g, e g bes g c,8 bes, e g c' g |                                 % c. 7
  f,8 c f es,8 a c' d,8 f bes c,8 es a |                               % c. 8
}

pianoIzqAc = \fixed c {
  bes,,8 f, d f bes f g,8 bes, e g bes g |                             % c. 9
  bes,,8 f, d f bes f f,8 bes, d f bes d' |                            % c. 10
  bes,,8 f, d f bes f ges,8 c es a es c |                              % c. 11
  bes,,8 f, d f bes f f,8 bes, d f bes f |                             % c. 12
}

pianoIzqAd = \fixed c {
  g,8 bes, es g bes g f,8 bes, d f bes f |                             % c. 13
  e,8 c bes e,8 g c' e,8 c bes es,8 a c' |                                   % c. 14
  d,8 f bes es,8 g c' f,8 f bes f,8 c a |                              % c. 15
  e,8 g bes e,8 bes, g e,8 g bes es,8 ges a |                         % c. 16
  << { r8 f bes r8 g c' r8 d bes r8 c es } \\ { d,4. es, f, f, } >> |  % c. 17
  <bes,, f,>4. q8-. r q-. q-. r q-. q-. r q-. |       % c. 18
}

pianoIzqCodetta = \fixed c {
  <bes,, f,>8-. r q-. q-. r q-. <bes,, f, bes,>8-. r q-. <bes,, f,>8-. r q-. |   % c. 19
  <bes,, f,>8-. r q-. <bes,, f, bes,>8-. r q-. <bes,, f,>8-. r q-. q-. r q-. |   % c. 20
  <bes,, f,>8-. r q-. q-. r q-. <bes,, f, bes,>8-. r q-. <bes,, f,>8-. r q-. |   % c. 21
  <bes,, f,>8-. r r q-. r r r4. <bes,, f, bes,>4.\fermata |                 % c. 22
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAb \pianoIzqAc \pianoIzqAd \pianoIzqCodetta }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s1.\p | s1. | s1. | s1. |                                 % c. 1–4
  s1.\< | s1.\mf | s1.\> | s4.\p s4.\pp s2. |               % c. 5–8
  s1.\mf | s1. | s1. | s2.\> s2.\mp |                       % c. 9–12
  s1.\< | s4. s4.\f s2. | s4.\> s4. s4.\mp\< s4. |          % c. 13–15
  s2.\sf\> s2. | s4.\mf s4. s4.\> s4. | s4.\p s4.\pp s2. |  % c. 16–18
  s4.\< s4. s4.\> s4.\! | s2.\< s4.\mp\> s4. |              % c. 19–20
  s2. s2.\pp | s1.\p |                                      % c. 21–22
}

% --- Pedal (debajo de la mano izquierda) --------------------------------------
pianoPedal = {
  s2.\sustainOn s2.\sustainOff\sustainOn |                                    % c. 1
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 2
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 3
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 4
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 5
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 6
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 7
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |   % c. 8
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 9
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 10
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 11
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 12
  s2.\sustainOff\sustainOn s2.\sustainOff\sustainOn |                         % c. 13
  s2.\sustainOff\sustainOn s4. s4.\sustainOff\sustainOn |                     % c. 14
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |   % c. 15
  s2.\sustainOff\sustainOn s4. s4.\sustainOff\sustainOn |                     % c. 16
  s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn s4.\sustainOff\sustainOn |   % c. 17
  s4.\sustainOff\sustainOn s4.\sustainOff s2. |                               % c. 18
  s1. | s1. | s1. |                                                           % c. 19–21
  s4. s4. s4. s4.\sustainOn |                                                 % c. 22
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = \new PianoStaff = "piano" \with {
  instrumentName = "Piano"
} <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer >>
  \new Dynamics = "piano-din" \pianoDin
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  \new Dynamics = "piano-pedal" \pianoPedal
>>

% En el audio, las dinámicas y el pedal se aplican a las dos manos.
audio = <<
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \marcas \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
