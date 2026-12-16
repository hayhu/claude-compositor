# Evaluación de la v4: Vals del último baile

> Método 2.2, modo autónomo, el usuario fuera del bucle. Encargo: rehacer la forma de la v3 por materiales (F3.5).
> - Partitura: `vals-del-ultimo-baile-v4.ly`, generada por `candidatos-v4/gen_v4.py` (`ELEGIDO = "a"`, `MAPA = "m1"`).
> - Plan: `plan-v4.toml`. Versiones intermedias: `candidatos-v4/vals-v4-ronda0.ly` y `-ronda1.ly`, con sus planes.
> - La v3 (`vals-del-ultimo-baile-v3.ly`, `plan-v3.toml`, `evaluacion-v3.md`) se conserva.

## La forma, por materiales

Tres materiales y uno de paso, y todos vuelven:
- **P**, la puerta (iv–N6–V con una nota que se queda): c. 1, 29, 49 (en el bajo) y 93;
- **A**, el tema D de la v3: A1 (5–20), A2 (21–28; el piano canta en octavas y el violín va en pizzicato), A′ (55–68; sobre un pedal de Do, con el lamento en la m.d.) y la liquidación en mayor (85–90);
- **B**, el trío en Mi mayor con su propio pie (35–48) y su vuelta como clímax en Do mayor (69–84), con el suspiro de A en terceras debajo.

El tema suena entero 3 veces. Cada regreso cambia una capa debajo (regla 9). El mapa es A–P–B–P–A′–B′–A″–P (`MAPA = "m1"`).

## Tabla: v3 frente a v4

| Medida | v3 | v4 |
|---|---|---|
| `analizar.py` | 0 errores, 20 avisos | 0 errores, 15 avisos (abajo) |
| Avisos de forma | `[un solo ritmo]` (B a 0,16) | ninguno: ni `[forma de catálogo]` ni `[un solo ritmo]` |
| Tema entero (tabla «Forma») | 2 veces, 20 % | **3 veces, 27 %** |
| Compases en secciones que vuelven (segmentador) | 54 % | 56 % (por el plan, unos 66 %; ver fallos) |
| Materiales · una sola vez | — | 2 · 1 (0,5 por minuto; techo 2,1) |
| Contraste rítmico de B · célula del tema fuera de él | 0,16 · 39 % | 0,24 · **0 %** (pasa por la célula; en la ronda 0 era 0,45) |
| `[salto de manual]` | 0 % | **43 %** (el pie de B; ver fallos) |
| Evaluador (z global) | −1,01 | **−0,79** (forma +1,79, en banda; bajo −1,09) |
| Evaluador `--frente-a` | frente al Rondó: Δ +0,23 | frente a la v3: Δ +0,22; frente al Rondó: Δ +0,45. Las dos, «empate en la práctica» |
| J2 frente a la otra versión | gana a la v2 2–0 | **gana a la v3 2–0** (confianza 3 y 2; el de 2 cuenta como «no sabe») |
| J2 frente al Rondó brillante | 1–1 | **2–0** (confianza 3 y 3) |
| J2 frente a un vals real (Brahms op. 39/15) | 2 de 2 válidos | **2 de 2 válidos** (confianza 4 y 4, sin reconocerlo); 2 juicios anteriores descartados (ver fallos) |
| Crítico (`critico-musical`) | 3,1 → 3,4 | 3,25 → **3,6** (pasa el umbral: ≥ 3,5 y ninguna < 3) |

Todos los J2 finales se hicieron con la versión final (tras las dos críticas), sin `--plan` y comprobados sin etiquetas: `juicios-j2/final-v4/`. Clave en `clave.json`: en el orden 1, A es la v4. El par con Brahms válido está en `final-v4/q3/` (p1: A = v4).

**Decisión: la v4 sustituye a la v3.** Gana en todas las medidas independientes: J2 frente a la v3, J2 frente al Rondó (la v3 empataba), el evaluador, el crítico y los avisos de forma. Contra el vals real, iguala a la v3. Pierde en `[salto de manual]`.

