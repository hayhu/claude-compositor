# Calibración de la gramática local (`analisis_gramatica.py`)

Seis avisos de gramática local, sacados de la evaluación del Vals del último baile y de sus dos críticas
(`obras/2026-12-15-vals-del-ultimo-baile/`): `[cadencia de fórmula]`, `[sin apoyaturas]`, `[diatonismo plano]`,
`[cromatismo de catálogo]`, `[piano cambiante]` y `[salto de manual]`. Se calibraron como la banda del bajo
(`calibracion-bajo.md`): el aviso se da solo fuera de la banda de los maestros, y en ≤ 10–15 % de ellos.

- Código: `herramientas/analisis_gramatica.py`. Lo llama `analisis_oficio.comprobar` tras `analisis_bajo`, y
  añade la tabla «Gramática local» al informe.
- Calibración: `python -I herramientas/calibrar_gramatica.py [--rehacer] [--md …]`. Caché en
  `salida/_calibracion-gramatica.json`.
- Tablas completas: [calibracion-gramatica-tablas.md](calibracion-gramatica-tablas.md).
- Pruebas: `herramientas/pruebas/gramatica-*.ly` (6 sembradas y un control); el caso está en
  `test_analizar.probar_gramatica_local`.

## Corpus y grupos

| Grupo | n | Qué es |
|---|---:|---|
| Maestros | 168 | `repertorio/corpus.toml` (corregido); con ellos se fijan los umbrales |
| Maestros pedagógicos | 32 | `corpus-pedagogico.toml`, grupo de maestros (piezas fáciles de maestros) |
| Menores | 51 | `corpus-pedagogico.toml`, grupo menor (Burgmüller op. 100 y otros) |
| Pastiches de melodía | 46 | `discriminador-superficie/pastiches/`: melodía de LLM sobre el acompañamiento del maestro, con sus originales |
| Pastiches de acompañamiento | 30 | `discriminador-armonia-capas/pastiches/`: melodía del maestro con el acompañamiento de LLM, con sus originales |
| Nuestras obras | 13 | Incluye el Vals, el Rondó y el Scherzo (v2 y v3) |

Los pastiches son fragmentos de 16–24 compases, y casi nunca llegan al mínimo de datos de un aviso. Sirven por
pares (pastiche frente a su original, mismos compases), no por tasa.

### Estilo y carácter

- Estilo por compositor:
  - **barroco**: Bach, Händel, Vivaldi, Petzold;
  - **clásico**: Haydn, Mozart, Beethoven, Clementi, Dussek, Vanhal, Pleyel, Müller, Kuhlau, Czerny;
  - **romántico**: el resto.
- En nuestras obras, el estilo es el `obra.estilo` del plan.
- Carácter: rápido si hay 100 negras/min o más, como en `analisis_global`.

## Qué se mide

### Base: tonalidad local y armonía

- **Tonalidad local**: Krumhansl–Kessler por ventana de compases, suavizada con Viterbi (cambiar cuesta 0,30) y
  un pequeño bono para la tonalidad de la obra.
- **Acordes**: un reconocedor por plantillas, adaptado de `comun.py`.
  - Trabaja por compás, y lo parte en mitades o pulsos si así puntúa mejor.
  - La melodía pesa 0,3.
  - Bajo de vals: si el bajo cae en un ataque de varias notas del pentagrama grave (el «pa-pa»), se toma la nota
    grave anterior del compás (el «oom»).
- **Melodía**: la línea alta del pentagrama que el plan da como melodía. En el corpus, la que da la ficha. Si esa
  parte calla en un compás, se usa la del solista.

### Cadencias (Caplin)

- **Llegada**: un tiempo fuerte con el acorde en estado fundamental, analizado pulso a pulso hasta dos compases
  atrás.
- **Cuándo cuenta**:
  - si la melodía cierra frase (silencio, nota final o nota larga);
  - o, en auténticas y rotas, si la melodía cae en nota del acorde y la progresión es cadencial (6/4, bajo por
    semitono o predominante).
