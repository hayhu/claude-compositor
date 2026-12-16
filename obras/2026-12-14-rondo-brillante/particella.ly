\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PARTICELLA de «Rondó brillante» (cambio de método, punto 5): la obra entera en dos líneas,
% la melodía principal (quien la lleve: violín o piano, anotado) y el bajo. El cifrado, en plan.toml.
% Se revisa la línea larga antes de escribir la textura (F7). Puesta al día tras las críticas 1 y 2 (183 c.).
% ============================================================================

\header {
  title = "Rondó brillante — particella"
  subtitle = "melodía principal y bajo"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \major
  \time 2/4
}

marcas = {
  \tempo "Allegro vivace" 4 = 132
  \mark \default
  s2*20 |                         % c. 1   A1 (c. 1–20)
  \mark \default
  s2*10 |                         % c. 21  T1 (c. 21–30)
  \mark \default
  s2*24 |                         % c. 31  B (c. 31–54)
  \mark \default
  s2*6 |                          % c. 55  R1 (c. 55–60)
  \mark \default
  s2*12 |                         % c. 61  A2 (c. 61–72)
  \mark \default
  \tempo "Poco meno mosso" 4 = 112
  s2*12 |                         % c. 73  C (c. 73–84)
  \mark \default
  s2*8 |                          % c. 85  C2 (c. 85–92)
  \mark \default
  \tempo "a tempo" 4 = 132
  s2*29 |                         % c. 93  Des (c. 93–121)
  \mark \default
  s2*16 |                         % c. 122 A3 (c. 122–137)
  \mark \default
  \tempo "ad libitum" 4 = 100
  s2*12 |                         % c. 138 Cad (c. 138–149)
  \mark \default
  \tempo "a tempo" 4 = 132
  s2*10 |                         % c. 150 Coda (c. 150–183)
  \tempo "Più mosso" 4 = 144
  s2*24 |                         % c. 160 stretta
  \bar "|."
}

% --- Melodía principal ---------------------------------------------------------
melA = \fixed c' {
  a,16-.\p^"vl. sul G" a,-. a,8-. fis8( e) |      % c. 1
  e16( d cis b,) cis8-. a,-. |                    % c. 2
  gis,16-. gis,-. gis,8-. e8( d) |               % c. 3
  cis16( b, cis d) e8-. r8 |                      % c. 4
  a,16-. a,-. fis8-. d16-. d-. b8-. |            % c. 5
  fis16-. fis-. dis'8->( cis'16 b a fis) |        % c. 6
  a16-. a-. a8-. f'8( e') |                       % c. 7   la promesa (Fa♮)
  d'16( cis' b a) gis8-. r8 |                     % c. 8
  a16-.\mf a-. a8-. fis'8( e') |                  % c. 9
  e'16( d' cis' b) cis'8-. a-. |                  % c. 10
  a16-. a-. a8-. g'8( fis') |                     % c. 11
  fis'16( e' d' cis') d'8-. a'-. |                % c. 12
  a'4->~ a'16( fis' e' d') |                        % c. 13
  cis'16( d' e' fis') e'8-. a'-. |                % c. 14
  gis'16( fis' e' d') cis'8( b) |                 % c. 15
  a16-. a-. a8-. fis'8( e') |                     % c. 16  cadencia evitada: «una vez más»
  d'16(\< e' fis' gis') a'8-. fis'-. |            % c. 17
  b'4->( a'8) fis'8-. |                           % c. 18  cima de A1 (Si5)
  e'8-- a'8-- gis'16( fis' e' d') |               % c. 19
  cis'16(\f d' cis' b) cis'4 |                    % c. 20  CAI: cierra en 3̂
}

melTUno = \fixed c' {
  r8 cis''4->\sf( a'8) |                          % c. 21  (la célula, en el bajo)
  gis'16( fis' gis' a') gis'8-. b'-. |            % c. 22
  r8 a'4->\sf( fis'8) |                           % c. 23  (la célula, en el bajo)
  fis'16( e' dis' e') fis'8-. cis''-. |           % c. 24
  b'16-. b'-. b'8-. gis'8( fis') |              % c. 25  liquidación de la célula del estribillo
  fis'16(\> e' dis' e') fis'8-. r8 |            % c. 26  solo la cola
  r8 e'16( dis' e'8-.) r8 |                     % c. 27  más corta
  r8. dis'16( e'8-.) r8 |                       % c. 28  más corta
  r4 b8-.\p r8 |                                % c. 29
  R2 |                                          % c. 30  cesura
}

