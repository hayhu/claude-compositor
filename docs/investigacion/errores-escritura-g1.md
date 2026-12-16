# Errores de escritura que nombra G1 y que el analizador no veía (15-12-2026)

**Pregunta.** El juez independiente G1 (Gemini, [`juez-gemini/README.md`](juez-gemini/README.md)) separa maestro de
menor 35 de 36 veces y pone las obras m24 por debajo incluso del menor. Sus razones son errores de escritura concretos,
con compás, que no vieron ni el analizador ni el crítico. ¿Cuáles son objetivos? ¿Se pueden medir? ¿Separan a los
maestros de nuestras obras?

**Resumen.**
- He leído las **22 respuestas** de G1 sobre m24: 8 de lento-chelo, 8 de lento-violin y 6 de la danza. Nombra
  **19 categorías** de defecto (A–S en la tabla del §1):
  - **nueve son errores de escritura objetivos** (A–I);
  - dos son medibles solo en parte (J, K);
  - cuatro ya las mide el analizador (L–O: repetición, acompañamiento mecánico, célula repetida y cambios de
    textura);
  - cuatro son de juicio (P–S).
- **Módulo nuevo:** [`herramientas/analisis_escritura.py`](../../herramientas/analisis_escritura.py), con 7 detectores
  que no usan el plan.
  - **Calibración:** [`calibrar_escritura.py`](../../herramientas/calibrar_escritura.py), con 168 maestros del corpus
    (74 lentos y 94 rápidos) y 10 obras nuestras. Tablas completas en
    [`errores-escritura-g1-tablas.md`](errores-escritura-g1-tablas.md).
  - **Pruebas:** [`pruebas/test_analisis_escritura.py`](../../herramientas/pruebas/test_analisis_escritura.py).
  - **Sin conectar** a `analizar.py`.
- **Encuentra los sitios que nombra G1.** En lento-chelo encuentra **12 de los 16 compases** que G1 señala como
  tropiezo de escritura, y en lento-violin, **10 de 15**. En la danza, en cambio, solo **2 de 12**: allí G1 habla sobre
  todo de paralelas entre manos, de textura hueca y de bajo anticipado.
- **Separa poco como tasa.** Los detectores estrictos (choque de manos, grave cerrado, disonancia suelta) superan el
  P95 de los maestros en **una sola obra cada uno**: lento-chelo, lento-chelo y lento-violin. La 7.ª abandonada
  **no separa**: los maestros la abandonan tanto como nosotros.
- **El que más separa es un diagnóstico de densidad:** el **roce largo**, es decir, una 2.ª, 7.ª o 9.ª larga entre la
  melodía y el acompañamiento, resuelva o no.
  - Cinco de nuestras diez obras superan el P95 de los maestros, y también el máximo de los maestros de su misma
    familia de textura: lento-chelo 24 %, lento-violin 41 %, vals m24 25 %, neoclásico 26 % y Vals del último baile
    v4 26 %.
  - Coincide con los «choques» que G1 nombra en los lentos.
  - **Es un aviso de densidad, no de error:** el Preludio op. 28 n.º 4 de Chopin llega al 32 %.
- **Orden de los tres encargos.** La unión de los detectores con el roce los ordena como G1, de peor a mejor:
  lento-violin (41 %), lento-chelo (40 %) y danza (5 %). Son solo tres puntos.

## 1. Las categorías de G1 en nuestras obras

He leído las 22 respuestas de `juez-gemini/respuestas/*/m24-r1/`. Abajo, las obras m24 son las nuestras: G1 las ve
como A o como B según el orden.
- «Resp.» cuenta en cuántas respuestas aparece la categoría, sobre las de esa obra: 8 en lento-chelo, 8 en
  lento-violin y 6 en la danza.
- En la danza, la p03/o2 es la única que G1 nos da como mejor. Ahí señala «algún desliz menor»: las octavas de c. 4–5
  y las disposiciones graves de c. 13 y c. 15.
