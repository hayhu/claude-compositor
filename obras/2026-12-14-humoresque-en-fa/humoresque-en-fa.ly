\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Humoresque en fa · violonchelo y piano
% Plan: plan.toml (88 compases; fa mayor, B en re menor)
%   Intro 1–2 · A1 3–12 · A2 13–24 · Puente 25–26 · B1 27–35 · B2 36–43 · B3 44–54
%   Retrans 55–60 · A'1 61–68 · A'2 69–76 · Coda 77–88
% Célula: Do–La (6.ª que sube, con puntillo) + bordadura Sol♯–La; respuesta por grado.
% Recurso firma: la nota común La que cambia de función (3.ª de Fa → raíz de La mayor):
%   puente c. 25–26, retransición c. 55–56 (al revés), guiño final c. 86–87.
% Convenciones: .claude/skills/compositor/references/lilypond-convenciones.md
% ============================================================================

\header {
  title = "Humoresque en fa"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

#(set-global-staff-size 18)
\paper { #(set-paper-size "a4") }

global = {
  \key f \major
  \time 2/4
}

% --- Marcas comunes: tempo, ensayo, agógica (una línea por sección) -----------
marcas = {
  \tempo "Poco lento e grazioso" 4 = 66
  s2*2 |                                                     % c. 1   Intro
  \mark \default
  s2*6 |                                                     % c. 3   A1
  \tempoOculto 63 s2 |                                       % c. 9   (rubato dentro de la frase)
  \tempoOculto 66 s2 |                                       % c. 10
  s2 |                                                       % c. 11
  \tempoOculto 63 s2 |                                       % c. 12


  \mark \default
  \tempoOculto 66 s2 |                                       % c. 13  A2
  s2*7 |                                                     % c. 14
  \tempoOculto 69 s2 |                                       % c. 21  (empuja hacia la cadencia)
  s2 |                                                       % c. 22
  \tempoOculto 63 s2 |                                       % c. 23
  \tempoOculto 66 s2 |                                       % c. 24
  \mark \default
  s2 |                                                       % c. 25  Puente
  \tempoOculto 56 s2^\markup \italic "poco rit." |           % c. 26
  \mark \default
  \tempo "Poco più mosso, appassionato" 4 = 76
  s2*9 |                                                     % c. 27  B1
  s2*8 |                                                     % c. 36  B2
  s2*7 |                                                     % c. 44  B3
  s4. \tempoOculto 60 s8 \breathe |                         % c. 51  (cesura antes de la caída)
  \tempoOculto 76 s2 |                                       % c. 52
  \tempoOculto 68 s2^\markup \italic "rit." |                % c. 53
  \tempoOculto 50 s2 |                                       % c. 54
  \mark \default
  \tempo "Tempo I, scherzando" 4 = 66
  s2*4 |                                                     % c. 55  Retransición
  \tempoOculto 54 s2^\markup \italic "rubato" |              % c. 59
  \tempoOculto 56 s2^\markup \italic "rit." |                % c. 60
  \mark \default
  \tempoOculto 66
  s2^\markup \italic "a tempo" | s2*7 |                    % c. 61  A'1
  \mark \default
  s2*7 |                                                     % c. 69  A'2
  \tempoOculto 58 s2^\markup \italic "allarg." |             % c. 76
  \mark \default
  \tempoOculto 66 s2^\markup \italic "a tempo" |             % c. 77  Coda
  s2*8 |                                                     % c. 78
  \tempoOculto 56 s2^\markup \italic "rit." |                % c. 86
  \tempoOculto 48 s2 |                                       % c. 87
  \tempoOculto 40 s2 \bar "|." |                             % c. 88
}

% ============================================================================
% VIOLONCHELO
% ============================================================================
celloIntro = {
  R2*2 |                                      % c. 1
}

% A1: frase-oración. Idea básica (c. 3–6), repetida en secuencia (c. 7–8), continuación que
% fragmenta en lombardo (c. 9) y cadencia suspensiva abierta (c. 11–12).
celloAuno = \fixed c {
  c'8.(\p^\markup \italic "dolce grazioso" a'16) gis'8( a'8) |   % c. 3   I
  bes'8.( a'16) g'8-. e'8-. |                 % c. 4   V65
  g8.( e'16) dis'8( e'8) |                    % c. 5   V43
  f'8.( g'16) a'8-. r8 |                      % c. 6   I6   (la respuesta sube: guiño)
  d'8.(\< bes'16) a'8( bes'8) |               % c. 7   IV
  e'8.( c''16) b'8( c''8) |                   % c. 8   V
  f'16(\mf d''8.) cis''16( d''8.) |           % c. 9   vi   (lombardo)
  c''8.(\> bes'16) a'8-. g'8-. |              % c. 10  ii6
  f'4--(\p e'16 d'16 c'16 b16) |              % c. 11  V65/V
  c'4 r4 |                                    % c. 12  V
}

