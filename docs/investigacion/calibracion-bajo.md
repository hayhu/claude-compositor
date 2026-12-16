# Calibración de los avisos de banda del bajo (15-12-2026)

Lo que ha resistido de `bajo-como-linea.md` (§5) y de `discriminador-armonia-capas.md` (§7) entra en el
analizador y en el validador. Este informe fija los umbrales con el corpus corregido (`correccion-corpus.md`)
y mide cuánto avisa cada uno en los maestros, los menores, los pastiches LLM y nuestras obras.

| Fichero | Qué es |
|---|---|
| `herramientas/analisis_bajo.py` | Los cinco avisos y la tabla «Bajo como línea» del informe; se engancha al final de `analisis_oficio.comprobar` |
| `herramientas/calibrar_bajo.py` | Mide los cuatro grupos con el mismo código del analizador y rehace las tablas |
| `docs/investigacion/calibracion-bajo-tablas.md` | Las tablas completas: medidas por grupo, umbrales, tasas, pares, nuestras obras y cada maestro que avisa |
| `herramientas/validar_plan.py` | `[secciones.bajo]` y `[obra] version_metodo` |
| `herramientas/pruebas/` | `bajo-inquieto`, `bajo-clavado`, `plantilla-bajo`, `repeticion-rearmonizada` y el control `bajo-bueno` (`.ly` y `.toml`) |

> **Actualización 16-12-2026** (`fricciones-analizador.md`, §3): «misma armonía» ya no compara clases de altura por
> unidad estructural, sino el bajo de cada pulso y las notas de acorde (sin las de paso ni las bordaduras), unidas por
> unidad estructural. Una nota de paso ya no rearmoniza; otro bajo en el tiempo fuerte, sí. El umbral (0,50) no cambia.
> Las cifras de §2–§3 son las de antes; las de ahora, en `calibracion-bajo-tablas.md` (rehecha).

## Respuesta corta

- **Los cinco avisos quedan entre el 2 y el 8 % de los maestros**, cada uno por separado. Juntos, alguno salta en
  el 27 % de los maestros: son cinco medidas casi independientes.
- **El que más separa es la repetición rearmonizada**, cuando se mide bien: los maestros rearmonizan el 8–14 % de
  sus pasajes repetidos (mediana), los pastiches el 27–50 % y nuestras obras el 36–40 %.
- **Lo que distingue nuestras obras es la plantilla** (4 de 10, frente al 8 % de los maestros) **y el bajo
  saltarín** (2 de 10, frente al 6 %). En la obra entera, **ninguna sale inquieta ni clavada**.
  - Es una corrección al diagnóstico de la tercera revisión (§3 de `vision-de-conjunto.md`), que salía de fragmentos de
    16 compases y de la banda P10–P90 de fragmentos.
  - Medida en la obra entera, la banda del maestro es más estrecha, y nuestros bajos quedan dentro: `b_repite` de
    0,17 a 0,63, y `b_cambia_pc` de 0,36 a 0,77.
  - La Romanza en vela (0,63) queda por encima del P90 lento (0,61), pero por debajo del umbral (P95 = 0,68).
- **El bajo inquieto y el saltarín son del lado del LLM, y el clavado del lado del menor**, como decía el estudio:
  - inquieto: 27 % de los pastiches frente al 8 % de los maestros;
  - saltarín: 20 % frente al 6 %;
  - clavado: 22 % de los menores (28 % en lo rápido) frente al 7 % de los maestros.
- **Dos avisos viejos castigaban la repetición literal: se retiran.**
  - `[ritmo]` de «compases de la melodía que repiten literalmente» saltaba en el 81 % de los maestros.
  - `[regreso]` de «repiten sin cambio melodía y bajo» queda invertido en `[repetición rearmonizada]`.

## 1. Cómo se mide (`analisis_bajo.medir`)

**Las líneas.** Las mismas que en `bajo-como-linea/medidas_bajo.py`, copiadas para no depender de `docs/`:
- **bajo por pulso**: la nota más grave del bajo (la m.i. del piano o la parte más grave) que suena o se ataca en el
  pulso del plan (`unidad_tempo`; en el corpus, `pulso`);