- Las alturas de G1 son las del kit, que puede ir transportado. Los compases sí coinciden: todo lo de lento-chelo está
  comprobado en `salida/lento-chelo/lento-chelo.texto.md`.

| | Categoría | Obra y compases (G1) | Resp. | ¿Objetiva y medible? | Detector |
|---|---|---|---:|---|---|
| A | **Choque de manos**: la m.d. y la m.i. en la misma tecla, en el grave | lento-chelo c. 18, 38 (`[D3 F3]` sobre `D3`) | 6/8 | Sí | `choque de manos` |
| B | **Registro grave embarrado**: acorde cerrado de la m.d. sobre un bajo cercano | lento-chelo c. 9 (`[C#3 A3]` sobre `A2`), c. 17 (`[D3 A3]` sobre `A2`); danza c. 13, 15 | 3/8 · 1/6 | Sí (la regla del límite grave) | `grave cerrado` |
| C | **7.ª o sensible sin resolver**: abandonada en un silencio, por salto o desviada | lento-chelo c. 28–29 (`G4` de La7); lento-violin c. 12–13 (`Ab4` de Si♭7 salta a `Eb4`) y c. 22–23 (Sol7 → Si♭: `B5` → `Bb5`) | 4/8 · 8/8 | Sí | `séptima abandonada` (la del c. 22, con la variante «por grado») |
| D | **Disonancia accidental al superponer materiales**: tríada aumentada, 9.ª o 7.ª de choque | lento-chelo c. 39 (`Bb3` sobre `[D4 F#4]`), c. 36 (`Bb4` sobre `[A3 C#4]`), c. 33 (`F4` sobre `[E3 G3]`/`C3`), c. 32, c. 5 (`F4` sobre `[E3 Bb3]`), c. 19 (`G3` sobre fa mayor); danza c. 28 (`Bb4` sobre `D3–F#3`) | 8/8 · 5/6 | Sí | `aumentada suelta`, `roce largo`, `disonancia suelta` |
| E | **Choques del patrón de la m.d.** («acorde + nota que baja») contra la melodía | lento-violin c. 1, 3, 4, 7, 15, 19, 28 | 8/8 | Sí, pero casi todas son notas de paso y bordaduras de un pulso o menos | `roce largo` (solo las largas: c. 1, 7, 15, 28) |
| F | **Nota larga sobre la dominante que «resuelve» con el piano callado** | danza c. 8 y c. 37 (`G5` sobre `D2 + [A3 C4]`) | 5/6 | Sí | `disonancia suelta` (c. 8; en el c. 37 el solape dura media negra) |
| G | **Acorde ajeno sobre el pedal**: sol menor sobre La en el clímax `ff` | lento-chelo c. 25 | 7/8 | Objetiva, pero no es un error de regla: el iv sobre el pedal de dominante es de manual | No (el pedal queda fuera: §5) |
| H | **Hueco de registro**: más de dos octavas vacías; o la textura hueca de solo octavas | lento-chelo c. 30 (`A1` y `C#5`); lento-violin c. 30 (`F2` y `[C5 Eb5]`); danza c. 39–41 (octavas de Mi, decimotercera entre manos) | 3/8 · 1/8 · 3/6 | El hueco sí; la textura hueca, no se ha medido | `hueco grave` (diagnóstico) |
| I | **Octavas o quintas paralelas entre manos** (con la 7.ª duplicada) | danza c. 4–5 (`C3/C4` → `Bb2/Bb3`); lento-chelo c. 26–27 | 3/6 · 1/8 | Sí | No: `[paralelas]` (H5) solo mira las voces externas (§5) |
| J | Enlaces armónicos bruscos: Sol7 → Si♭, La7 → Do7/Sol, Do7 → Rem, Mi → Mi♭ en el bajo | lento-violin c. 22–23 (8/8); lento-chelo c. 4–5, c. 25; danza c. 39–40 | 8/8 · 2/8 · 1/6 | Solo con la función armónica (el plan) | Parcial (C, variante «por grado») |
| K | Bajo que anticipa o se estanca a través de la barra | danza c. 1–2 y c. 12–13; lento-violin c. 28–29 (`G2` seis tiempos) | 1/6 · 4/8 | Sí | No (es pariente de `[bajo clavado]`) |
| L | Repetición literal o en bloque | lento-chelo c. 3–8 = c. 11–16 (6/8); lento-violin c. 1–6, 9–14, 25–30 (8/8); danza c. 1–4 = c. 9–12 (4/6) | — | Sí, y ya se mide | Ya está: `analisis_economia`, `[repetición rearmonizada]`. El método la pide a propósito (§6) |
| M | Acompañamiento mecánico, de patrón fijo | lento-chelo (24 compases del mismo patrón, 5/8); lento-violin (5/8); danza | — | Ya se mide | `[acompañamiento]`, `[piano socio]` |
| N | Célula rítmica repetida y frases cuadradas (8+8+8+8+2) | lento-violin (7/8: «13 veces en 34 compases»); lento-chelo c. 3–35 | — | Ya se mide | `[un solo ritmo]`, `[melodía]` (células), frases cuadradas |
| O | Cambios de textura que entran y se cortan de golpe | lento-violin c. 9–15, 20–23 (5/8); lento-chelo c. 19 | — | En parte ya se mide | `[piano cambiante]` (`analisis_gramatica`) |
| P | Sextas paralelas «escolares» entre el violín y la m.d. | danza c. 21–23 | 5/6 | Objetiva, pero no es un error: los maestros lo hacen | No |
| Q | Arpegios de la m.i. erráticos, con inversiones descuidadas | lento-chelo c. 19–24 | 4/8 | Contorno medible; el «descuido» es juicio | No |
| R | Clímax: el mismo motivo tres veces, efectista, dinámicas incoherentes | danza c. 36–42 | 3/6 | No: es juicio | No |
| S | Sección central melódicamente pobre (escala inerte) | lento-chelo c. 19–25 | 3/8 | No: es juicio | No |

