\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% SA3 · violín y piano · Si bemol mayor, 4/4, negra = 92, 32 compases
% Plan: docs/calibracion-discriminacion/sin-alma/SA3/plan.toml
% ============================================================================

\header {
  title = "SA3"
}

\paper { #(set-paper-size "a4") }

global = {
  \key bes \major
  \time 4/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Moderato cantabile" 4 = 92
  s1*4 |                          % c. 1   A-a (c. 1–4)
  s1*4 |                          % c. 5   A-b (c. 5–8)
  \mark \default
  s1*8 |                          % c. 9   A-cons (c. 9–16)
  \bar "||" \mark \default
  s1*4 |                          % c. 17  A2-a (c. 17–20)
  s1*4 |                          % c. 21  A2-b (c. 21–24)
  \mark \default
  s1*8 |                          % c. 25  A2-cons (c. 25–32)
  \bar "|."
}

% --- Violín -------------------------------------------------------------------
violinAa = \fixed c' {
  d'2\p( es'8 d' c' bes) |   % c. 1
  c'4.( d'8 c'4 f'4~ |        % c. 2
  f'8 es' d'2 c'4) |          % c. 3
  d'4\<( e'8 f' a'2) |        % c. 4
}

violinAb = \fixed c' {
  bes'2->\f( g'8 f' es' c') |  % c. 5
  d'4.->( es'8 d'4 a'4) |     % c. 6
  g'2\p( es'4. c'8 |           % c. 7
  d'4\> bes8 a g2) |         % c. 8
}

violinAcons = \fixed c' {
  d'2\p( es'8 d' c' bes) |   % c. 9
  c'4.( d'8 c'4 f'4) |        % c. 10
  d'4.( bes8) g'4.\<( a'8 |   % c. 11
  bes'4 a'8 f' d'4 f'4) |    % c. 12
  g'4.\mf\<( f'8 es'4 c''4 |  % c. 13
  des''4.->\f c''8 des'' c'' bes'4~ | % c. 14
  bes'2\p a'4) f'8( es' |     % c. 15
  d'2.\pp bes4) |               % c. 16
}

violinAdosA = \fixed c' {
  d'2\p\<( es'8 d' c' bes) | % c. 17
  c'8( bes c' d' es'4 f'4~ | % c. 18
  f'8 es' d'4) bes'4.( a'8 | % c. 19
  g'4 f'8 d' a'2) |          % c. 20
}

violinAdosB = \fixed c' {
  g'2->\f( es'8 g' bes' c'') | % c. 21
  d''2->( c''8 bes' a'4) |      % c. 22
  bes'2\p( a'4 es'4 |          % c. 23
  d'2\> bes4 g4) |            % c. 24
}

violinAdosCons = \fixed c' {
  f'2\mf( es'8 d' c' bes) |  % c. 25
  c'4.( d'8 c'4 f'4) |        % c. 26
  d'4.( bes8) bes'4.( a'8 |   % c. 27
  g'4 f'8 a' d'8 f' a'4) |   % c. 28
  g'4.\<( es'8 c''4. bes'8 |  % c. 29
  des''2.->\f c''8 bes'8~ |    % c. 30
  bes'2\p a'4) f'4( |          % c. 31
  es'4\pp d'2 bes4) |          % c. 32
}

violin = { \global \violinAa \violinAb \violinAcons \violinAdosA \violinAdosB \violinAdosCons }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerAa = \fixed c' {
  bes,8 d16 d <f bes>8 d16 d bes,8 d16 d <f bes>8 d16 d |       % c. 1
  c8 f16 f f,8 c16 c c8 f16 f f,8 c16 c |                       % c. 2
  g,8 bes,16 bes, <d g>8 bes,16 bes, g,8 bes,16 bes, <d g>8 bes,16 bes, | % c. 3
  f,8 a,16 a, <d f>8 a,16 a, f,8 a,16 a, <d f>8 a,16 a, |       % c. 4
}

pianoDerAb = \fixed c' {
  g,8 es16 es <g bes>8 es16 es g,8 c16 c <es g>8 c16 c |        % c. 5
  bes,8-> d16 d <g bes>8 d16 d a,8 c16 c <d fis>8 c16 c |       % c. 6
  bes,8 d16 d g8 d16 d a,8 c16 c <es g>8 c16 c |                % c. 7
  bes,8 d16 d g,8 bes,16 bes, bes,8 d16 d g,8 bes,16 bes, |     % c. 8
}

pianoDerAcons = \fixed c' {
  d8 f16 f bes8 f16 f d8 f16 f bes8 f16 f |                     % c. 9
  c8 f16 f f,8 c16 c c8 f16 f f,8 c16 c |                       % c. 10
  bes,8 d16 d g8 d16 d bes,8 d16 d g8 d16 d |                   % c. 11
  f8 d16 d f,8 d16 d f8 d16 d f,8 d16 d |                       % c. 12
  es8 g16 g c'8 g16 g es8 g16 g c'8 g16 g |                     % c. 13
  g8 bes16 bes g'8 bes16 bes g8 bes16 bes g'8 bes16 bes |       % c. 14
  c8 f16 f c'8 f16 f c8 f16 f c'8 f16 f |                       % c. 15
  d8 f16 f bes8 f16 f <d f bes>2 |                           % c. 16
}

