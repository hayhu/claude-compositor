\version "2.24.4"
\include "compositor.ly"
% Particella a (mapa P5: a″ con dúo nuevo y extensión): dúo de toda la obra (melodía y bajo).
\header { tagline = ##f }
global = { \key es \major \time 4/4 }
marcas = { \tempo 4 = 66 s1*34 \bar "|." }
violin = { \global \fixed c' {
  g2~( g8 aes8 bes8 c'8~ |
  c'4 bes4 aes4 f4) |
  aes2~( aes8 bes8 c'8 d'8~ |
  d'4 c'4 bes2) |
  c'4( bes4 d'4 f'4~ |
  f'4 es'8 d'8 es'8 g'8 f'4~ |
  f'8 es'4 d'8 c'8 bes8 aes4 |
  g2.) r4 |
  g2~( g8 aes8 bes8 c'8~ |
  c'4 bes4 aes4 f4) |
  aes2~( aes8 bes8 c'8 d'8~ |
  d'4 c'4 bes2) |
  c'4( bes4 d'4 f'4~ |
  f'4 es'8 d'8 es'8 g'8 f'4~ |
  f'8 es'4 d'8 c'8 bes8 aes4 |
  g2.) r4 |
  g2~( g8 aes8 b8 c'8~ |
  c'4 bes8 aes8 g8) g8( aes8 bes8 |
  c'2~ c'8 d'8 es'8 f'8~ |
  f'4. ges'8 a'2 |
  bes'2 c''8 bes'8 aes'4~ |
  aes'4 g'4 f'2 |
  g'4 f'4 es'2 |
  f'4 es'8 d'8 c'8 bes8 aes4) |
  g2~( g8 aes8 bes8 c'8~ |
  c'4 bes4 aes4 f4) |
  aes2~( aes8 bes8 c'8 d'8~ |
  d'4 c'4 bes2) |
  c'4( bes4 d'4 f'4~ |
  f'4 es'8 d'8 es'8 g'8 f'4~ |
  f'8 es'4 d'8 c'8 bes8 aes4) |
  g2~( g8 aes8 bes8 ces'8~ |
  ces'4 bes4 aes4 f4 |
  es1) |
} }
pianoIzq = { \clef bass \global \fixed c {
  es2 c2 | aes,1 | bes,2 d2 | d2 es2 | c2 bes,2 | aes,2 g,2 | aes,2 bes,2 | c2. r4 |
  es2 c2 | aes,1 | bes,2 d2 | d2 es2 | c2 bes,2 | aes,2 g,2 | aes,2 bes,2 | es2. r4 |
  es2 d2 | c1 | c1 | ces,1 | bes,,1 | bes,,1 | bes,,1 | bes,,1 |
  es,1 | f,2 aes,2 | bes,1 | d2 es2 | es2 d2 | c2 bes,2 | aes,2 bes,2 | g,2 aes,2 | aes,2 bes,2 | es,1 |
} }
\score { << \new Staff = "violin" << \marcas \violin >> \new Staff = "piano-izq" \pianoIzq >> \layout { \numerosDeCompas } }
\score { << \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >> \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq >> \midi { } }
