# La escala de cada regla

Cuándo leerlo: de consulta, en **F3 y F6** antes de aplicar una regla de forma o de textura, y en **F8–F9** antes de
corregir un aviso.

**Por qué existe.** Una regla aplicada a la escala que no es produce el defecto contrario al que corrige:
- **el Scherzo del reloj** leyó «repite el bloque» en todas las escalas, y le salió repetición anidada;
- **el Vals del último baile** leyó la matriz de contraste, que es por sección, fila a fila, compás a compás. Le
  salió un catálogo: el piano cambiaba de papel cada 1,6 compases, frente a 2,9 en las obras reales.

Cada regla vale **a su escala y a ninguna otra**. A las demás escalas se les aplica la suya.

## Las escalas

| Escala | Qué es |
|---|---|
| **Nota** | una nota o un pulso: su altura, su duración, dónde cae |
| **Compás** | un compás o un pulso estructural (medio compás en 4/4 y 2/2; un compás en 3/4 y 6/8) |
| **Frase** | 4–16 compases: el tema, su consecuente y **la repetición inmediata dentro del tema** |
| **Sección** | un bloque de la forma (A, B, la retransición, la coda) |
| **Regreso** | un bloque de ≥ 4 compases que vuelve a ≤ 40 compases (**regreso interno**), o más lejos |
| **Obra** | la obra entera, o ventanas fijas (por 16 o 32 compases) que se cuentan en toda ella |

## Qué regla, a qué escala

La escala de cada regla está en el canon (`references/reglas.toml`): campo `escala`, y `mala_lectura` con el defecto
que sale de leerla a otra escala. Los paquetes de lectura (`paquetes/lento.md`, `paquetes/rapido.md`) la traen
junto a cada regla. Las que más se han leído mal:

| Regla | Su escala | Leída a otra escala |
|---|---|---|
| `rep.inmediata` | frase (el consecuente, dentro del tema) | en cada regreso de la obra |
| `rep.regreso` | regreso interno | en la repetición del consecuente: la rearmonización del pastiche |
| `rep.densidad` | obra (ventana de 32 c.) | «repite el bloque» en todas las escalas: repetición anidada |
| `rep.matriz` | sección (material) | compás a compás: un catálogo |
| `tex.figura` | sección | el piano socio como un papel nuevo en cada compás |
| `forma.asimetria` | sección, sin la primera exposición | romper la primera exposición del tema |
| `mel.salto`, `mel.apoyaturas` | uno por frase; 2–3 momentos de la obra | la firma de cada frase |
| `sup.suelos-rapido` | obra (por 16 c.) | cambiar de figura en cada compás para «tener vocabulario» |
| `arm.color-lento` | obra (color de paso) y clímax (color firma) | quitar todo el color para guardar el clímax |
| `piano.voz-interior` | sección (qué papel); compás (se mueve en la nota larga del solista) | la m.d. muda porque «la figura se sostiene» |
| `clim.sitio` | obra, por carácter | adelantar el clímax de un lento para entrar en el rango del validador |

## Por carácter: lo lento

Muchas reglas se midieron sobre todo en lo rápido. El Nocturno de las dos orillas, el primer lento del
método (`obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`), muestra cuatro que en lo lento se leen de otra manera:

- **El contraste de B.** En los 72 lentos del corpus, B cambia el perfil de duraciones 0,37 de mediana [P10 0,13]
  (`calibracion-forma.md`): muchos maestros lentos **no** cambian el ritmo en B. Cambian la textura y el número de
  voces que cantan:
  - Schumann, op. 28 n.º 2, c. 17–25: el mismo largo–corto; la melodía sube a la voz superior y el bajo pasa a 8.as
    por grados;
  - Dvořák, op. 75 n.º 4, c. 21–29: la misma célula; el violín en dobles cuerdas (3.as y 6.as), con su segunda voz
    propia, y el bajo como pedal en el tiempo fuerte;
  - Mendelssohn, op. 19 n.º 6, c. 26–29: la barcarola se para; bajo en 8.as en el tiempo y acordes a contratiempo
    en la m.d.

  **Regla** (`forma.b-lento`). En lo lento, B contrasta en **al menos dos columnas de la matriz**, y una de ellas es la **textura con
  una segunda línea que canta** (contracanto de la m.d., dobles cuerdas, el tema en el piano y la cuerda en
  contrapunto). El ritmo propio es una opción, no la obligación. Si B cambia el ritmo a notas iguales, necesita esa
  segunda línea. Sin ella suena a coral. Las dos críticas del Nocturno discrepan en el remedio (la 1, marcar el 6/8;
  la 2, negras con puntillo y una línea de la m.d.), pero las dos piden una segunda línea. En lo rápido, la célula
  del tema fuera del tema sigue en ≤ 10 %. En lo lento puede ser el pie de B si cambian la textura y el número de
  voces; si salta `[un solo ritmo]`, la licencia cita los compases de B y la segunda línea que la sostiene.