% A2: la cabeza vuelve; la repetición se tiñe (iv6), la continuación se fragmenta en
% semicorcheas y la cadencia se evita (c. 19, rota a vi); «una vez más» hasta la CAP.
celloAdos = \fixed c {
  c'8.( a'16) gis'8( a'8) |                   % c. 13  I
  c''4( a'8 bes'8) |                          % c. 14  V42/IV
  f'8.( d''16) cis''8( d''8) |                % c. 15  IV6
  bes'8.( des''16) c''8-. bes'8-. |           % c. 16  iv6  (la sombra menor)
  a'8.(\< bes'16) a'16( gis'16 a'16 c''16) |  % c. 17  Cad64
  bes'8( a'16 g'16) e'16( f'16 g'16 e'16) |   % c. 18  V7
  f'4--(\p^\markup \italic "subito" e'16 f'16 g'16 a'16) |   % c. 19  vi (cadencia rota)
  bes'8.( g'16) fis'8( g'8) |                 % c. 20  ii6
  d''8.(\< g'16) a'8( d''8) |                 % c. 21  V65/V
  c''4--( d''16 c''16 b'16 c''16) |           % c. 22  Cad64
  e''8.(\mf d''16) c''8-. bes'8-. |           % c. 23  V7
  a'16(\p g'16 f'8-.) r8 c'8-. |              % c. 24  I   (el encogimiento de hombros)
}

% Puente: el La al aire se queda; el piano lo cambia de función debajo (Fa → La mayor).
celloPuente = \fixed c {
  \key d \minor
  \clef bass a2~\pp\<^\markup \italic "sul tasto" |   % c. 25  III
  a2\mp\> |                                    % c. 26  V
}

% B1: la célula aumentada y en menor; glissando expresivo al subir a la cuerda La.
celloBuno = \fixed c {
  d4.(\mf bes8) |                             % c. 27  i
  a8( gis8 a8 c'8) |                          % c. 28  i6
  bes2 |                                      % c. 29  ii/o65
  a8( g8 e8) r8 |                             % c. 30  V
  \clef tenor d'4.(\<\glissando bes'8) |      % c. 31  VI
  a'8(\f gis'8 a'8 c''8) |                    % c. 32  V7/iv
  \tuplet 3/2 { bes'8( d''8 c''8) } bes'8( a'8) |   % c. 33  iv
  f'4(\> e'8 cis'8) |                         % c. 34  Cad64 V7
  d'4\mf r4 |                                 % c. 35  i
}

% B2: el piano canta el tema de B en octavas; el violonchelo, contracanto en tresillos.
celloBdos = \fixed c {
  \clef bass
  \tuplet 3/2 { f8(\mf^\markup \italic "espressivo" e8 f8) } \tuplet 3/2 { bes8( a8 g8) } |   % c. 36  VI
  \tuplet 3/2 { f8( e8 f8) } \tuplet 3/2 { c'8( bes8 a8) } |     % c. 37  III
  \tuplet 3/2 { g8( fis8 g8) } \tuplet 3/2 { d'8( c'8 bes8) } |  % c. 38  iv
  \tuplet 3/2 { cis8( d8 e8) } \tuplet 3/2 { f8( e8 cis8) } |   % c. 39  V7
  d4 \tuplet 3/2 { f8( e8 d8) } |             % c. 40  i
  \tuplet 3/2 { d8( ees8 d8) } \tuplet 3/2 { a8( g8 a8) } |      % c. 41  V65/iv
  \tuplet 3/2 { d8( g8 a8) } \tuplet 3/2 { bes8( c'8 d'8) } |   % c. 42  iv
  a4(\> cis'4) |                              % c. 43  V
}

% B3: la cabeza de B fragmentada en semicorcheas sube con el bajo cromático y se desploma a
% la cuerda Do: el clímax es grave y oscuro (c. 52, Al6, ff).
celloBtres = \fixed c {
  d'16(\mf^\markup \italic "agitato" a16 gis16 a16) f8-. r8 |   % c. 44  i
  g'16( d'16 cis'16 d'16) bes8-. r8 |         % c. 45  ii/o7
  a'16( f'16 e'16 f'16) d'8-. r8 |            % c. 46  i6
  \clef tenor c''16(\< a'16 gis'16 a'16) ees'8-. d'8-. |   % c. 47  viio7/iv
  bes'16( g'16 fis'16 g'16) d''16( bes'16 a'16 bes'16) |   % c. 48  iv
  b'16(\f f'16 e'16 f'16) d''16( b'16 ais'16 b'16) |   % c. 49  viio7/V
  e''4( a'4) |                                % c. 50  V
  d''2\sf\< |                                 % c. 51  (Re5 tenido; cesura)  VI
  \clef bass d,4(\ff bes,8 gis,8) |           % c. 52  Al6  (CLÍMAX, cuerda Do)
  a,8(\f\> d16 cis16 d8 f8) |                 % c. 53  Cad64
  \tuplet 3/2 { g8(\mf\> f8 e8) } gis,8(\p a,8)\fermata |   % c. 54  V7
}

% Retransición: el violonchelo, en pizz., se equivoca de tonalidad (La mayor) y el piano le
% corrige con la célula en fa; segundo intento, arco, glissando y escala que cae.
celloRetrans = \fixed c {
  \key f \major
  \pizz e8.\pp^"pizz." cis'16 b8 cis'8 |     % c. 55  V/vi (salida en falso)
  r2 |                                        % c. 56  I6   (el piano corrige)
  bes8. g'16 fis'8 g'8 |                      % c. 57  ii6  (segundo intento)
  \arco "cello" g8.(\p^"arco" e'16) dis'8( e'8) |   % c. 58  V7
  \clef tenor e'4\glissando bes'4 |           % c. 59  V7
  bes'16(\> a'16 g'16 f'16 e'16 d'16 c'16 bes16) |   % c. 60  V7
}

% A'1: el tema pasa al piano, una octava arriba; el violonchelo acompaña en pizz.
celloAprimauno = \fixed c {
  \clef bass
  \pizz a8-.\pp^"pizz." <f c'>8-. r8 <f c'>8-. |   % c. 61  I
  r8 <g c'>8-. r8 <g c'>8-. |                 % c. 62  V65
  r8 <g bes>8-. r8 <g bes>8-. |               % c. 63  V43
  r8 a8-. r8 <a c'>8-. |                      % c. 64  I6
  r8 <bes d'>8-. r8 <bes d'>8-. |             % c. 65  IV
  r8 <a d'>8-. gis16-. a16-. r8 |             % c. 66  (el guiño, en pizz.)  vi
  r8 <bes d'>8-. r8 <g d'>8-. |               % c. 67  ii6 V65/V
  \arco "cello" r4^"arco" g16(\p c'16 b16 c'16) |   % c. 68  V
}

% A'2: la cabeza invertida (3.ª que baja) y reharmonizada con una nota alterada:
% Do–Do♯–Re–Re♭; cima del violonchelo en el c. 73 y cadencia rota a ♭VI (c. 75).
celloAprimados = \fixed c {
  \clef tenor
  c''8.(\mf^\markup \italic "espressivo" a'16) gis'8( a'8) |   % c. 69  I
  cis''8.( a'16) gis'8( a'8) |                % c. 70  I+
  f'8.(\< d''16) cis''8( d''8) |              % c. 71  (vuelve la 6.ª)  ii6
  f'8.( des''16) c''8( des''8) |              % c. 72  iv6
  f''2--\f |                                  % c. 73  Cad64  (cima)
  e''8( c''16 bes'16 a'16 g'16 f'16 e'16) |   % c. 74  V7
  f'4(\p^\markup \italic "subito" aes'8 g'8) |   % c. 75  ♭VI (cadencia rota)
  e'8.(\mp g'16) c''8( bes'8) |               % c. 76  V7   («una vez más»)
}

% Coda: pedal de tónica; la célula en la cuerda Do (IV64, iv64), el tema de B en mayor y el
% guiño: el armónico La, 3.ª de Fa, se vuelve raíz de La mayor y se escapa por iv6.
celloCoda = \fixed c {
  a'8(\p f'8) c'8-. f8-. |                    % c. 77  I
  \clef bass f,8.( d16) cis8( d8) |           % c. 78  IV64
  c16( a8.) gis16( a8.) |                     % c. 79  I
  f,8.( des16) c8( des8) |                    % c. 80  iv64
  c16( a8.) r8 a8-. |                         % c. 81  I
  d4.(\mp bes8) |                             % c. 82  IV   (el tema de B, en mayor)
  a8( gis8 a8 c'8) |                          % c. 83  I6
  bes4.( a8) |                                % c. 84  ii65
  g8(\> f8 e8) r8 |                           % c. 85  V7
  f4\pp \clef tenor a'4\flageolet~ |          % c. 86  I
  a'4\flageolet r4 |                          % c. 87  V/vi iv6
  \clef bass \pizz f,8-.^"pizz." r8 r4\fermata |   % c. 88  I
}

cello = {
  \clef bass \global
  \celloIntro
  \clef tenor \celloAuno \celloAdos
  \celloPuente \celloBuno \celloBdos \celloBtres
  \celloRetrans \celloAprimauno \celloAprimados \celloCoda
}

% ============================================================================
% PIANO · MANO DERECHA
% ============================================================================
pianoDerIntro = \fixed c' {
  r8 gis'16( a'16) r8 gis'16( a'16) |         % c. 1   I    (el guiño, antes del tema)
  r8 fis'16( g'16) r4 |                       % c. 2   V7
}

pianoDerAuno = \fixed c' {
  r8 <f' c''>4 <a' c''>8 |                    % c. 3   I
  r8 <g' c''>4 <g' bes'>8 |                   % c. 4   V65
  r8 <g' bes'>4 <g' bes'>8 |                  % c. 5   V43
  r8 <f' a'>8-. r8 gis'16( a'16) |            % c. 6   I6   (eco en el silencio del vc)
  f'4( d'8 f'8) |                             % c. 7   IV   (contracanto que baja)
  c'4( d'8 e'8) |                             % c. 8   V
  <a f'>2 |                                   % c. 9   vi
  <d' g'>2~ |                                 % c. 10  ii6
  <d' g'>2 |                                  % c. 11  V65/V
  <c' e'>4 g16( e'16 dis'16 e'16) |           % c. 12  V    (la célula disminuida)
}

pianoDerAdos = \fixed c' {
  f'8-. r8 c'8.( a'16) |                      % c. 13  I    (imitación a un tiempo)
  gis'8( a'8) r8 <c' f'>8-. |                 % c. 14  V42/IV
  <f' bes'>2 |                                % c. 15  IV6  (voz superior que baja)
  <f' des''>2 |                               % c. 16  iv6
  <f' a'>2 |                                  % c. 17  Cad64
  <c' g'>2 |                                  % c. 18  V7
  <a d'>4-- f''8.( a'16) |                    % c. 19  vi   (responde con la célula invertida)
  g'8( a'8) r8 <d' g'>8-. |                  % c. 20  ii6
  r8 <d' g'>8-. r8 <d' f'>8-. |               % c. 21  V65/V
  <c' f'>4 <f' c''>4 |                        % c. 22  Cad64
  <g' c''>2 |                                 % c. 23  V7
  r8 <a c' f'>8-. gis'16( a'16) r8 |          % c. 24  I    (la respuesta al encogimiento)
}

pianoDerPuente = \fixed c' {
  \key d \minor
  c'8.( a'16) gis'8( a'8) |                   % c. 25  III  (la célula sobre Fa…)
  cis'8.( a'16) gis'8( a'8) |                 % c. 26  V    (…y con una nota alterada, La mayor)
}

