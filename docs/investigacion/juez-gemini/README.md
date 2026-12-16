# Juez de texto G1 (Gemini por Antigravity CLI) para el examen fijo, 15-12-2026

**Por qué.** J2, el juez del examen (`examen/`), es circular: sus instrucciones piden lo mismo que el método enseña al
compositor (bajo como línea, cima reservada, repetición que cambia una capa). En la línea base m24 pone nuestras obras
a la altura de los maestros: lento-chelo +0,91 (`docs/investigacion/examen-m24-linea-base.md`). Hace falta un juez que
no sea Claude y que use un criterio neutro, para confirmar o desmentir esa posición.

**Resumen.**
- **G1 es un juez válido.** Entre un maestro y el menor de su encargo elige al maestro en 35 de 36 juicios, y en
  27 de 27 en modo estricto. Es coherente entre los dos órdenes en 17 de 18 pares y no tiene sesgo de posición
  (elige A en el 47 %).
- **G1 desmiente a J2.** En los 22 juicios de m24 que dio tiempo a hacer, la obra del método gana 1. En lento-chelo
  y lento-violin pierde los 7 juicios estrictos de cada uno, también contra el menor. Su posición frente a los
  maestros queda por debajo con el IC entero: −2,58 (−4,69 a −0,46) y −2,68 (−4,79 a −0,58). J2 las ponía en
  +0,91 y +0,10.
- **La cuota cortó la fase 3** en el juicio 23 de 48. Faltan 26 juicios: 2 de la danza y los 8 de vals,
  rápido-brillante y neoclásico.

## 1. El juez

- **Prompt neutro:** [`prompt.md`](prompt.md). Dice el carácter del encargo (el campo `juez` de
  `examen/encargos.toml`) y que una pieza es de un compositor de primera fila y la otra de un menor o de un imitador.
  Pregunta «¿Cuál es mejor música?» y prohíbe ejecutar comandos y escribir ficheros. El bloque final tiene el formato
  que lee `herramientas/juicios.py`: `Mejor` · `Confianza` · `Por qué` (con compases) · `¿Reconoces alguna?`. No
  usa el vocabulario de J2 ni del método: no habla de bajo, capas, cima, superficie ni estructura.
- **Montaje:** [`g1.py`](g1.py). Cada juicio va en `tools/kit-gemini/<ficha>/qNN/`, con solo `A.md` y `B.md`: copias
  sin cambios de `A-completa.md` y `B-completa.md` del kit del examen (anónimas, transportadas, con la grafía
  igualada). Ninguna ruta lleva «examen», «m24» ni «anclaje». `agy.exe -p` se lanza desde esa carpeta, en una sesión
  nueva, con 3 juicios en paralelo y unos 3–4 minutos por juicio. No se envió nada más del repositorio.
- **Registro:** `evaluacion/juicios.jsonl`, con juez `G1`, familia `gemini`, modelo `agy` y pregunta `examen`. El
  kit es el del examen (`examen/<encargo>/<ronda>`) y el id es `…#orden<n>/G1-pNN`. Las respuestas en bruto están en
  [`respuestas/<encargo>/<ronda>/pNN-oN.md`](respuestas/). No hizo falta normalizarlas: las 58 traen el bloque final
  que el parser espera, a la primera. `python -m herramientas.juicios validar`: 749 juicios, 0 errores.
- **Variante 2 del prompt** ([`prompt-v2.md`](prompt-v2.md), con una ficha de cada pieza antes del veredicto): **no se
  usó**, porque la variante 1 pasó la fase 2.

## 2. Fase 2: validez frente a un criterio independiente (maestro frente a menor)

Son los 18 pares del anclaje que enfrentan una referencia maestra con la menor de su encargo, las dos en estado
`listo`, cada uno en los dos órdenes (36 juicios). El papel de cada pieza sale de `examen/referencias.toml`, no de
ningún juez.

