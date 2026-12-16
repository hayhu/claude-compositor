\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Intermezzo «Primera luz» · violonchelo y piano
% Plan: plan.toml (70 compases, si menor → si mayor, arco A B C B' A' + coda)
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Intermezzo «Primera luz»"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

#(set-global-staff-size 18.5)
\paper { #(set-paper-size "a4") }

global = {
  \key b \minor
  \time 3/4
}

% --- Marcas comunes: tempo, ensayo, agógica (una línea por sección) -----------
marcas = {
  \tempo "Andante con moto" 4 = 76
  s2.*2 |                                                    % c. 1   Intro
  \mark \default
  s2.*13 |                                                   % c. 3   A
  \tempoOculto 72 s2. |                                      % c. 16  hemiolia: se ensancha sin escribirlo
  \tempoOculto 68 s2. |                                      % c. 17
  \tempoOculto 72 s2. \bar "||" |                            % c. 18
  \mark \default \tempoOculto 76
  s2.*10 |                                                   % c. 19  B
  \tempoOculto 72 s2.^\markup \italic "poco rit." |          % c. 29
  \tempoOculto 64 s2. \bar "||" |                            % c. 30
  \mark \default \tempoOculto 76
  s2.^\markup \italic "a tempo" |                            % c. 31  C
  s2.*11 |                                                   % c. 32
  \tempoOculto 70 s2.^\markup \italic "allargando" |         % c. 43
  \tempoOculto 62 s2. |                                      % c. 44  clímax
  \tempoOculto 74 s2.^\markup \italic "a tempo" |            % c. 45
  \tempoOculto 76 s2. \bar "||" |                            % c. 46
  \mark \default
  s2.*6 |                                                    % c. 47  B'
  \tempoOculto 70 s2.^\markup \italic "poco rit." |          % c. 53
  \tempoOculto 62 s2. \bar "||" |                            % c. 54
  \mark \default \tempoOculto 76
  s2.^\markup \italic "a tempo" |                            % c. 55  A'
  s2.*6 |                                                    % c. 56
  \tempoOculto 72 s2. |                                      % c. 62  hemiolia
  \tempoOculto 66 s2. |                                      % c. 63
  \tempoOculto 70 s2. \bar "||" |                            % c. 64
  \mark \default
  s2.^\markup \italic "più tranquillo" |                     % c. 65  Coda
  s2.*3 |                                                    % c. 66
  \tempoOculto 62 s2.^\markup \italic "rit." |               % c. 69
  \tempoOculto 46 s2.\fermata \bar "|." |                    % c. 70
}

% ============================================================================
% VIOLONCHELO
% ============================================================================
celloIntro = \fixed c {
  \clef bass
  R2.*2 |                                % c. 1
}

celloA = \fixed c {
  \clef tenor
  % antecedente: suspiros que suben (Re, Sol, La)
  r4 fis4\p(^\markup \italic "dolce" \< b4 |     % c. 3
  d'2\! cis'4) |                         % c. 4
  r4 b4( \< e'4 |                        % c. 5
  g'2\! fis'4) |                         % c. 6
  e'4( \< fis'4 g'4 |                    % c. 7
  a'2\mp\> g'4) |                        % c. 8
  fis'4( e'4 cis'4 |                     % c. 9
  d'2\p cis'4) |                         % c. 10
  % consecuente: el tercer intento llega a Si4 y cadencia con hemiolia
  r4 fis4( \< b4 |                       % c. 11
  d'2\! cis'4) |                         % c. 12
  r4 b4( \< e'4 |                        % c. 13
  cis'4 e'4 a'4 |                        % c. 14
  b'2\mf\> a'4) |                        % c. 15
  g'2--(\! fis'4~ |                      % c. 16  hemiolia: Sol–Fa♯–Do♯ en blancas
  fis'4 cis'2-- |                        % c. 17
  b2.\p) |                               % c. 18
}

