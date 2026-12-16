\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% CSÁRDÁS · para violonchelo y piano · sol menor · 133 c. (lassú 4/4, c. 1–16; friss 2/4, c. 17–133)
% Plan: plan.toml · material: tematico.md · particella: particella.ly
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Csárdás"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

% --- Marcas comunes: tempo, ensayo, barras ---------------------------------------
marcas = {
  \tempo "Lento, rubato (lassú)" 4 = 58
  \mark \default
  s2 \tempoOculto 52 s2 \tempoOculto 58 |           % c. 1   Intro: a capriccio
  s1 |                                              % c. 2
  \mark \default
  s1 |                                              % c. 3   La
  s1 |                                              % c. 4
  s1 |                                              % c. 5
  s2^\markup \italic "allarg." \tempoOculto 48 s4 \tempoOculto 40 s4 |   % c. 6   el armónico
  \mark \default
  \tempoOculto 58 s1^\markup \italic "a tempo" |    % c. 7   La2
  s1 |                                              % c. 8
  s1 |                                              % c. 9
  s4^\markup \italic "rit." \tempoOculto 50 s4 \tempoOculto 42 s4 \tempoOculto 34 s4 |   % c. 10  calderón
  \mark \default
  \tempo "Più appassionato" 4 = 63
  s1 |                                              % c. 11  Lb
  s1 |                                              % c. 12
  s2. \tempoOculto 34 s4 |                          % c. 13  calderón en la cima
  \tempoOculto 60 s1^\markup \italic "a tempo" |  % c. 14
  \mark \default
  \tempo "Cadenza, ad lib. — accel." 4 = 50
  s4 \tempoOculto 56 s4 \tempoOculto 64 s4 \tempoOculto 74 s4 |   % c. 15  Cad
  \tempoOculto 84 s2 \tempoOculto 70 s4 \tempoOculto 32 s4 |      % c. 16  calderón
  \bar "||"
  \time 2/4
  \mark \default
  \tempo "Allegro (friss)" 4 = 126
  s2*8 |                                            % c. 17  F1
  \tempoOculto 132 s2^\markup \italic "poco a poco più mosso" s2*9 |   % c. 25
  \tempoOculto 136 s2*2 |                           % c. 35  moto perpetuo: sin frenazo
  \tempoOculto 140 s2*2 |                           % c. 37
  \mark \default
  \tempo "Più mosso" 4 = 144
  s2*16 |                                           % c. 39  F2
  \tempoOculto 130 s2^\markup \italic "rit." |      % c. 55
  \tempoOculto 116 s2 |                             % c. 56
  \tempoOculto 100 s2 |                             % c. 57
  \tempoOculto 72 s4 \tempoOculto 40 s4 |           % c. 58  calderón
  \mark \default
  \tempo "Meno mosso, quasi lento" 4 = 84
  s2*10 |                                           % c. 59  Meno
  \tempoOculto 76 s2^\markup \italic "rit." |       % c. 69
  \tempoOculto 64 s2 |                              % c. 70  el armónico
  \tempoOculto 84 s2^\markup \italic "a tempo" |    % c. 71
  \tempoOculto 100 s2^\markup \italic "accel." |    % c. 72
  \mark \default
  \tempo "Tempo I" 4 = 138
  s2*6 |                                            % c. 73  F3
  \tempoOculto 140 s2^\markup \italic "accel. poco a poco" s2 |   % c. 79  stretto
  \tempoOculto 142 s2*2 |                           % c. 81
  \tempoOculto 144 s2*2 |                           % c. 83
  \tempoOculto 146 s2*2 |                           % c. 85
  \tempoOculto 148 s2*2 |                           % c. 87
  \tempoOculto 150 s2*2 |                           % c. 89  el accelerando se para en 150
  \mark \default
  s2*12 |                                           % c. 91  clímax: el lassú en aumentación
  \tempoOculto 146 s2^\markup \italic "rit." |      % c. 103
  \tempoOculto 140 s2 |                             % c. 104
  \tempoOculto 126 s2 |                             % c. 105
  \tempoOculto 112 s2 |                             % c. 106
  \tempoOculto 96 s2 |                              % c. 107
  s4 \tempoOculto 30 s4 |                           % c. 108 silencio general
  \bar "||"
  \mark \default
  \tempo "Presto" 4 = 176
  s4 \tempoOculto 40 s4 |                           % c. 109 el armónico
  \tempoOculto 176 s2^\markup \italic "stringendo poco a poco" s2*3 |   % c. 110 Coda
  \tempoOculto 180 s2*4 |                           % c. 114
  \tempoOculto 184 s2*4 |                           % c. 118
  \tempoOculto 188 s2*4 |                           % c. 122
  \tempoOculto 192 s2*5 |                           % c. 126 el descenso
  s2*2 |                                            % c. 131 martillos
  s4 \tempoOculto 120 s4 |                          % c. 133
  \bar "|."
}

