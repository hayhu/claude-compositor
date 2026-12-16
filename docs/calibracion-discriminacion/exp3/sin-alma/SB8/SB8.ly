\version "2.24.4"
\include "compositor.ly"

\header {
  title = "SB8"
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 2/4
}

% --- Marcas comunes -------------------------------------------------------------
marcas = {
  \time 2/4
  \tempo "Andantino" 4 = 63
  s2*8 |                          % c. 1   1.ª parte (c. 1–8)
  \bar "||"
  s2*8 |                          % c. 9   2.ª parte (c. 9–16)
  \bar "|."
}

% --- Violín -----------------------------------------------------------------------
violinA = \fixed c' {
  d4(\p_\markup \italic "dolce" a4 |  % c. 1
  g4 fis4) |                      % c. 2
  e4( a4~ |                       % c. 3
  a2) |                           % c. 4
}

violinAdos = \fixed c' {
  d4(\p a4) |                     % c. 5
  g8( fis16 g16) b8( e'8) |       % c. 6
}

violinAtres = \fixed c' {
  fis'8(\< e'8 d'8 cis'8) |       % c. 7
  e'4(\> d'4)\p |                 % c. 8
}

violinBuno = \fixed c' {
  r4 gis'8.(\f b'16) |            % c. 9
  e''4->(\> c''8 a'8)\p |         % c. 10
}

violinBdos = \fixed c' {
  r4 fis'8.(\f a'16) |            % c. 11
  d''4->(\> b'8 g'8)\p |          % c. 12
}

violinBtres = \fixed c' {
  c'8(\mf e'8 g'8 e'8) |          % c. 13
  b8( d'8 g'8 d'8) |              % c. 14
  e'8(\> c'8 b8 a8~ |             % c. 15
  a4 g4)\p |                      % c. 16
}

violin = { \global \violinA \violinAdos \violinAtres \violinBuno \violinBdos \violinBtres }

% --- Piano: mano derecha ------------------------------------------------------------
pianoDerA = \fixed c' {
  b8.( d'16) e'8( d'16 c'16) |    % c. 1
  b8.( g16) e'8( d'16 b16) |      % c. 2
  c'8.( a'16) e'8( g'8~ |         % c. 3
  g'8 fis'8) d'8.( c'16) |        % c. 4
}

pianoDerAdos = \fixed c' {
  b8.( d'16) e'8( d'16 c'16) |    % c. 5
  e'8( b8) g'8.( a'16) |          % c. 6
}

pianoDerAtres = \fixed c' {
  a'8( g'8 fis'8 e'8) |           % c. 7
  g'4( fis'4) |                   % c. 8
}

pianoDerBuno = \fixed c' {
  <fis a>8-. q-. <e b>-. q-. |    % c. 9
  a16( c'16 e'16 a'16 c'4) |      % c. 10
}

pianoDerBdos = \fixed c' {
  <e g>8-. q-. <d a>-. q-. |      % c. 11
  g16( b16 d'16 g'16 b4) |        % c. 12
}

pianoDerBtres = \fixed c' {
  g'8.( b'16) c''8( b'16 a'16) |  % c. 13
  g'8.( e'16) c''8( b'16 g'16) |  % c. 14
  <a' c''>8.( <e' a'>16 <g' b'>8 <fis' c''>8) |  % c. 15
  <g' c''>4( <g' b'>4) |          % c. 16
}

pianoDer = { \clef treble \global \pianoDerA \pianoDerAdos \pianoDerAtres \pianoDerBuno \pianoDerBdos \pianoDerBtres }

% --- Piano: mano izquierda ----------------------------------------------------------
pianoIzqA = \fixed c {
  g,8 d8 fis,8 d8 |               % c. 1
  e,8 b,8 d8 fis8 |               % c. 2
  c8~ <c e a>4 <cis e a>8 |       % c. 3
  d8~ <d a d'>8 <d fis c'>8 fis,8 |  % c. 4
}

pianoIzqAdos = \fixed c {
  g,8 d8 fis,8 d8 |               % c. 5
  e,8 b,8 cis8 g8 |               % c. 6
}

pianoIzqAtres = \fixed c {
  d8 <g, e>8 <a, d>8 <a, e>8 |    % c. 7
  d8 a,8 d,4 |                    % c. 8
}

pianoIzqBuno = \fixed c {
  r8 <d, d>16-> <c, c>16 <b,, b,>8 <e, e>8-> |   % c. 9
  <a,, a,>8 r8 r4 |               % c. 10
}

pianoIzqBdos = \fixed c {
  r8 <c, c>16-> <b,, b,>16 <a,, a,>8 <d, d>8-> |  % c. 11
  <g,, g,>8 r8 r4 |               % c. 12
}

pianoIzqBtres = \fixed c {
  c8 g8 e'8 g8 |                  % c. 13
  b,8 g8 d'4 |                    % c. 14
  <c, c>4 <d, d>4 |               % c. 15
  g8 d8 g,4 |                     % c. 16
}

pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAdos \pianoIzqAtres \pianoIzqBuno \pianoIzqBdos \pianoIzqBtres }

% --- Piano: dinámicas --------------------------------------------------------------
pianoDin = {
  s2\p | s2 | s2 | s2 |           % c. 1–4
  s2\p | s2 |                     % c. 5–6
  s2\< | s4\> s4\p |              % c. 7–8
  s2\mf | s2 |                    % c. 9–10
  s2\mf | s2 |                    % c. 11–12
  s2\mf | s2 | s2\> | s2\p |      % c. 13–16
}

% --- Piano: pedal -------------------------------------------------------------------
pianoPedal = {
  s4\sustainOn s4\sustainOff\sustainOn |                       % c. 1
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |            % c. 2
  s4.\sustainOff\sustainOn s8\sustainOff\sustainOn |           % c. 3
  s4.\sustainOff\sustainOn s8\sustainOff\sustainOn |           % c. 4
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |            % c. 5
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |            % c. 6
  s8\sustainOff s8 s8 s8 |                                     % c. 7
  s4\sustainOn s4 |                                            % c. 8
  s2\sustainOff |                                              % c. 9
  s4\sustainOn s4\sustainOff |                                 % c. 10
  s2 |                                                         % c. 11
  s4\sustainOn s4\sustainOff |                                 % c. 12
  s2\sustainOn |                                               % c. 13
  s2\sustainOff\sustainOn |                                    % c. 14
  s4\sustainOff\sustainOn s4\sustainOff\sustainOn |            % c. 15
  s4\sustainOff\sustainOn s4 |                                 % c. 16
}

% --- Ensamblaje -----------------------------------------------------------------------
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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
