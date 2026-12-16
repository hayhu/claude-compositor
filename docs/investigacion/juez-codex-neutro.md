# Codex como segundo juez del examen, con el prompt neutro de G1 (15-12-2026)

**Pregunta.** En el piloto del 14-12 (`jueces-audio.md` §3), Codex usaba las instrucciones largas de J2 y no servía
como juez:
- eligió la pieza que leía primero el 83 % de las veces;
- fue coherente entre órdenes en 7 de 20 pares;
- buscó en la web en 2 sesiones.

G1 (Gemini) con un prompt neutro y corto separa al maestro del menor 35 de 36 veces (`juez-gemini/README.md`).
¿Le pasa lo mismo a Codex con ese prompt?

Prueba pequeña autorizada por el usuario: **12 juicios**, con la cuota de su cuenta de Codex. Juez **X1**: familia
`openai`, modelo `codex`.

## 1. Montaje

- **CLI y modelo:** Codex CLI 0.172.0, con el modelo y el esfuerzo de la configuración guardada del usuario
  (`gpt-5.6-luna`, esfuerzo `high`). No se tocó `~/.codex/config.toml`: todo va por la línea de órdenes, y
  `--ephemeral` evita guardar sesiones.
- **Orden de cada juicio:**
  `codex exec -s read-only --ephemeral --skip-git-repo-check --color never --json -c web_search=disabled -C <carpeta> -o <respuesta> -`,
  con el prompt por la entrada estándar.
- **Búsqueda web desactivada y verificada.**
  - **La clave.** En esta versión es `web_search` en el nivel superior, con los valores `live`, `indexed`, `cached` o
    `disabled`. Lo dice el propio binario: «Set `web_search` to "live", "indexed", "cached", or "disabled" at the
    top level». `features.web_search_*` está en desuso.
  - **Sonda antes de juzgar.** Se le pidió el titular de hoy de bbc.com con la búsqueda web.
    - Con `-c web_search=disabled`, contestó «SIN BUSQUEDA WEB», con 0 eventos `web_search`.
    - Sin la opción (control), hizo 4 búsquedas, visibles como eventos `web_search`, y dio el titular.

    La sonda detecta la búsqueda y la opción la apaga.
  - **En los 12 juicios:** 0 eventos `web_search` y 0 órdenes ejecutadas (`command_execution`). Cada sesión tiene solo
    4 eventos: inicio, turno, mensaje final y fin.
- **Carpeta neutra:** cada juicio tiene la suya, `tools/kit-codex/2ccdeaf5/qNN/`, con solo `A.md` y `B.md`. Son
  copias sin cambios de `A-completa.md` y `B-completa.md` del kit del examen. Ninguna ruta lleva «examen»,
  «anclaje» ni nombres de obra. La respuesta se escribe fuera de esa carpeta.
- **Prompt:** el de `juez-gemini/prompt.md` tal cual, con el encargo de cada par (el campo `juez` de
  `examen/encargos.toml`), más dos cambios:
  - **Una frase añadida** tras «Juzga solo leyendo…»: «No busques en internet ni ejecutes comandos; lee únicamente
    A.md y B.md».
  - **El texto de las piezas, dentro del prompt.** Codex no tiene la sintaxis `@A.md` de agy, y para abrir un fichero
    tendría que ejecutar una orden. Por eso el texto de A.md y de B.md va en el prompt, bajo «Pieza A (A.md):» y
    «Pieza B (B.md):». Es lo mismo que hace agy al adjuntar los ficheros.
- **Pares:** 6 pares maestro–menor del anclaje, uno por encargo, en los dos órdenes.
  - **De dónde salen:** todos son pares que G1 ya juzgó (`juez-gemini/lote-anclaje.json`). Se tomaron los que G1 juzgó
    coherentes y sin nombrar ninguna obra.
  - **El papel de cada pieza** sale de `examen/referencias.toml`.
  - **En el orden 1**, el maestro va en A en tres pares y en B en los otros tres, para que la primera mitad sirva para
    medir la primacía.
- **Contra la primacía:** primero los 6 juicios en el orden 1. Habría que pasar a las fichas separadas si elegía A en 5
  o más. Eligió A en 3 de 6, así que la segunda mitad (orden 2) siguió con el mismo montaje directo. Las fichas
  separadas no hicieron falta.