| Encargo | Juicios | Elige al maestro | Pares en los dos órdenes | Coherentes | Coherentes con el maestro | Elige A | Nombra una obra |
|---|---:|---:|---:|---:|---:|---:|---:|
| lento-chelo | 6 | 5/6 (83 %) | 3 | 2/3 (67 %) | 2/2 (100 %) | 2/6 (33 %) | 2 |
| lento-violin | 6 | 6/6 (100 %) | 3 | 3/3 (100 %) | 3/3 (100 %) | 3/6 (50 %) | 1 |
| danza-compuesta | 6 | 6/6 (100 %) | 3 | 3/3 (100 %) | 3/3 (100 %) | 3/6 (50 %) | 2 |
| vals | 6 | 6/6 (100 %) | 3 | 3/3 (100 %) | 3/3 (100 %) | 3/6 (50 %) | 0 |
| rapido-brillante | 6 | 6/6 (100 %) | 3 | 3/3 (100 %) | 3/3 (100 %) | 3/6 (50 %) | 3 |
| neoclasico | 6 | 6/6 (100 %) | 3 | 3/3 (100 %) | 3/3 (100 %) | 3/6 (50 %) | 1 |
| **total** | **36** | **35/36 (97 %)** | **18** | **17/18 (94 %)** | **17/17 (100 %)** | **17/36 (47 %)** | **9** |

- **Sin los juicios que nombran una obra** (modo estricto), elige al maestro en **27 de 27**.
- **El único fallo** es el de lento-chelo p04/o2 (Viardot frente a Müller). G1 elige el Siciliano de Müller, que es el
  menor, y lo atribuye a Schumann (op. 68 n.º 11). En el otro orden había elegido a Viardot con confianza 5.
- **Criterio para seguir** (coherencia ≥ 70 % y maestro en ≥ 70 % de los juicios coherentes): **se cumple de sobra**.
- **J2 en los mismos pares maestro–menor** (sus juicios del anclaje): elige al maestro en 17 de 20 (85 %). Entre
  órdenes es coherente en 28 de 35 pares (80 %), contando el anclaje y m24-r1, y elige A en el 50 %. En este criterio
  independiente, G1 separa al maestro del menor al menos tan bien como J2.

## 3. Fase 3: la línea base m24 (cortada por la cuota)

Escala Bradley–Terry en modo estricto, con `escala_bt.py`, igual que `examen.py`. Se quitan los juicios que nombran o
atribuyen una obra. «Frente a los maestros» es la fuerza de la obra menos la media de los maestros de su componente,
en logits, con el IC al 95 %. Para G1 hay dos versiones de la escala: solo con sus juicios de m24-r1, y con sus juicios
del anclaje (maestro–menor). Para J2 se usan los juicios de la línea base: anclaje, humo y m24-r1. Reproducen las
cifras de `examen/informe.md` y de `examen-m24-linea-base.md`.

| Encargo | G1: ganados (m24-r1, estricto) | G1 frente a los maestros (solo m24-r1) | G1 frente a los maestros (con anclaje) | G1 frente al menor | J2: ganados (m24-r1) | J2 frente a los maestros | J2 frente al menor |
|---|---:|---|---|---|---:|---|---|
| lento-chelo | 0 de 7 | −2,08 (−4,18 a +0,02) | **−2,58 (−4,69 a −0,46)** | −1,22 (−3,45 a +1,01) | 6 de 7 | +0,91 (−0,93 a +2,74) | +2,76 (+0,16 a +5,35) |
| lento-violin | 0 de 7 | −2,08 (−4,18 a +0,02) | **−2,68 (−4,79 a −0,58)** | −1,10 (−3,28 a +1,08) | 5 de 8 | +0,10 (−1,41 a +1,62) | +1,62 (−0,74 a +3,97) |
| danza-compuesta | 1 de 4 | −1,49 (−4,10 a +1,12) | −1,74 (−4,03 a +0,56) | +0,20 (−1,95 a +2,34) | 5 de 8 | −0,03 (−1,64 a +1,58) | +2,10 (−0,17 a +4,38) |
| vals | — (cuota) | — | — | — | 4 de 7 | −0,14 (−1,84 a +1,57) | +0,91 (−1,21 a +3,02) |
| rapido-brillante | — (cuota) | — | — | — | 3 de 8 | −1,18 (−2,80 a +0,44) | +1,43 (−0,77 a +3,64) |
| neoclasico | — (cuota) | — | — | — | 2 de 7 | −1,47 (−3,28 a +0,34) | +1,15 (−1,04 a +3,34) |

