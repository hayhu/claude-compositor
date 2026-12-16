% Generado por herramientas/cuaderno.py: el candidato c10 (pregunta con silencio),
% c. 91–100 de bocetos.ly. No lo edites: edita bocetos.ly y vuelve a medir.
% Los comentarios «% c. N» son los de bocetos.ly; el candidato empieza en el c. 1.
\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Bocetos de F5: 10 candidatos de tema para el violonchelo sobre la armonía de A1
% (c. 3–12 del plan):
%   I | V65 | V43 | I6 | IV | V | vi | ii6 | V65/V | SC:V
%   bajo: F E G A | Bb C D | Bb B C
% Cada candidato ocupa 10 compases, con su marca de ensayo; el piano es el mismo en todos.
% Medir:  python -m herramientas.cuaderno elegir obras/2026-12-14-humoresque-en-fa/bocetos.ly \
%           --plan obras/2026-12-14-humoresque-en-fa/plan.toml
% ============================================================================

\header {
  title = "Bocetos: Humoresque en fa"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key f \major
  \time 2/4
}

% --- Marcas: una por candidato -------------------------------------------------
marcas = {
  \tempo "Poco lento e grazioso" 4 = 66
  \mark \default
  s2*10 |                         % c. 1   salto de 6.ª y guiño cromático
  \mark \default
  s2*10 |                         % c. 11  notas repetidas
  \mark \default
  s2*10 |                         % c. 21  lombardo
  \mark \default
  s2*10 |                         % c. 31  picado saltarín
  \mark \default
  s2*10 |                         % c. 41  síncopas
  \mark \default
  s2*10 |                         % c. 51  descenso desde lo alto
  \mark \default
  s2*10 |                         % c. 61  grupeto
  \mark \default
  s2*10 |                         % c. 71  cuerda Sol, legato
  \mark \default
  s2*10 |                         % c. 81  tresillos
  \mark \default
  s2*10 |                         % c. 91  pregunta con silencio
  \bar "|."
}

% --- Violonchelo: los 10 candidatos --------------------------------------------
celloUno = \fixed c {
  c'8.(\p a'16) gis'8( a'8) |     % c. 1
  bes'8.( a'16) g'8-. e'8-. |     % c. 2
  g8.( e'16) dis'8( e'8) |        % c. 3
  a'8.( g'16) f'8-. r8 |          % c. 4
  d'8.(\< bes'16) a'8( bes'8) |   % c. 5
  e'8.( c''16) b'8( c''8) |       % c. 6
  f'16(\mf d''8.) cis''16( d''8.) |  % c. 7
  c''8.(\> bes'16) a'8-. g'8-. |  % c. 8
  f'4--(\p e'16 d'16 c'16 b16) |  % c. 9
  c'4 r4 |                        % c. 10
}

celloDos = \fixed c {
  f'8.(\p f'16) f'8( a'8) |       % c. 11
  g'8.( g'16) g'8( e'8) |         % c. 12
  e'8.( e'16) e'8( g'8) |         % c. 13
  f'4 r4 |                        % c. 14
  d'8.(\< d'16) d'8( f'8) |       % c. 15
  e'8.( e'16) e'8( g'8) |         % c. 16
  f'8.(\mf f'16) f'8( a'8) |      % c. 17
  bes'8.(\> bes'16) bes'8( g'8) | % c. 18
  f'8.(\p f'16) d'8( b8) |        % c. 19
  c'4 r4 |                        % c. 20
}

celloTres = \fixed c {
  c'16(\p a'8.) gis'16( a'8.) |   % c. 21
  bes'16( g'8.) e'4 |             % c. 22
  g16( e'8.) dis'16( e'8.) |      % c. 23
  f'4 r4 |                        % c. 24
  d'16(\< bes'8.) a'16( bes'8.) | % c. 25
  e'16( c''8.) b'16( c''8.) |     % c. 26
  d''8.(\mf c''16) a'8( f'8) |    % c. 27
  bes'16(\> g'8.) d'4 |           % c. 28
  f'16(\p d'8.) b16( g8.) |       % c. 29
  c'4 r4 |                        % c. 30
}