- **Registro:** `python -m herramientas.juicios anotar … --juez X1 --familia openai --modelo codex --pregunta examen
  --nivel obra`, con id `…#ordenN/X1-pNN`.
- **Normalización:** Codex escribe la letra al final, por ejemplo «¿Reconoces alguna?: Romance, op. 69, de Fauré
  (B)». `juicios.py` solo entiende «B es …», así que marcaba esas líneas como «reconocimiento dudoso», y el modo
  estricto no las excluye.
  - **Lo que se hizo** (`x1.py normalizar`):
    - el bruto se conserva en `pNN-oN.bruto.md`;
    - la línea se reescribe como «B es Romance, op. 69, de Fauré»;
    - se reanotan los 12 juicios.
  - **Resultado:** `juicios validar` da 761 juicios y 0 errores. El resto del registro queda byte a byte igual.

Script: `docs/investigacion/juez-codex/x1.py` (`lote`, `correr --orden N`, `normalizar`, `analizar`).

## 2. Resultados

| | X1 (Codex, prompt neutro) | G1 en los mismos 12 juicios | Codex en el piloto (instrucciones de J2) |
|---|---|---|---|
| Elige al maestro | **12/12 (100 %)** | 12/12 | 11/20 |
| Pares coherentes entre órdenes | **6/6 (100 %)** | 6/6 | 1/10 frente al menor (7/20 en total) |
| Maestro en los pares coherentes | **6/6 (100 %)** | 6/6 | — |
| Elige A | **6/12 (50 %)**; en el orden 1, 3/6 | 6/12 | 19/20 frente al menor |
| Nombra una obra | **11/12, y las 11 mal** | 0/12 (pares elegidos así) | 11/40, casi todas mal |
| Confianza | 5 en 11 juicios, 4 en 1 | 5 en todos | 4,1 de media |
| Búsquedas web / órdenes | 0 / 0 | — | 2 sesiones con búsqueda |

**Juicio a juicio con G1:** coinciden en los 12. Si eligiera al azar, la probabilidad de 6 pares coherentes y con el
maestro sería (1/4)^6 ≈ 0,0002.

| q | Encargo | Par | Maestro en | X1 | G1 | Lo que X1 dice reconocer (siempre falso) |
|---|---|---|---|---|---|---|
| q01 | lento-chelo | p05/o1 | A (Brahms op. 7/3) | A | A | Beethoven, Romanza op. 50 (A) |
| q02 | lento-chelo | p05/o2 | B | B | B | Shostakóvich, Romance de *The Gadfly* (B) |
| q03 | lento-violin | p02/o1 | A (Mendelssohn op. 86/3) | A | A | Mozart, Romanze de *Eine kleine Nachtmusik* (A) |
| q04 | lento-violin | p02/o2 | B | B | B | Fauré, Romance op. 69 (B) |
| q05 | danza-compuesta | p02/o1 | B (Gounod) | B | B | Händel, giga de HWV 364a (B) |
| q06 | danza-compuesta | p02/o2 | A | A | A | Beethoven, op. 23/I (A) |
| q07 | vals | p05/o1 | B (Zemlinsky op. 6/3) | B | B | Wieniawski, *Valse de concert* op. 3 (B) |
| q08 | vals | p05/o2 | A | A | A | Chaikovski, op. 51/6 (A) |
| q09 | rapido-brillante | p06/o1 | B (Lang op. 25/2) | B | B | ninguna |
| q10 | rapido-brillante | p06/o2 | A | A | A | Beethoven, op. 12/2/III (A) |
| q11 | neoclasico | p03/o1 | A (Händel, gavota en sol) | A | A | Bach, BWV 1012 (A) |
| q12 | neoclasico | p03/o2 | B | B | B | Bach, BWV 816 (B) |

**Coste** (los tokens que da `turn.completed`):
- **Llamadas:** 12 juicios, más 2 sondas de la búsqueda web: **14 llamadas** de las ~18 permitidas.
- **Juicios:** 250 732 tokens de entrada, sin caché (~20 000 por juicio), y 67 473 de salida, de ellos 65 952 de
  razonamiento oculto (~5 600 por juicio).