- **melodía por pulso**: la que suena al empezar el pulso, del instrumento que la lleva según el plan
  (`secciones[].melodia`);
- **bajo estructural**: el más grave de cada medio compás (compases de 4 pulsos o más) o de cada compás;
- **frase**: una ventana de 8 unidades estructurales (4 compases en 4/4; 8 en 3/4, 2/4 y 6/8).

**Las medidas.**
- `b_repite`: el bajo repite la nota del pulso anterior.
- `b_cambia_pc`: el bajo cambia de clase de altura (la 8.ª no cuenta como cambio).
- `iv_otro`: de los cambios de nota, los tritonos, 6.as, 7.as y compuestos (no la 8.ª).
- `e_contrario` y `e_oblicuo`: movimiento con la melodía en el bajo estructural.
- **Plantilla**: frases distintas (sin las que repiten la melodía de otra anterior) con una progresión lineal de
  ≥ 3 pasos por grado en la misma dirección en el bajo estructural.
  - Es la bajada del lamento, o la subida.
  - Se cuenta la dirección más frecuente.
- **Repetición rearmonizada**: cada compás cuya melodía repite, literal o transportada, la de uno anterior. Con lo que
  hace el acompañamiento, se clasifica así:
  - «igual»: las mismas notas y el mismo ritmo, transportados si hace falta;
  - «misma armonía»: por unidad estructural, el bajo y los acordes son compatibles. Las clases de una contienen las de
    la otra, o comparten ⅔ y el bajo de cada una está en el acorde de la otra;
  - «rearmonizada»: lo demás.
- **Pasajes repetidos**: los compases repetidos seguidos se agrupan en pasajes. Un pasaje está rearmonizado si cambia la
  armonía en la mitad de sus compases o más. Un solo compás cambiado en un pasaje de 3 o más es «el cambio en un
  solo sitio», que es de maestro.

**La tolerancia de «misma armonía» decide la medida.** Se probaron tres versiones:

| Versión | Maestros (mediana, lento · rápido) | Pastiches | Nuestras |
|---|---|---|---|
| Clases por pulso idénticas | 0,23 · 0,15 | 0,71 · 0,79 | 0,83–1,00 |
| Clases por pulso compatibles | 0,14 · 0,10 | 0,45 · 0,72 | 0,53–0,81 |
| Por unidad estructural, bajo en el acorde (la que queda) | 0,04 · 0,06 | 0,21 · 0,14 | 0,25–0,58 |

- Con la versión estricta, una figura más delgada sobre el mismo acorde contaba como rearmonización. Por ejemplo, la
  Romanza en sol, c. 30–33, repite c. 3–6 con el mismo bajo y menos notas.
- Contada así, nuestras obras salían al 90 %.
- La que queda solo cuenta un cambio de acorde o de bajo de verdad. Separa menos, pero lo que separa es armonía, no
  figuración.

## 2. Umbrales (`analisis_bajo.UMBRALES`)

Calibrados con los maestros de `repertorio/corpus.toml` (sin la cuerda sola): 74 lentos y 94 rápidos, enteros, con las
repeticiones y el *da capo* desplegados. Rápido = ♩ ≥ 100 de media, como `analisis_global`. Cada aviso exige un mínimo
de datos: 40 pares de pulsos, 4 frases distintas y 3 pasajes repetidos.

| Aviso | Condición | Percentil | Lento | Rápido |
|---|---|---|---:|---:|
| `[bajo inquieto]` | `b_cambia_pc` > U **y** `b_repite` < U | P90 · P10 | 0,82 · 0,11 | 0,84 · 0,10 |
| | **o** `e_contrario` > U **y** `e_oblicuo` < U (el dúo de manual) | P95 · P5 | 0,54 · 0,12 | 0,47 · 0,13 |
| `[bajo clavado]` | `b_repite` > U **o** `b_cambia_pc` < U | P95 · P5 | 0,68 · 0,26 | 0,58 · 0,37 |
| `[bajo saltarín]` | `iv_otro` > U | P95 | 0,23 | 0,25 |
| `[plantilla de bajo]` | frases con la misma progresión lineal > U, y al menos 2 | P90 | 0,22 | 0,18 |
| `[repetición rearmonizada]` | pasajes repetidos rearmonizados > U | «la mayoría» (P90: 0,40 · 0,31) | 0,50 | 0,50 |