pianoDerAdosA = \fixed c' {
  bes,8 d16 d <f bes>8 d16 d bes,8 d16 d <f bes>8 d16 d |       % c. 17
  c8 f16-> f f,8 c16 c c8 f16-> f f,8 c16 c |                   % c. 18
  g,8 bes,16 bes, <d g>8 bes,16 bes, g,8 bes,16 bes, <d g>8 bes,16 bes, | % c. 19
  f,8 a,16 a, <d f>8 a,16 a, f,8 a,16 a, <d f>8 a,16 a, |       % c. 20
}

pianoDerAdosB = \fixed c' {
  bes,8 es16 es <g bes>8 es16 es g,8 c16 c <es g>8 c16 c |        % c. 21
  bes,8 d16-> d <g bes>8 d16-> d a,8 c16-> c <d fis>8 c16-> c | % c. 22
  bes,8 d16 d g8 d16 d a,8 c16 c <es g>8 c16 c |                % c. 23
  bes,8 d16 d g,8 bes,16 bes, bes,8 d16 d g,8 bes,16 bes, |     % c. 24
}

pianoDerAdosCons = \fixed c' {
  d8 f16 f bes8 f16 f d8 f16 f bes8 f16 f |                     % c. 25
  c8 f16 f f,8 c16 c c8 f16 f f,8 c16 c |                       % c. 26
  bes,8 d16 d g8 d16 d bes,8 d16 d g8 d16 d |                   % c. 27
  f8 d16 d f,8 d16 d f8 d16 d f,8 d16 d |                       % c. 28
  es8 g16 g c'8 g16 g es8 g16 g c'8 g16 g |                     % c. 29
  g8 bes16 bes g'8 bes16 bes g8 bes16 bes g'8 bes16 bes |       % c. 30
  c8 f16 f c'8 f16 f c8 f16 f c'8 f16 f |                       % c. 31
  f8 bes16 bes f8 bes16 bes <d f bes>2 |                           % c. 32
}

pianoDer = { \clef treble \global \pianoDerAa \pianoDerAb \pianoDerAcons
             \pianoDerAdosA \pianoDerAdosB \pianoDerAdosCons }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqAa = \fixed c {
  <bes,, bes,>1 |                 % c. 1
  <a,, a,>1 |                     % c. 2
  <g,, g,>1 |                     % c. 3
  <f,, f,>1 |                     % c. 4
}

pianoIzqAb = \fixed c {
  <es, es>2 es,2 |              % c. 5
  <d, d>2 d,4 <d, a,>4 |        % c. 6
  <g,, g,>2 c,4 c4 |              % c. 7
  <g,, g,>1 |                     % c. 8
}

pianoIzqAcons = \fixed c {
  <bes, bes>1 |                   % c. 9
  <a, a>1 |                       % c. 10
  <g, g>1 |                       % c. 11
  <f, f>1 |                       % c. 12
  <es, es>1 |                     % c. 13
  <e,, e,>4-> q q q |             % c. 14
  f,,4 f4 f,,4 f4 |               % c. 15
  <bes,, f, d>1\arpeggio |        % c. 16
}

pianoIzqAdosA = \fixed c {
  <bes,, bes,>1 |                 % c. 17
  <a,, a,>1 |                     % c. 18
  <g,, g,>1 |                     % c. 19
  <f,, f,>1 |                     % c. 20
}

pianoIzqAdosB = \fixed c {
  <es, es>2 es,2 |              % c. 21
  <d, d>2 d,4 <d, a,>4 |        % c. 22
  <g,, g,>2 c,4 c4 |              % c. 23
  <g,, g,>1 |                     % c. 24
}

pianoIzqAdosCons = \fixed c {
  <bes, bes>1 |                   % c. 25
  <a, a>1 |                       % c. 26
  <g, g>1 |                       % c. 27
  <f, f>1 |                       % c. 28
  <es, es>1 |                     % c. 29
  <e,, e,>1 |                     % c. 30
  f,,4 f4 f,,4 f4 |               % c. 31
  <bes,, bes,>1 |                 % c. 32
}

pianoIzq = { \clef bass \global \pianoIzqAa \pianoIzqAb \pianoIzqAcons
             \pianoIzqAdosA \pianoIzqAdosB \pianoIzqAdosCons }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\p | s2 s2\< | s1 | s2\mp\> s2\p |                          % c. 1–4
  s1\f | s1 | s1\p | s1\> |                                     % c. 5–8
  s1\pp | s1 | s1\< | s1 | s1\mf\< | s1\f | s1\p | s1\pp |      % c. 9–16
  s1\pp\< | s4\fz s4 s4\fz s4 | s1\p | s1 |                     % c. 17–20
  s1\pp\< | s1\p | s1 | s1\pp |                                 % c. 21–24
  s1\f | s1\p | s1\f | s1\p | s1\pp | s1 | s1 | s1 |            % c. 25–32
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s1\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 1–4
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 5
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 6
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 7
  s1\sustainOff\sustainOn |                                     % c. 8
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 9–12
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 13–16
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 17–20
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 21
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 22
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn |             % c. 23
  s1\sustainOff\sustainOn |                                     % c. 24
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 25–28
  s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | s1\sustainOff\sustainOn | % c. 29–31
  s2.\sustainOff\sustainOn s4\sustainOff |                      % c. 32
}

% --- Ensamblaje -----------------------------------------------------------------
partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