celloCuatro = \fixed c {
  a8-.\p r16 c'16 f'8-. r16 e'16 |    % c. 31
  g'8-. r16 f'16 e'8-. r16 c'16 |     % c. 32
  bes8-. r16 c'16 e'8-. r16 d'16 |    % c. 33
  c'4-- r4 |                          % c. 34
  d'8-.\< r16 f'16 bes'8-. r16 a'16 | % c. 35
  g'8-. r16 a'16 c''8-. r16 b'16 |    % c. 36
  d''4--(\mf cis''8) r8 |             % c. 37
  bes'8-.\> r16 a'16 g'8-. r16 f'16 | % c. 38
  d'8-.\p r16 f'16 b8-. r16 d'16 |    % c. 39
  c'4 r4 |                            % c. 40
}

celloCinco = \fixed c {
  c'8\p a'4 gis'8 |               % c. 41
  a'8( bes'4) g'8 |               % c. 42
  g8 e'4 dis'8 |                  % c. 43
  e'8( f'4) r8 |                  % c. 44
  d'8\< bes'4 a'8 |               % c. 45
  e'8 c''4 b'8 |                  % c. 46
  c''8(\mf d''4) a'8 |            % c. 47
  bes'8(\> d''4) g'8 |            % c. 48
  f'8(\p d'4) b8 |                % c. 49
  c'4 r4 |                        % c. 50
}

celloSeis = \fixed c {
  c''8.(\p bes'16 a'8 g'8) |      % c. 51
  bes'8.( a'16 g'8 e'8) |         % c. 52
  c''8.( bes'16) g'8( e'8) |      % c. 53
  f'4( a8) r8 |                   % c. 54
  d''8.(\< c''16 bes'8 a'8) |     % c. 55
  c''8.( bes'16 g'8 e'8) |        % c. 56
  d''8.(\mf c''16 a'8 f'8) |      % c. 57
  bes'8.(\> a'16 g'8 d'8) |       % c. 58
  f'8.(\p e'16 d'8 b8) |          % c. 59
  c'4 r4 |                        % c. 60
}

celloSiete = \fixed c {
  a8(\p bes16 a16 gis16 a16 c'8) |    % c. 61
  g8( a16 g16 fis16 g16 bes8) |       % c. 62
  e'8( f'16 e'16 dis'16 e'16 g'8) |   % c. 63
  f'4 r4 |                            % c. 64
  d'8(\< ees'16 d'16 cis'16 d'16 f'8) |  % c. 65
  e'8( f'16 e'16 dis'16 e'16 g'8) |   % c. 66
  f'8(\mf g'16 f'16 e'16 f'16 a'8) |  % c. 67
  bes'8.(\> a'16 g'8 d'8) |           % c. 68
  f'4(\p d'8 b8) |                    % c. 69
  c'4 r4 |                            % c. 70
}

celloOcho = \fixed c {
  a4(\p g8 f8) |                  % c. 71
  e4( g8 bes8) |                  % c. 72
  c'4( bes8 g8) |                 % c. 73
  a4 r4 |                         % c. 74
  bes4(\< a8 bes8) |              % c. 75
  c'4( d'8 e'8) |                 % c. 76
  f'4(\mf e'8 d'8) |              % c. 77
  d'8(\> c'8 bes8 g8) |           % c. 78
  f8(\p g8 a8 b8) |               % c. 79
  c'4 r4 |                        % c. 80
}