pianoDerBuno = \fixed c' {
  r8 <a d' f'>4 <d' f'>8 |                    % c. 27  i
  r8 <d' f'>8 <a d'>8 <a c' d'>8 |            % c. 28  i6   (voz interior por semitono)
  r8 <bes d' e'>4 <bes d' e'>8 |              % c. 29  (iiø, luego en estado fundamental)  ii/o65
  r8 <a cis' e'>4 r8 |                        % c. 30  V
  r8 <bes d' f'>4 <d' f' bes'>8 |             % c. 31  VI
  r8 <fis' d''>4 <fis' a' d''>8 |             % c. 32  V7/iv
  r8 <g' bes' d''>4 <g' bes' d''>8 |          % c. 33  iv
  <f' a' d''>4 <e' g' a'>4 |                  % c. 34  Cad64 V7
  r8 <f' a' d''>8-. r4 |                      % c. 35  i
}

pianoDerBdos = \fixed c' {
  <d' d''>4.( <bes bes'>8) |                  % c. 36  VI   (el tema de B en octavas)
  <a a'>8( <gis gis'>8 <a a'>8 <c' c''>8) |   % c. 37  III
  <bes bes'>4.( <a a'>8) |                    % c. 38  iv
  <a a'>8( <g g'>8 <e e'>8) r8 |              % c. 39  V7
  <d' d''>8( <cis' cis''>8 <d' d''>8 <f' f''>8) |   % c. 40  i
  <c' c''>4.( <bes bes'>8) |                  % c. 41  V65/iv
  <bes bes'>8( <a a'>8 <g g'>8 <bes bes'>8) | % c. 42  iv
  <a a'>4 r4 |                                % c. 43  V
}

