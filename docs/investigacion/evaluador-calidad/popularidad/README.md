# Popularidad relativa dentro de una misma grabación (Spotify)

`reproducciones.json`: reproducciones que muestra Spotify en la página pública de cada pista, leídas el
16-12-2026, para las 104 piezas de la lista de popularidad (y, cuando era fácil, el resto de la colección
en el mismo álbum, con `en_corpus = false`). 916 registros, 45 álbumes.

## Método

- Fuente: `open.spotify.com/intl-es`, sin sesión (no salió banner de cookies). La página del álbum no
  muestra cifras sin sesión; la de cada pista, sí (`data-testid="playcount"`). Se abrió cada pista del
  álbum en el navegador y se leyó la cifra; WebFetch no sirve (la página se pinta con JavaScript).
- Por cada colección, uno o, casi siempre, dos o tres álbumes que la contienen entera (o la mayor parte)
  en una sola grabación. Las cifras solo se comparan **dentro del mismo álbum**.
- Cada pista se identificó por opus y número en su título (no por el orden del álbum). Campos:
  `coleccion`, `id` (de la lista, o `null`), `titulo_pista`, `interprete`, `album_url`, `pista_url`,
  `reproducciones`, `en_corpus`, `fecha`; y, si hace falta, `clave_pieza` (pieza fuera de la lista),
  `nota` y `cifra_compartida`.

## Trampas

- **Cifras compartidas.** Spotify enlaza pistas de álbumes distintos y les da la misma cifra exacta. Si la
  misma pieza tiene la misma cifra en dos álbumes, se marca `cifra_compartida: true` y no cuenta como
  propia: Preludio op. 28/7 (26 412 132 en Pollini, Argerich, Pogorelich y Sokolov), op. 28/6 (Pollini y
  Argerich), Mazurca op. 33/1 (Rubinstein y Ashkenazy), Vals de Brahms op. 39/9 y Grieg op. 71/7.
- **Cifras ocultas.** Spotify no muestra la cifra por debajo de unas 1000 reproducciones; esas pistas
  quedan en `null`. Por eso se descartaron los álbumes recientes con cifras casi todas ocultas: Grieg
  completo de Feltsman (2026; solo se guardó op. 12), Burgmüller de Waldemar Moes y Grieg op. 73 de
  Claudio Colombo.
- **Saltos raros.** Algunas pistas tienen cifras de otra escala que el resto del álbum, seguramente por
  listas de reproducción o enlaces que no se pueden detectar. Ejemplos: Hough, valses op. 69/1 y op. 70/2
  (3,5 millones frente a unos 15 000); Kinderszenen n.º 1 (34 a 37 millones en Argerich y Horowitz);
  Argerich, Kinderszenen n.º 3 (7591) frente a 0,8 a 9,7 millones en las demás piezas del ciclo. La cifra mide también listas y apodos,
  no solo el gusto por la música. Conviene usar rangos o medianas entre álbumes, no una cifra suelta.
- **Numeraciones.** Op. 68: la lista llama «Matrosenlied» al n.º 36, pero el n.º 36 es «Lied italienischer
  Marinari» (el n.º 37 es «Matrosenlied»). La fuente del corpus es *Chant de marins italiens*, así que se
  asignó el n.º 36. El op. 39 de Chaikovski tiene dos ordenaciones: Shkoda sigue una y Pletnev y Osetinskaya
  otra. Los números 1, 5 y 16 coinciden en las dos; en las demás piezas, el número es el del álbum.
  El Grieg op. 73 no es una de las *Piezas líricas*, sino *Stimmungen*: va en su propia colección.
  Szokolay rotula op. 67/3 como «Op. 62: III»; se asignó a op. 67/3.

## Álbumes por colección