celloB = \fixed c {
  \key d \major \clef bass
  R2. |                                  % c. 19  el piano canta
  \pizz r4 cis'4-.\mp^"pizz." a4-. |     % c. 20  eco de la 3.ª que cae
  r2. |                                  % c. 21
  r4 b4-. g4-. |                         % c. 22
  r2. |                                  % c. 23
  r4 a8-. fis8-. r4 |                    % c. 24  (un tiempo más para dejar el pizz.)
  \arco "cello" a2(\mp^"arco" \< fis4 | % c. 25  contracanto que baja mientras el piano sube
  g2 d'4) |                              % c. 26  (Sol mientras suena la apoyatura Do→Si; sin 7.ª en el vc)
  e'2.( |                                % c. 27
  cis'2.\mf) |                           % c. 28  (sin Mi: Fa♯→Mi en el piano)
  ais2.(\< |                             % c. 29  (sin Do♯: Re→Do♯ en el piano)
  fis2.\mf) \breathe |                   % c. 30
}

celloC = \fixed c {
  \key g \major \clef bass
  % presentación: el motivo en mayor; el segundo intento ya no cae
  r4 d4(\pp^\markup \italic "subito pp, luminoso" g4 |   % c. 31
  b2 a4) |                               % c. 32
  r4 b4( \< d'4 |                        % c. 33
  e'2\mp c'4) |                          % c. 34
  % secuencia ascendente de 3 eslabones con el salto de 6.ª
  \clef tenor b2( \< gis'4 |             % c. 35
  a'4. g'8 e'4) |                        % c. 36
  cis'2(\mf ais'4 |                      % c. 37
  b'4. a'8 fis'4) |                      % c. 38
  d'2( \< b'4 |                          % c. 39
  c''4.\f b'8 g'4) |                     % c. 40
  a'2( \< g'4) |                         % c. 41
  g'4( bes'4 cis''4 |                    % c. 42
  b'2 d''4 |                             % c. 43  (sin 8.as paralelas con el bajo Do♯–Re)
  e''2.->\ff~ |                          % c. 44  clímax: el Mi5 se sostiene…
  e''4) d''4(\f\> c''4 |                 % c. 45  …y se vuelve nota del vi
  b'2\p a'4) |                           % c. 46  último suspiro 6–5 sobre V
}

celloBb = \fixed c {
  \key d \major \clef tenor
  % B': el tema de B en el violonchelo, comprimido
  r8 a'8(\mp b'8 a'8 fis'8 d'8 |         % c. 47  la figura de B, ahora en el vc
  e'2 fis'4) |                           % c. 48
  r8 b'8( cis''8 b'8 a'8 g'8 |           % c. 49
  fis'2\> d'4) |                         % c. 50
  % retransición: el suspiro se fragmenta sobre el pedal de Fa♯
  a'2(\p g'4) |                          % c. 51
  g'2(\p fis'4) |                        % c. 52
  d'2( cis'4) |                          % c. 53
  ais2.\pp |                             % c. 54
}