pianoDerBtres = \fixed c' {
  r8 <a d' f'>16 q16 r8 q16 q16 |             % c. 44  i
  r8 <bes e' g'>16 q16 r8 q16 q16 |           % c. 45  ii/o7
  r8 <a d' f'>16 q16 r8 q16 q16 |             % c. 46  i6
  r8 <a' c''>16 q16 r8 q16 q16 |              % c. 47  viio7/iv
  g'16 bes' d'' bes' g' bes' d'' g' |         % c. 48  iv
  b'16 d'' b' d'' b' d'' b' d'' |             % c. 49  viio7/V
  <a' cis''>8-> q8-> q8-> q8-> |              % c. 50  V
  <f' d''>2 |                                 % c. 51  VI
  <d' f'>32 gis' <d' f'> gis' <d' f'> gis' <d' f'> gis' <d' f'> gis' <d' f'> gis' <d' f'> gis' <d' f'> gis' |   % c. 52  Al6 (trémolo)
  <d' f'>32 a' <d' f'> a' <d' f'> a' <d' f'> a' <d' f'> a' <d' f'> a' <d' f'> a' <d' f'> a' |   % c. 53  Cad64
  <cis' e' a'>2\fermata |                     % c. 54  V7
}

pianoDerRetrans = \fixed c' {
  \key f \major
  r4 <e a>8-. r8 |                            % c. 55  V/vi
  c'8.( a'16) gis'8( a'8) |                   % c. 56  I6   (la corrección: la célula en fa)
  r4 <d' g'>8-. r8 |                          % c. 57  ii6
  r8 <g bes>8-. r4 |                          % c. 58  V7
  r2 |                                        % c. 59  V7
  r2 |                                        % c. 60  V7
}

