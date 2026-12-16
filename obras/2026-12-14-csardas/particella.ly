\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% PARTICELLA de «Csárdás» (F6, composicion-global.md §6): la obra entera en dos líneas,
% la melodía principal (quien la lleve: «vc.» o «pno.», anotado) y el bajo. El cifrado, en plan.toml.
% Se revisa la línea larga con las 5 preguntas (tematico.md) antes de escribir la textura (F7).
% Aviso de lectura: en La2 (c. 7–10), en el Meno (c. 59–70) y en los c. 47–50 y 71–76 la melodía es
% del piano, más aguda que el violonchelo; la escalera de registro del violonchelo está en plan.toml.
% ============================================================================

\header {
  title = "Csárdás — particella"
  subtitle = "melodía principal y bajo"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

#(set-global-staff-size 17)
\paper { #(set-paper-size "a4") }

marcas = {
  \tempo "Lento, rubato (lassú)" 4 = 58
  \mark \default
  s1*2 |                          % c. 1   Intro (c. 1–2)
  \mark \default
  s1*4 |                          % c. 3   La (c. 3–6)
  \mark \default
  s1*4 |                          % c. 7   La2 (c. 7–10)
  \mark \default
  s1*4 |                          % c. 11  Lb (c. 11–14)
  \mark \default
  \tempo "ad lib." 4 = 54
  s1*2 |                          % c. 15  Cad (c. 15–16)
  \time 2/4
  \mark \default
  \tempo "Allegro (friss)" 4 = 126
  s2*22 |                         % c. 17  F1 (c. 17–38)
  \mark \default
  \tempo "Più mosso" 4 = 144
  s2*20 |                         % c. 39  F2 (c. 39–58)
  \mark \default
  \tempo "Meno mosso, quasi lento" 4 = 84
  s2*12 |                         % c. 59  Meno (c. 59–70)
  \mark \default
  \tempo "Tempo I" 4 = 138
  s2*14 |                         % c. 71  F3 (c. 71–96)
  \tempo "stringendo" 4 = 160
  s2*12 |                         % c. 85  clímax
  \mark \default
  \tempo "Presto" 4 = 176
  s2*20 |                         % c. 97  Coda (c. 97–116)
  \bar "|."
}

% --- Melodía principal ---------------------------------------------------------
melLassu = \fixed c {
  \key g \minor \time 4/4
  r2^"pno." r8 g'16( fis' es'8. d'16) |                           % c. 1   i
  c,4--\fp^"vc." es,16( fis,8.)-> g,2-- |                          % c. 2   iv i
  \grace a,16 bes,16(\p cis8.)-> d4--~ d16( es d c) bes,8.( a,16) |  % c. 3   i
  g,2-- d''16(^"pno." cis'' d'' a') c''8.( bes'16) |               % c. 4   i V7
  es16(^"vc." fis8.)-> g4--~ g8.( f32 es) d8.( c16) |              % c. 5   VI6 iv64
  bes,8.( a,16) g,4( b'2\flageolet)\pp |                           % c. 6   VII i I: el armónico
  bes'16(\p^"pno." cis''8.) d''4-- c''8.( bes'16) a'8( bes') |          % c. 7   i VII6
  g'4.( a'16 bes') c''8.( d''16) es''8( d'') |                     % c. 8   VI6 iv6
  es''16(\mp fis''8.) g''4~ g''8( f''16 es'') d''4 |               % c. 9   VI iv
  c''4(\p a'4~ a'2)\fermata |                                      % c. 10  iv6 CF:V
  es,16(\mf^"vc." fis,8.) \tuplet 5/4 { g,16( a, bes, c d } e4--) g4-- |  % c. 11  VI IV
  a4.--(\< g16 e) es8.( f16) g8( bes16 c') |                       % c. 12  IV iv6
  es'8.( d'16) c'8.( d'16) \tuplet 6/4 { es'16( f' es' f' es' f' } g'4)\f\fermata |  % c. 13  iv viio7/V
  \tuplet 6/4 { e'16(\> cis' bes g e cis } d2.)\p |                % c. 14  viio7/V V
  es16( fis8.) g4 es16(\< fis g8) \tuplet 3/2 { es16( fis g } \tuplet 3/2 { es fis g) } |  % c. 15  V9
  fis16( g a c') bes16( cis' d'8) d'8-.\mf d'-. d'4\fermata |      % c. 16  SC:V7
}

