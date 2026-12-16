\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Largo en do menor · violonchelo y piano (H8: composición desde modelo, Vivaldi)
% Plan: plan.toml · Modelo: references/modelos/largo-vivaldi.md · Lecciones: references/autenticidad.md
% El piano hace de «tutti» (cuerda en corcheas, tamburo) y de continuo; el chelo es el solista.
% ============================================================================

\header {
  title = "Largo en do menor"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key c \minor
  \time 4/4
}

% --- Marcas: tempo y agógica ---------------------------------------------------
marcas = {
  \tempo "Largo" 4 = 42
  s1 | s1 |                                                     % c. 1–2    ritornello
  s1 | s1 |                                                     % c. 3–4    solo
  s1 | s1 |                                                     % c. 5–6    Fortspinnung
  s1 |                                                              % c. 7
  s1 | s1 |                                                         % c. 8–9    eco
  s1 | s1 | s1 |                                                % c. 10–12
  s2^\markup \italic "adagio" \tempoOculto 32 s2 |                  % c. 13     cadenza
  s1 |                                                              % c. 14
  \tempoOculto 42 s1 |                                          % c. 15     ritornello (a tempo)
  s2^\markup \italic "rit." \tempoOculto 33 s2 | % c. 16
  \tempoOculto 26 s1 |                                          % c. 17
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
% «Llora la noche en la torre, / nadie responde a mi voz; /
%  cruza el río la barca / sin remero y sin farol. (eco) / Sube el agua, sube el llanto…»
celloA = \fixed c {
  R1 | R1 |                                                        % c. 1–2  ritornello (piano)
  g4\p^\markup \italic "espressivo" aes16( g8.) f16( ees8.) d8 r16 g16 |   % c. 3
  f4 g16( f8.) ees16( ees'8.) d'16( c') r16 g16 |                   % c. 4   la 7.ª tenida sobre V
  c'16(\< aes f aes) ees'8.( d'16) d'16( bes f bes) aes8.( g16) |  % c. 5   Fortspinnung
  g16( ees bes ees) bes8.( aes16) aes16( ees c ees) c'8.( bes16)\! |% c. 6
  f'16(\mf c' aes c') f'( c' aes c') aes8 g16( f) d8.( ees16) |    % c. 7   bariolage; cadencia
}

celloB = \fixed c {
  ees8\f g16( bes) ees'8.( d'16) d'16( bes aes f) aes16( f8.) |    % c. 8   eco: f
  ees8\p g16( bes) ees'8.( d'16) c'16( bes g bes) g8.( f16) |        % c. 9   … p, y se tuerce
  \clef tenor c'4 des'16( c'8.) bes16( aes8.) f8 r16 ees'16~ |      % c. 10
  ees'4~\< ees'16( d' c' d') f'4~ f'16( ees' d' ees') |            % c. 11  peldaños sobre el pedal
  g'4~ g'16( f' ees' f') aes'4~ aes'16( g' f' g')\! |              % c. 12
  bes'4\f aes'4-- f'16(^\markup \italic "a piacere" des' c' aes) f16( d b, d) |% c. 13
  \clef bass d8.(\> ees16) d8.\trill( c16) c2\p |                   % c. 14
}

celloC = \fixed c {
  g4 aes16( g8.) f16( ees8.) d4 |                                   % c. 15
  c4\p aes16( c'8.) d2 |                                            % c. 16  cadencia frigia
  c1\fermata |                                                     % c. 17  tercera de picardía (en el piano)
}

cello = { \clef bass \global \celloA \celloB \celloC }

% --- Piano: mano derecha («tutti»: cuerda aguda) --------------------------------
pianoDerA = \fixed c' {
  <ees g c'>8 q q q <f g b>8 q q q |                                % c. 1
  <ees g c'>8 q q q <c f c'>8 q <d g b>8 q |                        % c. 2
  <ees g c'>8 q q q <f g>8 q q q |                                  % c. 3
  <b, d>8 q q q <g, c>8 q q q |                                      % c. 4
  <f aes>8 q q q <bes, f>8 q q q |                                  % c. 5
  <ees g>8 q q q <c' ees'>8 q q q |                                 % c. 6
  <c' f'>2 <bes f'>2 |                                              % c. 7
}

pianoDerB = \fixed c' {
  <ees' g'>4 r8 q8 <f' aes'>4 r8 q8 |                               % c. 8
  <ees' g'>4 r8 q8 <bes c' g'>4 r8 q8 |                            % c. 9
  <aes c' f'>2 <d' f'>2 |                                           % c. 10
  <g c' ees'>8 q q q <g b d'>8 q q q |                              % c. 11
  <c' ees' g'>8 q q q <b d' f'>8 q q q |                            % c. 12
  <f des' f'>8 q <f aes des' f'>8 q r2 |                            % c. 13
  <g b f'>4 q4 <g c' ees'>2 |                                % c. 14
}

pianoDerC = \fixed c' {
  <ees g c'>8 q q q <f g b>8 q q q |                                % c. 15
  <c f c'>2 <d g b>2 |                                              % c. 16
  <e g c'>1\fermata |                                               % c. 17
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda (el bajo) ------------------------------------------
pianoIzqA = \fixed c {
  c8 c c c d d d d |                   % c. 1   tamburo
  ees8 ees ees ees aes, aes, g, g, |   % c. 2   semicadencia frigia
  c4 r4 b,4 r4 |                       % c. 3   el bajo solo en el pulso fuerte
  g,4 r4 c4 r4 |                       % c. 4
  f,8 f, f, f, bes, bes, bes, bes, |   % c. 5
  ees8 ees ees ees aes, aes, aes, aes, |  % c. 6
  aes,8 aes, aes, aes, bes,2 |                                      % c. 7   salto de octava en la cadencia
}

pianoIzqB = \fixed c {
  ees,8 ees, g, ees, bes,, bes,, d, bes,, |                         % c. 8
  ees,8 ees, g, ees, e,4 e,4 |                                      % c. 9
  f,1 |                                % c. 10  pedal de fa
  g,8 g, g, g, g, g, g, g, |           % c. 11  pedal de dominante
  g,8 g, g, g, g, g, g, g, |           % c. 12
  <f, f>8 q q q r2 |                                                % c. 13  el bajo calla: cadenza
  g,2 c,2 |                                                          % c. 14
}

pianoIzqC = \fixed c {
  c,8 c, c, c, d, d, d, d, |                   % c. 15
  aes,,2 g,,2 |                                                     % c. 16
  c,1\fermata |                        % c. 17
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas ----------------------------------------------------------
pianoDin = {
  s1\p^\markup \italic "sempre piano" | s1 |   % c. 1–2
  s1\p | s1 | s1 | s1 | s1 |                                        % c. 3–7
  s1\f | s1\p | s1 | s1 | s1\< |               % c. 8–12
  s2\f s2 | s1\p |                             % c. 13–14
  s1\p | s1 | s1 |                                                  % c. 15–17
}

pianoPedal = { s1*17 | }

% --- Ensamblaje -----------------------------------------------------------------
partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