pianoDerAprimauno = \fixed c' {
  c'8.( a'16) gis'8( a'8) |                   % c. 61  I    (el tema, una octava arriba)
  bes'8.( a'16) g'8-. e'8-. |                 % c. 62  V65
  g8.( e'16) dis'8( e'8) |                    % c. 63  V43
  f'8.( g'16) a'8-. r8 |                      % c. 64  I6
  d'8.( bes'16) a'8( bes'8) |                 % c. 65  IV
  f'16( d''8.) cis''16( d''8.) |              % c. 66  vi   (lombardo)
  bes'8( g'16 a'16) g'8( f'8) |               % c. 67  ii6 V65/V
  e'4 r4 |                                    % c. 68  V
}

pianoDerAprimados = \fixed c' {
  r8 <a' c''>8-. r8 <a' c''>8-. |             % c. 69  I
  r8 <f' a'>8-. r8 <f' a'>8-. |               % c. 70  (la m.d. baja mientras el vc sube)  I+
  r8 <g' bes'>8-. r8 <g' bes'>8-. |           % c. 71  ii6
  r8 <f' bes'>8-. r8 <f' bes'>8-. |           % c. 72  iv6
  r8 gis''16( a''16) r4 |                     % c. 73  Cad64 (eco sobre la nota tenida)
  r8 <g' c''>8-. r4 |                         % c. 74  V7
  <aes' c''>4( <aes' des''>4) |               % c. 75  ♭VI
  r8 <g' c''>8-. r8 <g' c''>8-. |             % c. 76  V7
}

