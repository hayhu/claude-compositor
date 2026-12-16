# Evaluación de la v3: Vals del último baile

> Método 2.2, modo autónomo, el usuario fuera del bucle.
> - Partitura: `vals-del-ultimo-baile-v3.ly`, generada por `candidatos-v3/gen_v3.py` (tema D, clímax d).
> - Plan: `plan-v3.toml`.
> - La v2 (`vals-del-ultimo-baile.ly`, `plan.toml`, `evaluacion.md`) se conserva.

## Tabla: v2 frente a v3

| Medida | v2 | v3 |
|---|---|---|
| Tema frente a temas reales (ancla, J2) | no se ancló (lo ganó a otros candidatos de la misma fórmula) | **4 de 4** frente a la Gondellied de Pejačević y al Menuetto de Mozart K. 421 (`tematico-v3.md`) |
| `[salto de manual]` | 67 % (10 de 15) | **0 %** (0 de 11) |
| `analizar.py` | 0 errores | 0 errores, 20 avisos justificados (abajo) |
| Gramática local | — | figura del piano 2,8 c. idéntica, 5,9 c. tolerante (≥ 2,4); acordes cromáticos: secundaria 26, préstamo 6, 6.ª aumentada 3, napolitana y otros 2; cadencias: la fórmula más frecuente, 33 % |
| Evaluador (z global) | −1,88 | **−1,01** |
| Evaluador `--frente-a` | — | frente a la v2: Δ +0,87, gana la v3 (leve); frente al Rondó: Δ +0,23, empate en la práctica (la v2 perdía, Δ −0,64) |
| J2 frente a la otra versión | — | **la v3 gana 2–0** (confianza 4 y 3) |
| J2 frente al Rondó brillante | 1–1 | 1–1 |
| J2 frente a un vals real | 0–2 frente a Brahms op. 39/10 | **2 de 2 válidos** frente a Brahms op. 39/15; un tercer juicio, descartado porque reconoció a Brahms, había dado ganador a Brahms |
| Crítico (`critico-musical`) | 3,4 → 3,5 | 3,1 → **3,4** |

**Decisión: la v3 sustituye a la v2.** Gana en todas las medidas independientes:
- el ancla del tema;
- los saltos;
- el evaluador frente a la v2 y frente al Rondó;
- J2 frente a la v2 y frente al vals real.

Empata con el Rondó en J2. Solo el crítico la puntúa una décima por debajo de la v2 (3,4 frente a 3,5). Sus críticos dicen lo mismo de las dos: «catálogo de secciones».

## Pasos y decisiones

### 1. Tema (F5)

Ver `tematico-v3.md`. El candidato D gana 4 de 4. E saca 1 de 4 y F, 1 de 2.

### 2. Gramática

La matriz de contraste cambia por sección (`plan-v3.toml`) y el piano mantiene cada figura toda la sección.

El cromatismo ya no es solo de dominantes secundarias. Cada color va donde lo pide la curva:
- el lamento cromático del bajo (A1) y su espejo que sube;
- la 6.ª alemana (c. 10 y 70);
- la napolitana (c. 30);
- el lamento en mayor (A2, c. 21–24, y la liquidación, c. 87–92);
- el iv prestado (c. 56) y el iv6 (c. 91 y 96);
- la 6.ª francesa (c. 78).

Llegadas graduadas: el 6/4 cadencial queda para las cadencias del tema. A2 y B cierran sin él.

### 3. Clímax (F6.2): dos rondas de J2

Pasaje de los c. 73–92, sacado del texto sin plan; un juez nuevo por juicio.
- Ronda 1: `juicios-j2/v3-climax/ronda1/`.
- Ronda 2: `juicios-j2/v3-climax/ronda2/`.

| Ronda | Candidato | Juicios ganados |
|---|---|---|
| 1 | a: vals a dos manos, acordes llenos | 2/4 |
| 1 | b: los dos temas, con el suspiro de A en la m.d., en el registro del violín | 2/4 |
| 1 | c: bajo en octavas y corcheas quebradas | 2/4 |
| 2 | **d**: vals en la m.i.; el suspiro una 8.ª por debajo del violín; un solo cambio de figura en la cima | **6/6** (2–0 frente a a, b y c) |

- **Ronda 1: empate total, por un sesgo de orden.** En dos pares ganó A en los dos órdenes; en el otro, B. El evaluador también empató (Δ 0,00).
- **Ronda 2: d reúne lo que los jueces habían elogiado y quita lo que habían reprochado:**
  - la contravoz no pisa el registro del violín;
  - la descarga del c. 87 conserva su relevo;
  - las corcheas se guardan para la cima.
- La crítica 1 pidió después el suspiro en octavas en la m.d. No se aplicó, porque contradice este J2.

### 4. Revisión tras la crítica 1 (3,1)

Lo aplicado:
- B con anacrusa de corcheas y negra con puntillo (c. 37–38, 45–46, 81–82);
- hemiolia en la cima (c. 84–85: Mi6–Re6–Si5 sobre Fa–Re–Sol, IV7–ii7–V7);
- la liquidación de *f* a *mp*;
- los errores de los c. 30, 70–71 y 95.

Lo probado y retirado: la RT en corcheas en el violín (la cabeza de A en disminución, c. 60–62). Se probó quitando un cambio cada vez y midiendo con el evaluador (`--frente-a`):