**Lo que más repite G1 en nuestras obras:**
- en lento-chelo, la aumentada del c. 39 (8 de 8), el sol menor sobre La del c. 25 (7 de 8), los choques del bajo
  cromático en c. 32–36 (7 de 8) y el choque de manos (6 de 8);
- en lento-violin, el patrón de la m.d. que choca (8 de 8) y el Sol7 → Si♭ (8 de 8);
- en la danza, el `G5` sobre la dominante y la aumentada del c. 28 (5 de 6 cada uno).

## 2. Los detectores

Todos leen los eventos de LilyPond, como los otros `analisis_*.py`: `perfil_estilo._eventos`,
`analizar.construir_partes` y `analisis_musical.Analisis`. Unen las ligaduras y las notas repetidas sin silencio, y
**no usan el plan**, para medir igual el corpus (que no tiene plan) y nuestras obras. Del plan solo toman el pulso
(`unidad_tempo`).
- **Melodía:** sin plan, el primer pentagrama que no es de piano; en el piano solo, la m.d. de la ficha.
- **Acompañamiento:** todo lo demás.
- **Una disonancia «larga»** dura al menos un pulso, y nunca se exige más de una negra. En 6/8 lento, con pulso de
  negra con puntillo, basta una negra.

| Detector | Qué mide | Cuenta |
|---|---|---|
| `choque de manos` | La m.d. y la m.i. suenan juntas en la **misma tecla**, por debajo de Do4 | Unísonos. Los cruces se miden aparte y no cuentan (§3) |
| `grave cerrado` | Dos notas vecinas del piano que suenan juntas, al menos una corchea, por debajo del **límite grave** de su intervalo, con la de arriba en la m.d. | Límites: 2.ª m Mi3, 2.ª M Mi♭3, 3.ª m Do3, 3.ª M Si♭2, 4.ª Si♭2, tritón Si2, 5.ª Si♭1, 6.as y 7.as Fa2 |
| `séptima abandonada` | La 7.ª (o la sensible) de una 7.ª de dominante en la melodía, de un pulso o más. La dominante se lee de lo que suena en su último pulso: raíz y tritón, con la grafía de una 7.ª menor, así que una 6.ª aumentada no cuenta. Se abandona en un silencio de un pulso o más, o por salto con la armonía ya cambiada, sin resolver en la misma voz ni en otra a la misma octava | Silencio y salto. «Por grado al otro lado» (la sensible que baja, como Sol7 → Si♭) se mide aparte |
| `disonancia suelta` | 2.ª, 7.ª, 9.ª o tritón entre la melodía y el acompañamiento, en una sonoridad que no es acorde, durante un pulso o más. **Ninguna** de las dos notas resuelve por grado (en la melodía, con el acompañamiento sonando), así que no es nota de paso, bordadura, apoyatura ni retardo. El pedal grave (la nota más grave, de un compás o más) no cuenta | La definición del encargo |
| `aumentada suelta` | La melodía completa con el acompañamiento una tríada aumentada que el acompañamiento solo no tiene, durante un pulso o más | |
| `roce largo` | Como `disonancia suelta` (2.ª, 7.ª o 9.ª), **resuelva o no** | Diagnóstico de densidad |
| `hueco grave` | Más de dos octavas vacías entre el bajo y la nota siguiente, durante un pulso o más (todas las partes) | Diagnóstico |

