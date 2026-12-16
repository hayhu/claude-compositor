\version "2.24.4"
% E3-men X (cromatismo-de-linea, m): el mi♮ del canto (c. 6–7, 13–15), el re♭ (c. 6, 13–14) y el la♮ del bajo (c. 7) se vuelven diatónicos; el bajo sigue bajando por grados (E♭ D C B♭ A♭ → B♭)
% Generado por docs/investigacion/sencillez-justa/contrafacticos.py.

global = {
  \key ees \major
  \time 6/8
}

pianoDer = \fixed c' {
  \clef treble \global \tempo 4 = 120
  << { bes4. g'4. f'4. ees'4. c'8 b8 aes4 d'8 c'8 bes4 f8 aes4. g4 g8 bes4. aes4 ees8 g4 ees8 f8 ees8 f8 c'4 c8 ees4 aes,4 <aes, bes,>16 r8. bes4. g'4 g8 <bes f'>8 g16 r8. ees'4 g8 c'8 b8 c'8 <c' ees'>8 <aes d'>16 ees16 c'8 bes4 d8 aes4. g4 g8 bes4 ees8 aes4 ees8 g4 ees8 f8 ees8 f8 aes4 bes,8 ~ bes,2 g,16 r8. } \\ { s2. s2. s4 c'8 ees'8 s4 s2. s2. s2. s2. s4 bes,8 d8 s4 g8 s2 s8 s2. s2. s4. f8 s4 s2. s2. s2 s8 aes,8 ~ aes,4 g,8 s4. } \\ { s2. s2. s2. s2. s2. s2. s2. s2. s2. s2. s2. s2. s2. s2. s2 s8 d8 ees4 s2 } >>
  \bar "|."
}

pianoIzq = \fixed c' {
  \clef bass \global
  << { ees,8 bes,16 ees16 g4 ees16 bes,16 ees,8 ~ ees,8 bes,16 ees16 g4 ees16 bes,16 ees,8 ~ ees,8 aes,16 ees16 r4 ees16 aes,16 ees,8 ~ ees,2. ees,8 bes,16 ees16 r8 d8 bes,16 f,16 d,8 c,8 aes,16 c16 r8 bes,,8 g,16 ees16 r8 aes,,8 f,16 c16 r8 aes,,8 ees,16 f,16 r8 bes,,,8 bes,,16 f,16 r4 r16 f,16 bes,,8 ees,,8 ees16 bes,16 g,8 ees,8 bes,16 ees16 r8 r8. ees16 bes,8 <ees, g,>8 bes,16 ees16 r8 ees,8 aes,16 c16 aes8 r4 c8 ees,2. ees,8 bes,16 ees16 r8 ees,8 g,16 bes,16 r8 c,8 aes,16 c16 r8 bes,,8 g,16 ees16 r8 aes,,8 f,16 c16 r8 bes,,,8 bes,,16 f,16 r8 ees,,8 bes,,16 ees,16 r4 r16 ees,16 bes,,8 } \\ { s2. s2. s2. f,8 aes,16 d16 s4 d16 aes,16 f,8 s2. s2. s2. s2. s2. s2. s2. f,8 aes,16 bes,16 s4 d16 bes,16 aes,8 s2. s2. s2. s2. } >>
  \bar "|."
}

\score {
  <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
  \layout { }
  \midi { }
}
