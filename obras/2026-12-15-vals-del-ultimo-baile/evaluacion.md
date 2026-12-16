# Evaluación: Vals del último baile (método 2.1, autónomo)

> Violín y piano, do menor (Mi mayor en B; Do mayor en la coda), 3/4, ♩ = 144, 100 c., 2 min 12 s.
> Versión final: v2 con los errores objetivos de la crítica 2 corregidos (`vals-del-ultimo-baile.ly`).
> La v1 está archivada en `candidatos/version-1.ly`, con sus juicios en `juicios-j2/final-v1/`.
> Usuario fuera del bucle: la escucha está pendiente (`escucha.md`).

## Resumen

**No supera al Rondó brillante.**

| Prueba | Resultado |
|---|---|
| Evaluador | por debajo del Rondó (Δ −0,64, empate en la práctica) |
| J2 frente al Rondó | 1 a 1 |
| J2 frente a un vals real (Brahms op. 39 n.º 10) | pierde 0 a 2 |
| Crítico F9 | 3,5, justo en el umbral |

- **Lo que el método 2.1 sí consigue:** la forma. Los regresos cambian una capa debajo, hay unidades asimétricas y el A′ va sobre un bajo nuevo. Los tres jueces lo reconocen como «de maestro».
- **Lo que no consigue:** la superficie y la gramática del tema (ver «Qué falló en el método»).

## Evaluador de banda (`salida/2026-12-15-vals-del-ultimo-baile/evaluador*.txt`)

| | z total | melodía | textura | tramos (maestro / menor / llm) | superficie | bajo | capas | forma |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| Vals v1 | −1,92 | — | — | 4 / 1 / 1 | | | | |
| **Vals final** | **−1,88** | −1,01 | −1,96 | 2 / 3 / 0 | −1,02 | −1,31 | −0,72 | +0,99 |
| Rondó (git) | −1,24 | | | | +0,28 | −0,61 | −1,51 | +0,17 |
| Scherzo v3 | −2,10 | | | | −1,57 | −0,60 | +0,08 | +0,69 |

**`--frente-a` el Rondó:**
- Δ total −0,64: gana el Rondó, empate en la práctica.
- El vals gana en capas (+0,79) y forma (+0,82).
- El vals pierde en superficie (−1,30), melodía (−1,14) y bajo (−0,70).

**`--frente-a` el Scherzo v3:**
- Δ total +0,22: gana el vals, empate en la práctica.
- El vals gana en melodía (+0,98) y superficie (+0,55).
- El vals pierde en textura (−1,57).

**Frente a su v1:** Δ −0,05, empate. La revisión de la crítica 1 no movió la medida.

## J2 a ciegas (partitura en texto sin plan; un subagente nuevo por juicio)

### Frente al Rondó

Kits en `juicios-j2/final-v2/frente-rondo/`.

| Orden | Gana | Confianza | Razones |
|---|---|---|---|
| 1 (vals = A) | Rondó | 4 | La célula del Rondó genera todo; la cima se gana por grados. El vals es cuadrado y uniforme: el salto de 6.ª en cada unidad y un «um-pa-pa». |
| 2 (vals = B) | **Vals** | 3 | Una sola célula llega a todas las capas. Las modulaciones van por nota común. A′ cambia la estructura, no la superficie. El Rondó es «un catálogo de secciones y texturas». |

El juez del orden 1 dijo que el Rondó se parecía, «con dudas», al final de la Sonatina op. 100 de Dvořák. Es un parecido, no un reconocimiento: el juicio vale.

Con la v1 el Rondó había ganado en los dos órdenes, con confianza 4 en ambos (`juicios-j2/final-v1/frente-rondo/`). La v2 empata 1 a 1.

### Frente a una obra real del mismo carácter que no es el andamio

La primera prueba fue con Chopin, op. 69 n.º 2. Los dos jueces lo reconocieron, así que ese juicio se descarta (`juicios-j2/final-v1/frente-chopin-op69-2/`). Lo sustituye Brahms, Vals op. 39 n.º 10. Kits en `juicios-j2/final-v2/frente-brahms-op39-10/`.

| Orden | Gana | Confianza | Reconocimiento |
|---|---|---|---|
| 1 (vals = A) | Brahms | 3 | ninguno («suena a Schubert», sin identificar) → válido |
| 2 (vals = B) | Brahms | 3 | ninguno con certeza (Schubert) → válido |