celloAa = \fixed c {
  \key b \major \clef tenor
  % A': el tema en si mayor; las notas largas ya no caen
  r4 fis4(\p^\markup \italic "dolce, sostenuto" \< b4 |   % c. 55
  cis'2.\!) |                            % c. 56
  r8 b8( \< cis'8 dis'8 e'4 |            % c. 57
  g'2.~\! |                              % c. 58  la sombra (Sol natural, iv6)…
  g'4 \< gis'4 ais'4 |                   % c. 59  …se convierte en luz por semitonos
  b'4\mf d''2) |                         % c. 60  cadencia rota: la luz de C
  cis''4(\> b'4 gis'4 |                  % c. 61
  e'2--\p dis'4~ |                       % c. 62  hemiolia: Mi–Re♯–Do♯
  dis'4 cis'2-- |                        % c. 63
  b2.) |                                 % c. 64
}

celloCoda = \fixed c {
  \clef bass
  % liquidación: solo la 2.ª descendente, cada vez más grave
  cis'2(\pp b4) |                        % c. 65
  a2( gis4) |                            % c. 66  (IV64: el Sol natural se guarda para el c. 69)
  e4( dis4 cis4 |                        % c. 67  la célula se deshace en negras
  b,2.) |                                % c. 68
  g2.^\markup \italic "morendo" \> |    % c. 69  el último recuerdo de la sombra
  \clef tenor b'2.\flageolet\ppp^\markup \italic "sul G" |   % c. 70  armónico natural (5.º parcial, cuerda Sol)
}

cello = {
  \global
  \celloIntro \celloA \celloB \celloC \celloBb \celloAa \celloCoda
}

% ============================================================================
% PIANO: MANO DERECHA
% ============================================================================
pianoDerIntro = \fixed c' {
  r4 <d' fis'>4 q |                                  % c. 1
  << { d''2( cis''4) } \\ { r4 <fis' ais'>4 q } >> | % c. 2   el suspiro, insinuado
}

pianoDerA = \fixed c' {
  % bajo y acorde: díadas en los tiempos 2 y 3, por encima del violonchelo
  r4 <d' fis'>4 q |               % c. 3   i
  r4 <a fis'>4 q |                % c. 4   v6   (sin Do♯: el vc apoya Re→Do♯)
  r4 <b e'>4 q |                  % c. 5   iv6
  r4 <ais e'>4 q |                % c. 6   V7   (sin Fa♯: el vc apoya Sol→Fa♯)
  r4 <b d'>4 q |                  % c. 7   VI
  r4 <b e'>4 q |                  % c. 8   iv   (sin Sol: el vc apoya La→Sol)
  r4 <cis' g'>4 q |               % c. 9   iio6 (sin Mi: Fa♯→Mi en el vc)
  r4 <fis' b'>4 <fis' ais'>4 |    % c. 10  Cad64 → V (sin Re ni Do♯: 6–5 en el vc, sin 8.as)
  % consecuente: las díadas pasan a corcheas a contratiempo
  r8 <d' fis'>8 r8 q8 r8 q8 |     % c. 11  i
  r8 <a fis'>8 r8 q8 r8 q8 |      % c. 12  v6
  r8 <b e'>8 r8 q8 r8 q8 |        % c. 13  iv6
  r8 <cis' e'>8 r8 q8 r8 q8 |     % c. 14  V7/III (la 7.ª, Sol, va en la m.i.)
  r8 <d' fis'>8 r8 q8 r8 q8 |     % c. 15  III  (sin La: el vc apoya Si→La)
  <cis' e'>2 <b d'>4~ |           % c. 16  hemiolia: iio6 | Cad64 (6.as con el vc, no 8.as)
  q4 <ais e'>2 |                  % c. 17  … | V7
  <fis b d'>2. |                  % c. 18  i
}

pianoDerB = \fixed c' {
  \key d \major
  % el piano canta: el suspiro invertido (la 2.ª sube)
  % el piano canta una octava más arriba, con corcheas que fluyen (contraste rítmico con A)
  r8 a'8( b'8 a'8 fis'8 d'8 |     % c. 19  I
  e'2 fis'4) |                    % c. 20  V65
  r8 b'8( cis''8 b'8 a'8 g'8 |    % c. 21  I
  fis'2 g'4) |                    % c. 22  vi | ii6
  b'2( a'4) |                     % c. 23  V7 (9–8 sobre el bajo La)
  fis'2. |                        % c. 24  CAI
  r8 fis'8( a'8 d''8 c''8 a'8 |   % c. 25  V7/IV
  c''2 b'4) |                     % c. 26  IV (Do→Si: apoyatura y 7.ª resuelta)
  r8 g'8( b'8 e''8 d''8 b'8 |     % c. 27  ii
  fis''2 e''4) |                  % c. 28  viio43/vi (9–8 sobre el bajo Mi)
  d''2( cis''4) |                 % c. 29  V/vi: el suspiro de A (Re→Do♯)
  <cis' e' ais'>2. |              % c. 30  V7 completo: se espera si menor
}

