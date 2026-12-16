# Banco «célebre frente a olvidada»

Pares de piezas **reales, las dos de maestros**, de la misma colección o del mismo compositor y carácter. Una es
mucho más querida por el público que la otra. Sirve para ver si un juez que lee la partitura distingue la música
que engancha de la que no, sin que entre en juego la autoría ni el oficio.

## Criterio de popularidad

- Fuente: reproducciones de Spotify, leídas a mano en la página de cada pista (open.spotify.com, sin sesión),
  en diciembre de 2026.
- Se comparan **dos pistas del mismo álbum** (mismo intérprete, misma grabación y misma exposición). Las cifras
  de álbumes distintos no se mezclan.
- Un par entra si la razón es **≥ 3 en al menos un álbum** y no se invierte en otro. Cuando hay dos álbumes,
  se dan los dos. Sin cifras, el par queda fuera (ver `descartados` en `clave.json`).
- Trampas encontradas:
  - Spotify enlaza pistas de álbumes distintos y les da la misma cifra exacta. Por eso esa cifra no cuenta
    como segundo álbum.
  - En los álbumes completos de obras pedagógicas las cifras salen planas, porque se escuchan de corrido.
  - En Vivaldi, la fama es en parte del ciclo (*Las cuatro estaciones*).

## Montaje

- Texto con `herramientas/partitura_texto.py` (sin plan), compilado fuera del repositorio. Después:
  - neutralización con `texto_neutro` de `herramientas/examen.py`: cabecera neutra, sin nombre de archivo ni
    título, y transporte;
  - nombres de pentagrama iguales: `Piano (m.d.)` / `Piano (m.i.)`, `Violín`; en Vivaldi, `Violín 1…n`,
    `Viola 1…n` y `Violonchelo`, sin «solo»;
  - metrónomo (♩): se conserva solo si los dos lo traen y difieren ≤ 12 % (c01 y c04); en los demás pares se
    quita de los dos.
- Transporte a la misma tonalidad cuando los modos coinciden. El destino es la tonalidad de una de las dos, al
  azar, y con cuerda se sube para no salir del registro.
  - c06 (Dvořák) no se transporta: si bemol mayor frente a sol menor, que son relativas y comparten armadura.
  - c08 (Vivaldi): el Largo del Invierno sube a fa mayor, relativo del re menor del RV 356.
  - En estos dos pares `tarea.md` no dice que estén en la misma tonalidad.
- Longitud: todas dentro de 1,6 en compases o en duración; ninguna necesitó fragmento. En c05 y c06 las
  separa el número de compases (2,8 y 2,0), pero no la duración (1,16 y 1,24).
- Orden A/B al azar, equilibrado: 5 célebres en A y 4 en B.

## Ficheros

- `cNN/A.md`, `cNN/B.md`: las dos partituras en texto.
- `cNN/tarea.md`: el encargo común.
- `clave.json`, por par:
  - ids del corpus y cuál es la célebre;
  - evidencia: álbum, pistas, cifras y razón;
  - si la célebre es probablemente reconocible;
  - tonalidades originales y del texto;
  - longitudes, el trato dado al metrónomo y notas.

  Además lleva los pares descartados, con el motivo.

## Límites

- Son 9 pares, no los 12–16 pedidos: el corpus tiene pocas parejas con una diferencia de fama clara y
  comprobable dentro de un mismo álbum.
- Ocho célebres son probablemente reconocibles. La menos reconocible es Dvořák op. 75/1. Casi ultrafamosas:
  - la «Gota de agua» (c03);
  - el Adagio de la «Patética» (c04);
  - «De países y gentes lejanos» (c01).

  Un acierto en estos pares puede ser reconocimiento y no lectura. Conviene preguntar al juez si reconoce la
  pieza y analizar aparte los pares no reconocidos.
- Pares menos firmes:
  - c05 (Schubert): 8,7× y 5,2×, pero solo 1,5× con Brendel;
  - c06 (Dvořák): 38,6×, pero 2,9× con Ženatý;
  - c09 (Vivaldi): un solo álbum.
- La popularidad en Spotify mide también listas de reproducción, títulos con apodo y el ciclo al que pertenece la
  pieza. No es una medida pura del enganche de la música.
