# El ancla del tema: cada candidato, frente a temas reales del mismo carácter

Fecha: 15-12-2026. Rama `h9`. Origen: cuarta revisión de [vision-de-conjunto.md](vision-de-conjunto.md) (§3.1)
y la evaluación del Vals del último baile (`obras/2026-12-15-vals-del-ultimo-baile/evaluacion.md`, punto 1).
Juicios, kits y clave en [ancla-tema/](ancla-tema/); montaje, en `ancla-tema/montar_ancla.py`.

## 1. El problema

En F5, los candidatos de tema solo se comparaban entre sí. En el Vals, los tres (A, B y C) salieron de la misma
mano y con la misma fórmula: el giro sobre la dominante y el salto de 6.ª a la blanca. J2 eligió A, que ganó a B en
los dos órdenes. Al final, la obra perdió 0 a 2 con un vals real (Brahms, op. 39 n.º 10), y los jueces dijeron lo
mismo que la crítica: «el tema es una fórmula transportada». **Elegir el mejor de tres hermanos no dice si alguno
vale.** Hace falta un punto fijo fuera de la familia.

## 2. Diseño

**Qué se compara.** Cada candidato, frente a 2–3 temas reales del mismo carácter, con J2 a ciegas en los dos
órdenes y un subagente nuevo por juicio.

**Cómo se eligen los temas reales**, en el corpus (`repertorio/corpus.toml` y `corpus-pedagogico.toml`):
1. **El mismo carácter.** El mismo `tipo` o el más cercano (para un vals: vals, mazurca, ländler), el mismo compás
   y el mismo modo, y un tempo a ±25 %.
2. **Fuera de la prueba apartada** (`docs/investigacion/evaluador-banda/datos/particion.json`). No vale ninguna
   pieza de `prueba` ni de `fuga_de_compositor`, ni ninguna de los `compositores_enteros` (Brahms, Grieg,
   Beethoven, Kuhlau, Dussek, Behr, Laub, Pleyel y Rieding). El criterio usa la lista solo para excluir.
3. **Que el juez no la reconozca:**
   - no el andamio de F1, porque el candidato bebe de él;
   - ninguna de `repertorio/temas/temas.toml`, que son los temas célebres;
   - ninguna de los ejemplos que lee J2;
   - ninguna que un juez ya haya reconocido en un juicio anterior.

**Fragmentos comparables:**
- los 16 compases del tema (el período), sin la prueba de potencial;
- el tema real, transportado a la tonalidad del candidato, en un registro parecido;
- sin título ni metrónomo, del mismo texto sin `--plan`.

Encargo al juez: «juzga el tema (la melodía con su bajo y su armonía) y la música que promete, no la riqueza del
acompañamiento». Un candidato de F5 lleva el acompañamiento mínimo; el real, el suyo.

**Validez.** Se descarta el juicio en el que el juez **nombra una obra concreta** para cualquiera de las dos
piezas, acierte o no. Atribuir solo un estilo («suena a mazurca de Chopin») no descarta el juicio. El porqué está
en el §4: cuando el juez creyó que una pieza era una obra célebre, la eligió en los 3 casos.

**Decisión.**
- Un candidato **pierde con un real** si el real gana todos los juicios válidos del par, y hay al menos uno.
- Si pierde con todos los reales, **no se elige** aunque gane a sus hermanos: se escriben otros.

## 3. La prueba con el Vals

**Temas reales.** El corpus tiene solo tres valses fuera de la lista de célebres:
- Chopin, op. 64 n.º 1, que es el andamio del Vals;
- Chopin, op. 69 n.º 2, que dos jueces ya reconocieron (`juicios-j2/final-v1/frente-chopin-op69-2/`);
- Brahms, op. 39 n.º 15, que está en la prueba apartada.

Quedan dos danzas en 3/4 y en menor:
- **Chopin, Mazurca op. 6 n.º 1** (fa♯ menor, ♩ 132), transportada una 4.ª aumentada arriba;
- **Chopin, Mazurca op. 33 n.º 1** (sol♯ menor, ♩ 112), transportada una 4.ª disminuida arriba.

**Kits.**
- Los temas: `vals-tema-a`, `vals-tema-b` y `vals-tema-c` (c. 1–16), y el A1 de la obra final (c. 5–20).
- 8 pares con el número al azar, cada uno en los dos órdenes: 16 juicios con las instrucciones de J2
  (`docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`).