pianoDerC = \fixed c' {
  \key g \major
  <b d' g'>2. |                   % c. 31  I (sorpresa)
  <c' fis'>2. |                   % c. 32  V65 (sin La: el vc apoya Si→La)
  <b d' g'>2. |                   % c. 33  I
  <c' e'>2. |                     % c. 34  IV
  <d' e' b'>2. |                  % c. 35  V7/ii (sin la sensible: la m.d. baja mientras el vc sube)
  <c' e' a'>2. |                  % c. 36  ii
  <e' fis' cis''>2. |             % c. 37  V7/iii
  <d' fis' b'>2. |                % c. 38  iii
  \tuplet 3/2 { <f' g' d''>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { q q q } |    % c. 39  V7/IV
  \tuplet 3/2 { <e' g' c''>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { q q q } |    % c. 40  IV
  \tuplet 3/2 { <c' e' c''>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { <c' e' a'>8 q q } |   % c. 41  IV | ii65 (sin Sol: La→Sol en el vc)
  \tuplet 3/2 { <cis e g bes>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { q q q } |      % c. 42  viio7/V (arriba Si♭: sin 8.as Do♯–Re con el bajo)
  \tuplet 3/2 { <g b d'>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { <fis a c'>8 q q } | % c. 43  Cad64 | V7
  \tuplet 3/2 { <g b>8-> q q } \tuplet 3/2 { q q q } \tuplet 3/2 { q q q } |   % c. 44  I (por debajo del vc; Do→Si resuelve; sin Re bajo el Mi)
  <g b>2 <e a>4 |                % c. 45  vi | ii6
  <d fis>2. |                     % c. 46  V (sin La: 6–5 en el vc)
}

pianoDerBb = \fixed c' {
  \key d \major
  % síncopas a contratiempo
  r8 <d' fis'>4 q q8 |            % c. 47  I
  r8 <cis' g'>4 q q8 |            % c. 48  V65
  r8 <d' fis'>4 q q8 |            % c. 49  I
  r8 <d' fis'>4 q q8 |            % c. 50  vi
  r8 <e' b'>4 q q8 |              % c. 51  ii   (sin Sol: La→Sol en el vc)
  <ais cis'>2. |                  % c. 52  V/vi (sin Fa♯: Sol→Fa♯ en el vc)
  <ais e'>2. |                    % c. 53  V7/vi (sin Do♯: Re→Do♯ en el vc)
  <ais cis' e'>2. |               % c. 54
}

pianoDerAa = \fixed c' {
  \key b \major
  % contracanto en notas largas: Si–La♯–Sol♯–Sol–Fa♯, en movimiento contrario al vc
  <b dis'>2.( |                   % c. 55  I (Mi→Re♯, La♯→Si)
  fis'2. |                        % c. 56  V6
  e'2. |                          % c. 57  IV6
  e'2. |                          % c. 58  iv6
  e'2.) |                         % c. 59  V7 (la 7.ª…)
  <d' b'>4 <g' b'>2 |             % c. 60  bVI (…resuelve en Re; luego deja libre el Re5 del vc)
  gis'2. |                        % c. 61  IV   (sin Si: Do♯→Si en el vc)
  <cis' e' gis'>2 <fis b fis'>4~ |   % c. 62  hemiolia: ii6 | Cad64 (10.as con el vc)
  q4 <ais cis' e'>2 |             % c. 63  … | V7
  <b dis' fis'>2. |               % c. 64  I (Mi→Re♯, La♯→Si)
}

pianoDerCoda = \fixed c' {
  <dis' fis'>2. |                 % c. 65  I     (sin Si: Do♯→Si en el vc)
  <e' b'>2. |                     % c. 66  IV64  (sin Sol♯: La→Sol♯ en el vc)
  <fis' b'>2. |                   % c. 67  I     (sin Re♯: Mi→Re♯ en el vc)
  <e' gis'>2. |                   % c. 68  IV64
  <e' g' b'>2. |                  % c. 69  iv
  <dis' fis' b'>2. |              % c. 70  I
}

pianoDer = {
  \clef treble \global
  \pianoDerIntro \pianoDerA \pianoDerB \pianoDerC \pianoDerBb \pianoDerAa \pianoDerCoda
}

% ============================================================================
% PIANO: MANO IZQUIERDA
% ============================================================================
pianoIzqIntro = \fixed c {
  <b,, fis,>2. |                  % c. 1
  <fis,, fis,>2. |                % c. 2
}

pianoIzqA = \fixed c {
  <b,, fis,>2. |                  % c. 3
  <a,, a,>2. |                  % c. 4
  <g,, g,>2. |                    % c. 5
  <fis,, fis,>2. |                % c. 6
  <g,, g,>2. |                   % c. 7
  <e,, e,>2. |                   % c. 8
  <e,, e,>2. |                  % c. 9
  <fis,, fis,>2. |                % c. 10
  b,,4 <fis, d>2 |                % c. 11  bajo en el 1.er tiempo y 6.ª en el 2.º
  a,,4 <a, fis>2 |                % c. 12  (sin Do♯: Re→Do♯ en el vc)
  g,,4 <e, b,>2 |                 % c. 13
  a,,4 <a, g>2 |                  % c. 14  la 7.ª (Sol3)…
  d,4 <a, fis>2 |                 % c. 15  …resuelve en Fa♯3
  <e, cis>2 <fis,, fis,>4~ |      % c. 16  hemiolia
  q4 <fis, cis>2 |                % c. 17
  <b,, fis,>2. |                  % c. 18
}

pianoIzqB = \fixed c {
  \key d \major
  % arpegios de corcheas
  d,8( a, fis a, d a,) |          % c. 19
  cis,8( a, e a, g a,) |          % c. 20
  d,8( a, fis a, d a,) |          % c. 21
  b,,8( fis, b, d g, e) |         % c. 22  (ii6 completo: Sol en el bajo y Mi)
  a,,8( e, cis g e, cis) |        % c. 23
  d,8( a, fis a, d4) |            % c. 24
  d,8( a, c fis c a,) |           % c. 25
  g,,8( d, g, d g d,) |           % c. 26  (sin Si: Do→Si en la m.d.)
  e,,8( b,, e, g, b, g,) |        % c. 27
  e,8( ais, cis g cis ais,) |     % c. 28
  fis,,8( fis, ais, fis ais, fis,) |   % c. 29  (sin Do♯: Re→Do♯ en la m.d.)
  <fis,, fis,>2. |                % c. 30
}

pianoIzqC = \fixed c {
  \key g \major
  % arpegios amplios (más de una 10.ª, con pedal)
  g,,8( d, g, b, d b,) |          % c. 31
  fis,,8( d, c d c d,) |          % c. 32  (sin La: Si→La en el vc)
  g,,8( d, g, b, d b,) |          % c. 33
  c,8( g, c e g e) |              % c. 34
  e,,8( b,, e, gis, d gis,) |     % c. 35
  a,,8( e, a, c e c) |            % c. 36
  fis,,8( cis, fis, ais, e ais,) |   % c. 37
  b,,8( fis, b, d fis d) |        % c. 38
  g,,8( d, g, b, f b,) |          % c. 39
  c,8( g, c e g e) |              % c. 40
  % bajo cromático en octavas hacia el clímax
  <c, c>2 q4 |                    % c. 41
  <cis, cis>2. |                  % c. 42
  <d, d>2 q4 |                    % c. 43
  <g,, g,>2.-> |                  % c. 44
  <e, e>2 <c, c>4 |               % c. 45
  <d, d>2. |                      % c. 46
}

pianoIzqBb = \fixed c {
  \key d \major
  d,4 a, d |                      % c. 47
  cis,4 a, e |                    % c. 48
  d,4 a, d |                      % c. 49
  b,,4 fis, b, |                  % c. 50
  e,4 b, e |                      % c. 51
  <fis,, fis,>2.~ |               % c. 52  pedal de Fa♯
  q2.~ |                          % c. 53
  q2. |                           % c. 54
}

pianoIzqAa = \fixed c {
  \key b \major
  b,,8( fis, b, dis b, fis,) |    % c. 55
  ais,,8( fis, cis fis cis fis,) |    % c. 56  (la sensible, solo en el bajo)
  gis,,8( e, b, e b, e,) |        % c. 57
  g,,8( e, b, e b, e,) |          % c. 58
  fis,,8( cis, e, ais, e, cis,) | % c. 59
  <g,, g, d>2.\arpeggio |         % c. 60  bVI, abierto y arpegiado
  e,,8( gis, e gis, e gis,) |     % c. 61  (sin Si: Do♯→Si en el vc)
  <e, cis>2 <fis,, fis,>4~ |      % c. 62  hemiolia
  q4 <fis, cis>2 |                % c. 63
  b,,8( fis, b, dis b,4) |        % c. 64
}

pianoIzqCoda = \fixed c {
  b,,2.~ |                        % c. 65  pedal de tónica
  b,,2.~ |                        % c. 66
  b,,2.~ |                        % c. 67
  b,,2. |                         % c. 68
  <e,, e,>2. |                    % c. 69  iv en estado fundamental
  <b,,, b,,>2. |                  % c. 70
}

pianoIzq = {
  \clef bass \global
  \pianoIzqIntro \pianoIzqA \pianoIzqB \pianoIzqC \pianoIzqBb \pianoIzqAa \pianoIzqCoda
}

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2.\pp | s2. |                                  % c. 1–2   Intro
  s2.\pp | s2.*3 | s2.\< | s2.\p | s2.*2 |        % c. 3–10  A antecedente
  s2.\pp | s2. | s2.\< | s2. | s2.\p\> | s2. | s2. | s2.\pp |   % c. 11–18 consecuente
  s2.\mp | s2.*5 |                                % c. 19–24  B, 1.ª frase
  s2.\mp\< | s2. | s2. | s2.\mf | s2.\< | s2.\mf | % c. 25–30  B, 2.ª frase
  s2.\pp | s2. | s2.\< | s2.\mp |                 % c. 31–34  C, presentación
  s2.\< | s2. | s2.\mf | s2. |                    % c. 35–38  secuencia
  s2.\< | s2.\f | s2.\< | s2. | s2. |             % c. 39–43
  s2.\ff | s2.\f\> | s2.\p |                     % c. 44–46  clímax y descenso
  s2.\mp | s2. | s2. | s2.\> | s2. | s2.\p | s2.\> | s2.\pp |   % c. 47–54  B'
  s2.\p | s2. | s2. | s2. | s2.\< | s2.\mf | s2.\> | s2.\p | s2. | s2. |   % c. 55–64  A'
  s2.\pp | s2. | s2. | s2. | s2.\> | s2.\ppp |   % c. 65–70  Coda
}

