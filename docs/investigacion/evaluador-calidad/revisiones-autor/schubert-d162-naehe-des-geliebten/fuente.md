# F. Schubert, «Nähe des Geliebten»: D 162, primera versión → segunda versión (op. 5 n.º 2)

- **Tipo:** voz y piano, romántico temprano (lied estrófico, 12/8, sol bemol mayor). La voz hace de solista: no es
  instrumento y teclado en sentido estricto, por eso va aparte en el README.
- **Confianza en el par:** alta (las dos son de Schubert, del mismo día, y la segunda es la que publicó).
- **Tamaño del cambio:** pequeño.

## Ficheros

Las dos versiones están en **un solo fichero LilyPond**, en dos bloques `\score`: «1. Erste Fassung» y
«2. Zweite Fassung».

| Fichero | Contenido | Formato | Tamaño |
|---|---|---|---|
| `SchubertF-D162_NaeheDesGeliebten.ly` | las dos versiones (variables `Amelo…`, `ApianoHaut…`, `ApianoBas…` = primera; `Bmelo…`, `BpianoHaut…`, `BpianoBas…` = segunda) | LilyPond 2.11.34 | 30 KB |
| `SchubertF-D162_NaeheDesGeliebten.mid` | MIDI de Mutopia: primera versión, un compás de silencio y segunda versión, seguidas (bloque `midi` del final del `.ly`) | MIDI | 14 KB |
| `SchubertF-D162_NaeheDesGeliebten-a4.pdf` | partitura grabada de Mutopia | PDF | 796 KB |
| `SchubertF-D162_NaeheDesGeliebten.rdf` | ficha de metadatos de Mutopia | RDF | 2 KB |

El `.ly` es para LilyPond 2.11: con el 2.24 del proyecto hará falta `convert-ly` (fuera de esta carpeta, sobre una copia).

## De dónde sale

- Mutopia Project, pieza Mutopia-2007/10/13-1050, transcrita por Ph. Raynaud:
  <https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=1050>
- Ficheros: <https://www.mutopiaproject.org/ftp/SchubertF/D162/SchubertF-D162_NaeheDesGeliebten/>
  (`.ly`, `.mid`, `-a4.pdf`, `.rdf`). Descargado el 16-12-2026.
- Fuentes que declara la transcripción: primera versión, según una copia en limpio de Schubert (Wienbibliothek im
  Rathaus); segunda versión, según la edición de Breitkopf & Härtel (en IMSLP).

## Licencia

Dominio público (así lo declara Mutopia en la ficha y en el `.rdf`). Es la única pareja de esta carpeta con licencia
libre sin restricciones.

## Qué cambió, según la musicología

Schubert escribió las dos versiones el 27 de febrero de 1815 y publicó la segunda en 1821 como op. 5 n.º 2, dedicada a
Salieri. La melodía apenas cambia; cambian la forma de la introducción y la escritura del piano.

## Qué cambió, leído en el fichero

- **Introducción:** en la primera versión, la introducción del piano está dentro de la repetición (se toca en cada
  estrofa). En la segunda va aparte, una sola vez, antes de las cuatro estrofas, y el final tiene casillas de 1.ª y 2.ª.
- **Piano:** cambia la escritura de los cc. 4–6 y 9–10: la primera versión reparte la mano derecha en voces
  independientes (trémolos más una línea que acompaña a la voz); la segunda la escribe en acordes que doblan esa línea.
- **Voz:** dos retoques: en el c. 7, do bemol pasa a do natural; y la última nota del verso (c. 8) baja a sol bemol
  en vez de quedarse en si bemol.

## Cuál es la definitiva y por qué

La segunda versión: es la que Schubert eligió publicar (op. 5 n.º 2, Cappi y Diabelli, 1821).

## Avisos

- Es una pieza muy corta (unos 10 compases por estrofa), justo en el límite inferior del encargo.
- Al ser voz y piano, para el evaluador del proyecto (cuerda y piano) la voz puede leerse como el instrumento solista.