- La búsqueda de etiquetas (plan, secciones, títulos, tempo) salió vacía.

| Tema | Frente a op. 6/1 (orden 1 · orden 2) | Frente a op. 33/1 (orden 1 · orden 2) | Juicios válidos ganados |
|---|---|---|---|
| A (el elegido) | real (4) · ~~A (3)~~: lo toma por el Valse sentimentale op. 51 n.º 6 de Chaikovski | ~~A (3)~~ · ~~A (4)~~: los dos lo toman por el Vals de *Mascarada* de Jachaturián | **0 de 1** |
| B | real (4) · real (4) | real (3) · real (4) | **0 de 4** |
| C | real (4) · ~~real (5)~~: toma la mazurca por el Vals op. 64 n.º 2 | ~~real (4)~~: toma la mazurca por la op. 6/1 · real (4) | **0 de 2** |
| Final (A1 de la v2) | ~~real (4)~~: reconoce la op. 6/1 · real (4) | real (4) · real (3) | **0 de 3** |

Entre paréntesis, la confianza. Tachado, el juicio descartado por nombrar una obra.

**Resultado.**
- **Los reales ganan los 10 juicios válidos**, con confianza 3–4.
- Con una regla laxa, que solo descarta el reconocimiento acertado, quedan 15 juicios: los reales ganan 12 y A gana
  3. Esos 3 son justo los juicios en que el juez creyó que A era una obra célebre.

## 4. Qué habría decidido el ancla

1. **Ningún candidato pasa.** A, B y C pierden con los dos reales. Con el ancla, F5 no habría elegido A: habría
   pedido otros candidatos. El método 2.1 eligió A porque ganó a B. **El ancla da otra decisión.**
2. **El parecido con *Mascarada* habría salido en F5.** En la obra salió en F6, con un solo juez. Aquí, con el tema
   real al lado, dos jueces de dos lo dicen solos. Y los dos eligieron A por eso. Es la razón de descartar también
   el juicio con una atribución equivocada: el juez que cree estar ante una obra célebre la elige.
3. **El tema final también pierde** (0 de 3), aunque en F6 se le quitó el parecido. La revisión cambió las notas
   del salto, no la fórmula. El ancla, en 16 compases, da el mismo veredicto que J2 frente a Brahms con la obra
   entera, y mucho antes.
4. **Las razones de los jueces nombran el «nombre» del tema.**
   - Contra los nuestros:
     - el mismo molde de dos compases (giro y salto de 6.ª a la blanca), secuenciado tres veces;
     - un bajo que da la fundamental, un acorde por compás;
     - el consecuente copia seis compases;
     - el piano rellena cada nota larga con la misma escala.
   - A favor de los reales:
     - debajo de la célula que insiste, una capa avanza hacia una meta (el bajo o la voz interior cromática de los
       c. 5–8 de la op. 6/1, y el bajo do–do♭–si♭ hacia el relativo de la op. 33/1);
     - la cima se guarda y se insiste tres veces;
     - la repetición se desvía por debajo.

   Es la regla 9 del método **dentro del tema**. El tema real ya es una identidad con una capa que se mueve; el
   nuestro es una fórmula sobre fundamentales.

## 5. Límites

- **Solo dos reales, del mismo compositor y del mismo tipo** (mazurca, no vals). Al corpus le faltan valses poco
  célebres fuera de la prueba. Para la próxima danza en 3/4 conviene traer de Mutopia 3–4 (Schubert, Chaikovski
  op. 39, Chopin op. 34 y op. 70) y anotarlos en `corpus.toml`. Descargarlos requiere el permiso del usuario.
- **Falta un control positivo.** Ninguno de nuestros temas ha ganado a un real, y no sabemos si alguno podría. Si
  ningún tema propio pasa nunca, el ancla solo bloquea. Hay que pasar por el ancla el tema del Rondó o el de la
  Tarantela, los que más gustan al usuario. Mientras tanto, el método limita el bloqueo: dos tandas como mucho y,
  si no pasa ninguno, el que menos pierde, con un aviso.
- **La instrumentación delata.** Algunos jueces llaman a los nuestros «pieza pedagógica para violín» y a los reales
  «mazurca para piano». El encargo pide juzgar el tema, pero el oído del juez ve la plantilla.
