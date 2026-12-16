\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Minueto en re, para violín y piano (a la manera del Minueto en sol BWV Anh. 114)
% Versión con piano de la v5 (dúo de violín y violonchelo): la melodía del violín, idéntica;
% el bajo del violonchelo, en la m.i. (8.ª grave en las cadencias y el clímax, como un clave con 16′;
% el bassetto del regreso, c. 14–16, en el registro de tenor); la m.d. realiza la armonía del plan
% como un continuo escrito: acordes de 2–3 voces, quietos donde el violín corre, y una línea de negras
% (La–Si–Do♯, Fa♯–Mi–Re, La–Sol–Fa♯) donde el violín se sostiene. Sin pedal.
% Plantilla: violin-piano. Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% Mapa: A1 c. 1–4 · A2 c. 5–8 (a la mayor) · B c. 9–14 · A3 c. 15–19 (regreso, con hemiolia)
% ============================================================================

\header {
  title = "Minueto en re"
  subtitle = "para violín y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, barras (una línea por sección) ------------
marcas = {
  \tempo "Tempo di minuetto" 4 = 112
  s2.*4 |                         % c. 1   A1 (c. 1–4)
  s2.*4 \bar "||"                 % c. 5   A2 (c. 5–8)
  s2.*6 |                         % c. 9   B (c. 9–14)
  s2.*3 |                         % c. 15  A3 (c. 15–19)
  s2 \tempoOculto 104 s4^\markup \italic "poco rit." |   % c. 18
  \tempoOculto 96 s2 \tempoOculto 84 s4 |                % c. 19
  \bar "|."
}

% --- Violín (idéntico a la v5) -------------------------------------------------
violinA = \fixed c' {
  fis'8\mp( e' d' cis') d'4 |       % c. 1
  a4( b) d' |                       % c. 2
  g'8( fis' e' d') e'4 |            % c. 3
  cis'2( e'4) |                     % c. 4
}
violinAdos = \fixed c' {
  a'8\mf( g' fis' e') fis'4 |       % c. 5
  b'8( a' gis' fis') gis'4 |        % c. 6
  a'4\mordent cis''4( b'8 gis') |   % c. 7
  \appoggiatura b'8 a'2. |          % c. 8
}
violinB = \fixed c' {
  cis'8( b a gis) a4 |              % c. 9
  b2\<( fis'4) |                    % c. 10
  b'8( a' g' fis') g'4 |            % c. 11
  d''8( cis'' b' a') cis''( d'') |  % c. 12
  e''2.\f\mordent |                 % c. 13
  a'2.\> |                          % c. 14
}
violinAtres = \fixed c' {
  fis'8\mp( e' d' cis') d'4 |       % c. 15
  a4( b) d' |                       % c. 16
  g'2\>( e'4~ |                     % c. 17
  e'4 cis'2) |                      % c. 18
  d'2.\p |                          % c. 19
}
violin = { \global \violinA \violinAdos \violinB \violinAtres }

% --- Piano: mano derecha (continuo escrito) ----------------------------------
pianoDerA = \fixed c' {
  <d fis a>2. |                     % c. 1   I: quieta bajo la célula
  <d fis>2. |                       % c. 2   I6 (el La lo da el violín)
  <g b>2. |                         % c. 3   ii (el Mi lo da el bajo)
  <e a>2 <e cis'>4 |                % c. 4   V42 → V (el Do♯ del V42 lo da el violín)
}
pianoDerAdos = \fixed c' {
  <a d'>2. |                        % c. 5   IV6 de la: el Do♯ sube a Re
  <e b>2. |                         % c. 6   V de la (el Sol♯ lo da el violín)
  <fis d'>4 <e a> <e d'> |         % c. 7   IV I6 V7, en negras con el bajo
  <e cis'>4( <d b> <cis a>) |       % c. 8   la respuesta: Do♯–Si–La bajo el La5 tenido
}
pianoDerB = \fixed c' {
  <e a>4 r2 |                       % c. 9   el violín, solo en su grave
  fis4( e d) |                      % c. 10  Fa♯–Mi–Re bajo el Si4 tenido
  <d g b>2 <g b>4 |                 % c. 11  quieta: las dos voces en 10.as
  <d fis b>4 <d g b> <e a> |        % c. 12  vi IV V, en el pulso
  <e a>4( <e b> <e cis'>) |         % c. 13  la respuesta bajo el Mi6 (clímax)
  <cis' e'>2 e'4 |                  % c. 14  V7: encima del bajo que baja
}
pianoDerAtres = \fixed c' {
  <fis a>2. |                       % c. 15  bassetto: el piano, fino
  R2. |                             % c. 16  tasto solo: el bajo en el tenor
  <d g b>2 <e g b>4~ |              % c. 17  hemiolia: IV6 | ii6
  <e g b>4 <e g a>2 |               % c. 18  ii6 | V7 (el Sol preparado)
  <d fis a>4( <d g> <d fis>) |      % c. 19  I: La–Sol–Fa♯ bajo el Re5 tenido
}
pianoDer = { \clef treble \global \pianoDerA \pianoDerAdos \pianoDerB \pianoDerAtres }

% --- Piano: mano izquierda (el bajo del violonchelo de la v5) -----------------
pianoIzqA = \fixed c {
  d2. |                             % c. 1
  fis8( e d cis) d4 |               % c. 2
  e2. |                             % c. 3
  g8( fis e d) <a,, a,>4 |          % c. 4   SC: la 8.ª grave
}
pianoIzqAdos = \fixed c {
  fis2. |                           % c. 5
  e2. |                             % c. 6
  d4 cis e |                        % c. 7
  a8( gis fis e) <a,, a,>4 |        % c. 8   CAP en la: la 8.ª grave
}
pianoIzqB = \fixed c {
  a4-. cis-. cis'-. |               % c. 9
  d'8( cis' b ais) b4 |             % c. 10
  g8( fis e d) e4 |                 % c. 11
  b8( a g fis) a( b) |              % c. 12
  <cis cis'>8( <b, b> <a, a> <g, g>) <a, a>4 |   % c. 13  clímax: en 8.as
  \clef treble a'8( g' fis' e' d' cis') |        % c. 14  hacia el bassetto
}
pianoIzqAtres = \fixed c {
  d'2. |                            % c. 15
  fis'8( e' d' cis') d'4 |          % c. 16
  \clef bass <b,, b,>2 <g,, g,>4~ | % c. 17  hemiolia, en 8.as
  <g,, g,>4 <a,, a,>2 |             % c. 18
  d4 a, <d,, d,>4 |                 % c. 19  CAP: la 8.ª grave al final
}
pianoIzq = { \clef bass \global \pianoIzqA \pianoIzqAdos \pianoIzqB \pianoIzqAtres }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\p | s2. | s2. | s2. |                       % c. 1–4
  s2.\mp | s2. | s2. | s2. |                      % c. 5–8
  s2. | s2.\< | s2. | s2. |                       % c. 9–12
  s2.\f | s2.\> |                                 % c. 13–14
  s2.\p | s2. | s2.\> | s2. | s2.\pp |            % c. 15–19
}

% --- Piano: pedal (sin pedal: continuo de clave) ------------------------------
pianoPedal = {
  s2.*19 |                                        % c. 1–19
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