En los dos órdenes, los jueces dicen lo mismo del vals:
- **Contra el vals:**
  - el tema es una fórmula transportada: giro, salto de 6.ª y blanca;
  - va sobre un «oom-pah-pah»;
  - la m.d. rellena cada nota larga con la misma escala;
  - la cima llega por el mismo salto;
  - los sucesos se acumulan como un catálogo.
- **A favor del vals:** el bajo que baja en A′, la célula en el bajo de la coda y la nota común Mi. Es «más obra», pero el tema «no sale de su fórmula».

## Crítico F9 (2 rondas)

| Ronda | Corr. | Forma | Tema | Arco | Sorpresa | Idiom. | Orig. | Estilo | Media |
|---|---|---|---|---|---|---|---|---|---|
| 1 (v1) | 3 | 4 | 4 | 3 | 4 | 3 | 3 | 3 | 3,4 |
| 2 (v2) | 4 | 4 | 4 | 3 | 4 | 3 | 3 | 3 | **3,5** (justo en el umbral) |

- **Veredicto del crítico, en las dos rondas:** «¿lo escribió un maestro?» → no, confianza 3. En la ronda 2: «la máquina, en una versión disciplinada».
- **Ronda 1:** sus tres mejoras se aplicaron.
- **Ronda 2:** se corrigieron sus errores objetivos, pero ninguna de sus tres mejoras. Detalle en `critica-2.md`.

## Analizador

0 errores y 2 avisos, los dos con licencia:
- **registro relativo:** en B2, el violín va en la cuerda Sol bajo el contracanto, a propósito;
- **repetición rearmonizada:** es la regla 9 del método.

El validador da 2 avisos: el final es CAI, a propósito; el clímax está al 81 %.

| Medida | Valor | Objetivo |
|---|---|---|
| Piano socio | 18 % | ≥ 15 % |
| Tempo base | 100 % | |
| Ritmos del bajo por cada 16 c. | 5–6 | ≥ 3,5 |

## Qué falló en el método (por qué no supera al Rondó)

1. **El método 2.1 regula la forma, no la superficie, y el tema se eligió entre candidatos de la misma familia.**
   - Las reglas de densidad, asimetría, capas y vocabulario se cumplen todas, y la forma sale en banda (+0,99).
   - Pero lo que todos los jueces castigan es la célula. El salto de 6.ª a la blanca es el gesto del pastiche. En la v1 sonaba 17 veces; tras la crítica 1 quedan 12.
   - En F5, J2 eligió A frente a B y C, pero los tres candidatos eran variantes del mismo gesto. El método compara candidatos entre sí, no frente a un tema real del mismo carácter.
   - **Propuesta:** en F5, un J2 de cada candidato frente a un tema real.
2. **No hay reglas de gramática.**
   - A1 es diatónico y de acordes primarios.
   - Las seis cadencias llegan por Cad64–V7.
   - El tiempo 1 cae casi siempre en nota del acorde, y no hay apoyaturas.
   - El analizador no mide nada de esto, y la crítica 2 lo señala como el rasgo «del menor».
   - **Propuesta:** un aviso de «llegadas idénticas», contando la fórmula de cada cadencia, y otro de «apoyaturas en el tiempo 1 por cada 16 c.», calibrados con el corpus de valses.
3. **La matriz de contraste, aplicada fila a fila, produce un catálogo.**
   - El piano cambia de papel cada 1,6 compases; en las obras reales, cada 2,9.
   - Los J2 que dieron ganador al Rondó también se lo reprochan a él: «catálogo de secciones».
   - La regla 9 («en cada regreso cambia una capa») y el aviso «repetición rearmonizada» tiran en sentidos opuestos (62 %, por encima de la banda de ≤ 50 %).
   - **Propuesta:** fijar una figura de acompañamiento por sección y cambiar el bajo, no la textura.
4. **El clímax se ganó en el plan, no en la textura.** El mi6 está reservado y llega por una línea, pero en la apoteosis el vals se pierde en bloques. Es la mejora 1 de la crítica 2: no se aplicó por falta de ronda, y es la primera tarea si hay una v3.

## Pendiente

- La escucha del usuario (`escucha.md`), fuera del bucle.
- Si hay v3: las tres mejoras de la crítica 2, en este orden:
  1. el vals debajo de la apoteosis, con los dos temas juntos;
  2. llegadas graduadas y un vii°7/V en el c. 10;
  3. apoyaturas en B.