- **Ver el §7**: control positivo, temas de cámara y montaje en igualdad.
- **El coste.** Con 3 candidatos y 2 reales son 12 juicios. Es caro, pero sale más barato que componer la obra
  entera sobre un tema que pierde.

## 6. Qué entra en el método (2.2)

Se implanta en `SKILL.md` (regla 10 y F5) y en `elegir-versiones.md` §8, con los criterios del §2. Detalle de la
integración: [integracion-metodo-2.md](integracion-metodo-2.md) §8.

## 7. Control y temas de cámara

Dos huecos del §5: no había control positivo, y los reales (mazurcas para piano) se delataban por la plantilla. Aquí
se traen temas reales de cámara y de danza, se igualan las dos piezas de cada par y se pasan por el ancla nuestros
temas buenos, uno flojo y reales contra reales.

### 7.1 Temas nuevos (Mutopia)

- **Manifiesto aparte**: `repertorio/corpus-anclas.toml`, que las calibraciones no leen. `corpus.toml` y
  `corpus-pedagogico.toml` no se han tocado.
  - Lista: `repertorio/corpus/anclas-lista.toml`.
  - Tubería: `repertorio/corpus/anclas.py`, que envuelve `tuberia.py` con otro estado, otro manifiesto y el grupo
    `anclas-`. Se lanza con `python -I -X utf8 repertorio/corpus/anclas.py todo`.
  - No vuelve a descargar ni a convertir las carpetas compartidas (`haydn-op76`).
- **Normas de la tubería**: revisión del Scheme, una carpeta por obra en `repertorio/fuentes/ancla-*` y `-I`.
  Licencias: dominio público y CC BY-SA 3.0 (Halvorsen). Todo está fuera de la prueba apartada (`particion.json`).
- **13 temas válidos**:
  - Haydn op. 76: n.º 1, 4, 5 y 6, minuetos, y el final del n.º 5;
  - Mozart: K. 428, minueto y final; K. 458, minueto y final; K. 464, minueto;
  - Halvorsen, *Halling*, para violín y piano;
  - Spagnoletti, *Countess of Farnham's Waltz*;
  - Pejačević, *Gondellied* op. 4.
- **Descartes**:
  - Donizetti, Cuarteto n.º 18: su `defs.ily` usa `ly:parser-include-string` y `ly:get-option`. Parece inofensivo,
    pero la regla descarta la obra.
  - Halvorsen, *Brurelåtten* y *Nøringen*: pentagrama anónimo de más, y *Brurelåtten* solo tiene 14 c.; no pasan
    `comprobar`.
- **Límite del origen**: Mutopia casi no tiene danzas románticas de cámara. Los anclas nuevos son sobre todo cuartetos
  clásicos.

### 7.2 Montaje en igualdad: `montar_ancla2.py`

`docs/investigacion/ancla-tema/montar_ancla2.py` sustituye a `montar_ancla.py`.
- **Comandos**:
  - `ver <tema>` enseña la melodía y el bajo por compás, para elegir el tramo;
  - `montar <experimento.toml> <destino>` monta los kits.
- **Las dos piezas se reducen a lo mismo, tres líneas**:
  - melodía: la línea superior de los pentagramas de melodía;
  - bajo: `linea_bajo`, con pedal, para que el «pa» del vals no cuente;
  - armonía: las clases de altura por pulso, sin repetir pulsos iguales.
  - `A.md` y `B.md` llevan solo la melodía y el bajo. Desaparecen el instrumento, la textura y la figuración del
    acompañamiento.
- **Iguales también** en el número de compases (tramos elegidos, sin las repeticiones escritas), en la tonalidad (el
  real se transporta al tono del nuestro por el camino más corto) y en el registro (melodía y bajo, cada uno por
  octavas, a la mediana del nuestro).
- **Sin etiquetas**: la cabecera solo dice el compás y el número de compases, y un `assert` lo comprueba.
- La clave (`clave.json`) y los encargos quedan fuera de `kits/`.
- Este experimento: `ancla-tema/control/experimento.toml`, con 20 pares y 40 kits.

### 7.3 El experimento

J2 en los dos órdenes, un subagente nuevo por juicio, con la regla de validez del §8.4 de `elegir-versiones.md`: se
descarta todo juicio que nombra una obra concreta, acierte o no.