- **La unidad no múltiplo de 4** (`forma.asimetria`, `forma.exposicion-cuadrada`). La primera exposición del tema es la frase cuadrada que se recuerda; en lo lento,
  el período 8 + 8. La regla «≥ 1 unidad no múltiplo de 4» se cuenta en las secciones **siguientes** (transición, B,
  regreso, coda), no en A1. En el Nocturno: A1 8 + 8; TR 6, B 13, A′ 13 y coda 10. Ni el crítico ni los jueces se lo
  reprocharon.
- **El clímax** (`clim.sitio`). En lo lento el sitio no separa: en el corpus lento (53 piezas con dinámicas, medida gruesa: la
  nota más aguda con la dinámica máxima), la mediana es 52 % y la mitad central cae entre el 25 y el 72 %. Hay dos
  formas:
  - el clímax en B (Dvořák, op. 75 n.º 1, ~54 %; Mendelssohn, op. 30 n.º 6, ~39 %);
  - el clímax en el regreso del tema (Chopin, op. 27 n.º 2, 68 %; Mendelssohn, op. 85 n.º 1, 72 %; Dvořák, Largo de
    la 9.ª, 76 %; Mendelssohn, op. 19 n.º 6, 78 %; Schumann, op. 28 n.º 2, 79 %).

  Si el clímax va en el regreso (A′ sobre el tema), hasta ~85 % está bien siempre que la coda que lo descarga dure
  ≥ 10 % de la obra. El Nocturno, con el 81 % y una coda de 10 compases, está en esa forma, y ningún juez lo
  reprochó. Ocho lentos del corpus pasan del 80 % (Mozart, K. 379, Adagio; Beethoven, op. 13, II). El aviso del
  validador es orientativo: en lo lento no se mueve el clímax para entrar en él.
- **El color en lo lento** (`arm.color-lento`). Hay menos acordes por minuto. Quitar un cromatismo para «guardar la novedad» deja tramos
  de 16 c. diatónicos (el Nocturno, [diatonismo plano] 3,8 < 3,9). Se separan dos clases:
  - **color de paso**, a la escala de la obra, por 16 c.: dominantes secundarias, el iv prestado, el semitono de la
    voz interior (Chopin, op. 27 n.º 2, c. 29) y las apoyaturas cromáticas dentro de la figura (Mozart, K. 379, c.
    13–17). Va en todas las secciones, en la voz interior y el bajo antes que en la melodía;
  - **color firma** (la napolitana como acorde, la 6.ª aumentada, la mediante cromática), a la escala del clímax:
    una vez, donde la curva lo pide. Antes, como mucho **sembrado como nota**: el Sol♮ del Nocturno en c. 16 y 40,
    sin su acorde.

## El choque de la regla 9 con `[repetición rearmonizada]`

No se contradicen: cada uno habla de una escala distinta.

- **El aviso** (`rep.inmediata`) mira la **repetición inmediata dentro del tema**: el consecuente que repite el antecedente, o la
  segunda vuelta del período. Ahí el bloque vuelve con su bajo y su armonía, y cambia **una** cosa hacia la meta.
  Si el aviso salta en esos compases, es un defecto: se corrige.
- **La regla 9** (`rep.regreso`) mira **cada regreso interno de una sección**. La melodía vuelve reconocible, y debajo cambian el
  bajo o la textura primero. La armonía cambia solo como consecuencia del bajo nuevo, nunca «por variar».
- **Si el aviso salta en un regreso** (la melodía de A sobre un bajo nuevo en A′), no es este defecto. Se anota en
  `[[licencias]]`, con los compases y la escala: «regreso interno, regla 9». Una licencia genérica («es la regla
  9», como en el Vals) no vale si el aviso cuenta también los consecuentes. En ese caso hay que separar los compases.

## Cómo se usa

- **En el plan (F3, F6):** cada columna de la matriz, cada figura de `textura` y cada campo `cambia` se escriben a su
  escala. La matriz y la textura van por sección, `cambia` va por regreso y la repetición del consecuente, dentro del
  tema.
- **Ante un aviso o una crítica (F8, F9):** antes de corregir, pregúntate a qué escala habla. Si pide cambiar algo
  en cada compás o en cada repetición, casi seguro que lo está leyendo a la escala equivocada.
