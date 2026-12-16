# Calibración por carácter (15-12-2026)

Sale de la evaluación del **Nocturno de las dos orillas** (`obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`), la
primera obra lenta con el método 2.2. Varios avisos del analizador, calibrados sobre todo con música rápida o con 19
obras lentas, saltaban **contra el propio modelo**: el *Gondellied* op. 30 n.º 6 de Mendelssohn daba rejilla de bajo
en el 83 % de los compases, 33 seguidos, y bajo saltarín.

| Fichero | Qué es |
|---|---|
| `herramientas/calibrar_caracter.py` | Pasa **el analizador entero** por los 168 maestros de `repertorio/corpus.toml` (sin la cuerda sola), como una obra sin plan, y da la tasa de cada aviso por carácter y por familia de textura |
| `docs/investigacion/calibracion-caracter-tablas.md` | Las tablas, con los umbrales nuevos: tasas, controles, medidas, voz interior, rearmonización y los avisos de cada maestro lento |
| `herramientas/analisis_voz_interior.py` | El aviso nuevo `[piano sin voz interior]` |
| `herramientas/analisis_global.py` | `familia(a)` y `casilla(a, carácter)`: lento, **lento-canto** o rápido |
| `herramientas/validar_plan.py` | El clímax según el carácter del plan (método 2.3) |
| `herramientas/interpretar.py` | La stretta solo con una indicación explícita |

## Cómo se mide

- **Maestros**: 75 lentos y 93 rápidos (rápido: ♩ ≥ 100 con el `tempo_negra` de la ficha).
- **La melodía y el bajo**, los de la ficha. **El estilo**, el del compositor. **El carácter de la obra** (`obra.caracter`),
  el `tipo` de la ficha.
- **Familia de textura**, por el tipo:
  - **canto**: nocturno, barcarola, canción sin palabras, romanza, siciliana, coral, pieza lírica, intermezzo,
    zarabanda, loure, dumka. Son 15 lentos y 7 rápidos;
  - **danza**: minueto, rondó, giga, scherzo, marcha, mazurca, vals, tarantela… Son 6 lentos y 35 rápidos;
  - **otra**: sonata, preludio, impromptu, variaciones, sin tipo.
- **En nuestras obras**, la familia sale de `obra.caracter`: nocturno, barcarola, canción, romanza, siciliana, coral,
  lírica, intermezzo, berceuse, elegía, arioso, lamento… (`analisis_global.FAMILIA_CANTO`).
- **Regla de la recalibración**, la de `calibracion-bajo.md`:
  - el umbral es el P90 de los maestros de la casilla;
  - el P95, si con el P90 el aviso salta en más del 10 %.

```powershell
python -I herramientas/calibrar_caracter.py --rehacer --md docs/investigacion/calibracion-caracter-tablas.md   # ~4 min, 6 procesos
```

## 1. Qué avisos saltaban en los maestros lentos

Antes del cambio, saltaban en más del 15 % de los maestros lentos:

| Aviso | Lentos | Lentos · canto | Rápidos | Qué se hace |
|---|---:|---:|---:|---|
| `[bajo]` rejilla: el mismo ritmo 12 compases seguidos | 25 % | **47 %** | 40 % | Umbral por casilla |
| `[bajo]` rejilla: el ritmo más común en > 45 % de los compases | 21 % | 40 % | 19 % | Umbral por casilla |
| `[línea larga]` | 20 % | 40 % | 16 % | Umbral por casilla. El de antes salía de 19 lentas y 9 rápidas |
| `[regreso]` (calco del bajo bajo otra melodía) | 17 % | 20 % | 15 % | Umbral por carácter |
| `[reexposición nueva]` | **35 %** | **67 %** | 15 % | Umbral por casilla. Antes, uno solo para todo carácter |
| `[paralelas]` | 81 % | 53 % | 91 % | Fuera del encargo: ver «Pendiente» |
| `[ritmo]` (poca variedad rítmica) | 40 % | 20 % | 42 % | Fuera del encargo: ver «Pendiente» |
| `[melodía]` (culminante no único) | 32 % | 7 % | 31 % | Fuera del encargo: ver «Pendiente» |

