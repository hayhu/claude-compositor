\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PRUEBA SEMBRADA del cuaderno de bocetos (herramientas/pruebas/test_cuaderno.py): 6 candidatos de
% tema sobre la armonía de la sección «Tema» de cuaderno-sembrado.toml:
%   I | V6 | vi | SC:V | I | V43/IV IV | ii65 V7 | CAP:I
%   1. copia: la «Oda a la alegría» (Beethoven) en mi bemol, con su ritmo;
%   2. arpegio puro;
%   3. sin células que vuelvan (cada compás, otro ritmo y otro contorno);
%   4–6. correctos y distintos (puntillo, síncopas, descenso: los c03, c07 y c09 del piloto,
%        obras/2026-12-14-cuaderno-piloto/bocetos.ly).
% ============================================================================

\header {
  title = "Prueba sembrada del cuaderno de bocetos"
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
  s1*8 |                          % c. 1   copia (Oda a la alegría)
  \mark \default
  s1*8 |                          % c. 9   arpegio puro
  \mark \default
  s1*8 |                          % c. 17  sin células que vuelvan
  \mark \default
  s1*8 |                          % c. 25  puntillo tras silencio
  \mark \default
  s1*8 |                          % c. 33  síncopas
  \mark \default
  s1*8 |                          % c. 41  descenso desde lo alto
  \bar "|."
}

% --- Violín ----------------------------------------------------------------------
violinUno = \fixed c' {
  g'4\p g' aes' bes' |            % c. 1
  bes'4 aes' g' f' |              % c. 2
  ees'4 ees' f' g' |              % c. 3
  g'4. f'8 f'2 |                  % c. 4
  g'4 g' aes' bes' |              % c. 5
  bes'4 aes' g' f' |              % c. 6
  ees'4 ees' f' g' |              % c. 7
  f'4. ees'8 ees'2 |              % c. 8
}

violinDos = \fixed c' {
  ees'4\p g' bes' g' |            % c. 9
  f'4 d' bes d' |                 % c. 10
  ees'4 g' c'' g' |               % c. 11
  f'4 d' bes2 |                   % c. 12
  ees'4 g' bes' g' |              % c. 13
  g'4 bes' aes' c'' |             % c. 14
  aes'4 f' d' f' |                % c. 15
  ees'1 |                         % c. 16
}

violinTres = \fixed c' {
  bes4.\p c'8 d'4 ees' |          % c. 17
  f'8( ees' d'2.) |               % c. 18
  c'4( g') f'8( g' ees'4) |       % c. 19
  d'1 |                           % c. 20
  r4 ees'4.( bes8 g4) |           % c. 21
  aes4( des'2) c'4 |              % c. 22
  f'8.( ees'16 c'4) d'2 |         % c. 23
  ees'2. r4 |                     % c. 24
}

violinCuatro = \fixed c' {
  r4\p bes8.( ees'16 g'2) |       % c. 25
  f'8.( ees'16 d'2.) |            % c. 26
  r4 c'8.( ees'16 g'2) |          % c. 27
  f'8.( ees'16 d'2.) |            % c. 28
  r4 bes8.( ees'16 g'2) |         % c. 29
  r4 g'8.(\< bes'16 c''2\mf) |    % c. 30
  bes'8.( aes'16 f'4) aes'8.(\> g'16 f'4) |  % c. 31
  ees'2.\p r4 |                   % c. 32
}

violinCinco = \fixed c' {
  r8\p bes8( ees'4. f'8 g'4) |    % c. 33
  r8 f'8( d'4. ees'8 f'4) |       % c. 34
  r8 g'8( ees'4. f'8 g'4) |       % c. 35
  f'4( d'2.) |                    % c. 36
  r8 bes8( ees'4. f'8 g'4) |      % c. 37
  r8 bes'8(\< g'4. aes'8 c''4\mf) |  % c. 38
  r8 aes'8( f'4.\> ees'8 d'4) |   % c. 39
  ees'2.\p r4 |                   % c. 40
}

violinSeis = \fixed c' {
  bes'2\mp( aes'4 g') |           % c. 41
  f'2( ees'4 d') |                % c. 42
  ees'2( d'4 c') |                % c. 43
  bes4( c' d'2) |                 % c. 44
  bes'2( aes'4 g') |              % c. 45
  c''2(\f bes'4 aes') |           % c. 46
  aes'2(\> f'4 d') |              % c. 47
  ees'1\p |                       % c. 48
}

violin = {
  \global
  \violinUno \violinDos \violinTres \violinCuatro \violinCinco \violinSeis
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
}

pianoIzq = {
  \clef bass \global
  \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema \pianoIzqTema
}

pianoDin = {
  s1*8\pp |                       % c. 1
  s1*8\pp |                       % c. 9
  s1*8\pp |                       % c. 17
  s1*8\pp |                       % c. 25
  s1*8\pp |                       % c. 33
  s1*8\pp |                       % c. 41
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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
