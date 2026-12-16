# Calibración de la forma (`analisis_forma.py`)

Dos avisos nuevos, sacados de la v3 del Vals del último baile y de sus dos críticas
(`obras/2026-12-15-vals-del-ultimo-baile/evaluacion-v3.md`, `critica-v3-1.md`, `critica-v3-2.md`):

1. **La forma es un catálogo**: 10 secciones en 2 minutos, y el tema entero solo dos veces.
2. **Un solo ritmo**: todo vive en blanca–negra, también la sección contrastante.

Se calibraron como la gramática local (`calibracion-gramatica.md`): el aviso se da solo fuera de la banda de los
maestros, y en ≤ 10–15 % de ellos.

- Código: `herramientas/analisis_forma.py`. Lo llama `analisis_oficio.comprobar` tras `analisis_gramatica`, en su
  propio try/except, y añade la tabla «Forma» al informe.
- Calibración: `python -I herramientas/calibrar_forma.py [--rehacer] [--md …]`. Caché en
  `salida/_calibracion-forma.json`.
- Tablas completas, pieza a pieza: [calibracion-forma-tablas.md](calibracion-forma-tablas.md).
- Pruebas: `herramientas/pruebas/forma-catalogo.ly`, `forma-un-ritmo.ly` y el control `forma-buena.ly` (con su
  `.toml`). El caso está en `test_analizar.probar_forma`.

## Corpus y grupos

| Grupo | n (≥ 24 c.) | Qué es |
|---|---:|---|
| Maestros | 174 (72 lentos, 102 rápidos) | `repertorio/corpus.toml` entero (corregido: repeticiones y *da capo* desplegados), también la cuerda sola |
| Maestros pedagógicos | 28 | `corpus-pedagogico.toml`, `nivel = "maestro"` |
| Menores | 51 | `corpus-pedagogico.toml`, `nivel = "menor"` |
| Nuestras obras | 12 de 14 | Las 13 de `calibracion-gramatica.md` más el Vals v3. El Arioso (21 c.) y el Largo (17 c.) no llegan al mínimo |

- **Carácter**: rápido con 100 negras/min o más (`tempo_negra`), como en `analisis_gramatica`.
- **Duración**: `tempo_negra` en el corpus, y los tempos de la partitura en nuestras obras.

## Qué se mide

### Segmentación por novedad de material

**Lo que ya había no sirve para el corpus.**
- El plan solo existe en nuestras obras.
- El extractor de eventos no da marcas de ensayo, dobles barras ni cambios de armadura.
- `esquemas.py` encuentra esquemas de frase, no secciones.
- `Economia.ideas` sin plan cuenta tiradas de compases nuevos, y su propio informe la da por aproximación no
  comparable.

**Se hizo, por tanto, una segmentación por novedad (Foote, 2000)**, sin el plan, igual para el corpus y para
nuestras obras:

1. **Rasgos de cada compás:**
   - ritmo de la melodía: los ataques en el compás;
   - intervalos de la melodía;
   - densidad de la melodía;
   - ataques del acompañamiento;
   - perfil de clases de altura;
   - tonalidad local: Krumhansl–Kessler con Viterbi, `analisis_gramatica.tonalidades`.

   La melodía es la línea alta del pentagrama que la lleva:
   - en el corpus, el `melodia` de la ficha;
   - en nuestras obras, el `secciones[].melodia` del plan. Es lo único que se toma del plan.
2. **Parecido de dos compases**: la media ponderada de los rasgos (`PESOS`).
   - Pesos: ritmo 1, intervalos 2, densidad 0,5, acompañamiento 1, armonía 1 y tonalidad 1.
   - El registro y la densidad del acompañamiento pesan 0: no ayudaban.
3. **Novedad en cada barra**: el parecido medio dentro de cada lado menos el parecido medio entre los dos lados.
   - El núcleo es un tablero de ajedrez de 6 compases a cada lado, sin pasar de 24 negras: en 12/8, 4 compases.
   - Una frontera es un pico de novedad ≥ 0,08.
   - Una sección dura al menos 4 compases, sin pasar de 12 negras.