melFriss = \fixed c {
  \time 2/4
  r2^"pno. cimbalom" |                       % c. 17  i
  r2 |                                       % c. 18  i
  bes16-.(\p^"vc." cis'-.) d'8-. d'-. d'-. | % c. 19  i
  es'8( d') bes-. g-. |                      % c. 20  i6
  es'16( fis') g'8-. g'-. g'-. |             % c. 21  VI6
  a'8( g') es'-. c'-. |                      % c. 22  iv6
  d'16-. d'-. d'-. d'-. c'( bes a bes) |     % c. 23  V7
  a8( fis) d4-> |                            % c. 24  SC:V
  bes16(\mf cis') <d d'>8-. <d d'>-. <d d'>-. |  % c. 25  i
  es'8( d') g'-. d'-. |                      % c. 26  i6
  es'16( fis') g'8-. <d g'>-. <d g'>-. |     % c. 27  VI6
  a'4->(\f g'8) es'-. |                      % c. 28  iv: cima La4
  e'16( d' e' g') bes8-. cis'-. |            % c. 29  viio7/V
  d'16( c' bes a) bes8( a) |                 % c. 30  V7
  g8-. es'-. es'16( d' c' bes) |             % c. 31  CR:VI
  c'8-. es'-. g'16( f' es' d') |             % c. 32  iv6
  c'16( bes a bes) c'8-. fis-. |             % c. 33  V7
  g8-. d-. g4-> |                            % c. 34  CAP:i
  <g, d>8->\f r8 <g, d>8-> r8 |              % c. 35  i
  bes8.(\p cis'16) d'4\fermata |             % c. 36  i6: la célula, lenta
  r2^"pno." |                                % c. 37  V7/III
  r4 r8 d'8 |                                % c. 38  V7/III
  % --- F2, Si♭ mayor
  \key bes \major
  <f d'>8-.\f <f d'>-. d'16( e' f'8) |       % c. 39  I
  <es c'>8-. <es c'>-. c'16( d' es'8) |      % c. 40  V43
  d'8-. <d bes>-. bes16( c' d'8) |           % c. 41  I6
  es'8.( f'16) g'8-. es'-. |                 % c. 42  IV6
  c'8-. g-. es'16( d' c'8) |                 % c. 43  ii6
  c'16( bes c' es') d'8( c') |               % c. 44  V65
  f'8->( es'16 d') c'8-. a-. |               % c. 45  V7
  bes8-. d'-. d'4-> |                        % c. 46  CAI:I (en 3̂)
  d''8-.\p^"pno. 8.as" d''-. d''16( e'' f''8) |  % c. 47  I
  a'8-. c''-. c''16( d'' es''8) |           % c. 48  V7
  d''8-. f''-. bes'16( c'' d''8) |           % c. 49  I6
  es''8( d'') bes'-. g'-. |                  % c. 50  IV6
  es'16(\<^"vc." f') g'8-. g'-. g'-. |       % c. 51  IV
  fis'16( g') a'8-. a'-. a'-. |              % c. 52  V7/vi
  bes'4->(\f a'8) g'-. |                     % c. 53  vi: cima Si♭4
  g'16(\> es' c' es') d'8( c') |             % c. 54  ii6
  f'8-> es'16( d' c'8) a-. |                 % c. 55  V7
  es'16( d' c' d') c'8-. a-. |               % c. 56  V65
  c'4--( es'4--) |                           % c. 57  V7
  d'2\p\fermata |                            % c. 58  CR:III (Re mayor)
  % --- Meno mosso, Re mayor (con Si♭)
  \key d \major
  bes'16(\pp^"pno." cis''8.) d''4~ |         % c. 59  iv64
  d''8.( e''16) d''8( cis'') |               % c. 60  I
  bes'8.( a'16) a'4 |                        % c. 61  iv64
  fis'4.( g'16 a') |                         % c. 62  I6
  g'8.( fis'16) e'8( d') |                   % c. 63  iv6
  fis'2 |                                    % c. 64  I
  a'4(\p d''8 e'') |                         % c. 65  I6
  f''8.( e''16) d''8( f'') |                 % c. 66  bVI
  c''8.( bes'16) bes'4 |                     % c. 67  bVI
  b'2\pp^"+ vc. armónico Si4" |              % c. 68  IV
  a'2 |                                      % c. 69  PL:I
  a'4(\< c''4) |                             % c. 70  V7/IV
  % --- F3, sol menor
  \key g \minor
  bes'16-.(\mf^"pno. 8.as" cis''-.) d''8-. d''-. d''-. |  % c. 71  i
  es''8( d'') bes'-. g'-. |                  % c. 72  i6
  es''16( fis'') g''8-. g''-. g''-. |        % c. 73  VI6
  a''8( g'') es''-. c''-. |                  % c. 74  iv
  d''16( c'' bes' a') c''8( a') |            % c. 75  V65
  g'8-. d'-. g'4 |                           % c. 76  i6
  bes16(\p^"vc." cis') d'8-. bes16( cis') d'8-. |  % c. 77  i
  es'16(\< fis') g'8-. es'16( fis') g'8-. |  % c. 78  VI6
  a'16( bes') c''8-. a'16( bes') c''8-. |    % c. 79  VII
  f'16( g') bes'8-. f'16( g') bes'8-. |      % c. 80  III
  bes'16( a') g'8-. bes'16( g') e'8-. |     % c. 81  viio7/V
  fis'16( a') a'8-. a'-. a'-. |              % c. 82  V
  a'16(\cresc c'') c''8-. c''-. c''-. |     % c. 83  V7
  c''16(\f d'') d''8-. d''-. d''-. |        % c. 84  V7
  bes'16(\ff cis''8.) d''4 |                 % c. 85  i: clímax, el tema del lassú
  d''8.( es''16) es''4~ |                    % c. 86  VI
  es''4( d''8.) c''16 |                      % c. 87  VI: cima Mi♭5
  bes'8.( a'16) a'4 |                        % c. 88  viio65/V
  g'8.( fis'16) a'4 |                        % c. 89  V
  a'16( g' fis' g') a'8( c'') |              % c. 90  V7
  bes'16(\f cis'') d''8-. d''-. r8 |         % c. 91  i
  bes16( cis') d'8-. r4 |                    % c. 92  i6
  r8 cis'16(\> d') r8 cis16( d) |            % c. 93  i
  r8 fis,16( g,) r4 |                        % c. 94  iv
  r8 cis,16(\p d,) r4 |                      % c. 95  V7
  <d, a,>4 r4\fermata |                      % c. 96  SC:V7
  % --- Coda, Sol mayor
  \key g \major
  g,4(\pp b'4\flageolet\fermata) |           % c. 97  I
  b16-.(\f cis'-.) d'8-. d'-. d'-. |         % c. 98  I
  e'8( d') b-. g-. |                         % c. 99  I6
  e'16( fis') g'8-. g'-. g'-. |              % c. 100 vi
  a'8( g') e'-. c'-. |                       % c. 101 IV
  d'16-. d'-. d'-. d'-. c'( b a b) |         % c. 102 V7
  b'4->( g'8) d'-. |                         % c. 103 I6
  e'16( fis') g'8-. e'16( fis') g'8-. |      % c. 104 vi
  a16( b) c'8-. a16( b) c'8-. |              % c. 105 ii6
  es'16(\< fis') g'8-> es'16( fis') g'8-> |  % c. 106 bVI: la última sombra
  bes'4->( g'8) es'-. |                      % c. 107 bVI
  g'16( f' e' f') g'8-. c''-. |              % c. 108 IV6
  d''4->\ff b'8-. d''-. |                    % c. 109 I6: 5̂
  c''4-> g'8-. c''-. |                       % c. 110 IV: 4̂
  b'4-> d'8-. g'-. |                         % c. 111 Cad64: 3̂
  a'4-> c''8( fis') |                        % c. 112 V7: 2̂
  g'4-> d'8-. g'-. |                         % c. 113 CAP:I: 1̂
  <a, fis>8-> r8 <d c'>8-> r8 |              % c. 114 V7
  <g, d b>4-> <g, d b>4-> |                  % c. 115 I
  <g, d b>4-> r4 |                           % c. 116 I
}

