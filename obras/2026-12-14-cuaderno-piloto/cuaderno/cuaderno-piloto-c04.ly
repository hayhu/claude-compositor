% Generado por herramientas/cuaderno.py: el candidato c04 (arpegio que se rompe en grados),
% c. 25–32 de bocetos.ly. No lo edites: edita bocetos.ly y vuelve a medir.
% Los comentarios «% c. N» son los de bocetos.ly; el candidato empieza en el c. 1.
\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Bocetos de F5 (piloto del cuaderno de bocetos): 12 candidatos de tema para violín sobre la
% armonía de la sección «Tema» del plan (c. 1–8 del plan):
%   I | V6 | vi | SC:V | I | V43/IV IV | ii65 V7 | CAP:I
% Cada candidato ocupa 8 compases, con su marca de ensayo; el piano es el mismo en todos.
% Medir:  python -m herramientas.cuaderno medir obras/2026-12-14-cuaderno-piloto/bocetos.ly \
%           --plan obras/2026-12-14-cuaderno-piloto/plan.toml
% ============================================================================

\header {
  title = "Bocetos: Cuaderno piloto (tema en mi bemol)"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key ees \major
  \time 4/4
}

% --- Marcas: una por candidato -------------------------------------------------
marcas = {
  \tempo "Andante" 4 = 66
  \mark \default
  s1*8 |                          % c. 1   salto de 6.ª y suspiro
  \mark \default
  s1*8 |                          % c. 9   suspiros (apoyaturas que caen)
  \mark \default
  s1*8 |                          % c. 17  puntillo tras silencio
  \mark \default
  s1*8 |                          % c. 25  arpegio que se rompe en grados
  \mark \default
  s1*8 |                          % c. 33  giro (bordaduras)
  \mark \default
  s1*8 |                          % c. 41  cuerda Sol, grave y por grados
  \mark \default
  s1*8 |                          % c. 49  síncopas
  \mark \default
  s1*8 |                          % c. 57  tresillos
  \mark \default
  s1*8 |                          % c. 65  descenso desde lo alto
  \mark \default
  s1*8 |                          % c. 73  notas repetidas
  \mark \default
  s1*8 |                          % c. 81  ondas en secuencia
  \mark \default
  s1*8 |                          % c. 89  notas largas
  \bar "|."
}

% --- Violín: los 12 candidatos -------------------------------------------------
violinUno = \fixed c' {
  bes4\p( g'2 f'4) |              % c. 1
  ees'4( d'2.) |                  % c. 2
  c'4( aes'2 g'4) |               % c. 3
  g'4( f'8 ees' d'2) |            % c. 4
  bes4( g'2 f'4) |                % c. 5
  f'4(\< ees'2) aes'4 |           % c. 6
  c''4(\mf bes'8 aes') f'4(\> d') |  % c. 7
  ees'2.\p r4 |                   % c. 8
}

violinDos = \fixed c' {
  aes'4\p( g') ees'( d') |        % c. 9
  g'4( f') d'2 |                  % c. 10
  aes'4( g') ees'( d') |          % c. 11
  d'4( c') bes2 |                 % c. 12
  aes'4( g') ees'( d') |          % c. 13
  bes'4(\< g') c''2\mf |          % c. 14
  bes'4( aes') f'(\> d') |        % c. 15
  ees'2.\p r4 |                   % c. 16
}

violinTres = \fixed c' {
  r4\p bes8.( ees'16 g'2) |       % c. 17
  f'8.( ees'16 d'2.) |            % c. 18
  r4 c'8.( ees'16 g'2) |          % c. 19
  f'8.( ees'16 d'2.) |            % c. 20
  r4 bes8.( ees'16 g'2) |         % c. 21
  r4 g'8.(\< bes'16 c''2\mf) |    % c. 22
  bes'8.( aes'16 f'4) aes'8.(\> g'16 f'4) |  % c. 23
  ees'2.\p r4 |                   % c. 24
}

violinCuatro = \fixed c' {
  ees'4\p( g' bes' aes'8 g') |    % c. 25
  f'4.( d'8 bes2) |               % c. 26
  c'4( ees' g' f'8 ees') |        % c. 27
  d'2( f'2) |                     % c. 28
  ees'4( g' bes' aes'8 g') |      % c. 29
  g'4(\< bes' c''4.\mf bes'8) |   % c. 30
  aes'4( f' d'2\>) |              % c. 31
  ees'2.\p r4 |                   % c. 32
}

violinCinco = \fixed c' {
  g'4\p aes'8( g' f' g') bes'4 |  % c. 33
  bes'4( f'2) r4 |                % c. 34
  g'4 aes'8( g' fis' g') ees'4 |  % c. 35
  d'2. r4 |                       % c. 36
  g'4 aes'8( g' f' g') bes'4 |    % c. 37
  bes'4\< c''8( bes' a' bes') c''4\mf |  % c. 38
  aes'4 f'8( g' aes'4\>) d'4 |    % c. 39
  ees'2.\p r4 |                   % c. 40
}

violinSeis = \fixed c' {
  g,4\mp( aes, bes,2) |           % c. 41
  d4.( c8 bes,2) |                % c. 42
  c4( d ees2) |                   % c. 43
  f4.( ees8 d2) |                 % c. 44
  g,4( aes, bes,2) |              % c. 45
  g4(\< aes c'2\mf) |             % c. 46
  c'4.( bes8 aes4\> f) |          % c. 47
  ees2.\mp r4 |                   % c. 48
}