**Acorde:** una sonoridad cuenta como acorde si no tiene 2.as, 7.as ni tritones, o si cabe en una plantilla con sus
notas obligatorias. Las plantillas son la tríada mayor, menor y disminuida, las 7.as de dominante, mayor, menor,
semidisminuida y disminuida, la 9.ª de dominante (mayor y menor) y la 6.ª francesa.

**En lento-chelo m24 encuentra los cuatro errores verificados a mano:** c. 18 y 38 (choque de manos), c. 9 y 17
(grave cerrado), c. 28 (séptima abandonada en un silencio) y c. 39 (aumentada suelta). En la danza, c. 8 (disonancia
suelta: `G5` que resuelve con el piano callado) y c. 28 (aumentada suelta: `Bb4` sobre `D3–F#3`).

## 3. Calibración: maestros frente a nuestras obras

Tasa: el % de compases con algún caso. Los maestros son los de `repertorio/corpus.toml` con melodía acompañada, sin
la cuerda sola; el carácter sale de `tempo_negra` (rápido con ♩ ≥ 100). Las tablas completas, por textura y con todas
las variantes, están en [`errores-escritura-g1-tablas.md`](errores-escritura-g1-tablas.md).

**Maestros (todas las texturas), P95 y máximo:**

| Detector | Lentos: piezas con algún caso · P95 · máx. | Rápidos: piezas · P95 · máx. |
|---|---|---|
| choque de manos (unísono) | 22 % · 2,5 · 5,2 | 23 % · 2,0 · 5,0 |
| · con los cruces | 29 % · 2,6 · 8,1 | 28 % · 4,7 · **21,9** (la Träumerei: el tenor cruza) |
| grave cerrado (m.d.) | 22 % · 8,0 · 17,8 (Grieg, *La muerte de Åse*) | 21 % · 4,0 · 11,2 |
| · también la m.i. sola | 55 % · 27,2 · 38,0 | 54 % · 16,7 · 25,0 |
| séptima abandonada (silencio o salto) | 23 % · 5,7 · 13,6 | 44 % · 3,3 · 5,0 |
| · solo en un silencio | 8 % · 1,0 · 6,2 | 19 % · 2,1 · 4,5 |
| · con «por grado al otro lado» | 26 % · 6,5 · 13,6 | 50 % · 4,5 · 5,5 |
| disonancia suelta | 19 % · 4,1 · 5,7 | 44 % · 4,1 · 8,6 |
| aumentada suelta | 11 % · 2,4 · 8,0 | 15 % · 1,1 · 2,9 |
| roce largo | 39 % · 9,6 · 32,0 (Chopin op. 28 n.º 4) | 62 % · 14,0 · 20,6 |
| hueco grave | 27 % · 16,9 · 37,5 | 59 % · 20,4 · **70,5** (valses de Brahms y Chopin) |
| unión de los cinco estrictos | 49 % · 12,9 · 20,0 | 66 % · 6,5 · 16,9 |
| unión con el roce largo | 64 % · 16,4 · 40,0 | 73 % · 17,4 · 22,1 |

