\version "2.24.4"
% Partitura de prueba con errores sembrados a propósito para test_analizar.py.
% NO corregir: cada error está aquí para comprobar que el analizador lo detecta.

\header { title = "Errores sembrados" tagline = ##f }

global = { \key c \major \time 4/4 }

violin = \fixed c' {
  \global
  c'1 |          % c. 1
  <g, a,>1 |     % c. 2  doble cuerda imposible: G3 y A3 solo caben en la cuerda Sol
  d'''1 |        % c. 3  D7: fuera del registro cómodo (aviso)
  <g, e'>1 |     % c. 4  Sol al aire + Mi5 en la cuerda Re: correcta (sin límite de abertura)
  f'1 |          % c. 5
  g'1 |          % c. 6
}

cello = \fixed c {
  \clef bass \global
  b,,1 |         % c. 1  B1: por debajo del Do grave (error de registro)
  c1 |           % c. 2
  <a, a>1 |      % c. 3  octava pisada en el violonchelo: con extensión (aviso)
  <c d>1 |       % c. 4  segunda en cuerdas Do-Sol: correcta
  d1 |           % c. 6  comentario desfasado a propósito (es el compás 5)
  e1 |           % c. 6
}

pianoDer = \fixed c' {
  \global
  <c e g c'>1 |      % c. 1  correcto
  <c e g c' e'>1 |   % c. 2  abertura de 10.ª en una mano (error)
  <c d e f g a>1 |   % c. 3  seis notas en una mano (error)
  <c e g c' e'>1\arpeggio |   % c. 4  la misma 10.ª, arpegiada: correcta
  c1 |               % c. 5
  c1 |               % c. 6
}

pianoIzq = \fixed c {
  \clef bass \global
  <c d'>1 |      % c. 1  novena (aviso)
  c1 |           % c. 2
  c1 |           % c. 3
  c1 |           % c. 4
  c1 |           % c. 5  falta el compás 6 (error de longitud)
}

\score {
  <<
    \new Staff = "violin" \with { instrumentName = "Violín" } \violin
    \new Staff = "cello" \with { instrumentName = "Violonchelo" } \cello
    \new PianoStaff <<
      \new Staff = "piano-der" \pianoDer
      \new Staff = "piano-izq" \pianoIzq
    >>
  >>
  \layout { }
}