Por qué cada percentil:
- **P90/P10 cuando el aviso se queda en ≤ 10 % de los maestros; P95/P5 cuando no.**
  - En el clavado, con P90/P10, avisaba el 14 % de los maestros (sobre todo Vivaldi y pedales de Chopin y Grieg).
  - En el saltarín, el 10 %.
  - En la segunda rama del inquieto, sumaba hasta el 12 %.
- **El inquieto pide las dos medidas a la vez.** Cambiar de nota y no repetirla van casi juntas. Pedir solo una suma
  falsos positivos, como los bajos que caminan por 8.as.
- **La rearmonización usa el 50 %:** es lo que pide el encargo, que avise en la mayoría de las repeticiones y no en
  una. Queda por encima del P90 en los dos caracteres.
  - Con el P90 (0,40 y 0,31), avisaría en 4 de nuestras 10 obras: Humoresque 0,47, Rondó 0,41, Csárdás 0,36 y Primera
    luz 0,62. Hoy avisa solo en Primera luz.
  - Queda como opción si se quiere apretar.
- **La plantilla pide al menos 2 frases:** el maestro usa la progresión lineal una vez, no en cada frase. Con 4 frases,
  una sola ya pasaría del 22 %.
- **El plan exime lo que declara.** Las secciones con `bajo.tipo = "pedal"` no cuentan para el clavado, y las de
  «saltos» o «arpegio», para el saltarín. Se comprueba en la prueba de `bajo-clavado.ly`.

## 3. Tasas de aviso

| Grupo | n | inquieto | clavado | saltarín | plantilla | rearmonizada | alguno |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maestros, lento | 74 | 8 % | 7 % | 5 % | 7 % | 4 % | 27 % |
| Maestros, rápido | 94 | 9 % | 6 % | 6 % | 9 % | 0 % | 28 % |
| **Maestros** | 168 | **8 %** | **7 %** | **6 %** | **8 %** | **2 %** | 27 % |
| Menores (pedagógico) | 51 | 10 % | **22 %** | 6 % | 4 % | 0 % | 37 % |
| Maestros pedagógicos | 32 | 22 % | 3 % | 6 % | 9 % | 0 % | 34 % |
| Pastiches LLM (fragmentos) | 30 | **27 %** | 3 % | **20 %** | 3 % | 10 % | 33 % |
| Sus originales (mismos compases) | 30 | 13 % | 3 % | 0 % | 3 % | 7 % | 27 % |
| **Nuestras obras** | 10 | 0 | 0 | **2** | **4** | 1 | 4 |

**Pares maestro–pastiche**, con la misma melodía y los mismos compases:

| Aviso | Solo el pastiche | Solo el maestro | Los dos |
|---|---:|---:|---:|
| inquieto | 6 | 2 | 2 |
| saltarín | 6 | 0 | 0 |
| rearmonizada | 1 | 0 | 2 |
| clavado | 1 | 1 | 0 |
| plantilla | 1 | 1 | 0 |

**Qué maestros avisan** (lista completa en las tablas):
- **inquieto**: el bajo continuo que camina (Bach, BWV 1017/1–2 y el Air), los bajos en corcheas de Schumann op. 68 y
  Chopin op. 28/3 y 28/20, y el Alberti de Mozart K. 545/3. La regla es justa: es su estilo, y en nuestras obras es
  una alarma.
- **clavado**: los pedales de Vivaldi (largos de *Primavera*, *Invierno* y RV 310), Schubert (*Ungarische Melodie*),
  Dvořák op. 75/3, Grieg op. 73/7 y Chopin op. 28/24.