% --- Violonchelo --------------------------------------------------------------
celloLassu = \fixed c {
  \key g \minor \time 4/4
  R1 |                                                               % c. 1
  c,4--\fp^\markup \italic "a capriccio" es,16( fis,8.)-> g,2--\> |  % c. 2   iv64: X' en la cuerda Do
  \grace a,16 bes,16(\p^\markup \italic "sul G, espressivo" cis8.)-> d4--~ d16( es d c) bes,8.\turn( a,16) |  % c. 3   X
  g,2--\< r4\! r8 d8( |                                              % c. 4
  es16 fis8.)-> g4--~ g8.( f32 es) d8.\prall( c16) |                 % c. 5   X'
  bes,8.(\> a,16) g,4(\! \clef tenor b'2\flageolet\pp)^\markup \italic "arm." \clef bass |  % c. 6   el armónico fantasma
  bes,2(\pp c2) |                                                    % c. 7   contracanto
  es2( c2) |                                                         % c. 8
  g2( es2) |                                                         % c. 9
  c4( a,2.)\fermata |                                                % c. 10  CF: Do3 → La2 (sin 8.as con la m.d.)
  es,16(\mf^\markup \italic "sul C" fis,8.) \tuplet 5/4 { g,16( a,^\markup \italic "sul G" bes, c d } e4--)\glissando g4-- |  % c. 11  VI IV
  a4.--(\< g16 e) es8.( f16) g8( bes16 c') |                         % c. 12  IV iv6
  \clef tenor es'8.( d'16) c'8.( d'16) \tuplet 6/4 { es'16( f' es' f' es' f' } g'4)\f\fermata |  % c. 13  cima del lassú
  \tuplet 6/4 { e'16(\> cis' bes \clef bass g e cis } d2.)\p |       % c. 14  V
  es16(\p^\markup \italic "ad lib." fis8.) g4 es16(\< fis g8) \tuplet 3/2 { es16( fis g } \tuplet 3/2 { es fis g) } |  % c. 15  V9
  fis16( g a c') bes16( cis' d'8) d'8-.\mf d'-. d'4\fermata |        % c. 16  SC: la cabeza del friss
}

% ============================== FRISS (c. 17–116) ==============================