4. **Letra (material) de cada sección**:
   - repite la de una sección anterior si su melodía se le parece, alineada compás a compás con el mejor desfase;
   - el parecido se mide con ritmo, intervalos, densidad y tonalidad, y debe ser ≥ 0,62;
   - si no, la sección estrena una letra.

**Los parámetros se eligieron con 6 piezas segmentadas a mano**: las 5 de la tabla siguiente y el Vals v3, con su plan.
- Se probó una rejilla de ventana y umbral y 200 juegos de pesos al azar.
- Se eligió un juego estable: da F ≥ 0,79 con umbrales de 0,06 a 0,09.

#### Validación a mano (tolerancia ± 2 compases)

Con las repeticiones desplegadas, como están en el corpus. «Optativas» son las fronteras que un analista puede
marcar o no (frases dentro de una sección, retransiciones): no cuentan como acierto ni como error.

| Pieza | Forma a mano (fronteras principales) | Fronteras halladas | Aciertos | Falsas |
|---|---|---|---:|---:|
| Mozart, K. 545, Andante | A 1–32 · B 33 · A 41 · B 49 · A 57 · menor 65 · A 81 · coda 97 | 33, 41, 49, 57, 65, 74 (retransición, optativa) | 5 de 7 (no ve el regreso de A en el 81 ni la coda) | 0 |
| Chopin, op. 64 n.º 1 | intro 1–4 · a 5 · b 21 · trío 53 · trino 85 · a 93 · b 109 | 5, 52, 84, 89 (intro, optativa), 93, 137 (optativa) | 4 de 6 (a→b dentro de A, sin cambio de textura) | 0 |
| Chopin, op. 9 n.º 2 | A 1–8 · B 9 · A 13 · B 17 · A 21 · coda 25 · cadencia 29 | 32 (optativa) | **0 de 6** | 0 |
| Mozart, *Alla turca* | a menor 1–47 · La 48 · do♯ 65 · estribillo 81 · fa♯ 89 · estrib. 97 · fa♯ 105 · La 113 · a menor 128 · coda 176 | 47, 64, 90, 96, 106, 112, 129, 176, 184 (optativa) | 8 de 9 (no ve el primer estribillo, 81) | 0 |
| Schumann, *Träumerei* | A 1–16 · B 17 · A 25 | 18, 24 | 2 de 2 | 0 |
| Vals del último baile v3 (plan) | Intro · A1 5 · A2 21 · TR 29 · B1 35 · B3 51 · RT 58 · A′ 65 · Coda 79 · liquidación 87 | 7, 21, 31, 36, 50, 58, 65, 85, 93 | 8 de 9 (no ve el 79) | 1 (93) |
| **Total** | 39 | | **27 (69 %)** | **1 (precisión 96 %)** |

La segmentación es **conservadora**:
- casi no inventa fronteras;
- se deja un tercio de las que marcaría un analista, sobre todo los cambios de frase sin cambio de textura ni de
  tonalidad;
- el nocturno ornamentado (op. 9 n.º 2) sale como una sola sección: el adorno cambia cada compás y la novedad no
  sobresale.

Para avisar de «demasiadas secciones», contar de menos es el lado seguro. En el Vals v3 cuenta las mismas 10
secciones que las críticas.

### Las medidas

- **Granularidad**:
  - secciones por minuto;
  - longitud media de la sección, en compases y en segundos;
  - materiales distintos por minuto (letras distintas);
  - **materiales que suenan una sola vez, por minuto**: letras que no vuelven;
  - parte de la obra en secciones que vuelven: compases de una letra ya oída.
- **Presencia del tema**:
  - El tema es `Economia.tema` sin el plan: los 8 primeros compases con melodía y sus regresos de ≥ 4 compases
    parecidos, en cualquier pentagrama.
  - Su comienzo se elige entre los 12 primeros compases con melodía. Gana el que más veces vuelve entero y, a
    igualdad, el que más obra ocupa: así la introducción no pasa por tema.
  - Un regreso es «entero o casi» si cubre ≥ 6 de los 8 compases.
  - Un compás de una sola nota (la blanca con puntillo de la cadencia) cuenta si tiene el mismo ritmo. `Economia`
    no lo reconoce y cortaba ahí los regresos.