pianoDerCoda = \fixed c' {
  <f' a' c''>4 r4 |                           % c. 77  I
  r8 <f' bes' d''>8-. r4 |                    % c. 78  IV64
  r8 gis''16( a''16) r8 gis''16( a''16) |     % c. 79  I    (el guiño del principio)
  r8 <f' bes' des''>8-. r4 |                  % c. 80  iv64
  r8 gis''16( a''16) r4 |                     % c. 81  I
  r8 <f' bes'>8-. r8 <f' bes'>8-. |           % c. 82  IV
  r8 <f' c''>8-. r8 <f' a'>8-. |              % c. 83  I6
  r8 <g' bes' d''>8-. r8 <f' bes'>8-. |       % c. 84  ii65
  r8 <e' bes' c''>8-. r4 |                    % c. 85  V7
  <c' f' a'>4 r4 |                            % c. 86  I
  <cis' e'>4 <des' f' bes'>4 |                % c. 87  V/vi iv6
  <c' f' a'>8-. r8 r4\fermata |               % c. 88  I
}

pianoDer = {
  \clef treble \global
  \pianoDerIntro \pianoDerAuno \pianoDerAdos
  \pianoDerPuente \pianoDerBuno \pianoDerBdos \pianoDerBtres
  \pianoDerRetrans \pianoDerAprimauno \pianoDerAprimados \pianoDerCoda
}

% ============================================================================
% PIANO · MANO IZQUIERDA
% ============================================================================
pianoIzqIntro = \fixed c {
  f,8-. <a c'>8-. c8-. <a c'>8-. |            % c. 1
  c,8-. <e bes>8-. r4 |                       % c. 2
}

pianoIzqAuno = \fixed c {
  f,2 |                                       % c. 3
  e,4 r4 |                                    % c. 4
  g,2 |                                       % c. 5
  a,4 r8 c8 |                                 % c. 6
  bes,8-. f8-. d8-. f8-. |                    % c. 7   (el bajo empieza a andar)
  c8-. g8-. c'8-. g8-. |                      % c. 8
  d8-. a8-. f8-. a8-. |                       % c. 9
  bes,4 r8 d8 |                               % c. 10
  b,4 r8 g,8 |                                % c. 11
  c4 r4 |                                     % c. 12
}