**En bruto, G1 da a la obra del método 1 victoria en 22 juicios** (los 8 de lento-chelo, los 8 de lento-violin y 6
de la danza). La única victoria es frente a Burgmüller, el menor de la danza, en p03/o1, con confianza 4. En el otro
orden gana Burgmüller, también con confianza 4: es el único par incoherente de m24. Los otros 10 pares de m24 son
coherentes, todos contra la obra del método.

**Correlación de rangos con J2:** con 3 encargos sale ρ = −0,50, y no significa nada.
- G1 los ordena, de peor a mejor: lento-violin < lento-chelo < danza.
- J2: danza < lento-violin < lento-chelo.

Lo que sí se ve: el encargo en que J2 nos ponía mejor, **lento-chelo (+0,91)**, es en el que G1 nos pone peor, por
debajo incluso del menor. La pregunta «¿coinciden en qué encargos estamos peor?» queda abierta: faltan justo vals,
rápido y neoclásico, que J2 ya ponía por debajo.

### Lo que G1 reprocha a las obras m24

Las razones de G1 se repiten de un juicio a otro y citan compases concretos.
- **Repetición literal o en bloque:**
  - lento-chelo: «copia literalmente c. 3–8 en c. 11–16»;
  - lento-violin: «repite casi literalmente la misma melodía tres veces (c. 1–6, c. 9–14 y c. 25–30)»;
  - danza: «c. 9–12 calca c. 1–4».
- **Acompañamiento mecánico, de patrón fijo.**
- **Tropiezos de conducción de voces y de escritura pianística:**
  - lento-chelo: las dos manos chocan en el mismo D3 (c. 18 y c. 38); choques al rearmonizar el regreso sobre el bajo
    cromático (c. 33 y c. 36); B♭3 contra F♯4 en la coda (c. 39); la séptima G4 se abandona sin resolver (c. 28–29);
  - danza: un G5 sostenido sobre la dominante en la semicadencia (c. 8).

A los maestros les elogia el diálogo entre instrumentos, la imitación, la armonía cromática dirigida hacia el clímax y
los regresos transformados.

Es casi lo contrario de la vara de J2. J2 premia la «repetición en bloque con un cambio colocado» y el bajo que se
mueve. G1 lee esa repetición como calco y oye los choques que produce el bajo cromático añadido al regreso.

## 4. Sesgo, coherencia, reconocimientos y cuota

- **Sesgo de posición:** G1 elige A en 27 de 58 juicios (47 %); J2, en el 50 %.
- **Coherencia entre órdenes:** 27 de 29 pares (93 %); J2, 80 %.
- **Confianza:** G1 pone 5 en 56 de 58 juicios y 4 en los otros dos (los dos de danza p03 de m24). No está calibrada:
  no sirve como peso.
- **Reconocimientos:** G1 nombra una obra en 13 juicios; en modo estricto quedan todos fuera.
  - **Correctos:**
    - Schubert D 772, 2 veces;
    - Beethoven op. 69, 1 vez;
    - Händel HWV 361, 1 vez: el parser lo clasifica como «atribuye» porque busca «handel» y G1 escribe «Händel».
  - **Con el compositor bien y la obra mal:** Beethoven, 2 veces (op. 5/2 y op. 24 por op. 69 y op. 52/4).
    `juicios.py` los cuenta como «reconoce una obra».
  - **Falsos:**
    - Müller como Schumann op. 68/11;
    - Claribel como Dvořák op. 75/1;
    - Händel como Corelli op. 5/9, 3 veces;
    - Brahms op. 6/5 como Schumann op. 113/4 (lento-violin, m24-r1 p03/o2);
    - Bach BWV 817 como BWV 1012.
  - **Beethoven en el rápido:** G1 nombra a Beethoven en 3 de los 6 juicios del anclaje del rápido. Con la regla del
    examen («más de 1 de cada 4»), las dos referencias de Beethoven estarían **reconocidas por G1**. Si G1 entra en
    el panel, conviene revisarlas.