Otros dos avisos no pasaban del 15 % en lento, pero se recalibraron con la misma casilla:
- `[acompañamiento]`: 9 % de los lentos y **23 % de los rápidos**;
- `[bajo saltarín]`: 27 % de la familia canto lenta, y salta en el propio *Gondellied*.

**Lo que no depende del carácter.** La banda del bajo, la gramática y la forma ya estaban calibradas por carácter, y
quedan entre el 1 y el 12 % de los lentos. Salvo el saltarín en la familia canto, no se tocan.

## 2. Umbrales nuevos

| Aviso (medida) | Antes | Lento | Lento · canto | Rápido |
|---|---|---:|---:|---:|
| `[acompañamiento]`: la misma figura, compases seguidos (≥) | 12 | 12 | 18 (P95) | 18 (P90) |
| `[bajo]`: el mismo ritmo, compases seguidos (≥) | 12 | 18 (P90) | **34 (tope)** | 28 (P90) |
| `[bajo]`: % de compases con el ritmo de bajo más común (>) | 45 % | 85 % (P90) | 92 % (P90) | 70 % (P90) |
| `[regreso]`: % de compases con el bajo calcado (>) | 10 % | 12 % (P90) | 12 % | 13 % (P90) |
| `[línea larga]`: % de frases «compás a compás» (>) | 25 % · 50 % | 38 % (P90) | 80 % (P95) | 65 % (P90) |
| `[reexposición nueva]`: % de compases nuevos al 60–80 % (>) | 25 % | 49 % (P90) | 61 % (P95) | 32 % (P90) |
| `[bajo saltarín]`: `iv_otro` (>) | 0,23 · 0,25 | 0,23 | 0,29 (P95) | 0,25 |

Dónde está cada umbral en el código:
- `analisis_oficio.UMBRALES_CARACTER`;
- `analisis_global.UMBRALES` y `CANTO_LENTO`;
- `analisis_economia.REEXPO_NUEVA`;
- `analisis_bajo.UMBRALES["lento-canto"]`.

**Por qué un tope en la rejilla de la familia canto.** En el nocturno y la barcarola, la figura del bajo es el género:
- la mediana de los 15 maestros es de 11 compases seguidos con el mismo ritmo de bajo: el umbral viejo de 12 compases
  avisaba a la mitad;
- el P90 (30) y el P95 (31) dejan fuera al propio andamio, el op. 30 n.º 6, que llega a 33;
- con 15 piezas, esos percentiles son la 2.ª y la 1.ª más alta;
- por eso el umbral queda como **tope**, por encima del máximo de la familia. Es la misma lógica con la que nació
  `UMBRAL_FIGURA` («es un tope, no un rasgo que nos distinga»).

El defecto de textura que sí separa al maestro lo mide ahora `[piano sin voz interior]` (§4).

### Tasas después

| Aviso | Lentos | Lentos · canto | Rápidos |
|---|---:|---:|---:|
| `[bajo]` rejilla seguida | 7 % | 0 % | 11 % |
| `[bajo]` rejilla común | 4 % | 7 % | 10 % |
| `[acompañamiento]` | 8 % | 7 % | 10 % |
| `[línea larga]` | 8 % | 7 % | 10 % |
| `[regreso]` | 9 % | 7 % | 9 % |
| `[reexposición nueva]` | 7 % | 7 % | 10 % |
| `[bajo saltarín]` | 1 % | 7 % | 6 % |
| `[piano sin voz interior]` (nuevo) | 3 % | 0 % | 2 % |

**Los controles**, que ya no dan avisos de bajo ni de acompañamiento:

| Control | Antes | Después |
|---|---|---|
| Mendelssohn op. 30 n.º 6 (el andamio) | bajo saltarín, rejilla común, rejilla seguida, regreso, cadencia de fórmula | solo cadencia de fórmula |
| Mendelssohn op. 19 n.º 6 | rejilla común y seguida, línea larga, reexposición nueva, diatonismo plano, forma de catálogo, regreso literal, ritmo | diatonismo plano, forma de catálogo, regreso literal, ritmo |
| Schumann op. 28 n.º 2 | línea larga, reexposición nueva, registro | registro (la melodía del tenor, en el pentagrama del medio) |