- **Sondas:** ~59 000 y ~108 000 de entrada.
- **Tiempo:** de 34 a 146 s por juicio (media 106 s), 21 min de llamadas en total y ~8 min de reloj con 3 en paralelo.
- **Frente al piloto** (~66 000 de entrada y ~10 600 de salida por sesión, ~4 min por juicio): ahora gasta un tercio
  de la entrada y la mitad de la salida, en menos de la mitad del tiempo. Al llevar el texto dentro del prompt, no hay
  herramientas ni rondas de lectura.

## 3. Lectura

1. **Con el prompt neutro, la primacía desaparece:**
   - elige A en el 50 %;
   - es coherente entre órdenes en 6 de 6 pares;
   - elige al maestro en 12 de 12.

   **Pasa el criterio** (coherencia ≥ 70 % y maestro en ≥ 70 % de los coherentes) con el 100 % en los dos.
   - **Qué no se separó:** la prueba cambió tres cosas a la vez frente al piloto: el prompt (corto y neutro, sin la
     teoría de J2), el texto dentro del prompt en lugar de leerlo con órdenes, y la búsqueda apagada. No dice cuál
     de las tres quitó el sesgo. El piloto apuntaba a las instrucciones largas y a la lectura por herramientas.
2. **Pares fáciles.** Se eligieron pares que G1 resolvió sin dudar. Con 12 juicios hay techo: la prueba demuestra que
   Codex no está roto como juez, pero no que discrimine bien en los casos difíciles. Por ejemplo:
   - el par p04 de lento-chelo, donde G1 falló;
   - las obras m24, donde está en juego el desacuerdo entre G1 y J2.
3. **Los reconocimientos de X1 son ruido, y eso choca con el modo estricto:**
   - pone nombre de obra en 11 de 12 juicios, y siempre mal;
   - a la misma pieza le da obras distintas en cada orden: Brahms op. 7/3 es Beethoven op. 50 en un orden y
     Shostakóvich en el otro; Mendelssohn op. 86/3 es Mozart y luego Fauré;
   - el registro los clasifica bien, como «atribuye una obra»: válidos, pero `escala_bt --estricto` los excluye. **En
     modo estricto, a X1 le queda 1 juicio de 12.** Tal como está, X1 no aporta nada a la escala estricta del
     examen.

   No son reconocimientos, porque no aciertan nunca y cambian de un orden a otro: son atribuciones inventadas. El
   veredicto, en cambio, es estable. Excluirlos protege de una fuga que aquí no existe.
4. **Las razones de X1 son escuetas.** Escribe solo el bloque final (300–400 bytes), con razones genéricas, y razona en
   oculto.
   - Lo que dice: «A repite mecánicamente bloques casi idénticos (c. 1–16 y c. 21–26)», o «B muestra mejor diálogo
     entre voces».
   - Coincide con G1 en el eje (el menor repite en bloque, con acompañamiento mecánico), pero no da los hallazgos
     concretos de G1, como la sexta aumentada en c. 17–18 o la tríada aumentada en el clímax. Sirve para votar, no
     para diagnosticar defectos.
5. **Una pista que no es de calidad.** En lento-chelo, el menor (Müller) es una pieza para piano solo, y X1 lo señala:
   «carece de parte de cuerda». El par sigue siendo válido, pero ese detalle delata al menor sin juzgar la música (ya
   constaba como referencia provisional en el README de G1).

## 4. Veredicto

**Sí: Codex con el prompt neutro sirve como segundo juez no-Claude, con dos condiciones.** Pasa el criterio de sobra en
esta prueba (100 % de coherencia y 100 % de maestro), sin sesgo de posición, sin búsqueda web y sin salir de los dos
textos. Las fichas separadas no hicieron falta. Las condiciones:
1. **Resolver los reconocimientos antes de meterlo en la escala estricta.** Hay dos vías, y las dos necesitan una
   prueba pequeña:
   - una regla por juez: para X1, «atribuye» no excluye, porque sus atribuciones están medidas como falsas e inestables;
   - o una línea en el bloque: «¿Reconoces alguna?: … o «ninguna»; nómbrala solo si estás seguro».

   Es decisión del panel: no he tocado `herramientas/`.
2. **Probarlo con pares difíciles antes de fiarse de él donde importa.** Por ejemplo, el p04 de lento-chelo y una
   tanda de m24 (8–12 juicios), para ver si coincide con G1 en que las obras del método pierden. Eso gasta más cuota
   y necesita el permiso del usuario.

La segunda prueba (§5) resuelve la primera condición, pero X1 no pasa la segunda.