**Nuestras obras** (en negrita, por encima del P95 de los maestros de su carácter):

| Obra | Carácter | c. | Choque | Grave cerrado | 7.ª abandonada | Disonancia suelta | Aumentada | Roce largo | Hueco | Unión 5 | Unión + roce |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m24 lento-chelo | lento | 42 | **4,8** | **14,3** | 2,4 | 2,4 | 2,4 | **23,8** | 2,4 | **19,0** | **40,5** |
| m24 lento-violin | lento | 34 | 0 | 0 | 2,9 | **14,7** | 0 | **41,2** | **26,5** | **17,6** | **41,2** |
| m24 danza-compuesta | rápido | 42 | 0 | 0 | 0 | 2,4 | **2,4** | 2,4 | 0 | 4,8 | 4,8 |
| m24 vals | rápido | 48 | 0 | 0 | 2,1 | 2,1 | **2,1** | **25,0** | **31,2** | 6,2 | **25,0** |
| m24 rápido-brillante | rápido | 48 | 0 | 0 | 0 | 0 | 0 | 0 | 10,4 | 0 | 0 |
| m24 neoclásico | rápido | 34 | 0 | 0 | 0 | 2,9 | 0 | **26,5** | **47,1** | 2,9 | **26,5** |
| Vals del último baile v4 | rápido | 100 | 0 | 0 | 1,0 | 1,0 | 0 | **26,0** | **42,0** | 2,0 | **27,0** |
| Nocturno de las dos orillas v2 | lento | 65 | 0 | 1,5 | 1,5 | 0 | 0 | 7,7 | 1,5 | 3,1 | 10,8 |
| Rondó brillante | rápido | 183 | **2,2** | 1,1 | 0,5 | 0 | 0 | 0,5 | 10,9 | 3,8 | 4,4 |
| Tarantela en mi | rápido | 170 | 1,2 | 0,6 | 1,8 | 1,8 | 0,6 | 3,5 | 12,9 | 5,9 | 8,8 |

**Qué separa y qué no.**
- **Choque de manos.**
  - Los maestros llegan como mucho al 5 %. En la cuerda y piano rápida, el máximo es el 1,8 %.
  - Lento-chelo (4,8 %) y el Rondó (2,2 %: unísonos entre manos en Fa♯3, c. 83, y en Re2, Fa♯2 y Mi2, c. 163–165)
    pasan el P95. Son errores reales y pocos.
  - **Los cruces no cuentan:** con ellos, la Träumerei da el 22 %.
- **Grave cerrado (m.d.).**
  - Solo lento-chelo (14,3 %) pasa el P95. Está por encima del máximo de los dúos lentos (7,5 %) y cerca de *La
    muerte de Åse* (17,8 %), que es grave a propósito.
  - Si cuenta también la m.i. sola, salta en el 55 % de los maestros (los acordes graves de la m.i. son normales):
    por eso solo cuenta con la m.d.