- **Ritmo**:
  - **célula de cada compás**: los ataques de la melodía en el compás; se mide la fracción de compases con la célula
    dominante y con las tres más frecuentes;
  - **perfil rítmico de una sección**: qué parte del tiempo de la melodía suena en cada clase de duración (de la fusa a
    la redonda);
  - **contraste rítmico entre dos secciones**: la variación total entre sus perfiles (0, el mismo ritmo; 1, ninguna
    duración en común);
  - **sección del tema**: la letra que contiene más compases del tema;
  - **sección B**: la letra distinta más larga (con ≥ 6 compases con melodía). También se da el contraste máximo;
  - **célula del tema fuera del tema**: la fracción de compases de las otras letras que llevan la célula dominante de
    la sección del tema.

## Lo que da el corpus

Mediana [P10–P90] de los maestros (174), por carácter:

| Medida | Lentos (72) | Rápidos (102) | Menores (51) | Nuestras (12) |
|---|---|---|---|---|
| Secciones por minuto | 1,9 [0,8–3,7] | 4,6 [2,5–8,3] | 3,1 [1,0–6,4] | 4,6 [2,0–5,7] |
| Longitud media de la sección | 10 c., 31 s | 9 c., 13 s | 11 c., 19 s | 10 c., 13 s |
| Materiales distintos por minuto | 1,2 [0,5–1,9] | 1,7 [0,8–3,4] | 1,0 [0,5–4,0] | 1,8 [0,6–3,8] |
| **Materiales que suenan una sola vez, por minuto** | 0,8 [0–**1,5**] | 0,4 [0–**2,1**] | 0,4 [0–1,5] | **1,2** [0–2,7] |
| Compases en secciones que vuelven | 40 % [0–65] | **67 %** [40–84] | 51 % [0–77] | **38 %** [13–68] |
| Veces que suena el tema entero o casi | 2 [1–5] | 3 [2–6] | 3 [2–6] | 2 [1–3] |
| El tema y sus regresos (% de la obra) | 28 [12–53] | 22 [10–50] | 38 [25–67] | 20 [16–33] |
| Célula dominante (% de compases) | 23 [11–46] | 28 [14–59] | 31 [17–67] | 33 [22–40] |
| Contraste rítmico de la sección B | 0,37 [0,13–0,85] | 0,44 [0,13–0,81] | 0,43 [0,15–0,79] | 0,40 [0,17–0,62] |
| **Célula del tema fuera del tema** | **4 %** [0–34] | **7 %** [0–42] | 6 % [0–26] | **17 %** [0–39] |

Por duración, en los maestros:

| Medida | < 1,5 min (29) | 1,5–3 min (41) | 3–6 min (64) | ≥ 6 min (40) |
|---|---|---|---|---|
| Secciones por minuto | 3,1 | 3,5 | 3,6 | 3,8 |
| Materiales que suenan una sola vez, por minuto | 0,9 [0–2,2] | 1,0 [0–2,4] | 0,3 [0–1,2] | 0,4 [0–1,2] |
| Veces que suena el tema entero | 2 [2–4] | 2 [1–5] | 3 [2–6] | 3 [1–7] |
| El tema y sus regresos (% de la obra) | 50 | 27 [16–50] | 22 | 12 |
| Célula dominante | 44 % | 29 % | 25 % | 19 % |

**El número de secciones no separa.**
- Un rápido del maestro cambia de sección cada 13 s de mediana: 4,6 por minuto, 9 en dos minutos.
- El Vals v3 (4,8) está en la mediana, y nuestras obras rápidas, en la banda (4,3–6,2).
- Lo que dicen las críticas, «una sección cada ~12 s», también lo hace Mozart en el *Alla turca*.

