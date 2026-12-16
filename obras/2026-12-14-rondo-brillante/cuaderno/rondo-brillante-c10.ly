% Generado por herramientas/cuaderno.py: el candidato c10 (la célula en disminución, dos veces por compás),
% c. 73–80 de bocetos.ly. No lo edites: edita bocetos.ly y vuelve a medir.
% Los comentarios «% c. N» son los de bocetos.ly; el candidato empieza en el c. 1.
\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Bocetos de F5: 10 candidatos del antecedente del estribillo (violín, registro grave: cuerda Sol
% y Re) sobre la armonía del plan, c. 1–8:  I | V65 I | V43 | I6 | IV | V65/V | Cad64 | SC:V
% Cada candidato ocupa 8 compases con su marca; el piano es el mismo (solo el bajo).
% Medir:  python -m herramientas.cuaderno elegir obras/2026-12-14-rondo-brillante/bocetos.ly \
%           --plan obras/2026-12-14-rondo-brillante/plan.toml --candidatos obras/2026-12-14-rondo-brillante/candidatos.toml
% ============================================================================

\header {
  title = "Bocetos: Rondó brillante"
  subtitle = "estribillo: 10 candidatos"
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
  s2*8 |                         % c. 1   c01 repetidas + salto de 6.ª + suspiro (promesa en el c. 7)
  \mark \default
  s2*8 |                         % c. 9   c02 puntillo saltarín
  \mark \default
  s2*8 |                         % c. 17  c03 síncopas
  \mark \default
  s2*8 |                         % c. 25  c04 golpeteo de semicorcheas repetidas
  \mark \default
  s2*8 |                         % c. 33  c05 arpegio (control)
  \mark \default
  s2*8 |                         % c. 41  c06 escala que sube y cae
  \mark \default
  s2*8 |                         % c. 49  c07 trino y bordadura (galante)
  \mark \default
  s2*8 |                         % c. 57  c08 salto de 4.ª y suspiro largo
  \mark \default
  s2*8 |                         % c. 65  c09 entrada en la parte débil
  \mark \default
  s2*8 |                         % c. 73  c10 la célula en disminución, dos veces por compás
  \bar "|."
}