| Colección | Álbumes (intérprete) |
|---|---|
| Kinderszenen op. 15 | Argerich (DG 1984), Horowitz (1962), Weissenberg |
| Álbum para la juventud op. 68 | Weissenberg, Feltsman |
| Preludios op. 28 | Pollini, Argerich, Pogorelich, Sokolov |
| Nocturnos (Chopin) | Pires, Lisiecki, Rubinstein (Sony Classical Originals) |
| Mazurcas (Chopin) | Rubinstein (las 51), Ashkenazy (solo op. 6 y op. 33), Urasin (op. 6 y op. 33) |
| Valses (Chopin) | Rubinstein, Hough |
| Impromptus (Chopin), Fantasía-impromptu | Rubinstein (8 Polonesas - 4 Impromptus) |
| Estudios op. 10 (Chopin) | Pollini, Ashkenazy (1975) |
| Impromptus D 899 y D 935 | Zimerman, Perahia |
| Las estaciones op. 37a | Pletnev, Kolesnikov, Shkoda, Osetinskaya |
| Álbum para la juventud op. 39 | Shkoda, Pletnev, Osetinskaya |
| Canciones sin palabras | Barenboim, Szokolay |
| Piezas líricas (Grieg) | Austbø (integral, sin op. 73), Gieseking, Andsnes, Feltsman (solo op. 12) |
| Stimmungen op. 73 (Grieg) | Jeschko (n.º 3, 4 y 7) |
| Sonatas op. 49 (Beethoven) | Barenboim, Levit |
| Sonatas K 331 y K 545 (Mozart) | Schiff, Uchida |
| Sonata Hob. XVI:27 (Haydn) | Derzhavina, Buchbinder |
| Valses op. 39 (Brahms) | Kovacevich, Lechner |
| Seis piezas op. 118 (Brahms) | Kovacevich, Lupu |
| 25 estudios op. 100 (Burgmüller) | Petersson, Kwon, Aizawa |

Las URL de cada álbum y de cada pista están en el JSON.

## Qué faltó

- **Sin cifra propia:** `chopin-op28-7`. En los cuatro álbumes, la cifra es la misma, compartida.
- **Con un solo álbum:**
  - `chopin-op33-1`: solo Urasin; en Rubinstein y Ashkenazy la cifra es compartida;
  - `chopin-op66`: solo Rubinstein;
  - `grieg-op73-7`: solo Jeschko, con tres piezas de op. 73;
  - `schumann-op68-8`: solo Feltsman; la página de Weissenberg no muestra cifra.
- 103 de las 104 piezas tienen al menos una cifra propia; 99 tienen dos álbumes o más.
- No se guardaron: Gilels (Grieg; no tiene ninguna pieza de la lista), el resto del álbum de Ashkenazy
  (mazurcas) ni las piezas de otras obras de cada álbum (op. 19 de Chaikovski, Kreisleriana, etc.).

`lista.tsv`: las 104 piezas pedidas (id, título, compositor). `convertir.py`: el paso de las tablas por álbum (scratchpad del agente, no guardadas) a `reproducciones.json`.

## Conjunto de reserva

`reproducciones-reserva.json`: las mismas cifras para las 100 piezas de `lista-reserva.tsv` (movimientos de obras
de varios movimientos y piezas de colección), leídas el 16-12-2026 con el mismo método. 310 registros, 51 álbumes.
`reserva-crudo.tsv` guarda las lecturas en bruto por álbum (también las de los álbumes descartados) y
`convertir_reserva.py` las pasa al JSON: identifica cada pista por obra y movimiento, descarta álbumes, añade notas y
marca `cifra_compartida` y los saltos raros. Además de los campos de `reproducciones.json`, los movimientos que no
están en la lista llevan `clave_pieza` (por ejemplo, el II de op. 2/1 o la Corrente de BWV 1004), con `en_corpus = false`.

| Obra | Álbumes (intérprete) |
|---|---|
| Piezas románticas op. 75 (Dvořák) | Kremer y Maisenberg, Capuçon y Buniatishvili, Ženatý y Kubálek |
| Sonata para violonchelo op. 69 (Beethoven) | Rostropovich y Richter, Du Pré y Barenboim, Maisky y Argerich |
| Sonatas op. 2/1, op. 10/2 y op. 79 (Beethoven) | Barenboim, Levit, Kempff (integrales) |
| Cuarteto op. 18/4 (Beethoven) | Jerusalem, Alban Berg (integral de 1979), Emerson (integral) |
| Sonata para violín K 379 (Mozart) | Pires y Dumay, Kagan y Richter, Perlman y Barenboim |
| Cuarteto con piano K 478 (Mozart) | Fauré Quartett, Zacharias y los Zimmermann, Ax, Stern, Laredo y Ma |
| Cuartetos K 387 y K 421 (Mozart) | Emerson, Hagen, Quartetto Italiano |
| Sonata BWV 1017 (Bach) | Faust y Bezuidenhout, Laredo y Gould, Schayegh y Halubek |
| Suite para violonchelo n.º 1 BWV 1007 (Bach) | Rostropovich, Queyras, Ma (1983) |
| Partitas BWV 1004 y BWV 1006 (Bach) | Hahn, Faust, Perlman |
| Suites francesas BWV 816 y BWV 817 (Bach) | Perahia, Schiff, Gould |
| Sonatas HWV 361 y HWV 370 (Händel) | Kurosaki y Christie, Manze y Egarr, Minasi (las dos); Nishizaki (solo HWV 370); Standage y Pinnock (solo HWV 361) |
| Cuartetos op. 76/2 y op. 76/3 (Haydn) | Takács, Alban Berg, Quatuor Mosaïques |
| Sonata Hob. XVI:28 (Haydn) | Derzhavina, Buchbinder, Bavouzet |
| Sonatina op. 36/1 (Clementi) | Lang Lang (sencillo), Aletti, Chun-Young June |
| Sonatina op. 20/1 (Kuhlau) | Molnar, Jandó, The Piano Foundation, True y Snell |