**Lo que separa es cuánto de eso vuelve.**
- El rápido del maestro pasa dos tercios de la obra en secciones que ya sonaron (67 %).
- Casi ningún material suyo suena una sola vez (0,4 por minuto).
- Nuestras obras pasan el 38 % en secciones que vuelven y estrenan 1,2 materiales por minuto que no vuelven.
- **El catálogo no son muchas secciones, sino muchas secciones que no vuelven.**
- La cifra de la crítica, «≈ 1,2 ideas por minuto en las obras reales», es la de los materiales distintos del
  maestro lento (1,2). El rápido da 1,7.

**El tema entero dos veces es normal en una obra de 2 minutos.**
- Los maestros de 1,5–3 min lo exponen entero 2 veces de mediana, con el 27 % de la obra.
- El Vals v3 lo hace 2 veces y ocupa el 20 %: percentil 6 de las veces y 46 del porcentaje entre los rápidos.
- La condición del encargo («tema demasiado poco presente»: una sola vez y por debajo del P10 de la obra ocupada)
  salta en el 4 % de los maestros y en **ninguna** obra nuestra. Queda en la tabla, como información, pero no avisa.

**El ritmo dominante en el 40 % de los compases tampoco es raro.**
- La célula dominante ocupa el 28 % de los compases del maestro rápido de mediana. Su P90 es el 59 %.
- Lo llevan a lo alto los *moto perpetuo*: preludios de Bach, Chopin op. 28, Schubert D 899 n.º 3, el Vals op. 39/15
  de Brahms (64 %).
- **Lo que separa es dónde está la célula del tema.**
  - El maestro la guarda para el tema: fuera de él, la llevan un 4–7 % de los compases (mediana).
  - Su sección B cambia el perfil de duraciones en un 0,4 (mediana).
  - El Vals v3 lleva la célula del tema en el 39 % de los compases fuera del tema (percentil 87 de los rápidos), y
    su B cambia el perfil solo un 0,16 (percentil 12).
  - Las dos cosas a la vez son raras en el maestro: el 6 %.

## Avisos y umbrales (`analisis_forma.UMBRALES`)

| Aviso | Condición | Lento | Rápido |
|---|---|---|---|
| `[forma de catálogo]` | materiales que suenan una sola vez por minuto > P90 | 1,50 | 2,07 |
| `[un solo ritmo]` (a) | célula dominante > P95 (con el P90 saltaba en el 39 % de los pedagógicos y en los *moto perpetuo*, y en ninguna obra nuestra) | 56 % | 70 % |
| `[un solo ritmo]` (b) | contraste rítmico de la sección B < 0,25 **y** la célula del tema en > 35 % de los compases fuera del tema | 0,25 · 35 % | 0,25 · 35 % |

Mínimo: 24 compases.

Del contraste de la B (b) se tomó un umbral de 0,25, entre el P10 (0,13) y el P20. Con el P10 solo, la condición (b)
no veía al Vals v3, y con 0,25 salta en un 6 % de los maestros.

### Tasas de aviso

| Grupo | n | `[forma de catálogo]` | `[un solo ritmo]` | alguno |
|---|---:|---:|---:|---:|
| Maestros | 174 | 11 % | 9 % | 18 % |
| — lentos | 72 | 11 % | 7 % | 18 % |
| — rápidos | 102 | 11 % | 10 % | 19 % |
| Maestros pedagógicos | 28 | 4 % | 21 % | 25 % |
| Menores | 51 | 4 % | 6 % | 10 % |
| **Nuestras obras** | 12 | **42 %** | 8 % | 50 % |

Qué salta en el maestro:

- **`[forma de catálogo]`**:
  - rondós y finales: la *Patética*, Beethoven op. 30 n.º 2, op. 79 y op. 66;
  - preludios de Chopin: op. 28 n.º 3, 16 y 24;
  - Mendelssohn: Scherzo op. 16 n.º 2 y op. 19 n.º 6.
  - y además Chopin op. 27 n.º 2 y op. 10 n.º 12, Chaikovski op. 39 n.º 1 y op. 59, Mozart K. 545/3, Haydn
    op. 76 n.º 2/2, Vivaldi RV 310, Bach BWV 1017/2 y Händel HWV 361/2: 19 de 174.