Quedan dos casillas pequeñas, que no bastan para fijar umbral; se miden con su carácter:
- **danza lenta** (n = 6): rejilla seguida 50 %, `[acompañamiento]` 33 %. Es el minueto y la *Ungarische Melodie*: un
  pie de danza en tempo lento;
- **canto rápido** (n = 7).

## 3. `[repetición rearmonizada]` a su escala

`references/escalas.md` dice que el aviso mira la **repetición inmediata dentro del tema** (escala de frase) y no los
regresos internos, donde la regla 9 pide cambiar una capa. El código contaba cualquier compás con la misma melodía que
otro anterior, a cualquier distancia: en el Nocturno metía A′ (c. 42–48, que repite c. 3–9) y la coda.

**Cambios** (`analisis_bajo.repeticiones` y `medir`):
- **Cada repetición lleva su escala:**
  - «frase», si hay un compás anterior con la misma melodía a **un período o menos**. El período son 2 frases de 8
    unidades estructurales (`periodo_compases`): 8 compases en 4/4 y 2/2, 16 en 3/4, 2/4 y 6/8 con pulso de negra con
    puntillo;
  - «regreso», si la fuente más cercana está más lejos.
- **La clase** (igual, misma armonía, rearmonizada) se sigue midiendo frente a todas las fuentes: volver a la armonía
  del original lejano no es rearmonizar.
- **Separar por compases.** Un compás con una `[[licencias]]` cuya regla o justificación diga «regreso» o «regla 9»
  cuenta como regreso, compás a compás. Así se separa un regreso de un consecuente sin tapar el aviso entero. Es lo que
  pedía `escalas.md`: «hay que separar los compases».
- **Solo cuentan para el aviso las de escala «frase».** Los regresos salen en una fila nueva de la tabla «Bajo como
  línea», con sus compases. El texto del aviso dice cómo declararlos.

**En los maestros**, el P90 de pasajes rearmonizados queda así:

| Carácter | Todas las repeticiones | Solo la repetición inmediata |
|---|---:|---:|
| Lento | 0,40 | 0,40 |
| Rápido | 0,32 | 0,23 |

El umbral sigue en 0,50 («la mayoría»).

**En el Nocturno:**
- c. 42–44, 46–48, 55 y 57–58 pasan a regresos, y c. 50 también, por su licencia;
- quedan **6 de 9 pasajes** (67 %): c. 21–22 y 29–36, que son secuencias de la TR y de B; c. 51–53, el consecuente de A′
  frente a c. 43–45; y c. 60;
- el aviso sigue, ahora en la escala que le toca. Si c. 51–53 son el clímax como regreso, se declaran uno a uno.

**Límite.** Una secuencia tonal transportada se lee como melodía repetida con otra armonía (c. 21–22, 34–36).

## 4. Aviso nuevo: `[piano sin voz interior]`

**La lección del Nocturno:**
- la m.d. callaba o rellenaba en 39 de 64 compases;
- Schumann le ganaba con «el tenor y el bajo en un dúo».

**Qué mide** (`analisis_voz_interior.medir`), compás a compás, mientras suena la melodía. En cuerda y piano, solo
cuando la lleva la cuerda.
- **El acompañamiento**: lo que toca el piano menos la melodía y menos el bajo. El bajo es, en cada pulso, la nota más
  grave que ataca el pentagrama del bajo, con sus 8.as en el mismo ataque.
- **La voz interior**: en cada pentagrama del piano, la nota más aguda de cada ataque del acompañamiento.
- **Un paso propio**: un movimiento por grado (1–2 semitonos) que llega en el compás, sin un silencio de más de un
  pulso, y que no va en paralelo con la melodía. En ese instante la melodía no ataca, o ataca en otra dirección.
- **El compás tiene línea propia** con 2 pasos propios o más.
- **Lo que no cuenta**: el silencio, los acordes repetidos (como mucho un paso al cambiar de acorde), el arpegio de la
  barcarola o el Alberti (saltos), y las 3.as o 6.as que doblan la melodía en su ritmo.