## Decisiones del método

1. **Tres candidatos de B, con J2 en los dos órdenes** (`juicios-j2/v4-b/`, clave en `clave.json`). En los tres, la armonía es la misma y el bajo va en corcheas arpegiadas; cambia el pie del violín:
   - **a**, el pie que duda: negra y nota larga desde el 2 que cruza la barra, y retardo resuelto en corcheas;
   - **b**, negras seguidas;
   - **c**, negra con puntillo, corchea y negra.

   Resultado: **a** gana sus 4 juicios (2 frente a b y 2 frente a c, con confianza 4, 4, 3 y 3); c gana a b 2–0. Los seis jueces dicen lo mismo: «el violín sostiene cuando el piano se mueve».
2. **Dos mapas, con J2 en los dos órdenes** (`juicios-j2/v4-mapa/`):
   - **m1**: A1 y A2 seguidos, y el último A como liquidación en mayor;
   - **m2**: A B A B A; el A2 del piano va después del clímax, en menor.

   El evaluador prefería m2 (Δ +0,39, empate) y el segmentador también (regreso 60 % frente a 56 %). Pero los dos jueces eligieron **m1**, con confianza 3: en m2 la vuelta al menor después de la apoteosis «deshace la cima». Se impuso J2, como manda `elegir-versiones.md`.
3. **Crítica 1 (3,25)**, `critica-v4-1.md`. Aplicado:
   - la m.d. del clímax, una 8.ª más arriba, y el bajo en octavas solo en las llegadas;
   - la cima Mi6, ganada por grados sobre I6, sin la retrogresión V43 → IV7;
   - hemiolias en las cadencias de B (c. 41–42) y del clímax (c. 75–76);
   - la puerta en el bajo, en la retransición, con el Fa del violín como apoyatura del tema y sin *rit.*

   No aplicado: la línea por grados en los c. 39–40, porque contradice a los 4 jueces que eligieron ese B por su secuencia.
4. **Crítica 2 (3,6)**, `critica-v4-2.md`. Aplicado:
   - el final: el violín toma el Fa de la puerta y lo resuelve en Mi♮;
   - la dinámica escalonada en el clímax;
   - siete errores de voces.

   No aplicado: un giro rítmico nuevo en el tema A, porque el tema está anclado y el encargo pedía conservarlo.
5. **Piano con más cuerpo** en el clímax (el bajo en octavas en las llegadas y la m.d. en terceras en Do5–La5) y en el último A (la liquidación en terceras sobre el lamento en mayor). En los dos se conserva la figura del vals: el bajo en el 1 y el acorde en el 2–3.

## Avisos que quedan (15), justificados

- **`[armonía]` c. 74, 77, 85 y 87:** es el suspiro del tema en terceras (Fa–Re → Mi–Do), una apoyatura doble en el tiempo 1, a propósito.
- **`[sensible]` y `[séptima]` (6):** resoluciones en otra octava o en otra voz (c. 4→5, 62→63 y 76→77), el atajo de A′ (c. 64→65, ya suavizado con la anacrusa Fa3) y voces interiores del clímax.
- **`[ritmo]`:** 10 ritmos de compás distintos en 99 compases, porque el tema va en blanca–negra (ver fallos).
- **`[piano socio]`, 5 %:** el detector no cuenta como socio el suspiro en terceras del clímax ni la liquidación. Aun así, el piano tiene poco material propio fuera de A2.
- **`[bajo saltarín]`, 26 % (banda ≤ 25 %), y `[plantilla de bajo]`, 25 %:** la subida por grados del consecuente de A y la de B son la misma idea de bajo con meta.
- **`[salto de manual]`, 43 %:** el pie de B (ver fallos).

## Qué falló