melB = \fixed c' {
  b'8-.\mf b'4-> b'8-. |                          % c. 31  tema de B: X invertida y sincopada
  dis'8.( e'16) fis'8-. a'-. |                    % c. 32
  gis'8-. gis'4-> gis'8-. |                       % c. 33
  b8.( cis'16) e'8-. a'-. |                       % c. 34
  a'16( gis' fis' e') fis'8-. cis''-. |           % c. 35
  cis''4->( ais'8) b'8 |                          % c. 36
  gis'16( a' b' gis') e'8-. gis'-. |              % c. 37
  fis'16( gis' a' fis') dis'8-. b-. |             % c. 38
  b,8-.\p^"pno. (tenor)" b,4-> b,8-. |            % c. 39  el piano toma B; vl. bariolaje
  dis8.( e16) fis8-. a-. |                        % c. 40
  gis8-. gis4-> gis8-. |                          % c. 41
  b,8.( cis16) e8-. a-. |                         % c. 42
  a16(\<^"vl." b cis' dis') e'8-. cis'-. |        % c. 43
  dis'16( e' fis' gis') a'8-. fis'-. |            % c. 44
  gis'16( a' b' cis'') b'16( a' gis' b') |       % c. 45  Do♯6: nada pasa del Re6 antes del c. 109
  cis''16( b' ais' gis') fis'8-.\f r8 |           % c. 46
  e16-.\p^"pno. (falsa entrada)" e-. e8-. cis'8( b) | % c. 47
  b16( a gis fis) fis'16(\f^"vl." gis' ais' b') | % c. 48
  a'16( gis' fis' e') cis''8-. a'-. |             % c. 49
  fis'16( e' dis' cis') a'8-. fis'-. |            % c. 50
  gis'16( a' b' cis'') b'8-. gis'-. |             % c. 51
  fis'16( gis' a' gis') fis'8( dis') |            % c. 52
  e'8-. gis'-. e'4-> |                            % c. 53
  d''16( cis'' b' a') gis'8-. e'-. |              % c. 54  Re6: la 7.ª de V7 de La
}

melRUno = \fixed c' {
  cis''16( b' a' gis') fis'( e' d' cis') |        % c. 55
  b16( cis' d' e') fis'( gis' a' b') |            % c. 56
  cis''8-. a'-. e'-. cis'-. |                     % c. 57
  b'16( cis'' d'' b') gis'8-. e'-. |              % c. 58
  d''2~\> |                                       % c. 59
  d''4 r4\p |                                     % c. 60
}

melADos = \fixed c' {
  a16-.\p^"pno. canta" a-. a8-. fis'8( e') |      % c. 61
  e'16( d' cis' b) cis'8-. a-. |                  % c. 62
  gis16-. gis-. gis8-. e'8( d') |                 % c. 63
  cis'16( b cis' d') e'8-. r8 |                   % c. 64
  a,16-. a,-. fis8-. d16-. d-. b8-. |          % c. 65  reharmonizado: ii65
  fis16-. fis-. dis'8->( cis'16 b a fis) | % c. 66
  a16-. a-. a8-. fis'8( e') |                       % c. 67  sin la promesa
  d'16( cis' b a) gis8-. r8 |                     % c. 68
  cis'16-.\mf^"vl." cis'-. cis'8-. a'8( gis') |   % c. 69  sobre V65/vi: el Mi♯ en el bajo
  gis'16( fis' eis' fis') a'8-. cis''-. |         % c. 70
  b'8->( a'16 gis') eis'8-. gis'-. |              % c. 71
  gis'4(\> eis'4) |                               % c. 72  se para en el Mi♯
}