violinCand = \fixed c' {
  % --- c01
  a,16-.\p a,-. a,8-. fis8( e) |                 % c. 1
  e16( d cis b,) cis8-. a,-. |                    % c. 2
  gis,16-. gis,-. gis,8-. e8( d) |               % c. 3
  cis16( b, cis d) e8-. r8 |                      % c. 4
  a,16-. a,-. fis8-. d16-. d-. b8-. |            % c. 5
  fis16-. fis-. dis'8->( cis'16 b a fis) |        % c. 6
  a16-. a-. a8-. f'8( e') |                       % c. 7
  d'16( cis' b a) gis8-. r8 |                     % c. 8
  % --- c02
  a,8.( cis16) e8-. fis-. |                       % c. 9
  e8.( d16) cis8-. a,-. |                         % c. 10
  gis,8.( b,16) e8-. d-. |                        % c. 11
  cis8.( d16) e4 |                                % c. 12
  fis8.( a16) d'8-. a-. |                         % c. 13
  b8.( a16) dis'8-. fis-. |                       % c. 14
  a8.( cis'16) e'8-. cis'-. |                     % c. 15
  d'8.( cis'16) b8-. gis-. |                      % c. 16
  % --- c03
  r8 e4->( cis8) |                                % c. 17
  r8 d4->( cis8) |                                % c. 18
  r8 e4->( d8) |                                  % c. 19
  cis4( e4) |                                     % c. 20
  r8 fis4->( a8) |                                % c. 21
  r8 a4->( fis8) |                                % c. 22
  r8 e'4->( cis'8) |                              % c. 23
  b4( gis4) |                                     % c. 24
  % --- c04
  cis16-. cis-. cis-. cis-. e8-. cis-. |          % c. 25
  b,16-. b,-. b,-. b,-. cis8-. a,-. |             % c. 26
  d16-. d-. d-. d-. e8-. d-. |                    % c. 27
  cis16-. cis-. cis-. cis-. e4 |                  % c. 28
  fis16-. fis-. fis-. fis-. a8-. fis-. |          % c. 29
  a16-. a-. a-. a-. b8-. a-. |                    % c. 30
  cis'16-. cis'-. cis'-. cis'-. e'8-. cis'-. |    % c. 31
  b4-> gis8-. r8 |                                % c. 32
  % --- c05
  a,8-. cis-. e-. a-. |                           % c. 33
  gis8-. e-. a-. e-. |                            % c. 34
  b,8-. d-. e-. gis-. |                           % c. 35
  a8-. e-. cis-. a,-. |                           % c. 36
  d8-. fis-. a-. d'-. |                           % c. 37
  dis'8-. b-. fis-. a-. |                         % c. 38
  cis'8-. a-. e-. a-. |                           % c. 39
  b4 gis8-. r8 |                                  % c. 40
  % --- c06
  a,16( b, cis d) e8-. cis-. |                    % c. 41
  b,16( cis d e) cis8-. a,-. |                    % c. 42
  gis,16( a, b, cis) d8-. b,-. |                  % c. 43
  cis16( d e fis) e4 |                            % c. 44
  fis16( gis a b) a8-. fis-. |                    % c. 45
  a16( b cis' dis') b8-. a-. |                    % c. 46
  a16( b cis' d') cis'8-. a-. |                   % c. 47
  b16( a gis fis) e4 |                            % c. 48
  % --- c07
  cis8\trill( b,16 cis) e8-. a-. |                % c. 49
  gis8( fis16 e) cis8-. a,-. |                    % c. 50
  b,8\trill( a,16 b,) d8-. gis-. |                % c. 51
  a8( gis16 fis) e4 |                             % c. 52
  fis8\trill( e16 fis) a8-. d'-. |                % c. 53
  dis'8( cis'16 b) a8-. fis-. |                   % c. 54
  e'8\trill( d'16 cis') a8-. cis'-. |             % c. 55
  b4 gis8-. r8 |                                  % c. 56
  % --- c08
  e8-. a-. a4->~ |                                % c. 57
  a8 gis-. e-. cis-. |                            % c. 58
  e8-. b-. b4->~ |                                % c. 59
  b8 a-. e-. r8 |                                 % c. 60
  fis8-. d'-. d'4->~ |                            % c. 61
  d'8 cis'-. b-. a-. |                            % c. 62
  e8-. a-. cis'4->~ |                             % c. 63
  cis'8 b-. gis-. r8 |                            % c. 64
  % --- c09
  r8 e16( d) cis8-. a,-. |                        % c. 65
  gis,8-. r8 e16( d) cis8-. |                     % c. 66
  r8 e16( fis) gis8-. e-. |                       % c. 67
  cis8-. r8 r8 e8-. |                             % c. 68
  fis8-. a-. r8 d'16( cis') |                     % c. 69
  b8-. a-. r8 fis16( a) |                         % c. 70
  cis'8-. a-. r8 e'16( d') |                      % c. 71
  b8-. gis-. r4 |                                 % c. 72
  % --- c10
  a,16-. a,-. fis8-. a,16-. a,-. fis8-. |         % c. 73
  e16( d cis b,) cis8-. a,-. |                    % c. 74
  gis,16-. gis,-. e8-. gis,16-. gis,-. e8-. |     % c. 75
  cis16( b, cis d) e8-. r8 |                      % c. 76
  a,16-. a,-. fis8-. d16-. d-. b8-. |            % c. 77
  fis16-. fis-. dis'8-. b16( a fis dis) |         % c. 78
  a16-. a-. f'8-. e'16( d' cis' a) |              % c. 79
  b4-> gis8-. r8 |                                % c. 80
  % --- c11 (= c01)
  a,16-.\p a,-. a,8-. fis8( e) |                 % c. 81
  e16( d cis b,) cis8-. a,-. |                    % c. 82
  gis,16-. gis,-. gis,8-. e8( d) |               % c. 83
  cis16( b, cis d) e8-. r8 |                      % c. 84
  a,16-. a,-. fis8-. d16-. d-. b8-. |            % c. 85
  fis16-. fis-. dis'8->( cis'16 b a fis) |        % c. 86
  a16-. a-. a8-. f'8( e') |                       % c. 87
  d'16( cis' b a) gis8-. r8 |                     % c. 88
}

violin = { \global \violinCand }

bajoCand = \fixed c {
  a,4-. r4 | gis,4-. a,4-. | b,4-. r4 | cis4-. r4 | d4-. r4 | dis4-. r4 | e4-. r4 | e,4-. r4 |
}

pianoIzq = { \clef bass \global
  \bajoCand \bajoCand \bajoCand \bajoCand \bajoCand
  \bajoCand \bajoCand \bajoCand \bajoCand \bajoCand
}

pianoDer = { \clef treble \global R2*88 }

pianoDin = { s2*88\p }

pianoPedal = { s2*88 }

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
% --- recorte del cuaderno: c10 = c. 73–80 de bocetos.ly
\include "recortar.ly"
\header { piece = "Candidato c10 (c. 73–80 de bocetos.ly)" }
partitura = \recortarCompases #(ly:make-moment 36) #(ly:make-moment 40) \partitura
audio = \recortarCompases #(ly:make-moment 36) #(ly:make-moment 40) \audio


\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