celloNueve = \fixed c {
  \tuplet 3/2 { a8(\p bes c' } f'4) |     % c. 81
  \tuplet 3/2 { e'8( f' g' } bes'4) |     % c. 82
  \tuplet 3/2 { g'8( f' e' } c'4) |       % c. 83
  f'4 r4 |                                % c. 84
  \tuplet 3/2 { bes8(\< c' d' } f'4) |    % c. 85
  \tuplet 3/2 { c'8( d' e' } g'4) |       % c. 86
  \tuplet 3/2 { d'8(\mf e' f' } a'4) |    % c. 87
  \tuplet 3/2 { bes'8(\> a' g' } d'4) |   % c. 88
  \tuplet 3/2 { f'8(\p e' d' } b4) |      % c. 89
  c'4 r4 |                                % c. 90
}

celloDiez = \fixed c {
  c'8.(\p a'16) f'8-. r8 |        % c. 91
  r4 r8 e'8 |                     % c. 92
  g'8.( e'16) c'8-. r8 |          % c. 93
  r4 r8 c'8 |                     % c. 94
  d'8.(\< bes'16) a'8-. bes'8-. | % c. 95
  c''8.( g'16) e'8-. g'8-. |      % c. 96
  a'8.(\mf d''16) f'8-. a'8-. |   % c. 97
  bes'8.(\> g'16) d'8-. bes8-. |  % c. 98
  b8(\p d'8 f'8 g'8) |            % c. 99
  c'4 r4 |                        % c. 100
}

cello = {
  \clef bass \global
  \celloUno \celloDos \celloTres \celloCuatro \celloCinco
  \celloSeis \celloSiete \celloOcho \celloNueve \celloDiez
}

% --- Piano: el mismo acompañamiento bajo cada candidato -------------------------
pianoDerTema = \fixed c' {
  r8 <a, c f>8-. r8 <a, c f>8-. |         % c. 1   I
  r8 <g, bes, c>8-. r8 <g, bes, c>8-. |   % c. 2   V65
  r8 <bes, c e>8-. r8 <bes, c e>8-. |     % c. 3   V43
  r8 <c f>8-. r8 <c f>8-. |               % c. 4   I6
  r8 <bes, d f>8-. r8 <bes, d f>8-. |     % c. 5   IV
  r8 <g, c e>8-. r8 <g, c e>8-. |         % c. 6   V
  r8 <a, d f>8-. r8 <a, d f>8-. |         % c. 7   vi
  r8 <bes, d g>8-. r8 <bes, d g>8-. |     % c. 8   ii6
  r8 <g, d f>8-. r8 <g, d f>8-. |         % c. 9   V65/V
  r8 <g, c e>8-. r4 |                     % c. 10  V
}

pianoIzqTema = \fixed c {
  f,4 c4 |                        % c. 1
  e,4 c4 |                        % c. 2
  g,4 c4 |                        % c. 3
  a,4 f4 |                        % c. 4
  bes,4 f4 |                      % c. 5
  c4 g4 |                         % c. 6
  d4 a4 |                         % c. 7
  bes,4 g4 |                      % c. 8
  b,4 g4 |                        % c. 9
  c4 r4 |                         % c. 10
}

pianoDer = {
  \clef treble \global
  \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema
  \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema
}

pianoIzq = {
  \clef bass \global
  \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema
  \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema
}

% --- Piano: dinámicas (una línea por candidato) ---------------------------------
pianoDin = {
  s2*10\pp |                      % c. 1
  s2*10\pp |                      % c. 11
  s2*10\pp |                      % c. 21
  s2*10\pp |                      % c. 31
  s2*10\pp |                      % c. 41
  s2*10\pp |                      % c. 51
  s2*10\pp |                      % c. 61
  s2*10\pp |                      % c. 71
  s2*10\pp |                      % c. 81
  s2*10\pp |                      % c. 91
}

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
  >>
>>

% En el audio, las dinámicas del piano se aplican a las dos manos.
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
% --- recorte del cuaderno: c10 = c. 91–100 de bocetos.ly
\include "recortar.ly"
\header { piece = "Candidato c10 (c. 91–100 de bocetos.ly)" }
partitura = \recortarCompases #(ly:make-moment 45) #(ly:make-moment 50) \partitura
audio = \recortarCompases #(ly:make-moment 45) #(ly:make-moment 50) \audio


\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