| Grupo | Pruebas | Anclas (reales) |
|---|---|---|
| Danza 3/4 menor, 16 c. | Vals tema A (nuestro), H0 lb02 (negativo), Haydn op. 76/2 III (real) | Chopin op. 33/1, Pejačević *Gondellied* |
| Rondó 2/4 mayor, 16 c. | Rondó brillante (nuestro), Haydn Hob. XVI:27/III (real) | Mozart K. 428/IV, K. 458/IV |
| Minueto 3/4 mayor, 16 c. | Mozart K. 458/II (real) | Haydn op. 76/5 III, Mozart K. 464/II |
| Lento 4/4 mayor, 8 c. | Arioso en re (nuestro), Schumann op. 68/26 (real) | Händel HWV 361/1, Vivaldi RV 519 |
| 6/8 menor, 8 c. | Tarantela (nuestra), Schumann op. 68/8 *Wilder Reiter* (real) | Chaikovski op. 37a/8, Schumann op. 68/36 |

**Resultados.** «2–0» es el juicio de cada orden; × es un juicio descartado.

| Prueba | Frente al ancla 1 | Frente al ancla 2 | Ganados / válidos | Regla actual del §8 |
|---|---|---|---|---|
| **Rondó** (positivo) | K. 428/IV: gana 2–0 | K. 458/IV: gana 2–0 | **4/4** | pasa: gana a los dos |
| **Tarantela** (positivo) | Chaikovski: pierde 0–2 | op. 68/36: gana 2–0 | **2/4** | pasa: gana a uno |
| **Arioso** (positivo) | RV 519: 1–1, partido por el orden | HWV 361: × y pierde | **1/3** | pasa: empata uno |
| **Vals tema A** | op. 33/1: × × | *Gondellied*: × y gana | **1/1** | pasa, pero dos jueces lo toman por Chopin op. 64/2 |
| **H0 lb02** (negativo) | op. 33/1: × × | *Gondellied*: pierde 0–2 | **0/2** | pierde con todos los que tienen juicios válidos |
| Haydn Hob. XVI:27/III (real) | K. 458/IV: gana 2–0 | K. 428/IV: pierde 0–2 | 2/4 | pasa |
| Schumann op. 68/26 (real) | HWV 361: gana 2–0 | RV 519: 1–1 | 3/4 | pasa |
| Mozart K. 458/II (real) | K. 464/II: pierde 0–2 | op. 76/5: gana 1, × | 1/3 | pasa |
| Haydn op. 76/2 III (real) | op. 33/1: pierde 1, × | *Gondellied*: pierde 1, × | 0/2 | **bloqueado** |
| Schumann op. 68/8 (real) | op. 68/36: pierde 1, × | Chaikovski: pierde 0–2 | 0/3 | **bloqueado** |

Sin descartar nada, las cifras apenas cambian:
- el Vals tema A queda en 3/4: pierde una vez con la op. 33/1, le gana otra y gana dos veces al *Gondellied*;
- H0, en 0/4;
- Haydn op. 76/2, en 0/4;
- K. 458/II, en 1/4.

Las respuestas están en `ancla-tema/control/kits/pNN/oX/respuesta.md`.

**Validez y sesgos.**
- **9 de 40 juicios nombran una obra concreta.**
  - Ningún real se identifica bien: la reducción y el transporte anonimizan.
  - La op. 33/1 se toma por otra cosa 4 veces (otra mazurca de Chopin, Chaikovski op. 39, el *Valse sentimentale*).
    Hay que sustituirla, como pide el §8.4.
  - El *Gondellied* se toma por Shostakóvich, y Haydn op. 76/5 por Beethoven op. 22.
  - En dos de nuestros temas, el juez nombra **su modelo**: el Arioso, «el Arioso de BWV 156», que es su modelo
    declarado; el Vals tema A, «Chopin op. 64 n.º 2», dos veces. Es una señal de parecido (§8.4). La op. 64/2 no
    está en el corpus, y `no_copia.py` no puede comprobarlo.
  - **En 8 de los 9, el juez elige la pieza que cree reconocer.** Se repite lo que pasó con el Vals: la regla de
    descartar esos juicios es necesaria.