- **Clasificación**:
  - tipo: auténtica, plagal, semicadencia, frigia o rota;
  - 6/4 cadencial, sí o no;
  - dominante: V, V7 o vii°;
  - bajo cromático hacia la dominante (♯4 o ♭6), sí o no.
- **Cadencias repetidas**: las de un regreso literal (la misma melodía en los dos compases anteriores y en la
  llegada) se cuentan una vez.
- **Medida del aviso** (`formula_top_pct`): la fracción de cadencias distintas que usa la fórmula más frecuente.
  Pide al menos 5 cadencias.

### Apoyaturas (`apoy`)

- Fracción de las notas de la melodía en tiempo fuerte que son una disonancia acentuada: fuera del acorde y de lo
  que suena en el acompañamiento, y resuelta por 1–2 semitonos a una consonancia.
- Cuenta apoyaturas y retardos (retardo: la nota viene preparada). La nota de paso acentuada va aparte, en
  `disonancias`.

### Cromatismo (`crom_16`)

Sucesos cromáticos por cada 16 compases, de dos clases:

- **acordes cromáticos** de un pulso o más: dominantes secundarias, préstamo modal, napolitana, 6.ª aumentada y
  otros;
- **notas cromáticas de la melodía** (fuera de la escala local) a las que se llega o de las que se sale por
  semitono.

### Figura del piano (`figura_tolerante`)

- Compases que dura de media la figura del acompañamiento.
- La figura sigue si los ataques de dos compases seguidos comparten al menos ⅔ de su unión. La medida idéntica
  de `analisis_economia` (`figura_piano`) se rompe con una sola nota de paso y no separa.

### Salto de manual (`manual`)

- Saltos de 4.ª a 6.ª (5–9 semitonos) dentro de la frase.
- Cuenta la fracción que llega a una nota más larga que la de partida, de un pulso o más, y acentuada: en tiempo
  fuerte, o de dos pulsos o más (acento agógico, como la blanca del vals en el 2.º tiempo).
- El relleno por grado inmediato (`manual_relleno`) y la versión estricta (tiempo fuerte + relleno,
  `manual_estricto`) se miden, pero casi nunca pasan en nadie (P90 ≤ 0,07): no sirven como aviso.

## Umbrales

### Cómo se fijan

- «Demasiado» es el P90 de los maestros del mismo estilo y carácter; «demasiado poco», el P10.
- Con menos de 12 maestros en la casilla, se usa el estilo entero (es el caso del barroco).

| Aviso (medida) | barroco lento · rápido | clásico lento · rápido | romántico lento · rápido |
|---|---|---|---|
| `[cadencia de fórmula]` (fórmula más frecuente >) | 78 % · 78 % | 68 % · 46 % | 56 % · 60 % |
| `[sin apoyaturas]` (apoyaturas y retardos <) | no se da | 2 % con ≥ 48 notas | ninguna (< 0,5 %) con ≥ 80 notas |
| `[diatonismo plano]` (crom/16 c. <) | 5,1 | 6,0 · 5,1 | 3,9 · 2,9 |
| `[cromatismo de catálogo]` (crom/16 c. >) | 21,2 | 14,4 · 14,6 | 18,8 · 16,5 |
| `[salto de manual]` (manual >) | 20 % · 18 % | 12 % · 29 % | 36 % · 19 % |

`[piano cambiante]` se calibra por textura y no por estilo. Es la figura tolerante por debajo del P10 de los
maestros:

| Textura | Mediana | Umbral (<) |
|---|---:|---:|
| Cuerda y piano | 2,8 compases | 2,37 |
| Piano solo | 2,8 compases | 1,45 |
| Conjunto | 2,4 compases | 1,68 |

### Apoyaturas: por qué no hay P10

- El P10 es 0 en casi todas las casillas: muchos maestros no tienen ninguna apoyatura detectada en el tiempo
  fuerte.