- **Cuota:** se planearon 84 juicios (36 de anclaje y 48 de m24) y se hicieron **58**. El juicio q23 (danza p04/o1)
  chocó con «Individual quota reached… Resets in 2h14m» hacia las 18:50 del 15-12-2026.
  - **Faltan 26 de m24:** danza p04 (2), vals (8), rápido-brillante (8) y neoclásico (8).
  - **Para reanudar,** cuando vuelva la cuota: `python docs/investigacion/juez-gemini/g1.py correr m24`. Salta los
    juicios ya registrados. Después, `g1.py analizar` y `python -m herramientas.juicios validar`.

## 5. Conclusión

1. **G1 es un juez válido para la pregunta independiente.** Separa al maestro del menor (97 %, y 27 de 27 en modo
   estricto), es coherente entre órdenes (94 %) y no tiene sesgo de posición. Lo hace al menos tan bien como J2 (85 %),
   con un prompt que no conoce nuestra teoría.
2. **G1 desmiente la posición de m24 que da J2,** al menos en los tres encargos medidos:
   - en lento-chelo y lento-violin, nuestras obras pierden con todo, incluido el menor;
   - el IC frente a los maestros excluye el 0 y deja fuera las estimaciones de J2 (+0,91 y +0,10);
   - en la danza pierde 3 de 4 juicios estrictos.

   **Es la señal que pedía la línea base:** «si un juez independiente pone el lento de violonchelo por debajo de los
   maestros y J2 por encima, la escala de J2 está inflada por circularidad». Lo está.
3. **Cautelas:**
   - son pocos juicios (7–8 por obra) y faltan tres encargos;
   - G1 sabe que hay un imitador en cada par, y puede reconocer en la regularidad de las obras del método la marca de
     una máquina. Pero eso es justo lo que oiría un músico;
   - el menor de lento-chelo es una pieza de piano solo (referencia provisional);
   - G1 es otro LLM, no un músico. Sus razones sí son concretas y comprobables en la partitura: los choques de c. 18,
     33, 36 y 39 del lento-chelo m24 se pueden verificar.
4. **Qué hacer:**
   - completar los 26 juicios cuando vuelva la cuota;
   - meter G1 en el panel del examen como juez no-Claude (la meta de la revisión experta);
   - revisar en las obras m24 los defectos que nombra: calco de bloques y choques del bajo cromático al regresar. Son
     defectos que J2, por construcción, no ve.

## 6. Aviso: el informe del examen ya mezcla jueces

`herramientas/examen.py` (`Examen.juicios`, `analizar_encargo`, `informe`) toma **todos** los juicios de pregunta
`examen` de un encargo, sin filtrar por juez. Ahora que G1 está en el registro con esa pregunta y los kits del examen,
`examen.py informe` mezcla J2 y G1.
- Medido sin escribir nada, lento-chelo m24 pasa de +0,91 a −0,35 frente a los maestros.
- Ese número incluye también las rondas `ext-*` que otro proceso añadía mientras tanto.

**Antes de regenerar `examen/informe.md`**, `examen.py` necesita un filtro `--juez` (o un juez por informe). No he
tocado `herramientas/`.

## Ficheros

| Fichero | Qué hay |
|---|---|
| `prompt.md`, `prompt-v2.md` | El prompt neutro (usado) y la variante con ficha (no hizo falta) |
| `g1.py` | `lote`, `correr` (reanudable, para con la cuota), `reanotar` y `analizar` (las tablas de este informe) |
| `lote-anclaje.json`, `lote-m24.json` | La clave de cada juicio (qNN → par, A, B). Fuera de las carpetas del juez |
| `estado-*.json`, `log-*.txt` | Estado y registro de cada lote (qué se registró y qué quedó pendiente por la cuota) |
| `respuestas/<encargo>/<ronda>/pNN-oN.md` | Las 58 respuestas en bruto de G1 |