melC = \fixed c' {
  cis8(\p^"vl. dolce, sul G" cis cis4 |            % c. 73  X a doble valor, en menor
  a4 gis) |                                       % c. 74
  fis8( gis a cis' |                              % c. 75
  fis'4 d'8 e') |                                 % c. 76
  cis'4( eis4) |                                  % c. 77  SC: la promesa como sensible
  fis8( fis fis4 |                                % c. 78
  d'4 cis'8 b) |                                    % c. 79  con 7.ª
  ais8( b cis' e' |                            % c. 80
  d'8 fis' e' cis') |                                 % c. 81
  d'4( b8 gis8) |                                 % c. 82  viio7 (Mi♯ Sol♯ Si Re)
  a4( gis4) |                                     % c. 83
  eis4( fis4) |                                   % c. 84  CAP: Mi♯ → Fa♯
}

melCDos = \fixed c' {
  a8(\p^"pno. canta" a a4 |                        % c. 85  = X aumentada, en Re
  fis'4 e') |                                     % c. 86
  d'8( e' fis' a' |                               % c. 87
  b'4 a'8 g') |                                   % c. 88
  e'4( a4) |                                      % c. 89
  a8( a a4 |                                      % c. 90
  f'4 e') |                                       % c. 91  Fa♮: 3.ª de re menor
  e'8( g' f' cis') |                              % c. 92  Fa♮ como ♭9 de V
}

melDes = \fixed c' {
  d'16-.\pp^"vl. (canon con la m.d.)" d'-. d'8-. bes'8( a') | % c. 93
  a'16( g' f' e') f'8-. d'-. |                    % c. 94
  f'16-. f'-. f'8-. d''8( cis'') |                % c. 95
  cis''16( b' a' g') e'8-. ais'-. |               % c. 96
  b'16-.\p b'-. b'8-. d'8( e') |                  % c. 97  X invertida (como B)
  fis'16( e' d' cis') e'8-. cis'-. |              % c. 98
  b16-. b-. b8-. g'8( fis') |                     % c. 99
  e'16( fis' g' e') ais8-. cis'-. |               % c. 100
  e'16-.\< e'-. e'8-. b'8( a') |                  % c. 101 Monte
  a'16( b' cis'' d'') a'8-. fis'-. |              % c. 102
  fis'16-. fis'-. fis'8-. b'8( a') |              % c. 103
  gis'16( b' d'' b') gis'8-. e'-. |              % c. 104 pedal de Mi
  e'16-. e'-. e'8-. cis''8( b') |                 % c. 105
  gis'16-. gis'-. gis'8-. d''8( cis'') |          % c. 106
  b'16-.\f b'-. b'8-. cis''8->( b') |         % c. 107
  cis''16-. cis''-. cis''8-. d''8->( cis'') |     % c. 108
  d''16-. d''-. d''8-. e''8->( d'') |     % c. 109
  e'16(\< fis' gis' a' b' cis'' d'' e'') |        % c. 110
  a'8-.\ff^"tutti en cuatro octavas" a'-. a'4-> |                          % c. 111  X aumentada, en cuatro octavas
  f''2->~ |                                      % c. 112  CLÍMAX: Fa6, ♭9 de V, sostenido tres compases
  f''2~ |                                        % c. 113
  f''4.( e''8) |                                 % c. 114
  e''4( d''4) |                                  % c. 115
  d''4(\f b'4) |                                 % c. 116  bajada en octavas por el viio7 de C respelado
  gis'4(\mf f'4) |                               % c. 117
  d'4(\mp b4) |                                  % c. 118
  gis4(\p f4) |                                  % c. 119
  e4-> r4 |                                      % c. 120  el Fa baja a Mi
  R2\fermata |                                   % c. 121
}

melATres = \fixed c' {
  a16-.\f^\markup \italic "brillante" a-. a8-. fis'16( gis' fis' e') | % c. 122 ornamentado
  e'16( d' cis' ais) b8-. fis-. |                 % c. 123
  gis16-. gis-. gis8-. e'16( fis' e' d') |        % c. 124
  cis'8\trill( b16 cis') e'8-. a'-. |             % c. 125
  a16-. a-. fis'8-. d'16-. d'-. b'8-. |          % c. 126
  fis'16-. fis'-. dis''8->( cis''16 b' a' fis') | % c. 127
  a16-. a-. a8-. fis'8\trill( e'8) |                % c. 128 adornado, sin la promesa
  d'16( cis' b a) gis8-. r8 |                     % c. 129
  a'16-.\mf a'-. a'8-. d''8( cis'') |             % c. 130 una 8.ª arriba, con 4.ª
  e''16( d'' cis'' b') cis''8-. a'-. |            % c. 131
  cis''16( b' a' g') e'8-. a'-. |                 % c. 132
  d''16( cis'' b' a') b'8-. fis'-. |              % c. 133
  b'4->( a'8) fis'8 |                             % c. 134
  e'8--\< a'-- cis''-- e''-- |                    % c. 135
  d''16( cis'' b' a') gis'8( b') |                % c. 136
  b'2\f |                                % c. 137
}