pianoIzqAdos = \fixed c {
  f,4. <a c'>8 |                              % c. 13  (negra con puntillo + corchea)
  ees,4. <f c'>8 |                            % c. 14  bajo cromático Fa–Mi♭–Re–Re♭–Do
  d,4. <f bes>8 |                             % c. 15
  des,4. <f bes>8 |                           % c. 16
  c,4. <f a>8 |                               % c. 17
  c,8-. g,8-. c8-. c,8-. |                    % c. 18
  d,4 <f a>4 |                                % c. 19
  bes,,4. <d g>8 |                            % c. 20
  b,,4. <d g>8 |                              % c. 21
  c,4 c4 |                                    % c. 22
  c,8 g,8 <c, c>4 |                             % c. 23
  f,8-. r8 r4 |                               % c. 24
}

pianoIzqPuente = \fixed c {
  \key d \minor
  f,2 |                                       % c. 25
  <a,, a,>2 |                                 % c. 26
}

pianoIzqBuno = \fixed c {
  d,4 e,4 |                                   % c. 27  (bajo que anda por negras)
  f,4 fis,4 |                                 % c. 28
  g,4 e,4 |                                   % c. 29
  a,4 a,,4 |                                  % c. 30
  bes,,4 f,4 |                                % c. 31
  d,4 a,4 |                                   % c. 32
  g,4 bes,4 |                                 % c. 33
  a,4 a,,4 |                                  % c. 34
  d,4 r4 |                                    % c. 35
}

pianoIzqBdos = \fixed c {
  <bes,, bes,>4. <f,, f,>8 |                  % c. 36  (bajo en octavas, deja sitio al vc)
  <f,, f,>4 <c,, c,>4 |                       % c. 37
  <g,, g,>4. <bes,, bes,>8 |                  % c. 38
  <a,, a,>2 |                                 % c. 39
  <d,, d,>2 |                                 % c. 40
  <fis,, fis,>4 <d,, d,>4 |                   % c. 41
  <g,, g,>4. <d,, d,>8 |                      % c. 42
  <a,, a,>4 r4 |                              % c. 43
}

pianoIzqBtres = \fixed c {
  <d, d>4-- r8 a,8-. |                        % c. 44  bajo cromático Re → La
  <e, e>4-- r8 bes,8-. |                      % c. 45
  <f, f>4-- r8 a,8-. |                        % c. 46
  <fis, fis>4-- r8 c8-. |                     % c. 47
  g,8 d8 bes8 d8 |                            % c. 48
  gis,8 d8 b8 d8 |                            % c. 49
  <a, a>4-- <a,, a,>4-- |                     % c. 50
  bes,,32 bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, |   % c. 51
  bes,,32 bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, bes,, bes, |   % c. 52  (trémolo de octava, Si♭)  (Si♭1 solo, bajo la sexta aumentada)
  a,,32 a, a,, a, a,, a, a,, a, a,, a, a,, a, a,, a, a,, a, |   % c. 53
  <a,, a,>2\fermata |                         % c. 54
}

pianoIzqRetrans = \fixed c {
  \key f \major
  a,4-. r4 |                                  % c. 55
  <a, f>2 |                                   % c. 56
  bes,4-. r4 |                                % c. 57
  c,2~ |                                      % c. 58
  c,2~ |                                      % c. 59
  c,2 |                                       % c. 60
}

pianoIzqAprimauno = \fixed c {
  f,4 r4 |                                    % c. 61
  e,4 r4 |                                    % c. 62
  g,4 r4 |                                    % c. 63
  a,4 r4 |                                    % c. 64
  bes,4 r4 |                                  % c. 65
  d,4 r4 |                                    % c. 66
  bes,4 b,4 |                                 % c. 67
  c4 r4 |                                     % c. 68
}

