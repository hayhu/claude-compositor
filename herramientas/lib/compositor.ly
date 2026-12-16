%% Utilidades comunes para las partituras del proyecto.
%% compilar.py añade herramientas/lib a la ruta de inclusión: basta con
%%   \include "compositor.ly"

\version "2.24.0"
\include "articulate.ly"

%% --- Cuerda: pizzicato / arco ---------------------------------------------
%% Cambian también el sonido MIDI. El texto se escribe en la nota:
%%   \pizz c4^"pizz." d e f | \arco "cello" g2^"arco" ...
pizz = { \set Staff.midiInstrument = "pizzicato strings" }
arco = #(define-music-function (instrumento) (string?)
          #{ \set Staff.midiInstrument = #instrumento #})

%% --- Tempo -----------------------------------------------------------------
%% Cambio de tempo que solo afecta al MIDI (no se imprime). Sirve para realizar
%% rit., accel. y calderones en el audio:
%%   s2^\markup \italic "rit." \tempoOculto 54 s2 \tempoOculto 48 |
tempoOculto = #(define-music-function (negras) (integer?)
                 #{ \once \omit Score.MetronomeMark \tempo 4 = #negras #})

%% --- Partitura de trabajo ----------------------------------------------------
%% Número de compás en todos los compases (facilita la revisión y la crítica).
numerosDeCompas = \layout {
  \context {
    \Score
    barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.break-visibility = ##(#f #t #t)
  }
}