- **Séptima abandonada:** **no separa.**
  - Nuestras tasas (0–2,9 %) caen dentro de las de los maestros. Vivaldi, Chopin op. 28 n.º 7 y el Aire de Bach
    llegan al 6–14 %: es la 7.ª de la melodía que se deja en una cesura.
  - El caso de G1 (c. 28–29) está bien detectado, pero no es raro en un maestro.
  - Con la sensible que baja por semitono (Sol7 → Si♭) y la 7.ª que sube, los maestros rápidos con algún caso pasan
    del 44 % al 50 %, y el P95 del 3,3 % al 4,5 %. Lento-violin (8,8 % con esa variante) quedaría por encima, pero es
    la única obra.
  - **Queda solo como señalador**, sin umbral.
- **Disonancia suelta** (la definición estricta del encargo).
  - Solo lento-violin (14,7 %) supera el P95 (4,1 %) y el máximo (5,7 %). El resto de nuestras obras está en
    0–2,9 %, como los maestros.
  - El filtro de la resolución deja fuera casi todo lo que G1 oye: nuestras disonancias **sí resuelven por grado**.
    Son apoyaturas y bordaduras, y aun así suenan torpes.
- **Aumentada suelta:** es de un solo compás por obra. Un caso en una obra de 42 compases ya pasa el P95 rápido
  (1,1 %), y la mayoría de los maestros dan 0. Es una buena señal de sitio, pero una tasa mala: **sin umbral**.
- **Roce largo:** **el que más separa.**
  - Cinco obras nuestras quedan por encima del P95 de su carácter (9,6 % lento; 14,0 % rápido) y del máximo de los
    maestros de su misma familia:
    - lentos «canto» (nocturno, romanza…): máximo 12,9 %, frente al 23,8 % de lento-chelo;
    - danzas rápidas: máximo 17,0 % (el Vals op. 69 n.º 2 de Chopin), frente al 25–26,5 % de los dos valses y el
      neoclásico.
  - Mide la **densidad** de 2.as, 7.as y 9.as largas entre la melodía y el acompañamiento. En nuestros lentos, la
    mayoría son apoyaturas que el piano pisa con una nota vecina: Fa4 contra Mi3, Do5 contra Si♭3, Si♭4 contra La3…
  - Coincide con lo que G1 llama «choques» (§4).
  - **No es un error en sí:** el Preludio op. 28 n.º 4 de Chopin da el 32 %, y los valses de Chopin el 16–17 %. Es
    una señal de **exceso**.
- **Hueco grave:** depende del género. Los valses de los maestros dan el 42–70 % (el bajo solo en la parte fuerte,
  con la melodía arriba). En el vals no separa. En lento-violin (26,5 %), con un umbral por familia, sí separaría:
  el máximo de los lentos «canto» es el 4,2 %.
- **Unión de los cinco estrictos:** solo los dos lentos m24 superan el P95 lento (12,9 %). La danza y el resto,
  no.
- **El orden de los tres encargos que G1 juzgó** coincide con su juicio. La unión con el roce va de peor a mejor:
  lento-violin (41,2 %), lento-chelo (40,5 %) y danza (4,8 %). G1 los ordena igual: −2,68, −2,58 y −1,74 frente a los
  maestros. Con tres puntos, es una coincidencia que anima, no una prueba.

## 4. ¿Encuentran los compases que nombra G1?

Para cada obra juzgada, los compases que G1 nombra como tropiezo de escritura (categorías A–K del §1), frente a los
que marca el módulo.

| Obra | Compases de G1 | Con los 5 estrictos | + roce largo | + hueco y la 7.ª «por grado» | Marcados que G1 no nombra |
|---|---:|---:|---:|---:|---|
| lento-chelo | 16 | 6 (c. 9, 17, 18, 28, 38, 39) | 11 (+ c. 5, 19, 27, 33, 36) | **12** (+ c. 29) | c. 7, 34; y c. 13, 15, 35, 37, que repiten literalmente compases que sí nombra |
| lento-violin | 15 | 4 (c. 7, 12, 28, 29) | 9 (+ c. 1, 15, 16, 22, 30) | **10** (+ c. 3) | c. 5, 21, 24, 25, 27 (la reexposición, que G1 resume en «c. 28») |
| danza | 12 | 2 (c. 8, 28) | 2 | 2 | — |

