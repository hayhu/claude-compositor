\version "2.24.4"
% LÍNEA BASE H0 — escrita «a pelo», sin skill ni plan previo.

\header {
  title = "Canción sin palabras"
  subtitle = "para violín y piano"
  composer = "Línea base H0 (sin skill)"
  tagline = ##f
}

global = { \key a \minor \time 3/4 }

violin = \relative c'' {
  \global
  \tempo "Moderato" 4 = 84
  R2.*2 |
  e2\mp( c4 | b2 a4 | gis4 a b | e,2.) |
  f'2( e4 | d2 c4 | b4 c d | e2.) |
  e2( c4 | b2 a4 | gis4 a b | c2 d4 |
  e4 f g | a2 g4 | f4 e d | e2.) |
  c2\mf( e4 | g2 f4 | e4 d c | d2.) |
  b2( d4 | f2 e4 | d4 c b | c2.) |
  a'2\f( g4 | f2 e4 | d4 c b | a2 gis4 |
  a2.~ | a2.) | R2. | R2. \bar "|."
}

pianoRH = \relative c' {
  \global
  \repeat unfold 2 { a8\p( c e c e c) } |
  \repeat unfold 2 { a8( c e c e c) } | gis8( b e b e b) | gis8( b e b e b) | gis8( b e b e b) |
  a8( d f d f d) | g,8( b d b d b) | gis8( b e b e b) | gis8( b e b e b) |
  \repeat unfold 2 { a8( c e c e c) } | gis8( b e b e b) | a8( c e c f a) |
  c,8( e g e g e) | c8( f a f a f) | a,8( d f d f d) | gis,8( b e b e b) |
  c8( e g e g e) | b8( d g d g d) | c8( e g e g e) | b8( d g d g d) |
  g,8( b d b d b) | a8( d f d f d) | g,8( b d b d b) | g8( c e c e c) |
  a8( c f c f c) | a8( d f d f d) | gis,8( b e b e b) | a8( c e c e c) |
  a8( c e c e c) | a8( c e c e c) | <a c e>2.\pp | <a c e>2. \bar "|."
}

pianoLH = \relative c {
  \clef bass \global
  a2. | a2. |
  a2. | e2. | e2. | e2. |
  d2. | g2. | e2. | e2. |
  a2. | a2. | e2. | a2. |
  c2. | f,2. | d2. | e2. |
  c'2. | g2. | c2. | g2. |
  g2. | d'2. | g,2. | c2. |
  f,2. | d2. | e2. | a,2. |
  a2. | a2. | a2. | a2. \bar "|."
}

\score {
  <<
    \new Staff \with { instrumentName = "Violín" midiInstrument = "violin" } \violin
    \new PianoStaff \with { instrumentName = "Piano" } <<
      \new Staff \with { midiInstrument = "acoustic grand" } \pianoRH
      \new Staff \with { midiInstrument = "acoustic grand" } \pianoLH
    >>
  >>
  \layout { }
  \midi { }
}