% --- Piano: pedal (cambio con cada armonía) -----------------------------------
pianoPedal = {
  s2.\sustainOn | s2.\sustainOff\sustainOn |                                      % c. 1–2
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 3–5
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 6–8
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 9–10
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 11–13
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 14–15
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn | s4 s2\sustainOff\sustainOn |  % c. 16–17
  s2.\sustainOff\sustainOn |                                                       % c. 18
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 19–21
  s2\sustainOff\sustainOn s4\sustainOff\sustainOn | s2.\sustainOff\sustainOn |    % c. 22–23
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 24–26
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 27–29
  s2.\sustainOff\sustainOn |                                                       % c. 30
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 31–33
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 34–36
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 37–39
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 40–41
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 42–43
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 44–45
  s2.\sustainOff\sustainOn |                                                       % c. 46
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 47–49
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 50–52
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 53–54
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 55–57
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 58–60
  s2.\sustainOff\sustainOn | s2\sustainOff\sustainOn s4\sustainOff\sustainOn |    % c. 61–62
  s4 s2\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                          % c. 63–64
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn | % c. 65–67
  s2.\sustainOff\sustainOn | s2.\sustainOff\sustainOn |                            % c. 68–69
  s2\sustainOff\sustainOn s8 s8\sustainOff |                                        % c. 70
}

% ============================================================================
% ENSAMBLAJE
% ============================================================================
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