**Lo que da el corpus**: la fracción de compases con línea propia, en piezas de 16 compases medidos o más.

| Carácter | Textura | n | P10 | Mediana | P90 |
|---|---|---:|---:|---:|---:|
| Lento | cuerda y piano | 13 | **0,27** | 0,54 | 0,71 |
| Lento | piano solo | 41 | 0,00 | 0,11 | 0,34 |
| Rápido | cuerda y piano | 18 | **0,16** | 0,45 | 0,74 |
| Rápido | piano solo | 59 | 0,00 | 0,11 | 0,26 |

- **El umbral es el P10 del dúo** (`UMBRALES`): **0,27 en lo lento y 0,16 en lo rápido**.
- **En piano solo el P10 es 0 y no se avisa.** El pianista que canta lleva la melodía y la figura, sin voz interior: el
  *Gondellied* da 0,08 y el op. 19 n.º 6, 0,02.
  - La excepción es Schumann op. 28 n.º 2, con 0,54: es justo la textura que el juez le premió.
- **Qué dúos lentos quedan por debajo**: Dvořák op. 75 n.º 2 (0,21) y Händel HWV 370/1 (0,26).
- **Ninguno de los nuestros llega a la mediana del maestro:**

| Obra | Carácter | Línea propia | ¿Avisa? |
|---|---|---:|---|
| Lamento del camino alto | lento | 0,00 | sí |
| Primera luz | lento | 0,02 | sí |
| Romanza en vela | lento | 0,03 | sí |
| Humoresque | lento (♩ = 66) | 0,09 | sí |
| **Nocturno de las dos orillas** | lento | **0,10** | sí |
| Arioso en re | lento | 0,14 (el arreglo de Franko del mismo Bach, 0,40) | sí |
| Romanza en sol | lento | 0,18 | sí |
| Largo en do | lento | 0,42 | no (12 compases: no llega al mínimo) |
| Scherzo del reloj | rápido | 0,05 | sí |
| Vals v4 · Vals | rápido | 0,04 · 0,19 | sí · no |
| Rondó brillante | rápido | 0,10 | sí |
| Csárdás | rápido | 0,12 | sí |
| Tarantela | rápido | 0,14 | sí |

Es la medida que más separa nuestras obras del maestro de todas las de H9: la mediana del dúo lento es 0,54, y las
nuestras están entre 0,00 y 0,18.

**Límites:**
- los dúos rápidos del corpus son sonatas (Beethoven, Mozart, Bach, Händel). No hay ningún vals ni ninguna danza de
  cuerda y piano, y en un vals el P10 podría ser más bajo;
- el Rieding op. 35 (0,05), el único menor de la casilla, queda por debajo, como nuestras obras rápidas.

**Pruebas** (`test_analizar.probar_voz_interior`):
- `voz-interior.ly`, un alto por grados mientras el violín se queda: 100 %, no avisa;
- `repeticion-rearmonizada.ly`, con la m.d. en redondas: 0 %, avisa en c. 1–16.

## 5. El clímax en `validar_plan.py`, según el carácter

**Qué hace el validador**:
- lee el carácter del plan con `plan_lento`: el `tempo` en `unidad_tempo`, pasado a negras (< 100 es lento) o, sin
  tempo, el `caracter`;
- **en lo lento** (método 2.3), avisa fuera de dos rangos:
  - en B, 40–60 %;
  - en el regreso del tema, hasta el 85 %, si la última sección es una coda de al menos el 10 % de la obra;
- **en lo rápido**, sigue como estaba: avisa fuera del 55–80 % (orientativo, 60–75 %).
- El Nocturno (clímax al 81 %, coda del 16 %) valida sin aviso.

**Lo que dan mis datos.** Comprobación aparte, con el índice de tensión del analizador (dinámica, densidad y registro)
en los maestros con `tempo_negra`. Es un índice tosco: toma el primer máximo, y las repeticiones están desplegadas.