Descartados por cifras ocultas: Accardo y Canino (K 379), Wallfisch y Nicholson y Frydén y Leonhardt (BWV 1017),
Alpenheim (Hob. XVI:28), Miroe (Clementi), Kiyoko Tanaka (Kuhlau) y Colombo (Dussek op. 46).

**Qué faltó.**
- **Czerny op. 840** (10 piezas): no hay ninguna grabación en Spotify (ni por álbum ni por pista).
- **Dussek op. 46** (7 piezas): solo la grabación de Claudio Colombo (2022), con 11 de 12 cifras ocultas. Descartada.
- El resto, **83 de las 100 piezas, tiene cifra propia**: 80 en tres álbumes o más y 3 en dos (`beethoven-op69-3`,
  porque Maisky separa Adagio y Allegro vivace en dos pistas; `haydn-op76-3-1`, compartida en Alban Berg;
  `haydn-op76-3-2`, porque Alban Berg pone el tema y cada variación en su pista).

**Cosas que conviene saber al usarlo.**
- **Pistas que juntan dos piezas de la lista.** En K 379, el Adagio y el Allegro van en una sola pista en los tres
  álbumes: la misma cifra va a `mozart-k379-adagio` y a `mozart-k379-allegro` (no hay cifras separadas). Lo mismo
  pasa con los Menuets I y II de BWV 1007 en Queyras y Ma. Lo dice la `nota`.
- **Pistas partidas.** Maisky (op. 69: III y IV) y Alban Berg (op. 76/3: II en cinco pistas) llevan
  `clave_pieza` con sufijo (`beethoven-op69-3a`, `haydn-op76-3-2a`…) e `id` nulo.
- **Metadatos erróneos.** En Barenboim, las tres pistas de op. 10/2 llevan los nombres de los movimientos de
  op. 10/1; por el número de sonata y la duración son op. 10/2. Lang Lang rotula el I de op. 36/1 como «Spiritoso».
- **Reediciones.** Spotify suma las escuchas de todas las ediciones de una misma grabación: los cuatro movimientos de
  Maisky, los de Ma, los de Hahn, los de Ax y compañía y los de Capuçon tienen exactamente la misma cifra en otros
  álbumes de los mismos intérpretes. Eso no es la trampa de la cifra compartida (no son grabaciones distintas) y
  no se marca. Sí se marca el I del «Emperador» de Alban Berg: la misma cifra (7 211 115) aparece en su álbum de 1974,
  cuyo II tiene otra cifra.
- **Saltos raros** (más de 5 veces la mediana de las demás pistas de la obra en ese álbum; van en la `nota`):
  el Preludio de BWV 1007 de Ma (421 millones frente a unos 19), el Andante de K 478 de Ax y compañía (28 millones
  frente a 0,3), el I de op. 75 de Capuçon (6,2 millones frente a 0,16), la Chacona de Perlman, el Preludio de
  BWV 1006 de Hahn, el Adagio de op. 69 de Maisky, el II de op. 2/1 de Levit y el II de op. 36/1 de Lang Lang, entre
  otros. Como en el conjunto principal, conviene usar rangos o medianas entre álbumes.
- Las páginas de álbum con muchas pistas no se pintan enteras si el panel del navegador está oculto; se leyeron con
  una ventana emulada alta o, en Buchbinder, Alpenheim y Bavouzet (Hob. XVI:28), buscando las pistas por su título.