celloFriss = \fixed c {
  % --- F1: friss, oleada I (sol menor)
  \time 2/4
  R2 |                                                % c. 17  i: el cimbalom solo
  R2 |                                                % c. 18
  \clef tenor bes16-.(\p^\markup \italic "spicc." cis'-.) d'8-. d'-. d'-. |   % c. 19  i: X con la nota larga hecha notas repetidas
  es'8( d') bes-. g-. |                               % c. 20  i6
  es'16( fis') g'8-. g'-. g'-. |                      % c. 21  VI6: X'
  a'8( g') es'-. c'-. |                               % c. 22  iv6
  d'16-. d'-. d'-. d'-. c'( bes a bes) |              % c. 23  V7
  a8( fis) d4-> |                                     % c. 24  SC: bokázó
  bes16(\mf cis') <d d'>8-. <d d'>-. <d d'>-. |       % c. 25  i: dobles cuerdas con el Re al aire
  es'8( d') g'-. d'-. |                               % c. 26  i6
  es'16( fis') g'8-. <d g'>-. <d g'>-. |              % c. 27  VI6
  a'4->(\f g'8) es'-. |                               % c. 28  iv: cima de F1 (La4)
  e'16( d' e' g') bes8-. g-. |                       % c. 29  viio7/V
  d'16( c' bes a) bes8( a) |                          % c. 30  V7
  g8-. es'-. es'16( d' c' bes) |                      % c. 31  CR:VI
  c'8-. es'-. g'16( f' es' d') |                      % c. 32  iv6
  c'16( bes a bes) c'8-. bes-. |                     % c. 33  V7: la 7.ª baja por grado
  g8-. d-. g4-> |                                     % c. 34  CAP:i
  d'16(\f^\markup \italic "moto perpetuo" es' d' bes c' d' bes a) |   % c. 35  i: la cola del lassú (c. 3) en semicorcheas
  g16( bes d' bes c' d' es' f') |                     % c. 36  i6
  es'16( d' es' c' bes c' d' bes) |                   % c. 37  V7/III
  f16( a c' es' d' c' bes c') |                       % c. 38  V7/III: sin frenazo, entra en la oleada II
  % --- F2: Più mosso (Si♭ mayor)
  \key bes \major
  <f d'>8-.\f <f d'>-. d'16( e' f'8) |               % c. 39  I: 6.as en el tiempo fuerte, la célula en el 2.º
  <es a>8-. <es a>-. c'16( d' es'8) |                % c. 40  V43: Mi♭ y el La al aire (sin 8.as directas)
  d'8-. <d bes>-. bes16( c' d'8) |                   % c. 41  I6
  \clef tenor es'8.( f'16) g'8-. es'-. |              % c. 42  IV6
  c'8-. g-. es'16( d' c'8) |                         % c. 43  ii6
  c'16( bes c' es') d'8( c') |                       % c. 44  V65
  f'8->( es'16 d') c'8-. a-. |                       % c. 45  V7
  bes8-. d'-. d'4-> |                                % c. 46  CAI: la melodía en 3̂
  \clef bass bes,16-.\p^\markup \italic "bariolage" d-. bes,-. d-. bes,-. d-. bes,-. d-. |   % c. 47  I: el piano toma el tema; Re3 al aire
  f16-. c-. f-. c-. f-. c-. f-. c-. |                % c. 48  V7
  d16-. bes,-. d-. bes,-. f-. bes,-. d-. bes,-. |      % c. 49  I6
  es16-. g,-. es-. g,-. es-. bes,-. es-. bes,-. |      % c. 50  IV6
  \clef tenor es'16(\< f') g'8-. g'-. g'-. |          % c. 51  IV: primer eslabón
  fis'16( g') a'8-. a'-. a'-. |                      % c. 52  V7/vi: segundo eslabón
  bes'4->(\f a'8) g'-. |                             % c. 53  vi: cima de F2 (Si♭4), el tercero se rompe
  g'16(\> es' c' es') d'8( c') |                     % c. 54  ii6
  f'8-> es'16( d' c'8) a-. |                         % c. 55  V7: frenazo
  es'16( d' c' d') c'8-. a-. |                       % c. 56  V65
  c'4--( es'4--) |                                   % c. 57  V7
  d'2\p\fermata |                                    % c. 58  CR:III → Re mayor
  % --- Meno mosso (Re mayor, con Si♭): canta el violonchelo, 6 + 8
  \key d \major
  bes16(\pp^\markup \italic "sul A, sul tasto" cis'8.) d'4~ |   % c. 59  iv64: el tema, ahora ♭6̂–7̂–1̂
  d'8.( e'16) fis'8( a') |                           % c. 60  I
  a'4\flageolet( g'8 fis') |                         % c. 61  I6: armónico en la nota larga
  g'4( e'8 d') |                                     % c. 62  iv6
  cis'8.( d'16) e'8( cis') |                         % c. 63  V
  d'2\flageolet |                                    % c. 64  CAP:I (Re, el 5̂ de toda la obra)
  a'4\flageolet(\p fis'8 e') |                       % c. 65  I
  fis'8.( e'16) g'8( e') |                           % c. 66  I6 (el Fa♯ en el tiempo: sin apoyatura contra el bajo)
  f'4( d'8 bes) |                                    % c. 67  bVI
  c'8.( d'16) f'8( bes') |                           % c. 68  bVI: cima del Meno (Si♭4)
  bes'8( g' d' bes) |                                % c. 69  iv: el piano tiene el Si♭3...
  \clef bass g,4(\pp \clef tenor b'4\flageolet) |    % c. 70  IV: ...y lo sube a Si♮3 bajo el armónico
  d'2\flageolet |                                    % c. 71  PL:I
  d'4\flageolet r4 |                                 % c. 72  V7/IV
  % --- F3: Tempo I (sol menor)
  \key g \minor
  \clef bass d16-.\p^\markup \italic "bariolage" g-. d-. bes-. d-. g-. d-. bes-. |   % c. 73  i: el piano canta; Re3 al aire
  bes,16-. g-. bes,-. d-. g-. d-. bes,-. d-. |        % c. 74  i6
  g,16-. es-. g,-. bes,-. g,-. es-. g,-. bes,-. |    % c. 75  VI6: Sol2 al aire
  c16-. es-. g,-. es-. c-. g,-. es-. g,-. |          % c. 76  iv
  d16-. a-. d'-. a-. d-. a-. d'-. a-. |              % c. 77  V65: Re3 y La3 al aire
  d16-. g-. d-. bes-. d-. g-. d-. bes-. |            % c. 78  i
  d16(\p^\markup \italic "sempre leggiero" g d g a bes a g) |   % c. 79  i6: moto perpetuo; la m.i. entra con la cabeza del friss
  d16( es d g a bes a f) |                           % c. 80  i
  g16( c' g es f g a bes) |                          % c. 81  iv: 2.ª entrada (m.d.)
  c'16( bes c' g a bes c' d') |                      % c. 82  iv
  bes16(\mf^\markup \italic "la célula" cis') d'8-. d'-. d'-. |   % c. 83  III6: 3.ª entrada: el violonchelo rompe la secuencia
  g16( bes es' bes c' bes g f) |                     % c. 84  VI
  d'16( g bes g d' g bes g) |                        % c. 85  i
  d16-.^\markup \italic "bariolage" a-. d-. a-. d-. a-. d-. a-. |   % c. 86  V: Re y La al aire
  a16-. d-. a-. d-. a-. d-. a-. d-. |                % c. 87  V
  a16( d' a d' e' d' e' fis') |                      % c. 88  V
  \clef tenor c'16( d' fis' a' c'' a' fis' a') |     % c. 89  V7
  fis'16( a' c'' bes' a'8) r8\breathe |              % c. 90  V7: cesura
  bes'4\p^\markup \italic "subito p, sostenuto, sul A" cis''4~\< |   % c. 91  i: CLÍMAX, el lassú en aumentación
  cis''2 |                                           % c. 92  viio43/V
  d''2~ |                                            % c. 93  V6: Re5, cuatro compases
  d''2~ |                                            % c. 94  i
  d''2~ |                                            % c. 95  III6
  d''2 |                                             % c. 96  i6
  es''2~\ff |                                        % c. 97  VI: Mi♭5, cuatro compases
  es''2~ |                                           % c. 98  VI
  es''2~ |                                           % c. 99  iv7
  es''2 |                                            % c. 100 V9: el Mi♭ es la 9.ª menor
  d''2~ |                                            % c. 101 V7: Mi♭ → Re, el suspiro ♭6̂–5̂
  d''2 |                                             % c. 102 V7
  bes'16(\f cis'') d''8-. d''-. r8 |                 % c. 103 i: liquidación, X entera
  \clef bass bes16( cis') d'8-. r4 |                 % c. 104 i6: sin cola
  r8 cis'16(\> d') r8 cis16( d) |                    % c. 105 i: solo el chasquido
  r8 fis,16( g,) r4 |                                % c. 106 iv
  r8 cis,16(\p d,) r4 |                              % c. 107 V7
  <d, a,>4 r4\fermata |                              % c. 108 SC:V7 y silencio general
  % --- Coda: Presto (Sol mayor)
  \key g \major
  g,4(\pp \clef tenor b'4\flageolet\fermata) |       % c. 109 I: el armónico, por fin con su acorde
  d'16(\f^\markup \italic "moto perpetuo, sul D e A" g' d' g' a' g' fis' g') |   % c. 110 I6: el tema del friss pasa a la m.i.
  e'16( b e' g' fis' e' dis' e') |                   % c. 111 vi
  g'16( c'' g' e' fis' g' a' b') |                   % c. 112 IV6
  c''16( a' e' a' g' a' b' c'') |                    % c. 113 ii
  d''16( a' fis' a' b' a' g' fis') |                 % c. 114 V7
  g'16( d' b d' e' fis' g' a') |                     % c. 115 I6
  b'16( e' b' g' a' b' c'' b') |                     % c. 116 vi
  a'16( e' a' c'' b' a' g' fis') |                   % c. 117 ii
  bes'16( es' g' es' f' g' as' g') |                 % c. 118 bVI: la última sombra
  g'16( bes es' bes g' bes' as' g') |                % c. 119 bVI
  c''16(\< g' e' g' a' g' fis' e') |                 % c. 120 IV6
  e'16( a' c'' a' b' c'' b' a') |                  % c. 121 ii6
  d''16( a' fis' a' d'' a' fis' a') |                % c. 122 V
  fis'16( a' d'' a' fis' a' c'' a') |                  % c. 123 V
  c''16( d'' c'' a' b' a' c'' b') |                  % c. 124 V7
  c''16( a' fis' a' d' fis' d' c') |                % c. 125 V7
  \clef bass b16(\ff g d g b g d g) |                         % c. 126 I6: el descenso lo canta el piano; el violonchelo, debajo
  e16( g c' g e g e g) |                              % c. 127 IV
  d16( g b g d g b g) |                              % c. 128 Cad64
  fis16( a c' a d a d c') |                          % c. 129 V7: la 7.ª (Do4) baja a Si3 en su voz
  b16( g d g b, d g, d) |                            % c. 130 CAP:I
  <a, fis>8->\ff^\markup \italic "marcatissimo" r8 <d c'>8-> r8 |   % c. 131 V7: martillos
  <g, d b>4->\arpeggio <g, d b>4->\arpeggio |        % c. 132 I
  <g, d b>4->\arpeggio r4 |                          % c. 133 I
}

pianoDerFriss = \fixed c' {
  % --- F1
  \time 2/4
  r16 <bes d'>16-. <bes d'>-. <bes d'>-. \acciaccatura cis'8 <bes d'>8-> r8 |   % c. 17  cimbalom
  r16 <bes d'>16-. <bes d'>-. <bes d'>-. \acciaccatura cis'8 <bes d'>8-> r8 |   % c. 18
  r16 <bes d'>16-. <bes d'>-. <bes d'>-. \acciaccatura cis'8 <bes d'>8-> r8 |   % c. 19
  r16 <g bes>16-. <g bes>-. <g bes>-. \acciaccatura a8 <g bes>8-> r8 |       % c. 20
  r16 <bes es'>16-. <bes es'>-. <bes es'>-. \acciaccatura d'8 <bes es'>8-> r8 |  % c. 21
  r16 <c' es'>16-. <c' es'>-. <c' es'>-. \acciaccatura d'8 <c' es'>8-> r8 |    % c. 22
  r16 <d' fis'>16-. <d' fis'>-. <d' fis'>-. \acciaccatura g'8 <d' fis'>8-> r8 |  % c. 23
  <a d'>8-> r8 <a d'>8-> r8 |                                                   % c. 24
  r4 \acciaccatura fis'8 <bes d' g'>8-> r8 |          % c. 25  apoyatura en la 2.ª parte
  r4 \acciaccatura cis'8 <bes d'>8-> r8 |             % c. 26
  r4 \acciaccatura d'8 <bes es'>8-> r8 |              % c. 27
  r4 \acciaccatura d'8 <c' es'>8-> r8 |               % c. 28
  r4 \acciaccatura fis'8 <cis' e' g'>8-> r8 |       % c. 29
  r4 \acciaccatura gis8 <c' d' fis'>8-> r8 |         % c. 30  sin La: el Si♭3 del violonchelo es apoyatura
  r4 \acciaccatura d'8 <g bes es'>8-> r8 |            % c. 31
  r4 \acciaccatura d'8 <c' es'>8-> r8 |               % c. 32
  r4 <fis a d'>8-> r8 |                               % c. 33
  r4 \acciaccatura fis'8 <bes d' g'>8-> r8 |          % c. 34
  r4 \acciaccatura fis'8 <bes d' g'>8-> r8 |          % c. 35  sigue el acento en la 2.ª parte
  r4 \acciaccatura cis'8 <bes d'>8-> r8 |             % c. 36
  r4 <a c'>8-> r8 |                                   % c. 37
  r4 <a c' f'>8-> r8 |                                % c. 38
  % --- F2 (esztam: acordes a contratiempo, el 2.º con apoyatura)
  \key bes \major
  r8 <bes d' f'>8-. r8 \acciaccatura e'8 <bes d' f'>8-> |   % c. 39
  r8 <c' f'>8-. r8 \acciaccatura e'8 <c' f'>8-> |       % c. 40
  r8 <bes d' f'>8-. r8 \acciaccatura e'8 <bes d' f'>8-> |   % c. 41
  r8 <bes es' g'>8-. r8 \acciaccatura fis'8 <bes es' g'>8-> |   % c. 42
  <c' es' g'>8-. r8 r8 \acciaccatura fis'8 <c' es' g'>8-> |   % c. 43  esztam en el tiempo y en la última corchea
  <c' f'>8-. r8 r8 \acciaccatura e'8 <c' f'>8-> |           % c. 44
  <a c' f'>8-. r8 r8 \acciaccatura e'8 <c' f'>8-> |         % c. 45
  r8 <bes d' f'>8-. <bes d' f'>4-> |                        % c. 46
  <d d'>8-. <d d'>-. <d d'>16( <e e'> <f f'>8) |            % c. 47  el piano canta el tema en 8.as
  <a, a>8-. <c c'>-. <c c'>16( <d d'> <es es'>8) |          % c. 48
  <d d'>8-. <f f'>-. <bes, bes>16( <c c'> <d d'>8) |        % c. 49
  <es es'>8( <d d'>) <bes, bes>-. <g, g>-. |                % c. 50
  <g, bes, es>4-> r4 |                                      % c. 51  acordes por debajo de la cima; el bajo imita la célula
  <a, c>4-> r4 |                                            % c. 52
  <g, bes,>4-> r4 |                                         % c. 53
  <g, c>4-> r4 |                                            % c. 54
  <a c' f'>8-. r8 <a c' f'>8-. r8 |                         % c. 55  frenazo: deja de golpear
  <f c'>4 <f c'>4 |                                         % c. 56
  <f a>2 |                                                  % c. 57
  <fis a>2\fermata |                                         % c. 58  Re mayor
  % --- Meno mosso: el violonchelo canta; el piano, halo agudo y arpegio en el bajo
  \key d \major
  bes'4( a'4) |                                             % c. 59  contracanto, una 8.ª por encima del canto
  a'4( fis'4) |                                             % c. 60
  g'4( fis'4) |                                             % c. 61
  bes'4( a'4) |                                               % c. 62
  a'4( g'4) |                                               % c. 63
  fis'2 |                                                   % c. 64
  r8 fis'8( g' e') |                                        % c. 65  contracanto por encima del canto
  d'4( a4) |                                             % c. 66
  r8 d'8( c' bes) |                                         % c. 67
  bes4( c'8 d') |                                           % c. 68
  <bes, d g>2 |                                             % c. 69  el Si♭3...
  <b, d g>2 |                                               % c. 70  ...sube a Si♮3 bajo el armónico
  <a, d fis>2 |                                             % c. 71
  <fis a c'>2 |                                             % c. 72
  % --- F3: el tema del friss en el piano, en 8.as
  \key g \minor
  <bes, bes>16-.( <cis cis'>-.) <d d'>8-. <d d'>-. <d d'>-. |   % c. 73
  <es es'>8( <d d'>) <bes, bes>-. <g, g>-. |                % c. 74
  <es es'>16( <fis fis'>) <g g'>8-. <g g'>-. <g g'>-. |     % c. 75
  <a a'>8( <g g'>) <es es'>-. <c c'>-. |                    % c. 76
  <d d'>16( <c c'> <bes, bes> <a, a>) <c c'>8( <a, a>) |    % c. 77
  <g, g>8-. <d d'>-. <g, g>4 |                              % c. 78
  <d d'>8.-> q8.-> q8-> |                                   % c. 79  hemiolia 3+3+2 en 8.as
  <bes, bes>8.-> q8.-> q8-> |                               % c. 80
  es16(-> fis) g8-. g-. g-. |                               % c. 81  2.ª entrada de la cabeza (m.d.)
  <es es'>8.-> q8.-> q8-> |                                 % c. 82
  R2 |                                                      % c. 83  (entra el violonchelo)
  <g bes>2 |                                                % c. 84
  bes16(-> cis') d'8-. d'-. d'-. |                          % c. 85  entradas cada compás
  R2 |                                                      % c. 86
  d16(-> f) fis8-. fis-. fis-. |                            % c. 87
  r4 a16(-> c') d'8-. |                                     % c. 88  cada medio compás
  <a d'>4-> q4-> |                                          % c. 89
  q8-> q-> q-> r8 |                                         % c. 90  cesura
  \clef bass <bes,, bes,>16(-> <cis, cis>) <d, d>8-. <c, c>-. <bes,, bes,>-. |   % c. 91  contracanto en 8.as: la célula del friss, por debajo del lassú aumentado
  e16(-> fis) g8-. bes-. a-. |                              % c. 92
  <a,, a,>16(-> <c, c>) <d, d>8-. <c, c>-. <a,, a,>-. |     % c. 93
  <bes,, bes,>16(-> <c, c>) <d, d>8-. <es, es>-. <d, d>-. | % c. 94
  <d, d>16(-> <es, es>) <f, f>8-. <es, es>-. <d, d>-. |     % c. 95
  <g, g>16(-> <a, a>) <bes, bes>8-. <a, a>-. <g, g>-. |     % c. 96
  <es, es>16(-> <f, f>) <g, g>8-. <f, f>-. <es, es>-. |     % c. 97  X' bajo el Mi♭5
  <g, g>16(-> <f, f>) <es, es>8-. <f, f>-. <g, g>-. |       % c. 98
  \clef treble es16(-> fis) g8-. g-. g-. |                               % c. 99  iv7: la célula, bajo el Mi♭5
  d16(-> f) fis8-. fis-. fis-. |                            % c. 100 V9
  d16(-> f) fis8-. fis-. fis-. |                            % c. 101 V7
  d16(-> f) fis8-. fis-. r8 |                               % c. 102
  <bes, g>8-> r8 r4 |                                       % c. 103
  R2 |                                                      % c. 104
  r4 <g bes>8-. r8 |                                        % c. 105
  r8 <c es>8-. r4 |                                         % c. 106
  r4 <fis a c'>8-. r8 |                                     % c. 107
  <fis a c'>4 r4\fermata |                                  % c. 108
  % --- Coda
  \key g \major
  <g, b, d g>2\arpeggio |                                   % c. 109
  R2 |                                                      % c. 110 la m.d. calla: el tema, en la m.i.
  R2 |                                                      % c. 111
  R2 |                                                      % c. 112
  R2 |                                                      % c. 113
  R2 |                                                      % c. 114
  R2 |                                                      % c. 115
  R2 |                                                      % c. 116
  R2 |                                                      % c. 117
  r4 <bes es'>16-> q-. r8 |                               % c. 118 címbalo corto
  <bes es'>16-> q-. r8 r4 |                               % c. 119
  r4 <g c'>16-> q-. r8 |                                    % c. 120
  r4 <a c'>16-> q-. r8 |                                    % c. 121
  <d a>8-> r8 <d a>8-> r8 |                                 % c. 122
  <d a>8-> r8 <d a>8-> r8 |                                 % c. 123
  <d fis a>8-> r8 <d fis a>8-> r8 |                         % c. 124
  <d a>8-> q-> q-> r8 |                                     % c. 125
  <d d'>4-> <b, b>8-. <d d'>-. |                            % c. 126 el descenso Re–Do–Si–La–Sol, en 8.as
  <c c'>4-> <g, g>8-. <c c'>-. |                            % c. 127
  <b, b>4-> <d, d>8-. <g, g>-. |                            % c. 128
  <a, a>4-> <fis, fis>8( <a, a>) |                          % c. 129
  <g, g>4-> <d, d>8-. <g, g>-. |                            % c. 130
  <a d'>8-> r8 <a d'>8-> r8 |                               % c. 131 martillos
  <g b d'>4-> <g b d'>4-> |                                 % c. 132
  <g b d'>4-> r4 |                                          % c. 133
}

pianoIzqFriss = \fixed c {
  % --- F1
  \time 2/4
  g,16-. d-. g,-. d-. g,-. d-. g,-. d-. |             % c. 17  trémolo medido de bordón
  g,16-. d-. g,-. d-. g,-. d-. g,-. d-. |             % c. 18
  g,16-. d-. g,-. d-. g,-. d-. g,-. d-. |             % c. 19
  bes,16-. g-. bes,-. g-. bes,-. g-. bes,-. g-. |     % c. 20
  g,16-. es-. g,-. es-. g,-. es-. g,-. es-. |         % c. 21
  es,16-. c-. es,-. c-. es,-. c-. es,-. c-. |         % c. 22
  d,16-. a,-. d,-. a,-. d,-. a,-. d,-. a,-. |         % c. 23
  d,8-> r8 <d, a,>8-> r8 |                            % c. 24  bokázó
  g,8-. d-. bes,-. d-. |                              % c. 25  el bajo camina
  bes,8-. d-. g,-. bes,-. |                           % c. 26
  g,8-. es-. g,-. bes,-. |                            % c. 27
  c,4-> es,8-. g,-. |                                 % c. 28
  cis,8-. e,-. g,-. bes,-. |                          % c. 29
  d,4. d,8 |                                          % c. 30
  es,4. es,8 |                                        % c. 31
  es,8-. c-. g,-. c-. |                               % c. 32
  d,4 d,,4 |                                          % c. 33
  g,,4 g,8 r8 |                                       % c. 34
  g,8-. d-. bes,-. d-. |                              % c. 35  el bajo sigue andando
  bes,8-. d-. g,-. bes,-. |                           % c. 36
  f,8-. c-. f,-. c-. |                                % c. 37
  f,,8-. c,-. f,-. c,-. |                             % c. 38
  % --- F2
  \key bes \major
  <bes,, bes,>8-. r8 <f, f>8-. r8 |                   % c. 39  esztam
  c,8-. r8 <f, f>8-. r8 |                             % c. 40
  d,8-. r8 bes,,8-. r8 |                              % c. 41
  g,,8-. r8 es,8-. r8 |                               % c. 42
  es,8-. r8 c,8-. r8 |                                % c. 43
  a,,8-. r8 f,8-. r8 |                                % c. 44
  f,,8-. r8 f,8-. r8 |                                % c. 45  (sin 8.as por movimiento contrario)
  bes,,8-> r8 <bes,, bes,>4-> |                       % c. 46
  bes,,4-- r4 |                                       % c. 47
  f,,4-- r4 |                                         % c. 48
  d,4-- r4 |                                          % c. 49
  g,,4-- r4 |                                         % c. 50
  es,8-> r8 es16( f) g8-. |                           % c. 51  la célula, imitada en el bajo
  d,8-> r8 fis16( g) a8-. |                           % c. 52
  g,,8-> r8 d,8-. r8 |                                % c. 53
  es,8-> r8 c8-. r8 |                                 % c. 54
  f,,8 c, f, c, |                                     % c. 55
  a,,4 c,4 |                                          % c. 56
  f,,2 |                                              % c. 57
  d,2\fermata |                                       % c. 58
  % --- Meno mosso: arpegio en el bajo, sin «um-pa»
  \key d \major
  d,8( g, d4) |                                       % c. 59
  d,8( a, fis4) |                                     % c. 60
  fis,8( d a4) |                                      % c. 61
  bes,,8( g, d4) |                                    % c. 62
  a,,8( e, a,4) |                                     % c. 63
  d,8( a, d4) |                                       % c. 64
  d,2 |                                               % c. 65
  fis,2 |                                             % c. 66
  bes,,2 |                                            % c. 67
  bes,,2 |                                            % c. 68
  g,,2 |                                              % c. 69
  g,,2 |                                              % c. 70
  d,2 |                                               % c. 71
  d,2 |                                               % c. 72
  % --- F3
  \key g \minor
  g,,8-. d,-. g,,-. d,-. |                            % c. 73  bajo en corcheas, ligero
  bes,,8-. g,-. bes,,-. g,-. |                        % c. 74
  g,,8-. es,-. g,,-. es,-. |                          % c. 75
  c,8-. g,-. c,-. es,-. |                             % c. 76
  fis,,8-. d,-. fis,,-. d,-. |                        % c. 77
  g,,8-. bes,,-. g,,4 |                               % c. 78
  bes,,16(-> cis,) d,8-. d,-. d,-. |                  % c. 79  1.ª entrada de la cabeza (m.i.)
  g,,8.-> d,8.-> g,8-> |                              % c. 80  hemiolia
  c,8.-> g,8.-> c8-> |                                % c. 81
  c,8.-> es,8.-> g,8-> |                              % c. 82
  d,2 |                                               % c. 83
  es,16(-> fis,) g,8-. g,-. g,-. |                    % c. 84  4.ª entrada (m.i.)
  g,,4-> bes,,4-. |                                      % c. 85
  d,16(-> f,) fis,8-. fis,-. fis,-. |                 % c. 86  6.ª entrada (m.i.)
  d,2 |                                               % c. 87
  d16(-> f) fis8-. d,4 |                              % c. 88  cada medio compás
  <d,, d,>8-> q-. q-> q-. |                           % c. 89
  <d,, d,>8-> q-> q-> r8 |                            % c. 90  cesura
  <g,, g,>8-> q-. q-. q-. |                           % c. 91
  <g,, g,>8-> q-. q-. q-. |                           % c. 92
  fis,,8-> fis,,-. fis,,-. fis,,-. |                  % c. 93
  <g,, g,>8-> q-. q-. q-. |                           % c. 94
  <d,, d,>8-> q-. q-. q-. |                           % c. 95
  <bes,, bes,>8-> q-. q-. q-. |                       % c. 96
  <es,, es,>8-> q-. q-. q-. |                         % c. 97
  <es,, es,>8-> q-. q-. q-. |                         % c. 98
  <c, bes,>8-> q-. q-. q-. |                          % c. 99  iv7 (la 7.ª en la m.i.)
  <d, a, c>8-> q-. q-. q-. |                          % c. 100 V9 (la 7.ª Si♭ baja a La)
  <d, a, c>8-> q-. q-. q-. |                          % c. 101 V7
  <d, a, c>4-> q4-> |                                 % c. 102
  g,,8-> r8 bes,,16( cis,) d,8-. |                    % c. 103  el piano contesta en el bajo
  bes,,8-> r8 bes,,16( cis,) d,8-. |                  % c. 104
  g,,8 r8 d,,8 r8 |                                   % c. 105
  c,8 r8 r8 fis,,16( g,,) |                           % c. 106
  d,8 r8 r4 |                                         % c. 107
  d,,4 r4\fermata |                                   % c. 108
  % --- Coda
  \key g \major
  <g,, d, g,>2\arpeggio |                             % c. 109
  <b, b>16-.( <cis cis'>-.) <d d'>8-. q-. q-. |       % c. 110 el tema del friss en mayor, en 8.as
  <e e'>8( <d d'>) <b, b>-. <g, g>-. |                % c. 111
  <e, e>16( <fis, fis>) <g, g>8-. q-. q-. |           % c. 112
  <a, a>8( <g, g>) <e, e>-. <g, g>-. |                % c. 113
  <d d'>4-> <c c'>16( <b, b> <a, a> <b, b>) |        % c. 114
  <b, b>4->( <g, g>8) <b, b>-. |                      % c. 115
  <e, e>8.( <fis, fis>16) <g, g>4-> |                 % c. 116
  <a,, a,>8.( <b,, b,>16) <c, c>4-> |                 % c. 117
  <es, es>16( <fis, fis>) <g, g>8-. r4 |              % c. 118 X' sobre Mi♭; responde el címbalo
  <es, es>4-> <bes,, bes,>8-. <g, g>-. |              % c. 119
  <e, e>16( <fis, fis>) <g, g>8-. r4 |                % c. 120
  <c, c>16( <d, d>) <e, e>8-. r4 |                    % c. 121
  d,8-> a,,-. d,-. a,,-. |                            % c. 122 pedal de dominante
  d,8-> a,,-. d,-. a,,-. |                            % c. 123
  d,8-> a,,-. d,-. a,,-. |                            % c. 124
  d,8-> d,-> d,-> a,,-. |                             % c. 125
  <b,, b,>2 |                                         % c. 126
  <c, c>2 |                                           % c. 127
  <d, d>2 |                                           % c. 128
  <d, d>4 <d,, d,>4 |                                 % c. 129
  <g,, g,>4 <g, g>4 |                                 % c. 130
  <d,, d,>8-> r8 <d,, d,>8-> r8 |                     % c. 131
  <g,, g,>4-> <g,, g,>4-> |                           % c. 132
  <g,, g,>4-> r4 |                                    % c. 133
}

cello = { \clef bass \celloLassu \celloFriss }

% --- Piano: mano derecha ------------------------------------------------------
pianoDerLassu = \fixed c' {
  \key g \minor \time 4/4
  <g, bes, d>2\arpeggio r8 g16( fis es8. d16) |                     % c. 1   respuesta: X' al revés
  R1 |                                                               % c. 2
  <bes, d g>2\arpeggio r2 |                                          % c. 3
  <bes, d>2 << { d'16( cis' d' a) c'8.( bes16) } \\ { fis2 } >> |     % c. 4   respuesta en el silencio
  <bes, es g>2\arpeggio <c es g>2\arpeggio |                         % c. 5
  <c' f'>4 <bes d'>4 r2 |                                            % c. 6
  bes16( cis'8.) d'4-- c'8.( bes16) a8( bes) |                       % c. 7   el piano canta
  g4.( a16 bes) c'8.( d'16) es'8( d') |                              % c. 8
  es'16( fis'8.) g'4~ g'8( f'16 es') d'4 |                           % c. 9
  <g c'>4( <fis d'>2.)\fermata |                                     % c. 10  frigia: Do5 → Re5 sobre Mi♭ → Re
  <bes es' g'>2\arpeggio <g c' e'>2\arpeggio |                        % c. 11  Mi♭ → Do: mediante cromática
  <c' e'>2\arpeggio <c' g'>2\arpeggio |                              % c. 12
  <g c' es'>2.\arpeggio <bes e'>4\arpeggio\fermata |                 % c. 13
  <bes e'>4 <a d' fis'>2.\arpeggio |                                 % c. 14
  <a d'>1 |                                                          % c. 15  bordón (sin Do: la disminuida no se completa)
  R1 |                                                               % c. 16
}

