\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SB3 · piano solo · Fa mayor → la menor · 2/4 · ♩ = 63
% Plan: docs/calibracion-discriminacion/exp3/sin-alma/SB3/plan.toml
% Textura: bajo grave + arpegio ascendente en tresillos de semicorchea repartido
% entre las manos (3 notas la m.i., 3 la m.d.); melodía en la voz superior de la m.d.
% ============================================================================

\header {
  title = "SB3"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key f \major
  \time 2/4
}

% --- Marcas comunes -------------------------------------------------------------
marcas = {
  \tempo "Andante espressivo" 4 = 63
  s2 |                            % c. 1    Intro
  s2*4 |                          % c. 2    A1 (c. 2–5)
  s2*4 |                          % c. 6    A2 (c. 6–9)
  s2*4 |                          % c. 10   A3 (c. 10–13)
  \bar "||"
  s2*4                            % c. 14   B (c. 14–17)
  \bar "|."
}

% --- Mano derecha: melodía (voz 1) y final del arpegio con el pulgar (voz 2) ---
pianoDerIntro = \fixed c' {
  <<
    {
      r2 |                                              % c. 1
    } \\ {
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 c16 f } |         % c. 1
    }
  >>
}

pianoDerA = \fixed c' {
  <<
    {
      a8(^\markup \italic "cantabile" f'4 e'16 d' |     % c. 2
      c'4. a8) |                                        % c. 3
      c'8.( bes16 g8 c' |                               % c. 4
      bes4 a) |                                         % c. 5
    } \\ {
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 d16 f } |         % c. 2
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 c16 f } |         % c. 3
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 bes,16 c } |      % c. 4
      s8 \tuplet 3/2 { s16 g,16 c } s8 \tuplet 3/2 { s16 c16 f } |        % c. 5
    }
  >>
}

pianoDerAdos = \fixed c' {
  <<
    {
      a8( d'4 c'16 bes |                                % c. 6
      a4 g8. e16) |                                     % c. 7
      f8( d'4 c'16 bes |                                % c. 8
      c'8 d' c' bes) |                                  % c. 9
    } \\ {
      s8 \tuplet 3/2 { s16 a,16 d } s8 \tuplet 3/2 { s16 bes,16 d } |     % c. 6
      s8 \tuplet 3/2 { s16 a,16 d } s8 \tuplet 3/2 { s16 bes,16 d } |     % c. 7
      s8 \tuplet 3/2 { s16 a,16 d } s8 \tuplet 3/2 { s16 bes,16 f } |     % c. 8
      s8 \tuplet 3/2 { s16 bes,16 e } s8 \tuplet 3/2 { s16 g,16 gis, } |  % c. 9
    }
  >>
}

pianoDerAtres = \fixed c' {
  <<
    {
      a8( f'4 e'16 d' |                                 % c. 10
      c'4. a8) |                                        % c. 11
      c'8.( bes16 g8 c' |                               % c. 12
      e8. g16 f4) |                                     % c. 13
    } \\ {
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 d16 f } |         % c. 10
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 c16 f } |         % c. 11
      s8 \tuplet 3/2 { s16 c16 f } s8 \tuplet 3/2 { s16 bes,16 c } |      % c. 12
      s8 \tuplet 3/2 { s16 bes,16 c } s8 \tuplet 3/2 { s16 f,16 a, } |    % c. 13
    }
  >>
}

pianoDerB = \fixed c' {
  \key a \minor
  <<
    {
      e8( a4 b16 d' |                                   % c. 14
      cis'4 b8 d') |                                    % c. 15
      c'4( b |                                  % c. 16
      a2) |                                             % c. 17
    } \\ {
      s8 \tuplet 3/2 { s16 a,16 cis } s8 \tuplet 3/2 { s16 b,16 d } |     % c. 14
      s8 \tuplet 3/2 { s16 a,16 cis } s8 \tuplet 3/2 { s16 a,16 b, } |    % c. 15
      s8 \tuplet 3/2 { s16 a,16 c } s8 \tuplet 3/2 { s16 b,16 d } |       % c. 16
      s8 \tuplet 3/2 { s16 a,16 c } s8 \tuplet 3/2 { s16 a,16 c } |       % c. 17
    }
  >>
}

