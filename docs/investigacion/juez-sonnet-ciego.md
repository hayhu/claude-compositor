# Juez S1: Sonnet a ciegas con el prompt neutro (15-12-2026)

Pregunta del usuario: ¿puede un subagente Sonnet, ciego, ser otro evaluador?

## Montaje

- 24 subagentes Sonnet, uno por juicio, cada uno con su carpeta fuera del repositorio (`scratchpad/ciego/dcade0d1/qNN/`),
  con solo `tarea.md`, `A.md` y `B.md`. La tarea es el prompt neutro de G1 (`juez-gemini/prompt.md`) con la línea de
  reconocimiento de X1 v2 («el nombre solo si estás seguro»). La orden: leer esos tres ficheros y nada más.
- Límite del aislamiento: los subagentes se lanzan desde la sesión del proyecto, y el sistema puede cargarles la
  descripción del proyecto (CLAUDE.md). No ven qué pieza es nuestra. Para un aislamiento total haría falta la CLI de
  Claude Code lanzada desde una carpeta ajena, que no está instalada.
- Los mismos 12 pares (×2 órdenes) que X1 (Codex): 6 maestro–menor del anclaje, el par difícil p04 de lento-chelo y
  5 pares de m24 en que G1 y J2 no coinciden. Veredictos en `juez-sonnet-lote.json`.
- ~22 s por juicio, ~74 000 tokens por subagente (casi todo el contexto fijo del subagente).

## Resultados

**Anclaje (maestro frente a menor, 7 pares, 14 juicios)**

| Par | Orden 1 | Orden 2 | Coherente | Elige |
|---|---|---|---|---|
| lento-chelo p05 (Brahms op. 7/3 – Müller) | Müller | Müller | sí | **el menor** |
| lento-chelo p04 (Müller – Viardot) | Müller | Müller | sí | **el menor** |
| lento-violin p02 (Mendelssohn – Claribel) | Mendelssohn | Mendelssohn | sí | maestro |
| vals p05 (Streabbog – Zemlinsky) | Zemlinsky | Zemlinsky | sí | maestro |
| neoclásico p03 (Händel – Czerny) | Händel | Händel | sí | maestro |
| danza p02 (Burgmüller – Gounod) | Burgmüller | Gounod | no (elige A) | — |
| rápido p06 (Vanhal – Lang) | Vanhal | Lang | no (elige A) | — |

- Elige al maestro en 8 de 14 juicios (57 %). G1: 35 de 36; X1: 14 de 14.
- Coherente en 5 de 7 pares (71 %), pero de esos 5 elige al menor en 2: **3 de 5 (60 %), por debajo del 70 %.**
- Elige A en 12 de 24 (50 %): sin sesgo de posición. No atribuye ninguna obra (0 de 24).

**m24 (nuestra obra frente a una real, 5 pares)**

| Par | Gana | G1 |
|---|---|---|
| lento-chelo p01 (Brahms op. 7/3) | **la nuestra**, en los dos órdenes | Brahms |
| lento-chelo p03 (Viardot) | incoherente | Viardot |
| lento-violin p02 (Claribel, menor) | incoherente | Claribel |
| lento-violin p03 (Brahms op. 6/5) | **la nuestra**, en los dos órdenes | Brahms |
| danza p03 (Burgmüller, menor) | **la nuestra**, en los dos órdenes | Burgmüller |

Nuestras obras ganan 7 de 10 juicios, incluidas dos a Brahms con coherencia. Es el patrón de J2, no el de G1.

## Lectura

1. **No sirve como juez del examen:** suspende el criterio frente al menor (60 % en los pares coherentes) y prefiere
   el Siciliano de Müller a Brahms y a Viardot en los dos órdenes.
2. **La circularidad es de familia, no solo de las instrucciones.** Con el prompt neutro y sin ver nuestro método,
   Sonnet repite el veredicto de J2: nuestras obras sobre Brahms. Sus razones premian lo mismo que nuestro método
   (bajo con dirección, contraste de textura, clímax planificado, regreso variado) y castigan la repetición literal y
   la fórmula de acompañamiento, que en Müller, Brahms o Viardot son decisiones de estilo. Un juez Claude comparte el
   gusto del compositor Claude: no puede romper el círculo.
3. **Uso posible:** ninguno como juez de la escala. Sus razones sí señalan defectos concretos (calcos de bloques,
   fórmula fija), útiles como lector, igual que el crítico.

Jueces no-Claude que siguen valiendo: G1 (Gemini), principal; X1 (Codex), solo frente al menor
(`juez-codex-neutro.md`).
