\version "2.24.4"
% Prueba: un compás con duración incorrecta debe producir un aviso de LilyPond
% (barcheck failed), que el analizador trata como error.

\score {
  \new Staff = "violin" \fixed c' {
    \time 4/4
    c'2 d'2 |      % c. 1
    e'2 f'4 |      % c. 2  falta una negra
    g'1 |          % c. 3
  }
  \layout { }
}
