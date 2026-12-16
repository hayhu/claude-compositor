# Estado de las referencias del examen y prueba de humo

**El compositor no lee este fichero** (está en `claves/`, como las claves de los kits): nombra las referencias.
Se sacó del README el 15-12-2026, después de que un compositor de la línea base m24 leyera la tabla en el README.

## Estado de las referencias (antes, README §3)

**Estado** (`estado = listo | reserva | retirada | no-disponible`; 15-12-2026): **las seis listas tienen 3 maestros y
1 menor** que J2 no reconoce (24 listas, 7 de reserva, 5 retiradas, 18 no disponibles). Las que faltaban se trajeron con
`repertorio/corpus/examen_refs.py` (Mutopia y OpenScore Lieder, CC0; MusicXML → `musicxml2ly`; lista en
`repertorio/corpus/examen-lista.toml`) a su propio manifiesto, `repertorio/corpus-examen.toml`, que no lee ninguna
calibración: 19 Lieder poco conocidos (la voz, como cuerda) y la Gavotte en sol de Händel. Los cortes, de 30 a 48 c.,
terminan en un cierre de frase y saltan, si hace falta, repeticiones desplegadas o interludios del piano (tramos).

| Encargo | Maestros | Menor |
|---|---|---|
| lento-chelo | Viardot, *Lamento*; Brahms op. 7/3; Schubert D 772 | Müller, Siciliano |
| vals | Zemlinsky op. 6/1 y op. 6/3; Brahms op. 48/1 | Streabbog, *Les étoiles d'or* n.º 1 |
| rapido-brillante | Beethoven op. 69, III; J. Lang op. 25/2; Beethoven op. 52/4 | Vanhal op. 42/1 |
| danza-compuesta | Händel HWV 361, IV; R. Schumann op. 127/5; Gounod, *Venise* | Burgmüller op. 100/9 |
| lento-violin | Mendelssohn op. 86/3; Beethoven op. 52/3; Brahms op. 6/5 | Claribel, *Strangers Yet* |
| neoclasico | Bach BWV 817, Gavotte; Händel, Gavotte en sol; Poldowski, *Dans une musette* | Czerny op. 840/8 |

No están en Mutopia ni en OpenScore (no-disponible): los valses de Chopin, Grieg op. 12/2, Schubert D 365, Mozart K. 301
y K. 304, Beethoven op. 12/1, Schubert D 384, Prokófiev op. 12/2 y op. 32/3, Ravel, Heller op. 85/2, Seitz, Bohm y
Gurlitt. El neoclásico se queda sin gavota del s. XX: dos barrocas y una musette pastiche (Poldowski).

**Anclaje (15-12-2026)**: 47 juicios de J2, casi todos en un solo orden (el segundo, solo donde hacía falta para la
regla). Retiradas por reconocimiento: Chopin op. 9/1 (7 de 8) y op. 72/1 (5 de 8), Field (3 de 10), la Giga de la
Partita BWV 1004 (1 de 3, nombrada) y la Gavotte BWV 816 (1 de 3, nombrada). Beethoven op. 69 y la Gavotte BWV 817,
nombradas solo por el compositor una vez, se quedan: con el segundo orden, 1 de 6. Con tan pocos juicios la escala aún
no ordena: el menor queda abajo en cuatro encargos, pero en el vals Brahms op. 48/1 pierde sus 3 juicios (también con
Streabbog) y en el lento de violín Beethoven op. 52/3 queda por debajo de Claribel. Lo dirán las primeras rondas de obra.

**El reconocimiento es el primer filtro, más que la instrumentación** (§6): J2 reconoció el Nocturno op. 9/1 de Chopin en
7 de 8 juicios y el op. 72/1 en 5 de 8, y esos juicios se descartan. **Criterio nuevo: una referencia que J2 nombra bien
en más de 1 de cada 4 juicios del anclaje se sustituye.** Hay que preferir piezas poco conocidas de maestros (Lieder
de Schubert, Brahms, Fanny Hensel o Clara Schumann; sonatas de Mozart que no sean las célebres) a las piezas famosas.


## Prueba de humo (15-12-2026)

Encargo `lento-chelo`, con el **Nocturno de las dos orillas v2** (método 2.3) recortado a 42 c. (c. 1–18 y 42–65: A1
y A′ con la coda), transportado de fa♯ menor a re menor, como obra provisional (`version = "humo"`, no cuenta en la
regla). Referencias listas, provisionales (piano solo): Chopin op. 72/1 y op. 9/1 (c. 1–18) y Field H. 37 (maestros),
A. E. Müller, Siciliano (menor).

- **Tubería de punta a punta: funciona.** Anclaje (6 pares × 2 = 12 juicios), ronda 1 (4 pares × 2 = 8) y una ronda
  adaptativa (1 par × 2), 22 subagentes J2 nuevos. Los kits pasan la búsqueda de ceguera (ni nombres, ni rutas, ni
  plan). `recoger` lleva los 22 al registro, que valida; `informe` da la escala.
- **Lo que dicen los juicios** (válidos y descartados, para ver la tendencia): la obra pierde los 8 juicios frente a
  los tres maestros (1 válido en modo estricto) y empata 1–1 con el menor. En el anclaje, los maestros ganan al menor 6 de 6. Lo que
  nombran los jueces contra el Nocturno: el tema de ocho compases que vuelve cuatro veces casi literal sobre el mismo
  arpegio, una sola célula rítmica, y el bajo que solo es línea en el pasaje cromático (c. 14–18) y en la cima. Lo
  que le reconocen: el plan (pedal de dominante, la napolitana en ff, la coda en mayor). Coincide con el 0–2 del
  Nocturno v2 frente a Schumann op. 28/2.
- **Escala (modo estricto, 3 juicios válidos de 22):** la obra, −0,69 frente a los maestros (IC −3,33 a +1,95); el menor,
  −1,57. **Nada se decide**: con 3 juicios válidos, el intervalo cubre 5 logits.
- **El hallazgo: el reconocimiento se come dos tercios de los juicios.** 15 de 22 juicios se descartan porque J2 nombra
  bien la referencia: Chopin op. 9/1, 7 de 8 (queda fuera de la escala); op. 72/1, 5 de 8; Field, 3 de 10; Müller,
  0 de 8. Otros 4 juicios son válidos solo en modo laxo (atribuyen un nombre falso: Chaikovski op. 39/16 al
  Nocturno, Chopin op. 27/2 a Field). Por eso el criterio del §3: las referencias del examen tienen que ser piezas
  que J2 no reconozca, y eso se comprueba en el anclaje antes de juzgar ninguna obra.
- **Lo que falta para el examen de verdad:** traer las referencias por traer (sobre todo las de cuerda o voz con
  piano), fijar los cortes de las 8 del corpus, sustituir las de Chopin del lento, el estilo neoclásico y componer la
  línea base (`m23`, el método vigente) en los seis encargos.