pianoDer = { \clef treble \pianoDerLassu \pianoDerFriss }

% --- Piano: mano izquierda ----------------------------------------------------
pianoIzqLassu = \fixed c {
  \key g \minor \time 4/4
  <g,, d,>1\arpeggio~ |                                              % c. 1   bordón
  <g,, d,>1 |                                                        % c. 2
  <g,, d,>1 |                                                        % c. 3
  <g,, d,>2 <d, a,>2 |                                               % c. 4
  g,,1 |                                                             % c. 5
  f,,4 g,,4 <g,, d,>2 |                                              % c. 6   ♭VII–i: 5.ª vacía bajo el armónico
  <g,, d g>2\arpeggio <a,, f c'>2\arpeggio |                         % c. 7
  <g,, bes, g>2\arpeggio <es, c g>2\arpeggio |                       % c. 8
  <es, bes, es>2\arpeggio <c, g, c>2\arpeggio |                      % c. 9
  es,4 d,,2.\fermata |                                               % c. 10
  <es,, bes,,>2 <c, c>2 |                                            % c. 11  (sin el Mi♭2: unísono con el violonchelo)
  <c, c>2 <es, es>2 |                                                % c. 12
  <c, c>2. cis,4\fermata |                                           % c. 13
  <e, e>4 <d, d>2. |                                                 % c. 14
  <d, a,>1~ |                                                        % c. 15  bordón de dominante
  <d, a,>1\fermata |                                                 % c. 16
}