**De la obra:**
- **Dos tercios en secciones ya oídas: no se alcanzó según el segmentador** (56 %). Por el plan, son unos 66 %: A2, la puerta, la retransición, A′, el clímax (B′), la liquidación y la coda son regresos. El segmentador une la introducción, A1 y A2 en un solo bloque de 30 compases (un solo «primera vez»), y el clímax con A′ (49–84). Con m2 el segmentador daba un 60 %, pero J2 prefirió m1.
- **El pie de B dispara `[salto de manual]`** (de 0 % en la v3 a 43 %). Los críticos lo llaman «molde secuenciado» y los J2 lo llaman lo mejor del trío. Es el desacuerdo entre jueces que ya se vio en la v3 (J2 frente al crítico). Aquí mandó J2, y el crítico subió igual a 3,6.
- **La superficie de A sigue en un solo ritmo** (blanca–negra). Es la crítica más constante de las dos versiones, y no se tocó porque el tema estaba anclado. Debería ser lo primero de una v5: candidatos con un giro de corcheas en el compás de respuesta (c. 9 y 16), juzgados con J2.
- **El contraste rítmico de B bajó de 0,45 a 0,24** al poner las hemiolias de la crítica 1, que son blancas. Pasa porque la célula del tema no sale fuera de A (0 %).
- **El evaluador empeoró un poco con la crítica 1** (−0,60 → −0,79): «capas» se fue hacia el LLM, porque el bajo cambia de registro en el clímax. Los dos J2 finales y el crítico mejoraron.

**Del método:**
- **El nombre de la carpeta delató a Brahms.** En `final-v4/frente-brahms-op39-15/` los dos jueces reconocieron a Brahms, uno de ellos «porque el nombre de la carpeta lo indica», y los dos votaron a Brahms. Se descartaron y se repitieron en `final-v4/q3/`, con nombres neutros: allí nadie lo reconoció y la v4 ganó 2–0. Otro juez leyó «rondo» en la carpeta del Rondó. **`montar_j2.py` debería montar los pares en carpetas neutras (`q1`, `q2`…)** y guardar la clave aparte. La v3 tuvo el mismo problema con un juicio.
- **Los juicios sobre la v3 de `final-v3/` reutilizan los textos de entonces.** El texto del Rondó y el de Brahms son los mismos. El de la v3 es el de antes de su crítica 1 (`evaluacion-v3.md` ya lo señalaba), porque es el que había en `final-v3/frente-v2/`. La comparación con la v3 es, por tanto, con su versión del J2 de entonces.
- **El segmentador de forma no ve los cambios de portador ni de textura.** Para él, A1 + A2 + la introducción son un bloque, por similitud melódica. La meta de «dos tercios en regresos» medida así castiga la repetición inmediata con otro portador, que es justo lo que pide la regla 9. Hay que mirarlo antes de usarla como compuerta.
- **El heredoc de Git Bash parte las barras invertidas** al editar el generador con Python en línea (`\\pizz`, `\\mf`). Funcionó escribir los parches como ficheros.

## Ficheros

- Generador y candidatos: `candidatos-v4/` (`gen_v4.py --candidatos` escribe `vals4-b-{a,b,c}.ly`, `vals4-mapa-{m1,m2}.ly` y `vals4-obra-*.ly`; los planes de los mapas, en `plan-m1.toml` y `plan-m2.toml`).
- Evaluador: `candidatos-v4/evaluador-v4-frente-v3.txt`, `evaluador-v4-frente-rondo.txt`; `salida/2026-12-15-vals-del-ultimo-baile/evaluador-v4.txt`.
- J2: `juicios-j2/v4-b/`, `v4-mapa/`, `final-v4/`.
- Críticas: `critica-v4-1.md` y `critica-v4-2.md`.
- Informe: `informe-analisis-vals-del-ultimo-baile-v4.md`. Salida: `salida/2026-12-15-vals-del-ultimo-baile/` (PDF, PNG, MIDI, MP3).