pianoDer = { \clef treble \global \pianoDerIntro \pianoDerA \pianoDerAdos \pianoDerAtres \pianoDerB }

% --- Mano izquierda: bajo grave y las cuatro primeras notas del arpegio ------
pianoIzqIntro = \fixed c {
  \tuplet 3/2 { f,16 c f } a8 \tuplet 3/2 { f,16 c f } a8 |         % c. 1
}

pianoIzqA = \fixed c {
  \tuplet 3/2 { f,16 c f } a8 \tuplet 3/2 { f,16 d f } bes8 |       % c. 2
  \tuplet 3/2 { f,16 c f } a8 \tuplet 3/2 { f,16 c f } a8 |         % c. 3
  \tuplet 3/2 { g,16 c f } bes8 \tuplet 3/2 { c,16 g, e } g8 |      % c. 4
  \tuplet 3/2 { f,,16 f, c } e8 \tuplet 3/2 { f,16 c f } a8 |       % c. 5
}

pianoIzqAdos = \fixed c {
  \tuplet 3/2 { d,16 a, d } f8 \tuplet 3/2 { d,16 bes, e } g8 |     % c. 6
  \tuplet 3/2 { d,16 a, d } f8 \tuplet 3/2 { d,16 bes, d } g8 |     % c. 7
  \tuplet 3/2 { d,16 a, d } f8 \tuplet 3/2 { bes,,16 f, d } g8 |    % c. 8
  \tuplet 3/2 { c,16 g, c } g8 \tuplet 3/2 { c,16 g, bes, } e8 |    % c. 9
}

pianoIzqAtres = \fixed c {
  \tuplet 3/2 { f,16 c f } a8 \tuplet 3/2 { f,16 d f } bes8 |       % c. 10
  \tuplet 3/2 { f,16 c f } a8 \tuplet 3/2 { a,16 c f } a8 |         % c. 11
  \tuplet 3/2 { g,16 c f } bes8 \tuplet 3/2 { e,16 bes, c } g8 |    % c. 12
  \tuplet 3/2 { c,16 g, c } g8 \tuplet 3/2 { f,,16 c, f, } c8 |     % c. 13
}

pianoIzqB = \fixed c {
  \key a \minor
  \tuplet 3/2 { a,,16 e, a, } e8 \tuplet 3/2 { a,,16 a, d } f8 |    % c. 14
  \tuplet 3/2 { a,,16 e, a, } e8 \tuplet 3/2 { d,16 a, d } f8 |     % c. 15
  \tuplet 3/2 { e,16 a, c } e8 \tuplet 3/2 { e,16 b, e } gis8 |     % c. 16
  \tuplet 3/2 { a,,16 e, a, } e8 \tuplet 3/2 { a,,16 e, a, } e8 |   % c. 17
}

pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqA \pianoIzqAdos \pianoIzqAtres \pianoIzqB }

% --- Dinámicas (entre los dos pentagramas) -----------------------------------
pianoDin = {
  s2\mf |                                   % c. 1
  s2 |                                      % c. 2
  s2 |                                      % c. 3
  s4\< s4\> |                               % c. 4
  s4 s4\! |                                 % c. 5
  s2\p_\markup \italic "subito" |           % c. 6
  s2 |                                      % c. 7
  s2\cresc |                                % c. 8
  s4\mp s4\< |                              % c. 9
  s2\mf |                                   % c. 10
  s2 |                                      % c. 11
  s2 |                                      % c. 12
  s4\> s4 |                                 % c. 13
  s2\p |                                    % c. 14
  s4\< s4 |                                 % c. 15
  s4\mp s4\sfz |                            % c. 16
  s2\p |                                    % c. 17
}

% --- Pedal: cambio en cada cambio de armonía (por negra) ---------------------
pianoPedal = {
  s2\sustainOn |                                        % c. 1
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 2
  s2\sustainOff\sustainOn |                             % c. 3
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 4
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 5
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 6
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 7
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 8
  s2\sustainOff\sustainOn |                             % c. 9
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 10
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 11
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 12
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 13
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 14
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 15
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |     % c. 16
  s4\sustainOff\sustainOn s8. s16\sustainOff |          % c. 17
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