- **`[un solo ritmo]`**: sobre todo piezas de una sola textura por género (15 de 174):
  - *moto perpetuo* de Bach (BWV 1007/1 y /6, 1004, 1006, 1001);
  - preludios de Chopin (op. 28 n.º 4, 6 y 16);
  - Schubert D 899 n.º 3, Mendelssohn op. 102 n.º 3;
  - Schumann op. 15 n.º 5 y op. 68 n.º 2, Grieg op. 46 n.º 2;
  - Mozart K. 545/3 y Haydn Hob. XVI:27/1.

  No es la falta de contraste del vals: allí no hay una sección B que deba contrastar.
- **Los pedagógicos de maestro** (21 %) son piezas fáciles de un solo pie, a propósito.

### Nuestras obras

| Obra | car. | secc./min | una sola vez /min | en regreso | tema (veces · %) | célula dom. | B · célula del tema fuera | Avisos |
|---|---|---:|---:|---:|---|---:|---|---|
| Intermezzo «Primera luz» | lento | 3,1 | 1,4 | 61 % | 1 · 19 % | 41 % | 0,35 · 0 % | — |
| Lamento «El camino alto» | lento | 2,3 | 0,9 | 23 % | 1 · 17 % | 28 % | 0,44 · 0 % | — |
| Romanza en sol | lento | 2,9 | **2,0** | 27 % | 3 · 52 % | 34 % | 0,49 · 23 % | catálogo |
| Romanza «En vela» | lento | 1,9 | 0,9 | 14 % | 1 · 24 % | 22 % | 0,26 · 11 % | — |
| Humoresque en fa | lento | 1,9 | **1,9** | 0 % | 2 · 20 % | 33 % | 0,17 · 23 % | catálogo |
| Rondó brillante | rápido | 6,2 | **2,8** | 38 % | 3 · 16 % | 21 % | 0,30 · 4 % | catálogo |
| Tarantela en mi | rápido | 5,7 | 0,0 | 62 % | 2 · 20 % | 28 % | 0,60 · 11 % | — |
| Csárdás | rápido | 5,0 | **3,9** | 12 % | 1 · 9 % | 34 % | 0,85 · 0 % | catálogo |
| Scherzo del reloj v2 | rápido | 4,3 | 0,0 | 68 % | 5 · 34 % | 37 % | — | — |
| Scherzo del reloj v3 | rápido | 5,3 | 0,0 | 83 % | 3 · 25 % | 38 % | — | — |
| Vals del último baile v2 | rápido | 5,3 | **2,4** | 37 % | 2 · 21 % | 24 % | 0,53 · 15 % | catálogo |
| **Vals del último baile v3** | rápido | 4,8 | 1,0 | 54 % | 2 · 20 % | 40 % | **0,16 · 39 %** | **un solo ritmo** |

En los Scherzos, todas las secciones llevan la misma letra: no hay sección B que medir.

## Qué dicen del Vals del último baile

**v2: `[forma de catálogo]`.**
- 11 secciones; 5 de sus 7 materiales suenan una sola vez (2,4 por minuto; banda ≤ 2,1).
- Solo el 37 % de la obra está en secciones que vuelven.

**v3: ya no es un catálogo, pero sigue en el borde de la banda.**
- Junta materiales: 5 letras, y solo 2 que no vuelven (la introducción y la RT). Es 1,0 por minuto, percentil 71
  de los rápidos.
- El 54 % de la obra está en secciones que vuelven, frente al 67 % de mediana (percentil 25).
- El tema suena entero 2 veces (c. 4–11 y su regreso en 65–71), percentil 6 de los rápidos, pero normal para
  2 minutos.
- Las 10 secciones (4,8 por minuto) son las de un rápido de maestro.
- La crítica tiene razón en la dirección: cada medida de forma está en el cuartil malo. Pero ninguna sale de la banda.