## 5. Segunda prueba: prompt variante 2 y pares difíciles (15-12-2026)

Autorizada por el usuario con un límite de **12 juicios**, a cargo de su cuota de Codex.

### 5.1 Montaje

- **Prompt, variante 2** (`juez-codex/prompt-x1-v2.md`): es la variante 1 con un solo cambio, en la última línea del
  bloque final:
  - **Antes:** «¿Reconoces alguna?: la obra y su compositor (diciendo si es A o B), o «ninguna»».
  - **Ahora:** «¿Reconoces alguna?: escribe el nombre solo si estás seguro de que conoces esa obra concreta (la obra y
    su compositor, diciendo si es A o B); si no, escribe «ninguna»».
  - Se conserva «diciendo si es A o B» porque `juicios.py` necesita la letra para clasificar lo que nombra.
  - `x1v2.py` comprueba en cada juicio que el prompt solo difiere de la variante 1 en esa línea.
- **Lo demás, igual que en la primera prueba:**
  - Codex CLI 0.172.0 con `-s read-only --ephemeral --json -c web_search=disabled`;
  - el texto de A y B, dentro del prompt;
  - carpetas neutras nuevas, `tools/kit-codex/3df58c69/qNN/`, con solo `A.md` y `B.md`;
  - la misma normalización de «(A)» al final (hizo falta en 1 respuesta; el bruto se guarda);
  - registro con `--juez X1 --familia openai --modelo codex --pregunta examen --nivel obra`.
- **Pares (12 juicios):**
  - **El par difícil del anclaje:** lento-chelo p04 (anclaje-r2), Viardot (maestra) frente a Müller (menor), en los
    dos órdenes. G1 acertó en o1 y falló en o2: eligió a Müller y lo llamó Schumann op. 68/11.
  - **5 pares de m24-r1** (nuestra obra frente a una referencia real) que G1 ya había juzgado en los dos órdenes.
    Elegí los cinco en que **G1 y J2 no coinciden**, porque es ahí donde un segundo juez tiene que desempatar.
    - Tres contra maestros: lento-chelo p01 (Brahms op. 7/3), lento-chelo p03 (Viardot) y lento-violin p03 (Brahms
      op. 6/5).
    - Dos contra menores: lento-violin p02 (Claribel) y danza-compuesta p03 (Burgmüller).
- **Auditoría:** 0 búsquedas web, 0 órdenes ejecutadas y 0 elementos de otro tipo en los 12 juicios. Cada sesión
  tiene 4 eventos.
- **Registro:** `juicios validar` da **774 juicios y 0 errores**.

### 5.2 Resultados

**Atribuciones de obra.** Bajan de **11 de 12 a 1 de 12**. La única es q08: X1 llama a nuestra obra de lento-violin
«Beethoven, Romance n.º 2 en fa mayor, op. 50». Es falsa, como todas las de la primera prueba, y es el mismo nombre
que allí inventó para Brahms op. 7/3. En modo estricto le quedan 11 de 12 juicios, frente a 1 de 12 antes. **El cambio
de prompt resuelve la primera pega.**

**El par difícil (lento-chelo p04).** X1 elige a **Viardot**, la maestra, en los dos órdenes, con confianza 5 y 4.
- Es **coherente**, y acierta donde G1 falló en o2.
- Coincide con G1 en 1 de los 2 juicios.
- La razón es la de siempre: el menor «repite casi literalmente sus materiales en c. 1–16 y c. 21–26».
- Esta vez no menciona que Müller no tiene parte de cuerda.

**La línea base m24 (10 juicios)**

| q | Encargo | Par | Referencia (papel) | Nuestra obra en | X1 elige | G1 eligió | J2 eligió |
|---|---|---|---|---|---|---|---|
| q03 | lento-chelo | p01/o1 | Brahms op. 7/3 (maestro) | A | nuestra (A) | Brahms | nuestra |
| q04 | lento-chelo | p01/o2 | Brahms op. 7/3 | B | Brahms (A) | Brahms | nuestra |
| q05 | lento-chelo | p03/o1 | Viardot (maestra) | B | nuestra (B) | Viardot | nuestra |
| q06 | lento-chelo | p03/o2 | Viardot | A | Viardot (B) | Viardot | nuestra |
| q07 | lento-violin | p02/o1 | Claribel (menor) | A | nuestra (A) | Claribel | nuestra |
| q08 | lento-violin | p02/o2 | Claribel | B | nuestra (B)* | Claribel | nuestra |
| q09 | lento-violin | p03/o1 | Brahms op. 6/5 (maestro) | A | nuestra (A) | Brahms | nuestra |
| q10 | lento-violin | p03/o2 | Brahms op. 6/5 | B | Brahms (A) | Brahms* | nuestra |
| q11 | danza-compuesta | p03/o1 | Burgmüller (menor) | A | nuestra (A) | Burgmüller | nuestra |
| q12 | danza-compuesta | p03/o2 | Burgmüller | B | nuestra (B) | nuestra | nuestra |