melodia = { \clef bass \melLassu \melFriss }

% --- Bajo ------------------------------------------------------------------------
bajo = \fixed c {
  \key g \minor \time 4/4
  g,,1 |                    % c. 1
  c,2 g,,2 |                % c. 2
  g,,1 |                    % c. 3
  g,,2 d,2 |                % c. 4
  g,,2 g,,2 |               % c. 5
  f,,4 g,,4 g,,2 |          % c. 6
  g,,2 a,,2 |               % c. 7
  g,,2 es,2 |               % c. 8
  es,2 c,2 |                % c. 9
  es,4 d,2. |               % c. 10
  es,2 c,2 |                % c. 11
  c,2 es,2 |                % c. 12
  c,2. cis,4 |              % c. 13
  e,4 d,2. |                % c. 14
  d,1 |                     % c. 15
  d,1 |                     % c. 16
  \time 2/4
  g,,4-. d,4-. |            % c. 17
  g,,4-. d,8-. g,,8-. |     % c. 18
  g,,4 d,4 |                % c. 19
  bes,,4 f,4 |              % c. 20
  g,,4 es,4 |               % c. 21
  es,4 g,4 |                 % c. 22
  d,4 a,4 |                 % c. 23
  d,8 a,8 d,4 |             % c. 24
  g,,8 bes,, d, g, |        % c. 25
  bes,,8 d, g, bes, |       % c. 26
  g,,4 es,8 g, |            % c. 27
  c,8 es, g, c |            % c. 28
  cis,4 e,4 |               % c. 29
  d,4. d,8 |                % c. 30
  es,4. es,8 |              % c. 31
  es,4 c,4 |                % c. 32
  d,4 d,,4 |                % c. 33
  g,,4 g,8 r8 |             % c. 34
  g,,8-> r8 g,,8-> r8 |     % c. 35
  bes,,2\fermata |           % c. 36
  f,,4. f,8 |               % c. 37
  f,,2 |                    % c. 38
  \key bes \major
  bes,,4 d,4 |              % c. 39
  c,4 c4 |                 % c. 40
  d,4 bes,,4 |              % c. 41
  g,,4 bes,,4 |             % c. 42
  es,8 g, c es |            % c. 43
  a,,4 f,4 |                % c. 44
  f,,4 f,4 |                % c. 45
  bes,,8 f, bes,4 |         % c. 46
  bes,,2 |                  % c. 47
  f,,2 |                    % c. 48
  d,4 f,4 |                 % c. 49
  g,,4 bes,,4 |             % c. 50
  es,4 es,,4 |              % c. 51
  d,4 fis,4 |               % c. 52
  g,4 g,,4 |                % c. 53
  es,4 c,4 |                % c. 54
  f,,8 a,, c, es, |         % c. 55
  a,,4 c,4 |                % c. 56
  f,,2 |                    % c. 57
  d,2\fermata |             % c. 58
  \key d \major
  d,2 |                     % c. 59
  d,4 a,4 |                 % c. 60
  d,2 |                     % c. 61
  fis,4 a,4 |               % c. 62
  bes,,2 |                  % c. 63
  d,2 |                     % c. 64
  fis,4 a,4 |               % c. 65
  bes,,2 |                  % c. 66
  bes,,4 f,4 |              % c. 67
  g,,2 |                    % c. 68
  d,2 |                     % c. 69
  d,2 |                     % c. 70
  \key g \minor
  g,,4 d,4 |                % c. 71
  bes,,4 d,4 |              % c. 72
  g,,4 es,4 |               % c. 73
  c,4 g,,4 |                % c. 74
  fis,,4 a,,4 |             % c. 75
  bes,,4. d,8 |             % c. 76
  g,,8 r8 d,8 r8 |          % c. 77
  g,,8 r8 es,8 r8 |         % c. 78
  f,,8 r8 c,8 r8 |          % c. 79
  bes,,8 r8 f,8 r8 |        % c. 80
  cis,8 r8 e,8 r8 |         % c. 81
  d,4 d,,4 |                % c. 82
  d,8 a,, d, a,, |          % c. 83
  d,,8 d, d,, d, |          % c. 84
  g,,4 d,4 |                % c. 85
  es,,2 |                   % c. 86
  es,,4 es,4 |              % c. 87
  e,,2 |                    % c. 88
  d,,2 |                    % c. 89
  d,,4 d,4 |                % c. 90
  g,,8 r8 r4 |              % c. 91
  bes,,8 r8 r4 |            % c. 92
  g,,4 r4 |                 % c. 93
  c,4 r4 |                  % c. 94
  d,4 r4 |                  % c. 95
  d,,4 r4\fermata |         % c. 96
  \key g \major
  g,,2\fermata |            % c. 97
  g,,8 d, g, d, |           % c. 98
  b,,4 d,4 |                % c. 99
  e,4 b,,4 |                % c. 100
  c,4 g,4 |                 % c. 101
  d,8 a,, d, a,, |          % c. 102
  b,,4 g,4 |                % c. 103
  e,8 b, e, b, |            % c. 104
  c,4 e,4 |                 % c. 105
  es,4 bes,,4 |             % c. 106
  es,8 g, bes, es |         % c. 107
  e,4 c4 |                  % c. 108
  b,,4 b,4 |                % c. 109
  c,4 c4 |                  % c. 110
  d,2 |                     % c. 111
  d,4 d,,4 |                % c. 112
  g,,4 g,4 |                % c. 113
  d,8 r8 d,8 r8 |           % c. 114
  g,,4 g,,4 |               % c. 115
  g,,4 r4 |                 % c. 116
}

pianoIzq = { \clef bass \bajo }

partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Melodía"
    shortInstrumentName = "Mel."
    midiInstrument = "cello"
  } << \marcas \melodia >>
  \new Staff = "piano-izq" \with {
    instrumentName = "Bajo"
    shortInstrumentName = "B."
    midiInstrument = "acoustic grand"
  } \pianoIzq
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \melodia >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq { s1*16\mf s2*100 } >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