- **plantilla**: la Patética, II (4 de 9 frases), la subida de Chaikovski op. 37/2 y de Chopin op. 64/1, y Mozart K. 421.
- **rearmonizada**: Chopin op. 28/4, Brahms op. 118/2 y Händel, *Cara sposa*. Son las obras que rearmonizan a
  propósito: el preludio en mi menor es el caso de manual.

**Nuestras obras:**

| Obra | `b_repite` | `b_cambia_pc` | `iv_otro` | plantilla | rearm. (pasajes) | Avisos |
|---|---:|---:|---:|---:|---:|---|
| Arioso en re | 0,37 | 0,58 | 0,06 | 0/5 | 0,00 | — |
| Primera luz | 0,38 | 0,52 | **0,31** | **2/8** | **0,62** | saltarín, plantilla, rearmonizada |
| El camino alto | 0,17 | 0,77 | **0,28** | **2/6** | 0,33 | saltarín, plantilla |
| Largo en do | 0,54 | 0,46 | 0,00 | **2/4** | 0,00 | plantilla |
| Romanza en sol | 0,51 | 0,47 | 0,17 | 0/11 | 1,00 (1 pasaje) | — |
| Romanza en vela | 0,63 | 0,36 | 0,14 | 0/6 | 0,33 | — |
| Humoresque | 0,27 | 0,61 | 0,11 | 1/11 | 0,47 | — |
| Rondó brillante | 0,36 | 0,56 | 0,10 | 2/21 | 0,41 | — |
| Tarantela | 0,30 | 0,65 | 0,11 | **4/21** | 0,31 | plantilla |
| Csárdás | 0,43 | 0,50 | 0,17 | 2/17 | 0,36 | — |

Es el retrato del estudio, afinado:
- la bajada del lamento en El camino alto y en el Largo;
- los saltos de Primera luz y El camino alto;
- la rearmonización en casi todas las obras (0,31–0,62), por encima del maestro (mediana 0,08–0,14), pero sin llegar
  a la mayoría salvo en Primera luz.

El Arioso, la única obra dentro de la banda según el evaluador, no da ninguno.

## 4. Avisos viejos que castigaban la repetición literal

| Aviso | Dónde | Qué hacía | Cuánto saltaba | Qué se hace |
|---|---|---|---|---|
| `[ritmo]` «N compases de la melodía repiten literalmente uno anterior» (> 20 %) | `analisis_musical.melodia` | castigar la repetición literal de compases de la melodía | **137 de 169 maestros (81 %)** y 50 de 51 menores; mediana de los maestros, 44 % de compases literales. En nuestras obras, 1 de 10 | **Retirado**, con `UMBRAL_LITERAL`. Lo contrario ya se avisa: `[regreso literal]` (el tema que no vuelve como él mismo) y `[repetición rearmonizada]` |
| `[regreso]` «N compases repiten sin cambio (melodía y bajo) un tramo anterior… que vuelva cambiada» (> 50 %) | `analisis_oficio.comprobar` | castigar el regreso literal del bloque | 6 de 186 maestros (`correccion-corpus.md`) | **Retirado e invertido**: `[repetición rearmonizada]` avisa cuando la melodía repite y el acompañamiento no |
| «Hay secciones con la misma textura literal: varía el acompañamiento por sección» | `validar_plan.py` | pedir otra textura en cada sección, también en las que repiten | — | **Matizado**: una sección con `bajo.repite_de` puede repetir la textura de la que repite, y el aviso nombra las secciones |

| `[cima reservada]` «Reserva ese registro para el clímax, con cimas de sección que suban en escalones» | `analisis_global.comprobar` | contar cualquier compás en la zona de la cima antes del clímax, y pedir una escalera de cimas | Con plan, en 4 de nuestras 10 obras (2–4 compases); sin cambio al quitar el tema | **Conciliado** con `melodia-y-motivo.md` §3, `obra-completa.md` §9 y `rubrica.md`: no cuentan los compases del tema (la primera sección temática y los que repiten su melodía, literal o transportada); el texto ya no pide escalones, sino que cada récord por sección caiga en un punto formal y que el clímax no corone con todo a la vez. Sin plan (corpus) mide igual que antes, así que su calibración vale |