pianoIzq = { \clef bass \pianoIzqLassu \pianoIzqFriss }

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s1\pp | s1 |                                     % c. 1–2
  s1\pp | s2 s2\p | s1\pp | s1 |                   % c. 3–6
  s1\p | s1 | s1\mp | s1\p |                       % c. 7–10
  s1\mf | s1\< | s2. s4\f | s4\> s2 s4\p |        % c. 11–14
  s1\pp | s1 |                                     % c. 15–16
  s2\p | s2*7 |                                    % c. 17–24
  s2\mf | s2*2 | s2\f | s2*6 |                     % c. 25–34
  s2\f | s2*3 |                                    % c. 35–38
  s2\f | s2*7 |                                    % c. 39–46
  s2\p | s2*3 | s2\< | s2 | s2\f | s2\> | s2*3 | s2\p |   % c. 47–58
  s2\pp | s2*10 | s2\pp | s2 | s2\< |              % c. 59–72
  s2\mf | s2*5 |                                   % c. 73–78
  s2\p | s2\< | s2*9 | s2\f |                      % c. 79–90
  s2\p | s2\< | s2*4 | s2\ff | s2*5 |              % c. 91–102
  s2\f | s2\> | s2*2 | s2\p | s2 |                 % c. 103–108
  s4\sf s4\p | s2\mf | s2*7 | s2\< | s2*7 | s2\ff | s2*4 | s2 | s2*2 |    % c. 109–133
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s1\sustainOn | s1 |                                                   % c. 1–2
  s1\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 3–4
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn s2 |  % c. 5–6
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 7–8
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s4\sustainOff\sustainOn s2.\sustainOff\sustainOn |  % c. 9–10
  s2\sustainOff\sustainOn s2\sustainOff\sustainOn | s2\sustainOff\sustainOn s2\sustainOff\sustainOn |  % c. 11–12
  s2.\sustainOff\sustainOn s4\sustainOff\sustainOn | s4\sustainOff\sustainOn s2.\sustainOff\sustainOn |  % c. 13–14
  s1\sustainOff\sustainOn | s2. s4\sustainOff |                         % c. 15–16
  s2*22 |                                                               % c. 17–38: seco
  s2*19 |                                                               % c. 39–57
  s2\sustainOn |                                                        % c. 58
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 59–62
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 63–66
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 67–70
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |                   % c. 71–72
  s2\sustainOff | s2*17 |                                               % c. 73–90
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 91–96
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 97–102
  s2\sustainOff | s2*4 |                                                % c. 103–107
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff | s2*21 |      % c. 108–131
  s2\sustainOn | s4 s4\sustainOff |                                     % c. 132–133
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
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