**Lo que se escapa, y por qué:**
- **c. 25 de lento-chelo** (sol menor sobre La, 7 de 8 respuestas). El La1–La2 es un pedal de un compás, y el
  detector deja fuera el pedal. Sin esa excepción saltarían todos los pedales de los maestros.
- **c. 32 de lento-chelo y c. 3, 4 y 19 de lento-violin.** Son choques de media negra o de notas de paso del
  acompañamiento. Están por debajo de la duración mínima, y los maestros los tienen a montones.
- **La danza.** Lo que nombra G1 es de otras categorías:
  - las octavas paralelas entre manos (c. 4–5);
  - el bajo anticipado (c. 12–13);
  - la textura de solo octavas (c. 39–41);
  - en el c. 37, el `G5` dura sobre la dominante solo media negra después de que el piano entra.

## 5. Las categorías que no se miden, y por qué

- **G, acorde ajeno sobre el pedal.** Es objetivo, pero no hay regla que lo prohíba. El iv sobre el pedal de
  dominante y el vii°7 sobre el de tónica son de manual, y los maestros los usan.
  - Medirlo como «9.ª menor contra el pedal» castigaría a Bach.
  - Lo que G1 reprocha es el **contexto**: en el clímax `ff`, tras un enlace forzado.
  - Se podría medir solo en el compás de la cima, pero no está calibrado.
- **I, paralelas entre manos.** Es objetivo y medible. `[paralelas]` (H5) compara solo las voces externas: la
  melodía, la voz superior del piano y el bajo. Las octavas entre el bajo de la m.d. y la m.i. (danza c. 4–5) no
  las ve.
  - **Es el siguiente detector que conviene escribir:** paralelas entre la voz más grave de la m.d. y la m.i., sin
    contar los doblajes de 8.ª en el mismo ritmo, que son textura.
- **H, la textura hueca** (solo octavas, sin 3.ª; danza c. 39). Es medible, como sonoridad de un solo grado, pero no
  se ha calibrado.
- **J, enlaces bruscos** (Sol7 → Si♭, La7 → Do7/Sol, el bajo Mi → Mi♭). Necesitan la función armónica: sin plan, solo
  se ve la sensible que baja, y eso no separa: con esa variante, la mitad de los maestros rápidos tiene algún caso.
  - Con el plan ya los cubren `[sensible]`, `[séptima]` y `[armonía]` (H5), pero en lento-chelo m24 las **licencias
    del plan** cubrían 14 avisos (c. 3, 4, 8, 9, 11, 12, 16, 22, 23 y 36). El analizador dio 0 avisos.
  - **Es un hallazgo aparte:** entre los compases con licencia están el 9 y el 36, que G1 señala. Conviene revisar
    qué avisos se tapan con licencia en las obras m24.
- **K, el bajo que anticipa o se estanca.** Es medible, y es pariente de `[bajo clavado]`, pero G1 lo nombra poco
  (1 y 4 respuestas).
- **L, M, N y O ya se miden**, y aquí la discrepancia es de método, no de medida. J2 y el método piden «repetición en
  bloque con un cambio colocado» y G1 lo lee como calco. No es un error de escritura que se pueda arreglar con un
  detector: es una decisión de la skill. Ver `juez-gemini/README.md`, §3.
- **P, Q, R y S** son juicios: las sextas «escolares», los arpegios «descuidados», el clímax «efectista» y la
  sección central «pobre». Los maestros también escriben sextas paralelas y arpegios.

## 6. Umbrales propuestos

En `analisis_escritura.UMBRALES`: P95 de los maestros del mismo carácter (todas las texturas, porque los dúos son
solo 14 lentos y 18 rápidos), y al menos `MIN_AVISO = 2` compases.