- Maestros con apoyatura cero:
  - romántico: un 26 % con ≥ 24 notas, un 20 % con ≥ 48 y un 12 % con ≥ 80. Son Schumann op. 68, Grieg,
    Mendelssohn op. 53 n.º 5 y Dvořák op. 75 n.º 2–3: melodías de nota del acorde.
  - barroco: un 36 %.
  - clásico: solo un 3 %.
- Por eso el aviso es distinto en cada estilo:
  - clásico: menos de un 2 % con ≥ 48 notas (un 11 % de los maestros);
  - romántico: ninguna, con ≥ 80 notas (un 12 %);
  - barroco: no se da.
- **La hipótesis de que «la apoyatura es la firma romántica» no se sostiene en el corpus.** La mediana romántica
  (0,04–0,05) es la misma que la clásica (0,07).
- Lo que sí se sostiene es que **el pastiche se apoya menos que el original**. En los pares de melodía:
  - apoyaturas: el pastiche tiene menos en 24 pares y más en 13 (medianas 0,03 frente a 0,06);
  - disonancias acentuadas: menos en 29 y más en 12.

## Tasas de aviso por grupo

| Grupo | n | fórmula | sin apoy. | diatón. | catálogo | piano | salto | alguno |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Maestros | 168 | 7 % | 7 % | 11 % | 10 % | 9 % | 10 % | 41 % |
| Maestros barrocos | 24 | 4 % | 0 % | 8 % | 8 % | 12 % | 8 % | 33 % |
| Maestros clásicos | 66 | 11 % | 11 % | 11 % | 11 % | 8 % | 11 % | 44 % |
| Maestros románticos | 78 | 4 % | 5 % | 12 % | 10 % | 9 % | 9 % | 41 % |
| Maestros pedagógicos | 32 | 3 % | 0 % | 16 % | 3 % | 16 % | 6 % | 38 % |
| Menores | 51 | 4 % | 18 % | **43 %** | 2 % | 6 % | 10 % | 59 % |
| Pastiches de melodía (fragmentos) | 46 | 0 % | 0 % | 9 % | 0 % | 2 % | 2 % | 13 % |
| Originales de esos pastiches | 46 | 0 % | 0 % | 7 % | 2 % | 4 % | 4 % | 13 % |
| Pastiches de acompañamiento (fragmentos) | 30 | 7 % | 0 % | 7 % | 0 % | 0 % | 10 % | 23 % |
| Originales de esos pastiches | 30 | 0 % | 0 % | 3 % | 0 % | 3 % | 13 % | 20 % |
| **Nuestras obras** | 13 | 8 % | 0 % | 8 % | 0 % | **31 %** | **15 %** | 38 % |

Cada aviso se queda en el 7–12 % de los maestros. Cuatro de cada diez maestros dan alguno: los seis avisos miden
cosas casi independientes. Lo que separa cada aviso:

- **`[diatonismo plano]`** separa al maestro del menor: 11 % frente a 43 %.
  - Lo mismo, en continuo: acordes cromáticos por cada 16 compases, maestros 5,9 [P10–P90: 2,4–10,0] y menores
    2,8 [1,2–4,3].
  - **Nuestras obras están con los menores: 3,4 [2,5–4,3].** Solo el Scherzo v2 cae fuera de la banda, pero todas
    están en el tercio bajo del maestro (percentil 9–41 en acordes cromáticos).
  - El tiempo en I, IV y V (`primarios`) da lo mismo: maestros 0,63 y menores 0,79. Nuestras obras dan 0,67.
- **`[salto de manual]`** es la señal más fuerte de nuestras obras: Vals 0,67, Romanza en sol 0,50 y Romanza en
  vela 0,33 (esta, dentro de la banda romántica lenta, que llega al 0,36).
  - La mediana del maestro es 0,05.
  - En los pares, el pastiche no tiene más saltos de manual (13 frente a 15). Sí tiene menos saltos ligeros (32
    pares de 45; medianas 0,70 frente a 0,88): el pastiche salta menos fuera del pulso.