Se quedan, porque no castigan el regreso literal:
- `[regreso]` del **calco**: el mismo bajo nota a nota bajo **otra** melodía, en más del 10 % de los compases;
- `[regreso literal]` y `[reexposición nueva]` de la economía: ya avisan de que falta el regreso literal;
- `[cadencias]`: no cuenta las frases que vuelven enteras;
- `[acompañamiento]`: la misma figura 12 compases seguidos. Es un ostinato, no un regreso.

`[ritmo]` por poca variedad rítmica (el molde de compás) no se toca. Mide ritmos, no regresos, y nadie lo ha medido
contra el corpus corregido: queda pendiente.

## 5. El validador (`validar_plan.py`)

Es el esquema acordado: `[secciones.bajo]` con `salida`, `meta`, `grave`, `tipo`, `duo` y `repite_de`, más
`[obra] version_metodo`.

**Errores:**
- una altura que no se lee: en español con octava, do4 = Do central («re3», «fa#2», «sib1», «mi♭2»);
- una altura fuera del registro absoluto del instrumento grave: el piano, o el violonchelo en el cuarteto;
- `grave` por encima de la salida o de la meta;
- un `tipo` fuera de `grados | pedal | arpegio | cromatico | saltos | mixto`;
- `repite_de` hacia una sección que no existe o que va después;
- `version_metodo` que no es 1 ni 2.

**Avisos:**
- una altura fuera del bajo cómodo: el piano de re1 a mi4, el violonchelo de do2 a sol4;
- un campo desconocido. En TOML, lo que se escriba debajo de `[secciones.bajo]` cae dentro: el modelo lo advierte;
- todas las secciones con el mismo `tipo`, sin contar las que repiten otra: es la plantilla de bajo;
- con `version_metodo = 2`, una sección sin `bajo`.

Los planes viejos, sin el campo, no reciben ningún aviso del bajo. `artefactos/plan.toml` y el esqueleto de
`nueva_obra.py` llevan ya `version_metodo = 2`; el modelo, un bajo por sección y un `repite_de` comentado.

## Límites

- **La unión de los cinco avisos salta en el 27 % de los maestros.** Cada uno, por separado, queda en el 2–8 %. Un
  aviso de banda en una obra no es una lesión: es una pregunta. Dos o más a la vez sí la retratan. Ningún maestro da
  tres, y nuestras Primera luz y El camino alto dan tres y dos.
- **Los pastiches son fragmentos** de 16–32 compases, y 11 de ellos no llegan a los 40 pares de pulsos que pide la
  banda. Sus tasas, y las de sus originales, se miden en los mismos compases. No son comparables pieza a pieza con las
  de los maestros enteros.
- **El bajo por pulso lee el Alberti y los arpegios de la m.i. por su nota más grave**, como en el estudio. Por eso
  avisan del inquieto K. 545/3 y Schumann op. 68. La rearmonización se mide por unidad estructural para no caer en eso.
- **La plantilla solo ve la progresión lineal.** «El mismo diseño» en general (el mismo contorno de bajo en cada frase)
  no se mide: con la repetición en bloque, el maestro también lo repite, y separarlo exige saber qué frase es nueva.
- **Nuestras obras son 10**, y en su versión de `obras/`, no en la de git que usaron los estudios.

## Reproducir

```powershell
python -I herramientas/calibrar_bajo.py --rehacer --md docs/investigacion/calibracion-bajo-tablas.md   # ~10 min
python -I herramientas/calibrar_bajo.py --md docs/investigacion/calibracion-bajo-tablas.md             # con salida/_calibracion-bajo.json
python -m herramientas.pruebas.test_analizar
python -m herramientas.pruebas.test_validar_plan
```