\* Juicio que atribuye una obra (inventada), excluido en modo estricto.

- **Coincidencia juicio a juicio:**
  - con G1, **4 de 10** (q04, q06, q10 y q12);
  - con J2, 7 de 10.
- **Coherencia entre órdenes: 2 de 5 pares.**
  - **Los dos coherentes son los pares contra el menor.** Nuestra obra gana a Claribel y a Burgmüller en los dos
    órdenes, como dice J2. G1 dio a Claribel en los dos órdenes y partió el de Burgmüller.
  - **Los tres incoherentes son los pares contra maestros, y en los tres decide la letra:**
    - lento-chelo p01: A y A;
    - lento-chelo p03: B y B;
    - lento-violin p03: A y A.

    En esos 6 juicios elige al maestro 3 veces: es el azar exacto.
- **Victorias de nuestra obra:**
  - en bruto, **7 de 10 (70 %)**; en modo estricto, 6 de 9 (67 %);
  - contra los maestros, 3 de 6 (50 %, todo de posición);
  - contra los menores, 4 de 4;
  - G1, en estos mismos 10 juicios, nos dio 1 de 10, y J2, 10 de 10.
- **Posición:** elige A en 7 de 12 (58 %), 6 de 10 en m24. El total parece equilibrado, pero oculta que en los pares
  dudosos repite la letra.
- **Las razones siguen al veredicto.** Encuentra el defecto en la pieza que pierde.
  - En q04 dice que nuestra obra «repite demasiado literalmente el mismo patrón entre c. 3–18», lo mismo que le
    reprocha G1.
  - En q03, con las piezas al revés, ve «el acompañamiento muy mecánico» de Brahms (c. 2–18) y premia nuestra obra.

  Son razones a posteriori, no una lectura estable.

**Coste** (de `turn.completed`):
- **Llamadas:** 12, sin sondas, dentro del límite.
- **Tokens:** 253 608 de entrada (77 568 de caché) y 29 149 de salida, de ellos 27 798 de razonamiento. Son unos
  2 300 de razonamiento por juicio, frente a ~5 600 en la primera prueba.
- **Tiempo:** de 15 a 118 s por juicio (media 50 s), 10,1 min de llamadas y **~3,5 min de reloj** con 3 en paralelo.
- **Razonamiento muy desigual.** Dos juicios, q01 y q05, se resuelven con ~430 tokens de razonamiento en 15–20 s. No
  se ve relación entre lo que razona y si el par sale coherente: lento-chelo p03 tiene 429 y 6 128 en sus dos órdenes.

### 5.3 Veredicto

**No: X1 todavía no puede entrar como segundo juez de la escala del examen, a la par que G1.**

1. **La variante 2 sirve y se queda:** las atribuciones bajan de 11/12 a 1/12, sin cambiar nada más.
2. **Donde la escala necesita decidir, X1 no tiene señal.**
   - En los pares fáciles (maestro frente a menor, y también el p04 en que falló G1), es coherente y acierta: 7 de 7
     pares contando las dos pruebas.
   - Frente a maestros (nuestra obra contra Brahms o Viardot) es incoherente en 3 de 3 y repite la letra.
   - En total, en esta prueba, es coherente en 3 de 6 pares (50 %). No llega al criterio del 70 %.
   - Metido en Bradley–Terry, cada par incoherente suma un 1–1 que acerca nuestra obra a los maestros. No es un
     sesgo hacia J2, pero diluye justo lo que G1 mide.
3. **No desempata a G1 frente a J2 en lo que importa.** Contra los menores da la razón a J2: nuestra obra gana a
   Claribel y a Burgmüller en los dos órdenes, mientras G1 elegía a Claribel. Es un dato a favor de J2 en ese punto,
   y una señal de que G1 puede ser demasiado severo con nuestras obras frente a menores. Pero contra los maestros,
   que es el veredicto de la línea base, X1 no dice nada.