| Versión medida | z global |
|---|---|
| Revisión completa | −1,61 |
| Antes de la revisión | −1,06 |
| Revisión sin la RT nueva | −1,01 |
| Revisión sin el ritmo nuevo de B | −1,67 |
| Revisión sin la hemiolia | −1,61 |

La RT en corcheas era la única causa del descenso: movía la superficie hacia el LLM. Se volvió a la RT anterior. La versión final mide −1,01.

### 5. Avisos del analizador (20), justificados

| Avisos | Compases | Justificación |
|---|---|---|
| `[armonía]`, `[sensible]` | 66–68 | Pedal de Do en A′: el plan cifra la armonía de arriba. `cifrados.py` no tiene notación de pedal. |
| `[armonía]`, `[apoyatura]` | 83 | Doble apoyatura Re6/Fa4 sobre vi, a propósito. |
| `[armonía]` | 85 | El bajo Re de la hemiolia (ii7 que entra en el t. 3 del c. 84). |
| `[apoyatura]` | 95 | El Sol5 sobre el Fa del IV6, un 9–8. |
| `[sensible]` | 38–39, 46–47 | La sensible salta a la apoyatura de B, el 4–3 que pidió la crítica de la v2. |
| `[sensible]` | 82–83 | Lo mismo en el clímax. |
| `[séptima]` | 54–55, 81–82 | 7.as transferidas al violín. |
| `[séptima]` | 27 | Voz interior en la m.i. |
| `[sensible]` | 74–75 | Bajo cromático que sube (Mi–Fa♯), por la compresión del consecuente. |
| `[ritmo]` | — | Blanca–negra: es el tema. |
| `[bajo]` | — | 30 % de acordes invertidos, en el umbral. |
| `[registro relativo]` | — | Licencia del plan: el piano canta y el violín toca los acordes; contracanto de b′. |
| `[piano socio]` | — | El piano socio sale en el 3 % (mínimo 15 %). La medida no cuenta como «socio» la voz del suspiro ni el lamento en la m.d. Las dos críticas lo confirman en parte: el piano es delgado. |
| `[repetición rearmonizada]` | — | 54 % (banda ≤ 50 %). |

## Lo que falló

1. **La forma sigue siendo un catálogo.** Las dos críticas lo dicen (3,3 ideas por minuto; 10 secciones en 2 min), y lo mismo les reprocharon a la v2 y al Rondó. La v3 mantuvo a propósito el mapa c de la v2, que había ganado 4–0 en F6. Ese mapa es el límite: el tema nuevo pasó el ancla, pero la obra lo expone entero solo dos veces. Primera tarea de una v4: la mejora 1 de la crítica 2. A2 pasa a ser la segunda vuelta del tema con cambio de portador, y la obra tiene una idea menos.
2. **Un solo pie rítmico.** El suspiro blanca–negra es el tema (por eso pasó el ancla), pero se extendió a B, a la RT y al final. Cuando se quiso dar al violín una capa rápida (la RT en corcheas), el evaluador la castigó. La mejora 2 de la crítica 2 propone otra cosa: notas que cruzan la barra en B, no corcheas.
3. **El piano es delgado** (`[piano socio]` 3 %, notas tenidas sueltas en la m.d.). El J2 del clímax prefirió una contravoz ligera a los acordes llenos. El crítico, que lee la partitura entera, pide cuerpo. Los dos jueces miden cosas distintas y no se resolvió.
4. **Fallos del método:**
   - **`partitura_texto.py` no extrae un tramo de compases.** Para el J2 del clímax se usó `juicios-j2/montar_j2.py --desde/--hasta` sobre el texto completo, que renumera desde 1 y quita el título. Funciona, pero conviene que el método lo documente.
   - **J2 entre versiones casi iguales tiene un fuerte sesgo de orden.** En la ronda 1 del clímax, la pieza que iba en la misma posición ganó en los dos órdenes de cada par, y el resultado fue un empate total. Hace falta un candidato que difiera en algo audible, o más jueces por orden.
   - **El J2 final se hizo con la v3 antes de la revisión de la crítica 1.** La revisión cambia el ritmo de B, la hemiolia, las dinámicas y algunas voces. El evaluador se repitió con la versión final (−1,01 frente a −1,06); el J2 no.
   - **El vals real.** Brahms op. 39/10 está en el conjunto de prueba (`bueno-frente-a-simple/pares.toml`, P19) y op. 64/1 es el andamio, así que se usó op. 39/15. Un juez lo reconoció y ese juicio se descartó. Se repitió el mismo kit con otro juez nuevo, que no lo reconoció.

## Ficheros

- Generador y candidatos: `candidatos-v3/`:
  - `gen_temas_v3.py`, `gen_v3.py` (`--candidatos` regenera los clímax a–d);
  - `armonias-v3.tsv`;
  - `evaluador-v3-frente-v2.txt`, `evaluador-v3-frente-rondo.txt`.
- Ancla del tema: `ancla-v3/`.
- J2 del clímax: `juicios-j2/v3-climax/`.
- J2 final: `juicios-j2/final-v3/` (frente a la v2, al Rondó y a Brahms op. 39/15; clave en `clave.json`: en el orden 1, A es la v3).
- Crítica: `critica-v3-1.md`, `critica-v3-2.md`.
- Analizador: `informe-analisis-vals-del-ultimo-baile-v3.md`.
- Compilados: `salida/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v3.*` (PDF, PNG, MIDI, MP3) y `evaluador-v3.txt`.