- **`[piano cambiante]`** salta en el 31 % de nuestras obras: Vals, Romanza en sol, Humoresque y Scherzo v2.
  - El pastiche de acompañamiento se equivoca al revés: su figura dura más (8,0 frente a 2,7 compases, en 22
    pares de 30). Por eso el aviso es solo por abajo.
  - La cifra del estudio de anatomía (maestros ~2,9 compases) es la mediana de cuerda y piano con la medida
    tolerante: 2,8. Con la medida idéntica, 1,8; con esa, el Vals (1,6) no se distingue.
- **`[cadencia de fórmula]`** no separa grupos: maestros 0,36, menores 0,40 y nuestras 0,31.
  - Avisa a la Romanza en vela (V7–I en 4 de 7 cadencias).
  - En los fragmentos de pastiche, la fórmula domina (0,67–1,00), pero el original también.

## Qué dicen del Vals del último baile

Romántico, rápido, cuerda y piano.

- **Avisa de `[salto de manual]`**: 10 de 15 saltos de 4.ª–6.ª (67 %) caen en una nota larga y acentuada (c. 6,
  8, 11, 14, 16, 22, 55, 66, 68, 71). El P90 del romántico rápido es 19 %, así que está muy fuera de la banda:
  es el «salto de manual» que vio la crítica.
- **Avisa de `[piano cambiante]`**: la figura del piano dura 1,9 compases (tolerante; 1,6 con la idéntica)
  frente a un P10 de 2,37 en cuerda y piano.
- **Cadencias: dentro de la banda.** 12 cadencias distintas en 8 fórmulas.
  - La fórmula más frecuente, Cad64–V7–I, va en el 25 % (umbral 60 %).
  - La llegada Cad64–V7 está en 6 de 12 (50 %; P90 del maestro 0,77).
  - El 6/4 cadencial, en el 50 % (P90 0,59).
  - Conclusión: las seis llegadas por Cad64–V7 que señaló la crítica son normales en el maestro romántico. El
    defecto no es la fórmula, sino lo que la rodea.
- **Apoyaturas: dentro de la banda.** 4 de 81 tiempos fuertes (4,9 %, percentil 57 del romántico).
- **Cromatismo: dentro de la banda.** 6,6 por cada 16 compases (banda 2,9–16,5). Pero son 3,0 acordes cromáticos
  (percentil 19 del romántico), casi todos dominantes secundarias (14 de 19): el «diatónico y de acordes
  primarios» de la crítica sale como vocabulario cromático estrecho y escaso, no como ausencia.

## Rondó y Scherzo

- **Rondó brillante: ningún aviso.**
  - 16 cadencias.
  - Apoyaturas, 0,069.
  - Cromatismo, 5,6, con 3,4 acordes cromáticos: tercio bajo.
  - Figura, 2,6.
  - Saltos de manual, 0,04.
- **Scherzo del reloj v2: `[diatonismo plano]` y `[piano cambiante]`.**
  - Cromatismo, 2,2 (umbral 2,9).
  - Figura, 2,1.
  - Apoyaturas, 0,007 (1 de 136): la más baja de nuestras obras, pero no llega a cero.
- **Scherzo del reloj v3: ningún aviso.**
  - Cromatismo, 3,5.
  - Figura, 2,8.

## Límites

- **El reconocedor de acordes es por plantillas.** En texturas contrapuntísticas (Bach) o con muchas notas de
  adorno, el cromatismo se sobrestima. Los «cromatismo de catálogo» del Air y del Adagio del Brandeburgués
  vienen de ahí.
- **La melodía del corpus es la de la ficha.** En piano solo, la línea alta de la m.d. Sus apoyaturas dependen de
  que la armonía la lleve la m.i.
- **El barroco tiene pocos maestros** (24; 4–11 con cadencias suficientes): sus umbrales son del estilo entero.
- **Los pastiches son fragmentos.** No llegan a los mínimos de datos, y solo valen por pares.