| Detector | Lento | Rápido | Maestros que avisarían | Nuestras que avisan |
|---|---:|---:|---|---|
| `choque de manos` | 2,5 % | 2,0 % | 1 de 55 lentos; 2 de 78 rápidos | lento-chelo, Rondó |
| `grave cerrado` | 8,0 % | 4,0 % | 3 de 55; 4 de 78 | lento-chelo |
| `disonancia suelta` | 4,1 % | 4,1 % | 4 de 74; 5 de 94 | lento-violin |
| `roce largo` | 9,6 % | 14,0 % | 4 de 74; 5 de 94 (Chopin op. 28 n.º 4, sus valses, Grieg op. 73 n.º 7, Mozart K 387) | lento-chelo, lento-violin, vals m24, neoclásico, Vals del último baile v4 |
| `séptima abandonada`, `aumentada suelta`, `hueco grave` | — | — | — | Sin umbral: solo se nombran sus compases en la tabla |

## 7. Recomendación

1. **Conectar a `analizar.py` los tres detectores estrictos como avisos:** `choque de manos`, `grave cerrado` y
   `disonancia suelta`.
   - Son errores de escritura sin discusión.
   - Los maestros casi nunca los disparan: un 2–5 %, con un umbral que exige dos compases.
   - **No los tapan las licencias.** Hay que decidir si una licencia del plan puede cubrirlos: los de G1 estaban
     justo en compases con licencia.
2. **El roce largo, como aviso de densidad con umbral por carácter**, mejor aún por familia de textura (lento
   «canto»: P95 7 %; danza rápida: P95 15 %).
   - Es el único que separa en cinco obras.
   - Es lo que más se parece a lo que G1 oye en nuestros lentos: un piano que pisa con una nota vecina la apoyatura
     del solista, compás tras compás.
   - **El remedio no es quitar las apoyaturas,** sino que el acompañamiento no ataque la nota de resolución mientras
     la melodía está en la disonancia. Ese es el patrón que G1 describe en lento-violin: «acorde + nota que baja».
   - **Antes de conectarlo**, hay que confirmar en el examen fijo que bajar el roce no empeora otra cosa: ninguna
     regla aprendida de una sola obra entra sin pasar el examen.
3. **La séptima abandonada, la aumentada y el hueco, solo en la tabla.** Ayudan a encontrar los sitios (el c. 39 de
   lento-chelo, el c. 28 de la danza), pero no separan a los maestros como tasa.
4. **Lo siguiente que hay que medir:** las paralelas entre manos (I) y la textura hueca (H). Las dos aparecen en la
   danza, que es donde peor cubre el módulo.
5. **Para el crítico** (`critico-musical`): G1 ve estos errores leyendo la partitura en texto con las alturas exactas.
   Conviene pedirle al crítico una pasada vertical (qué suena a la vez en cada pulso, entre las dos manos y frente al
   solista), no solo la forma y la línea.

**Honestidad.**
- Los umbrales salen del P95, así que un 5 % de los maestros avisa por construcción.
- La cuerda y piano del corpus es pequeña (32 obras) y casi toda barroca o clásica: los dúos lentos románticos
  faltan.
- Las referencias del examen (`repertorio/corpus-examen.toml`) **no se han usado** para calibrar, por la regla de
  independencia del examen.
- «Encontrar los compases de G1» es una comparación con un solo juez LLM. G1 no es un músico.

## Reproducir

```powershell
python herramientas/analisis_escritura.py examen/obras/m24/lento-chelo/lento-chelo.ly --plan examen/obras/m24/lento-chelo/plan.toml --todos
python -I herramientas/calibrar_escritura.py --rehacer --md docs/investigacion/errores-escritura-g1-tablas.md
python -m herramientas.pruebas.test_analisis_escritura
```

La caché de la calibración se guarda en `salida/_calibracion-escritura.json`.