violinSiete = \fixed c' {
  r8\p bes8( ees'4. f'8 g'4) |    % c. 49
  r8 f'8( d'4. ees'8 f'4) |       % c. 50
  r8 g'8( ees'4. f'8 g'4) |       % c. 51
  f'4( d'2.) |                    % c. 52
  r8 bes8( ees'4. f'8 g'4) |      % c. 53
  r8 bes'8(\< g'4. aes'8 c''4\mf) |  % c. 54
  r8 aes'8( f'4.\> ees'8 d'4) |   % c. 55
  ees'2.\p r4 |                   % c. 56
}

violinOcho = \fixed c' {
  ees'2\p \tuplet 3/2 { d'8( ees' f' } g'4) |   % c. 57
  f'2 \tuplet 3/2 { ees'8( d' c' } d'4) |       % c. 58
  ees'2 \tuplet 3/2 { d'8( ees' f' } g'4) |     % c. 59
  g'4( f') d'2 |                                % c. 60
  ees'2 \tuplet 3/2 { d'8( ees' f' } g'4) |     % c. 61
  bes'2\< \tuplet 3/2 { c''8(\mf bes' aes' } aes'4) |  % c. 62
  aes'2 \tuplet 3/2 { g'8(\> f' ees' } d'4) |   % c. 63
  ees'2.\p r4 |                                 % c. 64
}

violinNueve = \fixed c' {
  bes'2\mp( aes'4 g') |           % c. 65
  f'2( ees'4 d') |                % c. 66
  ees'2( d'4 c') |                % c. 67
  bes4( c' d'2) |                 % c. 68
  bes'2( aes'4 g') |              % c. 69
  c''2(\f bes'4 aes') |           % c. 70
  aes'2(\> f'4 d') |              % c. 71
  ees'1\p |                       % c. 72
}

violinDiez = \fixed c' {
  g'4\p g'8 g' g'4( bes') |       % c. 73
  f'4 f'8 f' d'2 |                % c. 74
  ees'4 ees'8 ees' ees'4( g') |   % c. 75
  f'2. r4 |                       % c. 76
  g'4 g'8 g' g'4( bes') |         % c. 77
  bes'4\< bes'8 bes' c''2\mf |    % c. 78
  aes'4 aes'8 aes' f'4(\> d') |   % c. 79
  ees'2.\p r4 |                   % c. 80
}

violinOnce = \fixed c' {
  ees'8\p( f' g' f' ees'4) bes |  % c. 81
  d'8( ees' f' ees' d'4) bes |    % c. 82
  c'8( d' ees' d' c'4) g |        % c. 83
  f'2( d'2) |                     % c. 84
  ees'8( f' g' f' ees'4) bes |    % c. 85
  g'8(\< aes' bes' aes') c''2\mf |  % c. 86
  bes'8( aes' g' aes') f'4(\> d') |  % c. 87
  ees'2.\p r4 |                   % c. 88
}

violinDoce = \fixed c' {
  ees'2.(\p f'4) |                % c. 89
  d'1 |                           % c. 90
  g'2.( aes'4) |                  % c. 91
  f'1 |                           % c. 92
  ees'2.( f'4) |                  % c. 93
  g'2(\< c''2\mf) |               % c. 94
  bes'4( aes') f'(\> d') |        % c. 95
  ees'1\p |                       % c. 96
}

violin = {
  \global
  \violinUno \violinDos \violinTres \violinCuatro \violinCinco \violinSeis
  \violinSiete \violinOcho \violinNueve \violinDiez \violinOnce \violinDoce
}

% --- Piano: el mismo acompañamiento bajo cada candidato -------------------------
pianoDerTema = \fixed c' {
  <bes, ees g>4 q q q |           % c. 1
  <d f bes>4 q q q |              % c. 2
  <c ees g>4 q q q |              % c. 3
  <d f bes>4 q q q |              % c. 4
  <bes, ees g>4 q q q |           % c. 5
  <des ees g>4 q <c ees aes> q |  % c. 6
  <c f aes>4 q <d f aes> q |      % c. 7
  <bes, ees g>2. r4 |             % c. 8
}

pianoIzqTema = \fixed c {
  ees,2 bes,2 |                   % c. 1
  d,2 bes,2 |                     % c. 2
  c,2 g,2 |                       % c. 3
  bes,,2 d,2 |                    % c. 4
  ees,2 bes,2 |                   % c. 5
  bes,,2 aes,,2 |                 % c. 6
  aes,,2 bes,,2 |                 % c. 7
  ees,2. r4 |                     % c. 8
}

pianoDer = {
  \clef treble \global
  \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema
  \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema \pianoDerTema
}

pianoIzq = {
  \clef bass \global
  \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema
  \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema
}

% --- Piano: dinámicas (una línea por candidato) ---------------------------------
pianoDin = {
  s1*8\pp |                       % c. 1
  s1*8\pp |                       % c. 9
  s1*8\pp |                       % c. 17
  s1*8\pp |                       % c. 25
  s1*8\pp |                       % c. 33
  s1*8\pp |                       % c. 41
  s1*8\pp |                       % c. 49
  s1*8\pp |                       % c. 57
  s1*8\pp |                       % c. 65
  s1*8\pp |                       % c. 73
  s1*8\pp |                       % c. 81
  s1*8\pp |                       % c. 89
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
  >>
>>

% En el audio, las dinámicas del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>
% --- recorte del cuaderno: c04 = c. 25–32 de bocetos.ly
\include "recortar.ly"
\header { piece = "Candidato c04 (c. 25–32 de bocetos.ly)" }
partitura = \recortarCompases #(ly:make-moment 24) #(ly:make-moment 32) \partitura
audio = \recortarCompases #(ly:make-moment 24) #(ly:make-moment 32) \audio


\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