melCad = \fixed c' {
  a,16-.\f_\markup \italic "sul G" a,-. a,8-. fis8( e) | % c. 138 la célula en la cuerda Sol
  e16( d cis b,) cis8-. a,-. |                    % c. 139
  <gis, e>8(\p^\markup \italic "come una memoria" <gis, e> <gis, e>4 | % c. 140 el tema de C en la menor, en 6.as
  <e c'>4 <d b>4) |                               % c. 141
  <c a>8( <d b> <e c'> <gis e'> |                 % c. 142
  <c' a'>4 <a f'>4) |                             % c. 143
  f'8( e'8) r4\fermata |                          % c. 144 la promesa, como pregunta
  f'8(\pp e'8) r4\fermata |                       % c. 145
  b16(\p\< e' d' e') gis'( e' b' e') |           % c. 146  bariolaje con el Mi al aire, por el V7
  d''16( e' gis' e') b'(\f e' d'' e') |           % c. 147
  e''16( e' d'' e') b'( e' gis' b') |          % c. 148
  b'2\trill\fermata |                             % c. 149 trino en 2̂
}

melCoda = \fixed c' {
  f16-.\pp^"pno. canta, en Fa" f-. f8-. d'8( c') |                      % c. 150  el piano canta el antecedente del estribillo en Fa, pp
  c'16( bes a g) a8-. f-. |                      % c. 151
  e16-. e-. e8-. c'8( bes) |                     % c. 152
  a16( g a bes) c'8-. r8 |                       % c. 153
  f16-. f-. d'8-. bes16-. bes-. g'8-. |          % c. 154
  d'16-. d'-. b'8->( a'16 g' f' d') |            % c. 155
  f16-. f-. f8-. d'8( c') |                      % c. 156
  c''8(\<^"vl." a' f' dis') |                          % c. 157  alemana, en el 8.º compás
  e'4->( a'8 cis'') |                            % c. 158  Fa → Mi
  b'16( cis'' d'' b') gis'8-. e'-.\! |           % c. 159
  e'8-.\f e'4-> e'8-. |                          % c. 160  stretta: el tema de B, en La, en el violín
  gis8.( a16) b8-. d'-. |                        % c. 161
  cis'8-. cis'4-> cis'8-. |                      % c. 162
  e8.( fis16) a8-. d'-. |                        % c. 163
  fis16( a b a) fis( a b a) |                % c. 164  bariolaje con el La al aire
  a16( e' cis' e') a( e' cis' e') |              % c. 165  bariolaje con el Mi al aire
  b'16( cis'' d'' b') gis'8-. e'-. |             % c. 166
  d''16( cis'' b' a') gis'8-. e'-. |             % c. 167
  a16-.\p a-. a8-. f'8( e') |                     % c. 168 la promesa, por última vez
  d'16( cis' b a) gis8-. r8 |                     % c. 169
  a,16-.\f^\markup \italic "sul G" a,-. a,8-. fis8( e) | % c. 170 corregida: Fa♯
  e16( gis b e' gis' b' d''16 cis'') |            % c. 171
  e''2->\< |                                     % c. 172 5̂
  d''2-> |                                        % c. 173 4̂
  cis''2-> |                                      % c. 174 3̂
  b'2->\trill |                                   % c. 175 2̂
  a'4->\! r4 |                                      % c. 176 1̂
  fis'16( gis' a' b') a'8-. fis'-. |              % c. 177
  gis'16( a' b' cis'') d''8-. b'-. |              % c. 178
  cis''16( b' a' gis') a'8-. e'-. |               % c. 179
  d'16-.\ff d'-. fis'8-. a'8-. d''8-. |              % c. 180
  <b gis'>8-> <e' d''>-> r8 <e' b'>8 |            % c. 181
  <a e' cis''>4-> r4 |                            % c. 182
  <a, e a>4-> r4 |                                % c. 183
}