- **Sesgo de orden.**
  - A gana 23 de 40.
  - 15 de 20 pares son coherentes en los dos órdenes.
  - De los 5 partidos, 4 los gana A en los dos órdenes, y 3 son del grupo lento de 8 compases. Ahí, A gana 7 de 8:
    con 8 compases de lento barroco ornamentado, el juez no decide, y el orden manda.

### 7.4 Conclusiones

1. **Hay control positivo, y el ancla no es un detector de «real».**
   - Con las piezas igualadas, el Rondó gana a los dos finales de Mozart en los 4 juicios, y la Tarantela gana a
     Schumann op. 68/36 en los dos órdenes.
   - Los reales del lado de la prueba ganan 6 de 17 juicios válidos (35 %) frente a los anclas. Los anclas son
     piezas fuertes, a propósito.
   - Dos reales sencillos pierden todo: el minueto en canon de Haydn, cuyo canon a la octava se aplana en la
     reducción, y el *Wilder Reiter*, una pieza infantil.
   - Lo que el ancla mide es lo que dicen los jueces: una capa que avanza bajo una célula que insiste, la cima
     ganada y la repetición que se desvía. No mide la procedencia.
   - Los 10 de 10 del §3 venían, en buena parte, de comparar en desigualdad: el violín con piano contra las
     mazurcas de piano, y una pieza entera contra otra.
2. **Gradúa, con grano grueso.**
   - De más a menos, por juicios ganados:
     - el Rondó (1);
     - Schumann op. 68/26 (0,75);
     - la Tarantela y Hob. XVI:27 (0,5);
     - el Arioso y K. 458/II (0,33);
     - H0, el *Wilder Reiter* y el minueto en canon (0).
   - El orden es razonable: el control negativo queda abajo, con los reales más simples, y los temas que más gustan
     al usuario, arriba.
   - Con 4 juicios por tema, el grano es de 0,25, y un empate por orden pesa lo mismo que una victoria. Gradúa
     tramos, no décimas.
3. **Umbral.**
   - «**Pierde con todos**» bloquea bien: H0 y los dos reales más simples. Bloquear a un real infantil no es un
     error, porque el objetivo es el nivel de los anclas, no el de cualquier real. Debe seguir siendo el bloqueo.
   - «**Gana a uno en los dos órdenes**» es el pase claro: el Rondó, la Tarantela, Hob. XVI:27 y op. 68/26.
   - «**Empate en los dos órdenes**» (un par partido) no es una victoria. Casi siempre es el sesgo de A, como en el
     Arioso y en RV 519. Cuenta como medio punto y como pase con aviso.
4. **El Vals tema A no queda absuelto.** De sus 4 juicios, 3 se descartan, y dos de ellos lo toman por Chopin
   op. 64/2. Lo que gana puede ser el parecido. El §8.4 ya obliga a cambiarle el ritmo o el intervalo característico.

### 7.5 Propuesta para `elegir-versiones.md` §8 (no aplicada)

1. **Paso 1, reales.**
   - Añadir `repertorio/corpus-anclas.toml` como fuente, con las mismas exclusiones.
   - Quitar la op. 33/1 de los anclas: se ha tomado por otra obra en 4 juicios.
2. **Paso 2, montaje.**
   - Montar con `montar_ancla2.py` y no con `partitura_texto.py`: melodía, bajo y armonía; los mismos compases, el
     mismo tono, el mismo registro y sin etiquetas.
   - En los lentos, 16 compases, o 3 anclas: con 8 compases manda el orden.
3. **Paso 4, validez.** Un par que se queda sin juicios válidos se repite con otro real. No cuenta como «no pierde».
   Con la regla actual, H0 no habría perdido con la op. 33/1, porque se descartaron los dos juicios.
4. **Paso 5, decisión.**
   - **Puntuación**: juicios válidos ganados entre juicios válidos, con 2 anclas y 2 órdenes.
   - **Bloqueo**: 0, con al menos 3 válidos (pierde con todos).
   - **Pase**: gana un par en los dos órdenes.
   - **Pase con aviso**: solo empates por orden.
   - **Entre los que pasan**: elige primero por la puntuación frente a los reales. J2 entre hermanos desempata.
5. **Quitar el «Límite conocido»** y citar este §7: el Rondó y la Tarantela son el control positivo, y H0 el
   negativo.