pianoIzqAprimados = \fixed c {
  f,4. <a c'>8 |                              % c. 69  (negra con puntillo y corchea, como en A2)
  f,4. <a cis'>8 |                            % c. 70
  bes,4. <d g>8 |                             % c. 71
  des,4. <f bes>8 |                           % c. 72
  c,4. <f a c'>8 |                            % c. 73
  c,4 <g bes>4 |                              % c. 74
  des,4 <f aes>4 |                            % c. 75
  c,8 g,8 c8 c,8 |                            % c. 76
}

pianoIzqCoda = \fixed c {
  f,,4 f,4 |                                  % c. 77  pedal de tónica
  f,,4 f,4 |                                  % c. 78
  f,,4 r8 f,8 |                               % c. 79
  f,,4 f,4 |                                  % c. 80
  f,,4 f,4 |                                  % c. 81
  bes,,4 f,4 |                                % c. 82
  a,8 c8 f8 c8 |                              % c. 83
  bes,4 g4 |                                  % c. 84
  c,4 c4 |                                    % c. 85
  f,4 r4 |                                    % c. 86
  <a,, a,>4 <des, des>4 |                     % c. 87
  <f,, f,>8-. r8 r4\fermata |                 % c. 88
}

pianoIzq = {
  \clef bass \global
  \pianoIzqIntro \pianoIzqAuno \pianoIzqAdos
  \pianoIzqPuente \pianoIzqBuno \pianoIzqBdos \pianoIzqBtres
  \pianoIzqRetrans \pianoIzqAprimauno \pianoIzqAprimados \pianoIzqCoda
}

% --- Piano: dinámicas (entre los dos pentagramas) -----------------------------
pianoDin = {
  s2\p^\markup \italic "leggiero" | s2 |                          % c. 1–2
  s2\pp | s2*3 |                                                  % c. 3–6
  s2\< | s2 | s2\mp | s2\> | s2 | s2\pp |                         % c. 7–12
  s2\p | s2*3 | s2\< | s2\mp | s2\pp | s2 | s2\< | s2 | s2\mf | s2\p |   % c. 13–24
  s2\pp | s2 |                                                    % c. 25–26
  s2\mf | s2*3 | s2\< | s2\f | s2 | s2\> | s2\mf |                % c. 27–35
  s2\mp | s2*3 | s2\mf | s2 | s2\> | s2\mp |                    % c. 36–43
  s2\mf | s2*2 | s2\< | s2 | s2\f | s2 | s2\mf\< | s2\f | s2\> | s2\mp\> |   % c. 44–54
  s2\pp | s2\p | s2\pp | s2\p | s2 | s2\> |                       % c. 55–60
  s2\mp | s2*3 | s2\< | s2\mf | s2\> | s2\p |                     % c. 61–68
  s2\p | s2 | s2\< | s2 | s2\f | s2\> | s2\p | s2\mp |            % c. 69–76
  s2\p | s2\pp | s2*3 | s2\mp | s2*2 | s2\> | s2\pp | s2\ppp | s2 |   % c. 77–88
}

% --- Piano: pedal (debajo de la mano izquierda) ------------------------------
pianoPedal = {
  s2*8 |                                                          % c. 1–8
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff |   % c. 9–12
  s2*12 |                                                         % c. 13–24
  s2\sustainOn | s2\sustainOff\sustainOn |                        % c. 25–26
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 27–35
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |
  s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |             % c. 36–43
  s2\sustainOff | s2*7 |                                          % c. 44–51
  s2\sustainOn | s2\sustainOff\sustainOn | s2\sustainOff\sustainOn |   % c. 52–54
  s2\sustainOff | s2*2 | s2\sustainOn | s2*2 |                    % c. 55–60
  s2\sustainOff | s2*7 |                                          % c. 61–68
  s2*4 | s2\sustainOn | s2\sustainOff | s2\sustainOn | s2\sustainOff |   % c. 69–76
  s2*9 | s2\sustainOn | s4\sustainOff\sustainOn s4\sustainOff\sustainOn | s4 s4\sustainOff |   % c. 77–88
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
