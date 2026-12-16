\version "2.24.4"
\include "compositor.ly"
% Prueba de potencial del candidato A (tema.potencial), como dúo:
% c. 1–4 fragmentación de la cabeza; c. 5–6 secuencia de 2 eslabones (do menor → fa menor);
% c. 7–8 cambio de modo (la cabeza en mi bemol menor).
\header { title = "Potencial A" tagline = ##f }
global = { \key es \major \time 4/4 }
violin = { \global \fixed c' {
  g4.\p( g8 es'8 d'8 c'4) |            % c. 1
  f4.( f8 d'8 c'8 bes4) |              % c. 2
  g8( es'8 d'4) f8( d'8 c'4) |         % c. 3
  es8( c'8 bes4) es2 |                 % c. 4
  g4.( g8 es'8 d'8 c'8 b8) |           % c. 5
  c'4.( c'8 aes'8 g'8 f'8 es'8) |      % c. 6
  ges2( ges8 es'8 des'8 ces'8~ |       % c. 7
  ces'8 bes8 aes8 ges8 f2) |           % c. 8
} }
pianoIzq = { \clef bass \global \fixed c {
  es2 c2 | aes,2 bes,2 | g,2 aes,2 | bes,2 es2 |
  es2 d2 | c2 ces2 | es2 ces2 | aes,2 bes,2 |
} }
\score { << \new Staff = "violin" \violin \new Staff = "piano-izq" \pianoIzq >> \layout { } }