| Carácter | n | Mediana | P25–P75 | < 40 % | 40–60 % | 60–75 % | 75–85 % | > 85 % |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Lento | 79 | 0,58 | 0,37–0,76 | 22 | 21 | 16 | 4 | 16 |
| Rápido | 103 | 0,50 | 0,20–0,72 | 40 | 28 | 12 | 4 | 19 |

- **En lo lento** no contradice los rangos del método: la mediana es 0,58 (el corpus lento, 0,52) y hay una cola tardía.
- **En lo rápido**, este índice no sostiene el 60–75 % (mediana 0,50). Es demasiado tosco para cambiar el rango:
  - la cima de registro y dinámica de una sonata cae a menudo en la exposición;
  - las repeticiones desplegadas adelantan el primer máximo.

  Queda como pregunta para una medida del clímax de verdad.

## 6. El perfil «stretta» del intérprete (`interpretar.py`)

**Antes**, «più mosso» activaba la stretta. Le quitaba el rubato al B del Nocturno: variabilidad del 1,3 %.

**Ahora** (`es_stretta`, `mosso_en_lento`, `MOSSO_LENTO`):
- **la stretta solo se activa con una indicación explícita**: «stretta»; «accel.» en la última sección; o «presto» o
  «più presto» en la coda (la última sección, o la que se llama coda);
- **«più mosso», «animato» o «più fluido» en una obra lenta** dejan el perfil cantabile, con su rubato. Si la partitura
  no escribe ya el tempo más rápido, el intérprete lo sube un 6 %, como si estuviera escrito: no se devuelve al
  normalizar el rubato.
  - Lenta es la obra cuyo carácter es lírico o cuyo tempo base va a menos de 80 pulsos.
- **En lo rápido**, «più mosso» fuera del final ya no es stretta: cae en danza.
  - Efecto en la Csárdás: la oleada II («Più mosso») y la III («accelerando», que no es la última sección) dejan de ser
    stretta y pierden el techo de +15 %.
  - El Rondó («stretta» en la coda) y la Tarantela (id «Stretta») no cambian.

**Prueba** (`test_interpretar.prueba_mosso_lento`):
- nueve casos de perfil;
- un nocturno con B «poco più mosso» sin tempo escrito: B va más deprisa que A y conserva una variabilidad de al menos
  el 2 %.

## 7. Antes y después en cuatro obras (`analizar.py --plan`)

| Obra | Avisos antes | Después | Qué cambia |
|---|---:|---:|---|
| Nocturno de las dos orillas | 28 | 24 | **Se van** `[bajo]` ×4 (rejilla común 90 % y seguida 20, 12 y 23 compases) y `[línea larga]`. **Quedan** `[acompañamiento]` (20 compases; el tope de la familia es 18: Chopin op. 27 n.º 2) y `[repetición rearmonizada]` (6 de 9, ya sin los regresos). **Entra** `[piano sin voz interior]` (10 %; P10 27 %) |
| Vals del último baile v4 | 15 | 16 | Entra `[piano sin voz interior]` (4 %; P10 rápido 16 %) |
| Rondó brillante | 5 | 6 | Entra `[piano sin voz interior]` (10 %) |
| Tarantela en mi | 6 | 7 | Entra `[piano sin voz interior]` (14 %) |

En ninguna de las cuatro cambia nada más: los umbrales nuevos de lo rápido solo suben, y ninguna daba esos avisos.

## Pendiente

- **Tres avisos de H5** saltan en más del 15 % de los maestros, lentos y rápidos por igual. Recalibrarlos por carácter
  no los arregla:
  - `[paralelas]`, 81–91 %: los doblajes de 8.ª de la escritura pianística;
  - `[ritmo]` (molde rítmico), 40–42 %: ya estaba anotado como pendiente en `calibracion-bajo.md`;
  - `[melodía]` (culminante no único), 31–32 %: el maestro repite la nota más aguda.

  Piden revisar la medida, no el umbral.
- **`calibracion-h9.md` y `calibracion-bajo.md`** citan los umbrales viejos de la rejilla, la línea larga y la
  rearmonización. Este informe los sustituye.
- **El tope de la rejilla en la familia canto lo fija el propio andamio**, el op. 30 n.º 6. Si entran más barcarolas en
  el corpus, hay que pasarlo a un percentil.