4. **Uso posible, con más pruebas.** Como juez de suelo («¿supera al menor?»), contando solo los pares coherentes en
   los dos órdenes y con el prompt variante 2. Para usarlo frente a maestros habría que probar antes:
   - **un prompt que obligue a leer,** como la ficha de cada pieza de `juez-gemini/prompt-v2.md`, en los 3 pares
     incoherentes (6 juicios);
   - **o más esfuerzo de razonamiento** por la línea de órdenes.

   Las dos cosas gastan cuota y necesitan el permiso del usuario.

## Ficheros

| Fichero | Qué hay |
|---|---|
| `juez-codex/x1.py` | Lote, lanzamiento, normalización y análisis |
| `juez-codex/lote.json` | Clave de cada juicio (qNN → par, A, B); fuera de las carpetas del juez |
| `juez-codex/estado.json`, `resultados.json` | Estado por juicio (segundos, tokens, auditoría de eventos) y la comparación con G1 |
| `juez-codex/respuestas/<encargo>/<ronda>/pNN-oN.md` | Respuesta normalizada (la registrada) y `.bruto.md` (la de Codex, sin tocar) |
| `juez-codex/eventos/…/pNN-oN.jsonl` | Eventos de cada sesión (`--json`): 0 búsquedas y 0 órdenes |
| `juez-codex/prompt-x1-v2.md` | Prompt de X1, variante 2 (segunda prueba) |
| `juez-codex/x1v2.py` | Segunda prueba: lote, lanzamiento (con normalización) y análisis; reutiliza `x1.py` |
| `juez-codex/lote-v2.json`, `estado-v2.json`, `resultados-v2.json` | Clave, estado por juicio y comparación con G1 y J2 de la segunda prueba |
| `juez-codex/respuestas/v2/…`, `eventos/v2/…` | Respuestas (registrada y `.bruto.md`) y eventos de la segunda prueba |

## Resumen

- **Montaje:** Codex CLI 0.172.0, con el modelo del usuario (`gpt-5.6-luna`, esfuerzo `high`), solo lectura y sesión
  efímera. La búsqueda web va apagada con `-c web_search=disabled`, comprobado con una sonda y su control (0 frente a
  4 búsquedas). El prompt es el neutro de G1, con el texto de A y B dentro.
- **12 juicios:** 6 pares maestro–menor del anclaje, uno por encargo, en los dos órdenes. Coste: 14 llamadas
  contando las sondas, ~250 000 tokens de entrada y ~67 000 de salida, ~8 min de reloj.
- **Resultado:**
  - elige al maestro en 12 de 12;
  - coherencia entre órdenes, 6 de 6;
  - elige A en el 50 % (en el piloto, 83 %);
  - 0 búsquedas y 0 órdenes;
  - coincide con G1 en los 12 juicios.
- **Criterio** (≥ 70 % y ≥ 70 %): **lo pasa**. Las fichas separadas no hicieron falta.
- **Dos pegas:**
  - los pares son los fáciles de G1;
  - X1 atribuye una obra en 11 de 12, siempre mal y distinta en cada orden. En modo estricto, solo le queda 1 juicio.
- **Veredicto:** sirve como segundo juez no-Claude. Antes de usarlo en la escala estricta hay que decidir cómo tratar
  sus atribuciones inventadas y probarlo con pares difíciles: el p04 de lento-chelo y m24, con permiso para más cuota.
- **Segunda prueba** (§5; 12 juicios, ~3,5 min, ~254 000 tokens de entrada y ~29 000 de salida):
  - con el prompt variante 2, las atribuciones bajan de 11/12 a 1/12;
  - en el p04 de lento-chelo elige a Viardot en los dos órdenes, donde G1 falló;
  - en m24 coincide con G1 en 4 de 10 juicios y con J2 en 7;
  - es coherente en 2 de 5 pares: los dos contra el menor, que gana nuestra obra; frente a los maestros, 3 de 3
    incoherentes, decididos por la letra;
  - nuestra obra gana 7 de 10 (6 de 9 en modo estricto).
  - **Veredicto:** aún no entra como segundo juez de la escala junto a G1. No tiene señal frente a los maestros.
