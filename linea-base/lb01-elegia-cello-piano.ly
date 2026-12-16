\version "2.24.4"
% LÍNEA BASE H0 — escrita «a pelo», sin skill ni plan previo.

\header {
  title = "Elegía"
  subtitle = "para violonchelo y piano"
  composer = "Línea base H0 (sin skill)"
  tagline = ##f
}

global = { \key d \minor \time 4/4 }

cello = \relative c {
  \clef bass \global
  \tempo "Adagio" 4 = 60
  d2\p( f4 e | d4. c8 bes2) | a4( bes c d | e2 a,) |
  d2( f4 a | g4. f8 e2) | f4( e d cis | d1) |
  c'2\mf( a4 f | g4. a8 bes2) | a4( g f e | f2 c) |
  d'2( c4 bes | a4. g8 f2) | e4( f g a | a1)\< |
  d2\f( f4 e | d4. c8 bes2) | a4( bes c d | e2 a,) |
  bes2( a4 g | f4. e8 d2) | e4( f g e | d1)\> |
  a2\p( d4 f | e2 d) | cis4( d e f | e2 a,) |
  bes2( g4 e | a1) | d,1~ | d1\pp \bar "|."
}

pianoRH = \relative c' {
  \clef treble \global
  <d f a>2\p <d f a> | <d g bes> <d f bes> | <cis e a> <d f a> | <cis e a>1 |
  <d f a>2 <f a d> | <e g bes> <e g cis> | <d f a> <e g a> | <d f a>1 |
  <c f a>2\mf <c f a> | <d g bes> <d g bes> | <c e g> <c e g> | <c f a>1 |
  <d f bes>2 <d f bes> | <c f a> <c f a> | <cis e g> <e g a> | <cis e a>1 |
  <f a d>2\f <f a d> | <g bes d> <f bes d> | <e a cis> <f a d> | <e a cis>1 |
  <d g bes>2 <d f a> | <d f a> <d f a> | <cis e g> <cis e a> | <d f a>1 |
  <d f a>2\p <d f a> | <cis e g> <d f a> | <cis e a> <d f a> | <cis e a>1 |
  <d g bes>2 <cis e g> | <cis e a>1 | <d f a>1~ | <d f a>1\pp \bar "|."
}

pianoLH = \relative c {
  \clef bass \global
  d1 | g,1 | a1 | a1 |
  d1 | cis1 | d2 a | d1 |
  f1 | g1 | c,1 | f1 |
  bes,1 | f'1 | a,1 | a1 |
  d1 | g,1 | a2 d | a1 |
  g1 | d'1 | a1 | d1 |
  d1 | a1 | a2 d | a1 |
  g1 | a1 | d,1~ | d1 \bar "|."
}

\score {
  <<
    \new Staff \with { instrumentName = "Violonchelo" midiInstrument = "cello" } \cello
    \new PianoStaff \with { instrumentName = "Piano" } <<
      \new Staff \with { midiInstrument = "acoustic grand" } \pianoRH
      \new Staff \with { midiInstrument = "acoustic grand" } \pianoLH
    >>
  >>
  \layout { }
  \midi { }
}