violin = { \global \melA \melTUno \melB \melRUno \melADos \melC \melCDos \melDes \melATres \melCad \melCoda }

% --- Bajo ----------------------------------------------------------------------
bajo = \fixed c {
  a,4-. r4 | gis,4-. a,4-. | b,4-. r4 | cis4-. r4 |              % c. 1–4
  d4-. r4 | b,4-. r4 | e4-. r4 | e,4-. r4 |                      % c. 5–8
  a,2 | gis,4 g,4 | g,2 | fis,2 | fis,4 b,4 | e,2 | e,2 | cis2 |  % c. 9–16  lamento La–Sol♯–Sol–Fa♯–Mi
  d2 | dis2 | e4 e,4 | a,2 |                                      % c. 17–20
  a,16-. a,-. a,8-. fis8( e) | eis,2 | fis,16-. fis,-. fis,8-. d8( cis) | ais,2 | % c. 21–24
  b,2 | b,,2 | b,,2 | b,,2 | b,,2 | R2 |                       % c. 25–30  pedal de Si en blancas; cesura
  e,2 | fis,2 | gis,2 | a,2 | a,2 | fis,2 | b,2 | b,,2 |          % c. 31–38
  e,2 | fis,2 | gis,2 | a,2 | a,2 | b,2 | gis,2 | fis,2 |          % c. 39–46
  e,2 | dis,4 fis,4 | a,2 | a,2 | b,2 | b,,2 | e,2 | e,2 |        % c. 47–54
  e,2 | e,2 | e,2 | e,2 | e,2 | e,2 |                             % c. 55–60
  a,2 | gis,4 a,4 | b,2 | cis2 | d2 | b,2 | e2 | e,2 |            % c. 61–68
  eis,2 | fis,2 | gis,2 | cis2 |                                  % c. 69–72
  fis,2 | eis,2 | fis,2 | d2 | cis2 | fis,2 |                     % c. 73–78
  fis,2 | fis,2 | b,2 | b,2 | cis4 cis4 | fis,2 |                 % c. 79–84
  d2 | cis2 | d2 | g,2 | a,2 | d2 | d2 | a,2 |                     % c. 85–92
  d2 | cis2 | d2 | a,2 | b,2 | ais,2 | b,2 | fis,2 |             % c. 93–100
  cis2 | d2 | dis2 | e2 |                                         % c. 101–104
  e,2 | e,2 | e,2 | e,2 | e,2 | e,2 | e,2 | e,2 |                 % c. 105–112
  e,2 | e,2 | e,2 | e,2 | e,2 | d,4 b,,4 | gis,,4 f,,4 | e,4-> r4 | R2\fermata | % c. 113–121
  a,2 | fis,4 d4 | b,2 | a,2 | d2 | b,2 | e2 | e,2 |              % c. 122–129
  a,2 | gis,4 a,4 | g,2 | fis,2 | d2 | e2 | e,2 | e,2 |           % c. 130–137
  R2*12 |                                                         % c. 138–149
  f,2 | e,4 f,4 | g,2 | a,2 | bes,2 | g,2 | c2 | f,2 | e,2 | e,2 | % c. 150–159
  a,2 | b,2 | cis2 | d2 | fis,2 | e,2 | e,2 | e,2 |               % c. 160–167
  d2 | e,2 | d2 | e,2 |                                           % c. 168–171
  a,2 | d2 | e2 | e,2 | a,2 | d2 | e2 | a,2 |                     % c. 172–179
  d2 | e2 | a,2 | a,,4-> r4 |                                     % c. 180–183
}

pianoIzq = { \clef bass \global \bajo }

partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Melodía"
    shortInstrumentName = "Mel."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new Staff = "piano-izq" \with {
    instrumentName = "Bajo"
    shortInstrumentName = "B."
    midiInstrument = "acoustic grand"
  } \pianoIzq
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq { s2*183\mf } >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
