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
  g'4\p^\markup \italic "espressivo" ( c''8 aes'8~) aes'4( g'8 f'16 g'16~) | % c. 3  retardo 7–6 sobre el lamento (la♭ sobre si♭)
  g'4( f'4) d''4( b'8 d''16 b'16) |                                % c. 4  otro 7–6 (sol sobre la♭), y la sensible sube
  c''16(\< d'' c'' bes') aes'16( bes' c'' aes') f'4~ f'16( ees' d' f') | % c. 5  Fortspinnung: x sin nota larga
  g'8( f') g'16( aes' g' f') ees'4 ees'16( f' g' ees') |           % c. 6   bajo que baja por grados
  aes'8(\mf g') f'16( g' aes' f') d'8.\trill( ees'16) ees'4 |      % c. 7   fórmula de cadencia
}

celloB = \fixed c {
  bes'16(\f g' ees' g') bes'16( g' ees' g') aes'16( f' bes f') aes'16( g' f' g') | % c. 8  eco f: bariolage sobre el pedal de mi♭
  bes'16(\p g' ees' g') bes'16( g' ees' g') bes'16( g' c' g') bes'16( g' c' g') | % c. 9  … p, literal, y se tuerce hacia fa menor
  aes'4 c''16( bes' aes' bes') aes'4 g'16( aes' bes' b') |         % c. 10  pedal de fa: paciencia armónica
  c''4~\< c''16( d'' c'' a') b'4~ b'16( c'' d'' c'') |             % c. 11  peldaños del Monte
  ees''2\f d''8( c'' b' aes') |                                    % c. 12  clímax: mi♭5, la nota más aguda
  g'4\mf( b'8 d'') aes'8(^\markup \italic "a piacere" f'16 d') ees'16( c' b c') | % c. 13  cadenza sobre el pedal de sol (la♭ = 9.ª menor)
  ees'8.(\> d'16) d'8.\trill( c'16) c'2\p |                        % c. 14
}

celloC = \fixed c {
  \clef bass g4 g16( aes g f) d8( f) g4 |                          % c. 15  x, por última vez
  c4\p c16( d c bes,) g,8( d) b,4 |                                % c. 16  cadencia frigia
  c1\pp\fermata |                                                  % c. 17  tercera de picardía (en el piano)
}

cello = { \clef tenor \global \celloA \celloB \celloC }

% --- Piano: mano derecha («tutti»: cuerda aguda) --------------------------------
pianoDerA = \fixed c' {
  <ees g c'>8 q q q <d g d'>8 q q q |                              % c. 1
  <f aes c'>8 q q q <b, d g>8 q q q |                              % c. 2
  <c ees>8 q q q <bes, d>8 q q q |                                 % c. 3
  <aes, c>8 q q q <b, d>8 q q q |                                  % c. 4
  <f aes>8 q q q <f aes>8 q q q |                                  % c. 5
  <g, bes,>4 <f, bes,>4 <g, c>4 <aes, c>4 |                        % c. 6
  <aes c'>4 <f c'>4 <f aes>4 <ees g>4 |                            % c. 7
}

pianoDerB = \fixed c' {
  <bes, ees>4 r8 q8 <aes, d>4 r8 q8 |                              % c. 8
  <bes, ees>4 r8 q8 <g, bes,>4 r8 q8 |                             % c. 9
  <f, aes,>8 q q q <aes, c>8 q q q |                               % c. 10
  <a, d>8 q q q <d f>8 q q q |                                     % c. 11
  <c ees>8 q q q <d f aes>8 q q q |                                % c. 12
  r1 |                                                             % c. 13
  <g, b, f>4 q4 <g, c ees>2 |                                       % c. 14
}

pianoDerC = \fixed c' {
  <ees g c'>8 q q q <d g d'>8 q q q |                              % c. 15
  <c f c'>2 <d f>2 |                                               % c. 16
  <g, c e>1\fermata |                                               % c. 17
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerB \pianoDerC }

% --- Piano: mano izquierda (el bajo) ------------------------------------------
pianoIzqA = \fixed c {
  c8 c c c bes,8 bes, bes, bes, |                                  % c. 1   tamburo: lamento por grados
  aes,8 aes, aes, aes, g,2 |                                       % c. 2   semicadencia frigia
  c8 c c c bes,8 bes, bes, bes, |                                  % c. 3   el bajo en blancas bajo el solo
  aes,8 aes, aes, aes, g,8 g, g, g, |                              % c. 4
  f,8 g, aes, f, bes, c d bes, |       % c. 5   el bajo camina
  ees4 d4 c4 aes,4 |                   % c. 6
  f,4 aes,4 bes,4 ees,4 |              % c. 7
}

pianoIzqB = \fixed c {
  ees,8 ees, g, ees, bes,, bes,, d, bes,, |                         % c. 8
  ees,8 ees, g, ees, e,4 e,4 |                                      % c. 9
  f,8 f, f, f, f, f, f, f, |                                       % c. 10  pedal de fa
  fis,8 fis, fis, fis, g, g, g, g, |                               % c. 11  Monte hacia la napolitana
  aes,8 aes, aes, aes, f, f, f, f, |                               % c. 12  VI – ii65
  g,8 g, g, g, g, g, g, g, |                                       % c. 13  pedal de sol bajo la cadenza
  g,2 c,2 |                                                          % c. 14
}

pianoIzqC = \fixed c {
  c,8 c, c, c, bes,,8 bes,, bes,, bes,, |                          % c. 15
  aes,,2 g,,2 |                                                     % c. 16
  c,1\fermata |                        % c. 17
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqB \pianoIzqC }

% --- Piano: dinámicas ----------------------------------------------------------
pianoDin = {
  s1\p^\markup \italic "sempre piano" | s1 |   % c. 1–2
  s1\p | s1 | s1 | s1 | s1 |                                        % c. 3–7
  s1\f | s1\p | s1 | s1\< | s1\f |               % c. 8–12
  s2\mf s2 | s1\p |                             % c. 13–14
  s1\p | s1 | s1\pp |                                                  % c. 15–17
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