**v3: `[un solo ritmo]`.**
- La sección B (la letra D: c. 36–57 y su regreso en el clímax, 65–84) cambia el perfil de duraciones solo un
  0,16, frente a 0,44 de mediana.
- El 39 % de los compases fuera del tema lleva el suspiro blanca–negra, frente al 4–7 % del maestro.
- El ritmo nuevo que pidió la crítica 1 para B (anacrusa de corcheas y negra con puntillo, c. 37–38 y 45–46) no
  llega a cambiar el perfil.
- La célula dominante sola (40 %) está dentro de la banda. El defecto no es cuánto suena el suspiro, sino que suena
  también donde debería sonar otra cosa.

## Propuesta para la skill (no aplicada)

1. **¿Cuántas secciones caben en unos 2 minutos?**
   - No es el número lo que cuenta.
     - Un rápido de maestro tiene unas 9 secciones en 2 minutos (4,6 por minuto; banda 2,5–8,3).
     - Un lento, unas 4 (1,9 por minuto).
   - Lo que hay que limitar es el material.
     - **Rápido**: 3–4 materiales distintos (1,7 por minuto) y como mucho uno que no vuelva (la introducción o la
       coda; mediana 0,4 por minuto, techo 2 por minuto).
     - **Lento**: 2–3 materiales (1,2 por minuto) y no más de uno o dos que no vuelvan.
     - **En los dos**: al menos la mitad de la obra (dos tercios en lo rápido) en secciones que ya sonaron.
   - Regla práctica para el mapa formal (F4): contar en el plan las letras que no vuelven. Con más de una en
     2 minutos, se funden o se hacen volver.
2. **¿Cuántas veces debe sonar el tema?**
   - Entero al menos 2 veces en 2 minutos, y 3 en lo rápido si la obra pasa de 3 minutos.
   - Con sus regresos parciales, el 25–30 % de la obra: mediana de 1,5–3 minutos, 27 %.
   - El regreso inmediato con cambio de portador (la mejora 1 de la crítica 2) es la forma más barata de sumar una
     vez sin sumar una sección.
3. **¿Cómo debe contrastar el ritmo la sección B?**
   - Con su propio pie: la célula del tema en ≤ 10 % de los compases fuera del tema (maestro 4–7 %).
   - Un perfil de duraciones distinto en ≥ 0,4 (la mediana). En la práctica, otra duración dominante:
     - si A vive en blanca–negra, B en negras, en corcheas o en notas que cruzan la barra;
     - no basta con una anacrusa por frase.
   - La célula del tema puede volver en B como cita, en un sitio, no como pie.
4. **¿Cómo se concilia con la matriz de contraste (`composicion-global.md`, §5)?**
   - La matriz debe ser **por material, no por sección del plan**.
     - Entre A y B cambian varias dimensiones, y **el ritmo de superficie es obligatoria**: hoy la matriz cambia
       textura, armonía y registro, y deja el ritmo igual.
     - Dentro de un mismo material (A1, A2, A′), la matriz se queda quieta y solo cambia una dimensión colocada
       (portador u octava), como pide el método 2 («repetición en bloque con un cambio colocado»).
   - Así la matriz deja de multiplicar secciones: cada fila nueva de la matriz es un material, y cuenta contra el
     límite de materiales del punto 1.

## Límites

- **La segmentación se deja un tercio de las fronteras** de un analista, y no ve las secciones de una melodía muy
  ornamentada (Chopin op. 9 n.º 2).
  - Cuenta de menos, que es el lado seguro de `[forma de catálogo]`.
  - Pero una obra con secciones muy parecidas puede pasar por menos catálogo del que es.
- **La letra de una sección depende de la melodía.** Dos secciones con la misma melodía y otro acompañamiento son
  el mismo material.
- **El tema es la frase inicial que más vuelve**, no el que declara el plan. En el Vals v3 el elegido es c. 4–11: el
  último compás de la introducción y siete del tema.
- **El tiempo sale de `tempo_negra`** en el corpus y de la partitura en nuestras obras.
- **Las tasas de nuestras obras son de 12.** El Arioso y el Largo no llegan a 24 compases.
