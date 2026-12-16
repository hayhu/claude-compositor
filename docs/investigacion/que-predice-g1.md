# Qué medidas de la partitura predicen lo que elige G1 (16-12-2026)

**Pregunta.** La cuota de Gemini está agotada hasta el 22-12. Con los **143 juicios de G1** que ya hay y sus «Por qué»,
¿qué medidas calculables de la partitura predicen lo que elige G1? Si las medidas de repetición (2.ª frase literal,
regreso en 8 c., capa que cambia, ecos, patrón conservado) lo predicen, la hipótesis de m31 queda contrastada sin gastar
cuota, y sabremos qué medidas sirven de filtro antes de gastar G1.

Es un estudio de solo lectura: no se ha tocado ninguna herramienta, regla ni obra, y no se ha lanzado ningún juez. Las
referencias del examen se han leído solo para medirlas; no se usan como modelo de nada. Los scripts están en el
*scratchpad* y su código va en el apéndice.

## Respuesta corta

- **Entre versiones nuestras, ninguna medida aguanta la corrección por comparaciones múltiples.**
  - Hay 12 pares juzgados en los dos órdenes; 9 son decisivos (2–0) y 3 quedan partidos (1–1).
  - En 7 de los 9 decisivos gana la versión nueva. «Gana siempre la nueva» ya acierta 7 de 9, y cualquier medida que
    haya ido cambiando con el método se lleva esos 7.
  - Se probaron 147 medidas. La mejor, `tex.acomp_patron_top_pct`, da p = 0,008 sin corregir y **p = 0,09 corregida**.
- **Cuatro medidas aciertan 8 de 8 pares decisivos** y también los dos pares en que G1 prefirió la versión anterior:
  - **acompañamiento menos de fórmula**: menos compases con el patrón de ataques más frecuente del piano;
  - **menos saltos grandes** en el solista;
  - más **`eval.fam_forma`**;
  - más **`eval.melodia`** (8 de 9).

  Ninguna detecta la procedencia: su AUC entre las reales y las nuestras va de 0,32 a 0,69. Son las candidatas a filtro.
  Su ventaja sobre «gana la nueva» descansa en solo dos pares.
- **Las medidas de repetición, como hipótesis a priori, no predicen entre nuestras versiones, y la del acompañamiento
  sale al revés.**
  - **2.ª frase literal, regreso literal en los c. 5–8, capas que cambian:** aciertan el 50 %.
  - **Patrón del piano conservado en la 2.ª frase** (`rep.frase2_patron`): **2 de 18**. Gana la versión que **cambia**
    la figura (7 de 7 pares decisivos). Con la fuerza de G1, ρ = −0,80.
  - **Votando juntas, como predice la hipótesis:** 2,5 de 9 pares. Peor que el azar.
- **Frente a las reales, G1 no deja nada que predecir.**
  - **Frente al maestro**, elige la real en 46 de 46 juicios estrictos. Ahí cualquier medida que separe lo real de lo
    nuestro «acierta».
  - **Hay 34 medidas** que aciertan ≥ 80 % (o ≤ 20 %) de esos juicios. Solo 15 de 32 apuntan en la misma dirección
    entre versiones nuestras: son **detectores de procedencia**, no de calidad.
  - **La trampa más clara es `eval.textura`:** separa lo real de lo nuestro 46 de 46, y entre nuestras versiones apunta
    al revés (6 de 20).
  - **Lo que separa al maestro del menor** (RR) tampoco se transfiere a nuestras versiones: acierta en media 0,53.
- **Las razones de G1** (en el «Por qué» de los 143 juicios):
  - **Las que da contra el perdedor:**
    - choques y conducción, 105;
    - **acompañamiento mecánico o de fórmula, 96 (67 %)**;
    - repetición literal, 62;
    - molde rítmico y cuadratura, 62.
  - **Las que da a favor del ganador:**
    - armonía, 125;
    - forma, 83;
    - bajo, 76;
    - diálogo e imitación, 65;
    - clímax, 63;
    - canto, 59;
    - regreso transformado, 50.
  - **Lo que miden nuestras herramientas** coincide con las del perdedor solo en el acompañamiento de fórmula y en el
    molde rítmico. Los choques que G1 cita en casi todos los juicios no los ve el analizador: da 0 errores en todas
    nuestras versiones.
- **La hipótesis de m31 queda partida en dos:**
  - **La mitad melódica (cabeza literal, continuación recompuesta) tiene a favor:**
    - el único par mínimo, m29 → m30 del violín (solo cambian 3 compases del regreso): G1 elige m30 en los dos
      órdenes y dice por qué: «B se limita a calcar la melodía»;
    - la razón de perdedor «repetición literal»: 62 de 143;
    - el anclaje: los menores repiten la 2.ª frase literal y los maestros no (0 de 15).
  - **La mitad del acompañamiento (sostener la figura del piano)** va contra todo lo medible: contra el par
    `frase2_patron`, contra `acomp_patron_top_pct` y contra la razón número 1 de G1.
  - Pero ningún juicio existente prueba la combinación de m31 (melodía que cambia sobre la misma figura). Todos los
    pares en que «cambiar la figura» ganó tenían la melodía literal.
  - **Predicción registrada:** los cinco mejores proxies dan **m31 perdedor** frente a m29 y frente a m30 en los dos
    lentos (0–5 en el violín). El voto de la hipótesis de la repetición da a m31 ganador. El examen de m31 decide entre
    las dos lecturas.

## 1. Material

**Juicios.** Son los 143 de G1 en `evaluacion/juicios.jsonl`. El análisis principal usa los **113 estrictos**: sin los
13 que reconocen una obra (no válidos) ni los 17 que atribuyen una. Se repitió con los 130 válidos y las conclusiones no
cambian (`salida-todos.txt`).

| Conjunto | Qué enfrenta | Juicios estrictos | Pares | Lo que elige G1 |
|---|---|---:|---:|---|
| **NN** | dos versiones nuestras del mismo encargo (m24–m30, lentos) | 24 | 12 | 9 pares 2–0 y 3 pares 1–1 |
| **NR-maestro** | nuestra frente a un maestro del examen | 46 | 41 | el maestro, 46 de 46 |
| **NR-menor** | nuestra frente al menor del encargo | 16 | 13 | el menor, 12; la nuestra, 4 |
| **RR** | maestro frente a menor (anclaje) | 27 | 16 | el maestro, 27 de 27 |

**Las 4 victorias nuestras** son todas frente a un menor:
- la danza m24 frente a Burgmüller (y en el otro orden pierde);
- el neoclásico m24 frente a Czerny;
- el violín m29 y el violín m30 frente a Claribel.

**Piezas.**
- **Las nuestras:** las 14 versiones lentas (m24–m30, violonchelo y violín) y m24 de la danza, el vals, el rápido y el
  neoclásico, de `examen/obras.toml`.
- **Las reales:** 24 referencias de `examen/referencias.toml`.
- **Sin juicio:** también se midieron m29 de los cuatro encargos nuevos y m31, solo para las predicciones.
- **Cada pieza se mide en el fragmento que vio G1:** el campo `compases`, renumerado desde 1 y con los tramos cosidos,
  como `examen.tramos`. Las medidas de partitura entera (idiolecto, superficie y evaluador) miden la obra completa; en
  las referencias recortadas es más de lo que vio G1.
- **Plan mínimo igual para todas** (unidad de tempo y carácter vacío), como en los `calibrar_*.py`. Así nuestras obras
  no llevan ventaja por tener `plan.toml`.

**Medidas (147, de 12 familias).**

| Familia | Fuente | Qué |
|---|---|---|
| `rep.*` (37) | `analisis_repeticion.medir` + `planas` + `configuraciones` | 2.ª frase (literal en 8, en c. 1–4 y 5–8, patrón, bajo), regreso del tema en 8 c., tramos que vuelven, repetición inmediata, eco, ritmos por 8 c., configuración de los regresos |
| `bajo.*` (23) | `analisis_bajo.medir` (escalares de `calibrar_bajo`) | repite, cambia, intervalos, movimiento frente a la melodía, plantilla, repetición rearmonizada |
| `forma.*` (23) | `analisis_forma.medir` (escalares de `calibrar_forma`) | secciones, materiales, tema y regresos, células, contraste |
| `oficio.*` (12) | funciones de `analisis_oficio` (como `calibrar_oficio`) | figura, racha del bajo, calco, regresos, huella melódica, paralelas interiores, escalera |
| `global.*` (14) | `analisis_global.medir` | cima, fórmulas de catálogo, frases sin cambio, cadencias repetidas |
| `piano.*` (5) | `calibrar_global.medir_piano` | oom-pah, socio, fórmula, doblaje, enmascaramiento |
| `voz.*` (1) | `analisis_voz_interior.medir` | compases con línea interior propia |
| `aviso.*` (2) | `Analisis.ejecutar` | errores y avisos del analizador por cada 10 c. |
| `tex.*` (19, propias) | `medir_frag.textura_propia` | voces simultáneas del piano, hueco piano–solista, silencios del solista, molde rítmico de la melodía, **patrón de ataques del acompañamiento más frecuente**, saltos, cima, **choques de semitono en el pulso (y sin resolver por grado)** |
| `idio.*`, `sup.*`, `eval.*` (11) | `idiolecto.Oyente`, `superficie.evaluar`, `evaluador.evaluar` | idiolecto de melodía y bajo; puntuación de superficie; z del evaluador de banda (familias y ajustes) |

## 2. Método

- **Acierto de una medida:** de los juicios en que A y B difieren en la medida, la fracción en que gana la de valor
  **más alto**. 0,5 no predice; cerca de 0 predice al revés. Los empates de la medida no cuentan.
- **IC al 95 %:** *bootstrap* de pares, en el que cada par lleva sus dos órdenes (1000 remuestras).
- **Comparaciones múltiples:**
  - permutación del máximo, invirtiendo el ganador de pares enteros;
  - en NN, las 4096 combinaciones de los 12 pares; en RR, 2000 al azar;
  - estadístico: la z binomial |aciertos − n/2| / √(n/4), su máximo sobre las 122 medidas con ≥ 6 juicios útiles en
    NN (107 con ≥ 10 en RR);
  - umbral al 5 %: z = 3,67 en NN y 4,31 en RR.
- **Procedencia:** AUC de «la real tiene más que la nuestra», dentro de cada encargo. Una medida con AUC lejos de 0,5
  separa lo real de lo nuestro. Si además «predice» NR y no NN, es un detector de procedencia.
- **Fuerza de G1:** Bradley–Terry (`escala_bt.ajustar`) con todos los juicios estrictos de cada encargo. Para cada
  medida, ρ de Spearman con la fuerza de las 7 versiones de cada lento (media de los dos encargos). Ojo: esa fuerza la
  mueven sobre todo los juicios NN.
- **Transferencia:** la dirección de una medida se elige en un conjunto y se prueba en otro (RR → NN, NN → RR,
  RR → NR-menor y NN → NR-menor). Es la prueba fuera de muestra que permite el poco dato que hay.
- **Votos (filtro):**
  - **a priori:** las medidas de la hipótesis de la repetición, o las sacadas de las razones de G1;
  - **aprendido:** las k mejores de NN, elegidas dejando fuera el par que se predice.

## 3. Nuestras frente a nuestras (NN)

### 3.1 Los 12 pares

Δ de la versión anterior a la nueva. Los porcentajes de repetición son fracciones de compases.

| Par (anterior → nueva) | G1: gana la nueva | a′ literal | a′ c. 5–8 lit. | a′ patrón = | regr. c. 1–4 lit. | regr. c. 5–8 lit. | regr. patrón = | eco | patrón top % | moldes/c. | choques % | bajo cambia | superficie |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lento-chelo m24 → m25 | 1 de 2 | 75→62 | 50→25 | 100→75 | 62→100 | 25→0 | 62→0 | 3→13 | 57→82 | 0,13→0,24 | 9,4→1,1 | 0,50→0,66 | 1,08→0,50 |
| lento-chelo m24 → m26 | 2 de 2 | 75→75 | 50→50 | 100→75 | 62→62 | 25→25 | 62→31 | 3→3 | 57→40 | 0,13→0,18 | 9,4→8,2 | 0,50→0,51 | 1,08→0,70 |
| lento-chelo m26 → m27 | 2 de 2 | 75→75 | 50→50 | **75→0** | 62→62 | 25→25 | 31→12 | 3→3 | 40→29 | 0,18→0,23 | 8,2→7,1 | 0,51→0,51 | 0,70→0,66 |
| lento-chelo m27 → m28 | **0 de 2** | 75→75 | 50→50 | 0→12 | 62→100 | 25→25 | 12→0 | 3→2 | **29→81** | 0,23→0,21 | 7,1→5,8 | 0,51→0,45 | 0,66→0,89 |
| lento-chelo m28 → m29 | 2 de 2 | 75→50 | 50→0 | 12→0 | 100→50 | 25→12 | 0→19 | 2→5 | 81→68 | 0,21→0,23 | 5,8→3,4 | 0,45→0,77 | 0,89→0,50 |
| lento-chelo m29 → m30 | 1 de 2 | 50→50 | 0→0 | 0→0 | 50→38 | 12→12 | 19→25 | 5→5 | 68→68 | 0,23→0,25 | 3,4→1,1 | 0,77→0,78 | 0,50→0,54 |
| lento-violin m24 → m25 | **0 de 2** | 75→50 | 50→0 | 12→62 | 62→50 | 25→0 | 38→38 | 0→0 | **47→69** | 0,21→0,39 | 10,3→11,1 | 0,47→0,78 | 0,65→0,67 |
| lento-violin m24 → m26 | 2 de 2 | 75→62 | 50→25 | 12→0 | 62→75 | 25→25 | 38→12 | 0→0 | 47→29 | 0,21→0,35 | 10,3→6,6 | 0,47→0,53 | 0,65→0,79 |
| lento-violin m26 → m27 | 2 de 2 | 62→62 | 25→25 | 0→0 | 75→75 | 25→25 | 12→0 | 0→0 | 29→21 | 0,35→0,38 | 6,6→6,6 | 0,53→0,55 | 0,79→0,81 |
| lento-violin m27 → m28 | 1 de 2 | 62→50 | 25→0 | 0→25 | 75→100 | 25→25 | 0→0 | 0→3 | 21→53 | 0,38→0,28 | 6,6→5,6 | 0,55→0,30 | 0,81→0,62 |
| lento-violin m28 → m29 | 2 de 2 | **50→100** | **0→100** | 25→0 | 100→100 | **25→75** | 0→0 | 3→3 | 53→35 | 0,28→0,30 | 5,6→2,2 | 0,30→0,46 | 0,62→0,99 |
| lento-violin m29 → m30 | 2 de 2 | 100→100 | 100→100 | 0→0 | 100→75 | **75→25** | 0→0 | 3→3 | 35→35 | 0,30→0,39 | 2,2→2,9 | 0,46→0,46 | 0,99→0,94 |

Se lee sin estadística:
- **El único par mínimo es m29 → m30 del violín.** Cambia solo la continuación del regreso (los c. 5–8 literales pasan
  del 75 % al 25 %), y G1 elige m30 en los dos órdenes, con confianza 4. Lo dice: «Ambas partituras son idénticas
  salvo en la reexposición (c. 27, c. 30 y c. 31), donde A repite literalmente la melodía del violín por tercera vez
  mientras B la enriquece». **Es el apoyo directo a la mitad melódica de m31.**
- **m28 → m29 del violín:** gana m29 aunque **sube** la repetición literal (a′ del 50 al 100 %, regreso del 25 al
  75 %). m29 se rehízo de cero con P1–P5: lo que cambió el veredicto fue otra cosa, y la repetición literal no lo
  hundió.
- **Los dos pares en que gana la anterior** (m27 → m28 del chelo y m24 → m25 del violín) son los dos en que el
  **patrón más frecuente del acompañamiento** sube mucho (29 → 81 % y 47 → 69 %). G1 lo dice de m28: «repite
  mecánicamente el mismo motivo melódico y fórmula de acompañamiento (c. 2–15, c. 29–33)». En dos de los tres pares
  partidos también sube (57 → 82 % y 21 → 53 %): subirlo no gana nunca, y lo más que saca es un empate.
- **m29 → m30 del chelo (1–1):** G1 decide por la escritura de los compases alterados y elige la versión en posición B
  las dos veces. Es un empate con sesgo de posición, no un veredicto.

### 3.2 Las medidas que mejor separan los pares

| Medida | NN | IC 95 % | p | p corregida | RR | NR-menor | NR-maestro | AUC procedencia | ρ con la fuerza G1 |
|---|---|---|---:|---:|---|---|---|---:|---:|
| `tex.acomp_patron_top_pct` (patrón más frecuente del piano, % de compases) | 2/20 (0,10) | 0,00–0,25 | 0,008 | 0,09 | 11/27 (0,41) | 12/16 (0,75) | 22/46 (0,48) | 0,51 | −0,59 |
| `rep.frase2_patron` (patrón igual en la 2.ª frase) | 2/18 (0,11) | 0,00–0,25 | 0,016 | 0,23 | 0/22 (0,00) | 6/12 (0,50) | 7/31 (0,23) | 0,50 | −0,80 |
| `eval.fam_forma` | 19/22 (0,86) | 0,71–1,00 | 0,008 | 0,15 | 19/27 (0,70) | 4/16 (0,25) | 19/44 (0,43) | 0,32 | +0,75 |
| `tex.mel_saltos_grandes_pct` (saltos > 5.ª justa) | 3/22 (0,14) | 0,00–0,29 | 0,008 | 0,15 | 7/27 (0,26) | 9/16 (0,56) | 17/46 (0,37) | 0,54 | −0,78 |
| `eval.melodia` | 19/24 (0,79) | 0,58–0,96 | 0,039 | 0,67 | 25/27 (0,93) | 7/16 (0,44) | 39/46 (0,85) | 0,69 | +0,77 |
| `bajo.e_repite` | 3/20 (0,15) | 0,00–0,29 | 0,016 | 0,34 | 14/27 (0,52) | 8/16 (0,50) | 26/46 (0,57) | 0,53 | −0,23 |
| `tex.choques_sin_resolver_pct` | 3/18 (0,17) | 0,00–0,32 | 0,031 | 0,79 | 20/27 (0,74) | 3/16 (0,19) | 26/46 (0,57) | 0,49 | −0,65 |
| `tex.mel_moldes_por_compas` | 19/24 (0,79) | 0,58–0,96 | 0,039 | 0,67 | 18/25 (0,72) | 10/16 (0,62) | 29/46 (0,63) | 0,56 | +0,41 |
| `rep.eco` | 8/10 (0,80) | 0,57–1,00 | 0,250 | 1,00 | 7/22 (0,32) | 9/11 (0,82) | 25/36 (0,69) | 0,68 | +0,53 |
| *Detector de procedencia:* `eval.textura` | 6/20 (0,30) | — | 0,29 | 1,00 | 23/26 (0,88) | 11/16 (0,69) | **46/46** | **0,97** | −0,25 |
| *Detector de procedencia:* `eval.fam_bajo` | 16/20 (0,80) | 0,57–1,00 | 0,070 | 0,83 | 20/27 (0,74) | 12/16 (0,75) | **46/46** | **0,99** | +0,49 |
| *Detector de procedencia:* `piano.formula` | 8/20 (0,40) | 0,15–0,68 | 0,73 | 1,00 | 0/5 | 6/8 | 41/46 (0,89) | 0,90 | −0,38 |
| `voz.interior_pct` | 7/22 (0,32) | 0,10–0,55 | 0,29 | 1,00 | 22/23 (0,96) | 4/16 (0,25) | 7/46 (0,15) | 0,12 | −0,22 |
| `sup.posicion` (superficie) | 9/24 (0,38) | — | 0,51 | 1,00 | 6/27 (0,22) | 7/16 (0,44) | 24/46 (0,52) | 0,54 | +0,11 |
| `idio.mel` (idiolecto) | 17/24 (0,71) | — | 0,18 | 1,00 | 6/27 (0,22) | 13/16 (0,81) | 30/46 (0,65) | 0,65 | +0,30 |

- **Nada pasa la corrección.** Con 9 pares decisivos no se puede, y no hay que esperarlo. La mejor llega a
  p = 0,09 corregida.
- **El sesgo de la base.** «Gana la nueva» acierta 7 de 9. La información está en los dos pares en que gana la
  anterior:
  - `eval.melodia`, `tex.mel_saltos_grandes_pct`, `tex.acomp_patron_top_pct` y `eval.fam_forma` aciertan esos dos y
    8 de 8 (o 8 de 9) en total;
  - `rep.frase2_patron` y `bajo.e_repite` aciertan 7 de 7;
  - acertar los dos por azar tiene una probabilidad de 1/4 por medida. Es una pista, no una prueba.
- **Los choques que cuento yo** (semitono atacado en el pulso que no resuelve por grado) bajan versión a versión y
  aciertan en NN: 3 de 18, menos choques gana. **En RR salen al revés:** los maestros tienen más (Brahms op. 7/3:
  15 %; Zemlinsky op. 6/3: 17 %; los menores, 0–6 %). G1 juzga la disonancia por su contexto, y un recuento no la ve.
- **El analizador da 0 errores en todas nuestras versiones.** `aviso.errores_10c` no varía y no puede predecir, aunque
  «choques» sea la razón más citada por G1.

### 3.3 Las hipótesis de la repetición, una por una

El signo esperado sale del estudio de la repetición y de m31: menos literal en a′ y en los c. 5–8 del regreso; cabeza
literal; patrón conservado; más eco.

| Medida | Esperado | NN | IC 95 % | RR | NR-menor | NR-maestro | AUC procedencia | ρ con la fuerza G1 |
|---|---|---|---|---|---|---|---:|---:|
| `rep.frase2_lit` | − | 6/12 (0,50) | 0,14–0,83 | 0/15 (0,00) | 8/16 (0,50) | 4/41 (0,10) | 0,26 | +0,18 |
| `rep.frase2_lit_5_8` | − | 6/12 (0,50) | 0,17–0,83 | 1/10 (0,10) | 7/13 (0,54) | 8/37 (0,22) | 0,35 | +0,18 |
| `rep.tema_lit_1_4` | + | 7/16 (0,44) | 0,19–0,72 | 2/4 | 5/6 | 7/16 (0,44) | 0,44 | −0,03 |
| `rep.tema_lit_5_8` | − | 5/10 (0,50) | 0,00–1,00 | 6/6 (1,00) | 2/3 | 19/20 (0,95) | 0,85 | +0,24 |
| `rep.tema_dif` | + | 5/20 (0,25) | 0,06–0,50 | 2/4 | 2/8 | 9/19 (0,47) | 0,44 | −0,39 |
| `rep.frase2_patron` | + | **2/18 (0,11)** | 0,00–0,25 | **0/22 (0,00)** | 6/12 (0,50) | 7/31 (0,23) | 0,50 | **−0,80** |
| `rep.tema_patron` | + | 6/16 (0,38) | 0,10–0,65 | 2/6 | 4/6 | 11/20 (0,55) | 0,66 | −0,36 |
| `rep.rep_patron` | + | 4/20 (0,20) | 0,00–0,43 | 2/9 | 5/8 | 7/15 (0,47) | 0,70 | −0,69 |
| `rep.reg_patron` | + | 4/10 (0,40) | 0,00–0,75 | 5/14 (0,36) | 11/15 (0,73) | 9/15 (0,60) | 0,77 | 0,00 |
| `rep.cfg_regresos_literal-nuevo` | − | 3/8 (0,38) | 0,00–1,00 | 5/5 | 5/9 | 2/9 (0,22) | 0,33 | +0,26 |
| `rep.eco` | + | 8/10 (0,80) | 0,57–1,00 | 7/22 (0,32) | 9/11 (0,82) | 25/36 (0,69) | 0,68 | +0,53 |
| `rep.reg_capas` | − | 8/16 (0,50) | 0,19–0,79 | 5/12 (0,42) | 3/15 (0,20) | 8/19 (0,42) | 0,22 | −0,14 |

- **Lo literal de la melodía no predice entre nuestras versiones** (0,44–0,50). Nuestras versiones lo movieron poco, y
  en direcciones mezcladas (m29 del violín lo subió y ganó).
- **Sí separa al maestro del menor:** `frase2_lit` da 0 de 15 en RR. Y separa lo real de lo nuestro: 4 de 41 en
  NR-maestro, AUC 0,26. Es a la vez marca de calidad (RR) y de procedencia.
- **El regreso de las reales del examen es *más* literal en los c. 5–8 que el nuestro:** 19 de 20, AUC 0,85. Solo 4–5
  reales tienen un regreso de la cabeza medible, pero en esta muestra «recomponer la continuación» no es lo que nos
  separa de ellas.
- **El patrón conservado va al revés en todos los niveles.**
  - Entre nuestras versiones gana la que cambia la figura en a′: 7 de 7 pares decisivos (`frase2_patron`) y 8 de 8
    (`acomp_patron_top_pct`).
  - Entre maestro y menor, los menores de piano solo conservan su Alberti o su balanceo, y pierden: 0 de 22.
- **Una salvedad que importa.** En los pares en que ganó «cambiar la figura» (m24/m26 → m27), la melodía de a′ era
  literal. Era la regla `rep.inmediata`: «si todo repite, cambia la textura», y cambiar la figura rescataba una copia.
  **Ningún juicio prueba la combinación de m31**, con la melodía que cambia sobre la figura sostenida. El 24 % de los
  regresos de los maestros lentos son así («variada-quieta»).
- **Los votos de la hipótesis de la repetición**, en los 12 pares, aciertan **2,5 de 9 pares decisivos**. El voto de las
  razones de G1, 5,5 de 9 (`compuesto.py`).

## 4. Nuestras frente a las reales, y el anclaje

**NR-maestro no deja nada que predecir:** G1 elige al maestro 46 de 46 veces.
- **Lo que «predice» ahí es procedencia.** Hay 34 medidas que aciertan ≥ 80 % o ≤ 20 %, con ≥ 20 juicios. De las 32 que
  tienen datos en NN, **15 apuntan en la misma dirección** entre nuestras versiones: es el azar.
- **Los detectores perfectos** (46 de 46) son `eval.fam_bajo`, `eval.textura` y `piano.masc`.
  - `eval.textura` apunta **al revés** entre nuestras versiones (6 de 20).
  - Como filtro, retendría las versiones que G1 prefiere.

**NR-menor:** las 4 victorias nuestras no las predice nada que venga de otro conjunto.
- La transferencia desde RR acierta en media 0,44, y desde NN 0,49.
- G1 dice por qué ganaron: el menor «encadena repeticiones literales sin desarrollo […] sobre un acompañamiento
  invariable» (Claribel), o es «un ejercicio mecánico de escalas» (Czerny).
- `tex.acomp_patron_top_pct` acierta 12 de 16, pero **al revés**: el menor tiene más fórmula y, aun así, gana 12 de 16
  veces. G1 no castiga la fórmula sola: la castiga cuando no hay otra cosa.

**RR (maestro frente a menor).** G1 coincide aquí con la verdad (27 de 27), así que «predecir a G1» es separar al
maestro del menor. Pasan la corrección:

| Medida | RR | p corregida | NN | AUC procedencia |
|---|---|---:|---|---:|
| `tex.piano_ataques_compas` | 27/27 | 0,001 | 15/24 | 0,81 |
| `rep.frase2_patron` | 0/22 | 0,015 | 2/18 | 0,50 |
| `bajo.n_rep` | 1/25 | 0,017 | 10/16 | 0,31 |
| `forma.tema_regresos` | 0/20 | 0,019 | 6/12 | 0,17 |
| `rep.reg_cubierto` | 2/27 | 0,044 | 6/16 | 0,44 |
| `eval.melodia`, `eval.todas`, `eval.fam_capas` | 25/27 | 0,044 | 19/24, 17/24, 8/22 | 0,69–0,89 |
| `voz.interior_pct` | 22/23 | 0,049 | 7/22 | 0,12 |

- **Los menores repiten más:**
  - la 2.ª frase literal;
  - el tema que vuelve;
  - los tramos que regresan.
- **`tex.piano_ataques_compas` es un artefacto de plantilla.** Cinco de los seis menores son de piano solo: su
  «acompañamiento» es solo la m.i.
- **El evaluador de banda no se invierte aquí** (25 de 27), pero juega en casa: los menores del examen (Burgmüller,
  Czerny, Streabbog, Vanhal, Müller) están en su entrenamiento (`docs/investigacion/evaluador-banda/datos/pliegues.json`).
- **La transferencia RR → NN es nula:** 46 medidas con |acierto − 0,5| ≥ 0,25 en RR aciertan en media **0,53** en NN.
  Lo que separa al maestro del menor no ordena nuestras versiones. Las excepciones son `rep.frase2_patron` (0,89) y
  `eval.melodia` (0,79).
- **La transferencia NN → RR es algo mejor:** 26 medidas, 0,62 de media.

## 5. Las razones de G1

Las respuestas se parten en frases. Cada una se atribuye a la pieza que nombra: «**A**», «Pieza B», «la A», o la
cabecera de su sección. Cuando una frase nombra las dos, se corta en cada mención. Un tema cuenta una vez por juicio y
por lado.
- **Es un recuento por palabras clave:** se comprobó a mano en 12 respuestas.
- **El lado sale bien casi siempre.** Algunas menciones del ganador son elogios negados: «nada se copia
  mecánicamente».
- **El «Por qué»** (las 2–4 frases del veredicto) es la señal más limpia. El análisis completo cita más cosas a los dos
  lados.

**En el «Por qué» (143 juicios): nº de juicios que dan el tema a favor del ganador / contra el perdedor**

| Tema | Todos | NN (24) | NR, gana la real (79) | NR, gana la nuestra (4) | RR (36) |
|---|---|---|---|---|---|
| armonía: color, modulación, cromatismo | **125** / 24 | 18 / 5 | 69 / 13 | 4 / 0 | 34 / 6 |
| choques / conducción / sin resolver | 28 / **105** | 8 / **18** | 16 / 67 | 0 / 3 | 4 / 17 |
| **acompañamiento mecánico / de fórmula** | 1 / **96** | 0 / 8 | 0 / 54 | 0 / 4 | 1 / 30 |
| forma / transiciones / proporción | **83** / 33 | 16 / 8 | 41 / 18 | 3 / 1 | 23 / 6 |
| bajo (línea, cromático, pedal) | **76** / 10 | 11 / 1 | 41 / 6 | 2 / 0 | 22 / 3 |
| diálogo / imitación / camerístico | **65** / 7 | 9 / 2 | 35 / 5 | 4 / 0 | 17 / 0 |
| clímax / culminación | **63** / 27 | 15 / 7 | 22 / 19 | 4 / 0 | 22 / 1 |
| repetición literal / calco | 1 / **62** | 1 / 7 | 0 / 27 | 0 / 4 | 0 / 24 |
| ritmo: célula, molde, cuadratura | 2 / **62** | 0 / 6 | 2 / 38 | 0 / 2 | 0 / 16 |
| canto / línea larga / fraseo | **59** / 9 | 11 / 5 | 25 / 2 | 3 / 0 | 20 / 2 |
| escritura idiomática | 53 / 32 | 5 / 4 | 37 / 25 | 1 / 0 | 10 / 3 |
| regreso / reexposición (transformado) | **50** / 5 | 8 / 2 | 25 / 3 | 3 / 0 | 14 / 0 |
| desarrollo / economía motívica | 46 / 21 | 6 / 3 | 24 / 9 | 2 / 2 | 14 / 7 |
| cadencias | 32 / 23 | 6 / 6 | 20 / 10 | 1 / 2 | 5 / 5 |
| textura: voces interiores, densidad | 11 / 22 | 2 / 2 | 7 / 13 | 0 / 0 | 2 / 7 |

- **Lo que hunde a una pieza en G1:**
  - choques sin resolver (73 % de los juicios);
  - acompañamiento mecánico (67 %);
  - repetición literal (43 %);
  - molde rítmico (43 %).
- **Lo que la salva:**
  - una armonía con color (87 %);
  - forma y transiciones;
  - un bajo con línea;
  - diálogo;
  - clímax;
  - canto;
  - un regreso transformado.
- **La asimetría es casi total en tres temas:**
  - repetición literal: 1 a 62;
  - acompañamiento mecánico: 1 a 96;
  - molde rítmico: 2 a 62.

  Nunca son razón para ganar, solo para perder.
- **Entre versiones nuestras (NN), lo que pesa es la escritura:** choques, 18 de 24. Le siguen el acompañamiento (8)
  y la repetición (7).
- **Las 14 críticas F9 de G1** (los «Qué falla» de nuestra pieza: m26–m29, lentos) dan el mismo orden:
  - choques, 13 de 14;
  - clímax, 12;
  - acompañamiento mecánico, armonía y cadencias, 11 cada uno;
  - repetición literal y molde rítmico, 9 cada uno.

  Coincide con `defectos-recurrentes-g1.md`. En `docs/investigacion/juez-gemini/critico/` hay 14 críticas, no 15.

**¿Coinciden las razones con las medidas?**

| Razón de G1 (contra el perdedor) | Medida que la sigue | ¿Predice? |
|---|---|---|
| Acompañamiento mecánico / de fórmula | `tex.acomp_patron_top_pct` (patrón de ataques dominante) | **Sí entre nuestras** (8 de 8 pares; AUC procedencia 0,51). No frente al menor (12 de 16 al revés). `piano.formula` y `oficio.figura_pct` no predicen en NN (0,40–0,44): la primera es procedencia (AUC 0,90) |
| Repetición literal | `rep.frase2_lit`, `oficio.calco_pct`, `rep.tema_lit_*` | **No entre nuestras** (0,50). Sí maestro/menor (0 de 15) y procedencia (0,26) |
| Molde rítmico | `tex.mel_moldes_por_compas`, `tex.mel_molde_top_pct`, `forma.celula_dom` | Débil: 0,79 en NN, 0,72 en RR (más moldes distintos gana). `mel_molde_top_pct` va al revés en NN (0,75) |
| Choques sin resolver | `aviso.errores_10c` (siempre 0); `tex.choques_sin_resolver_pct` | La mía, sí en NN (3 de 18), **al revés en RR**. No es medible por recuento |
| Piano delgado / sin voces interiores | `tex.piano_voces_media`, `voz.interior_pct` | `piano_voces_media`: 0,64 NN, 0,78 RR. `voz.interior_pct`: al revés en NN (0,32) y procedencia (0,12): nuestras obras tienen **más** «línea propia» que las reales, y G1 dice que nos faltan voces interiores. El aviso mide otra cosa |
| Armonía, bajo, diálogo, clímax, regreso (a favor) | `eval.fam_forma`, `eval.melodia`, `bajo.*`, `global.cima_*` | `eval.fam_forma` y `eval.melodia`, sí en NN (0,79–0,86). El resto, nada claro. El diálogo y el color armónico no tienen medida |

## 6. ¿Sirve algo como filtro previo?

**El voto aprendido, dejando un par fuera** (`compuesto.py`), sobre los 9 pares decisivos:

| Voto | Acierto en 9 pares decisivos |
|---|---:|
| «Gana siempre la nueva» (base) | 7 |
| Hipótesis de la repetición, a priori (14 medidas) | 2,5 |
| Razones de G1, a priori (12 medidas) | 5,5 |
| La mejor medida de los otros 11 pares (k = 1) | 6,5 |
| Las 3 mejores (k = 3) | 7 |
| Las 5 mejores (k = 5) | **8** |

**Ningún proxy sustituye a G1:** el mejor gana a la base por un par.

**Como filtro, para no gastar G1 en una versión que ya pierde frente a su anterior,** el material da para esto:
- **Comparar la versión nueva con la anterior del mismo encargo en cuatro medidas:**
  - `tex.acomp_patron_top_pct`: el patrón de ataques más frecuente del piano, en % de compases (menos es mejor);
  - `tex.mel_saltos_grandes_pct`: menos es mejor;
  - `eval.melodia`: más es mejor;
  - `eval.fam_forma`: más es mejor.
- **Si empeora en 3 o 4 de ellas, revisarla antes de juzgarla.** Las cuatro aciertan los dos pares en que G1 prefirió la
  versión anterior, y ninguna es un detector de procedencia.
- **Solo en lo lento, y solo entre versiones.** Es lo único validado. Frente a las reales o al menor no predice nada.
- **`eval.fam_forma` tiene un aviso propio:** su docstring advierte que sube al hacer literales los regresos.

**No usar como filtro:**
- **los detectores de procedencia:** `eval.textura`, `eval.fam_bajo`, `eval.fam_capas`, `piano.formula`,
  `piano.masc`, `aviso.avisos_10c`, `tex.solista_silencio_pct`. Separan lo real de lo nuestro y no ordenan nuestras
  versiones; `eval.textura` las ordena al revés;
- **los separadores maestro/menor**, por sí solos: no se transfieren (0,53);
- **los recuentos de disonancia.**

## 7. Qué dice esto de la hipótesis de m31

m31 = m29 con tres cambios en los dos lentos (`repeticion-frente-a-maestros.md`, propuesta 5):
1. a′ con la continuación nueva sobre la misma figura;
2. a″ con la cabeza literal y la continuación recompuesta;
3. la figura del piano de a, sostenida en a′ y a″.

**Dos mitades, con suerte distinta.**
- **Melodía (1 y 2): a favor, con poca prueba.**
  - El par mínimo m29 → m30 del violín (2–0) y lo que G1 dice de él.
  - «Repetición literal», que es razón de perdedor en 62 juicios y de ganador en 1.
  - Los menores repiten la 2.ª frase literal y los maestros no (RR).
  - En contra, o neutro: entre nuestras versiones, lo literal no ordena nada (0,50), y las reales del examen recomponen
    *menos* que nosotros la continuación del regreso. Es una muestra pequeña.
- **Acompañamiento (3): en contra de todo lo medible.**
  - Lo dicen `rep.frase2_patron` (7 de 7 pares decisivos y 0 de 22 en RR) y `tex.acomp_patron_top_pct` (8 de 8).
  - Lo dice también la razón número 1 de G1 contra el perdedor: «acompañamiento mecánico», en el 67 % de los juicios.
  - G1 tampoco quiere el extremo contrario. A m27 del violín le reprocha que «cambia de textura de forma mecánica cada
    ocho compases»: quiere una figura que evolucione, ni fija ni a bloques.
  - La única defensa de (3) es que nunca se ha probado con la melodía que cambia encima.

**Predicción registrada antes de que vuelva G1** (`compuesto.py`, voto de las 5 mejores medidas con todos los pares):

| Par | Top-5 NN | Razones de G1 | Hipótesis de la repetición |
|---|---|---|---|
| lento-chelo m31 frente a m29 | **m29** (2 a 3) | m31 (3 a 2) | m31 (8 a 3) |
| lento-chelo m31 frente a m30 | **m30** (0 a 4) | m30 (2 a 3) | m31 (8 a 3) |
| lento-violin m31 frente a m29 | **m29** (0 a 5) | m29 (2 a 7) | m31 (10 a 1) |
| lento-violin m31 frente a m30 | **m30** (0 a 5) | m30 (2 a 7) | m31 (11 a 0) |

- **m31 del violín consigue lo melódico:** a′ literal baja del 100 al 38 %, y los c. 5–8 del regreso del 75–25 % al 0 %.
- **Y sostiene la figura:** el patrón dominante del piano sube del 35 % al **85 %** de los compases, y el patrón igual
  en a′ del 0 al 100 %.
- **Los proxies de G1 lo leen como «acompañamiento de fórmula»;** la hipótesis, como el plan del maestro.

**Si m31 pierde,** la mitad del acompañamiento sobra.

**Si gana,** el proxy del acompañamiento solo vale cuando la melodía repite, y hay que quitarlo del filtro.

**Para que los 16 juicios de m31 respondan a las dos mitades,** conviene la variante que pedía el estudio: **m31 con la
melodía nueva y el piano de m29/m30**, sin sostener la figura. Juzgada frente a m29, m30 y m31, separa los dos efectos.

**Otras predicciones** (m29 frente a m24 en los encargos nuevos, solo para calibrarnos):
- el top-5 da m24 en el rápido, la danza y el neoclásico, y m29 en el vals;
- las razones de G1 dan m29 en la danza y el neoclásico, y m24 en el vals y el rápido.

Son de poca confianza: el filtro solo está validado en lo lento.

## 8. Límites

- **Pocos datos.**
  - Entre versiones: 12 pares, 9 decisivos y dos encargos, los dos lentos.
  - **Se probaron 147 medidas**, más 2 votos a priori y 3 votos aprendidos. Nada de NN sobrevive a la corrección.
- **Las medidas no son independientes de la historia del método.**
  - Las versiones mejoraron casi siempre (7 de 9), y cualquier medida que derivara con el método parece predecir.
  - Por eso pesan los dos pares en que se retrocedió.
- **RR no es independiente por pares:** seis menores salen en todos los pares de su encargo. La permutación supone
  pares independientes, así que las p de RR son optimistas.
- **NR es casi determinista,** y por eso solo mide procedencia.
- **El fragmento.**
  - Las medidas de repetición, bajo, forma, oficio y textura se toman del fragmento que vio G1.
  - El idiolecto, la superficie y el evaluador, de la partitura entera.
  - El kit transportaba y normalizaba la grafía. Las medidas son relativas y no les afecta.
- **Las razones se cuentan por palabras clave.**
  - Sirven para el orden de frecuencias y para el lado, no para cifras finas.
  - «Choques» incluye las menciones de paralelas y de tritonos, y alguna de elogio («disonancias sobre pedal… de gran
    fuerza»).
- **G1 es un solo modelo:** lo que se predice es su gusto, que es el juez válido del proyecto pero no un músico
  (`vision-de-conjunto.md`, riesgo de Goodhart).

## Apéndice: código

En `<scratchpad>\g1-proxy\`. Orden:

```
python medir_frag.py
python medir_ly.py
python predice.py
python predice.py --todos
python razones.py
python pares.py
python compuesto.py
```

Las salidas son `medidas.json`, `medidas_ly.json`, `resultados*.json`, `salida-*.txt`, `razones.json`, `razones.txt`,
`pares.md` y `compuesto.json`. Se ejecutan desde la raíz del repositorio; leen `evaluacion/juicios.jsonl`, `examen/*.toml`,
`repertorio/corpus*.toml` y las respuestas de `docs/investigacion/juez-gemini/`.

### `medir_frag.py`

```python
"""Mide cada pieza que G1 ha juzgado (las nuestras del examen y las referencias), sobre el FRAGMENTO que vio el juez.

    python medir_frag.py            -> medidas.json (una fila plana por pieza)

Solo lee: no toca herramientas, reglas ni obras. Las mismas funciones que usan los calibrar_*.py, con un plan mínimo
igual para todas (unidad de tempo, estilo, carácter): así nuestras obras no llevan ventaja por tener plan.toml.
"""
from __future__ import annotations

import json
import sys
import tomllib
import traceback
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path("<repo>")
sys.path.insert(0, str(RAIZ))
AQUI = Path(__file__).resolve().parent

from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas import analisis_repeticion as ar  # noqa: E402
from herramientas import analisis_bajo as ab  # noqa: E402
from herramientas import analisis_forma as af  # noqa: E402
from herramientas import analisis_global as gl  # noqa: E402
from herramientas import analisis_oficio as of  # noqa: E402
from herramientas import analisis_voz_interior as vi  # noqa: E402
from herramientas import analizar as az  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.calibrar_bajo import ESCALARES as ESC_BAJO  # noqa: E402
from herramientas.calibrar_forma import ESCALARES as ESC_FORMA  # noqa: E402


def piezas() -> dict[str, dict]:
    """id del registro -> {ly, spec, mel, bajo, pulso, tempo_negra, tonalidad, encargo, papel}."""
    enc = {e["id"]: e for e in tomllib.loads((RAIZ / "examen/encargos.toml").read_text(encoding="utf-8"))["encargo"]}
    refs = tomllib.loads((RAIZ / "examen/referencias.toml").read_text(encoding="utf-8"))["referencia"]
    obras = tomllib.loads((RAIZ / "examen/obras.toml").read_text(encoding="utf-8"))["obra"]
    fichas = {}
    for man in ("corpus.toml", "corpus-examen.toml", "corpus-pedagogico.toml"):
        for p in tomllib.loads((RAIZ / "repertorio" / man).read_text(encoding="utf-8"))["pieza"]:
            fichas[p["ly"]] = p
    out = {}
    for r in refs:
        if not r.get("ly"):
            continue
        f = fichas[r["ly"]]
        out[r["id"]] = {"ly": r["ly"], "spec": r.get("compases"), "mel": f["melodia"], "bajo": f.get("bajo", ["piano-izq"]),
                        "pulso": f.get("pulso", "4"), "tempo_negra": f.get("tempo_negra"),
                        "tonalidad": r.get("tonalidad") or f.get("tonalidad"), "encargo": r["encargo"],
                        "papel": r["papel"], "real": True}
    for o in obras:
        if not o["version"].startswith("m"):
            continue
        e = enc[o["encargo"]]
        solista = "cello" if e["plantilla"].startswith("violonchelo") else "violin"
        u = e["unidad_tempo"]
        tn = e["tempo"] * (1.5 if u.endswith(".") else 1) * (4 / int(u.rstrip(".")))
        out[f"examen-{o['encargo']}@{o['version']}"] = {
            "ly": o["ly"], "spec": o.get("compases"), "mel": [solista], "bajo": ["piano-izq"], "pulso": u,
            "tempo_negra": tn, "tonalidad": o.get("tonalidad", e["tonalidad"]), "encargo": o["encargo"],
            "papel": "nuestra", "version": o["version"], "real": False}
    return out


def tramos(spec: str | None) -> list[int] | None:
    if not spec:
        return None
    out = []
    for parte in spec.split(","):
        a, _, b = parte.strip().partition("-")
        out.extend(range(int(a), int(b or a) + 1))
    return out


def fragmento(ev, spec):
    """Los eventos de los compases del fragmento (como `examen.tramos`: desde el c. 1, sin anacrusa), renumerados
    desde 1 y con el tiempo cosido (sin huecos entre tramos)."""
    todos = sorted({e.compas for e in ev})
    cs = tramos(spec) or [c for c in todos if c >= 1]
    cs = [c for c in cs if c in set(todos)]
    largo = {}
    for e in ev:
        largo.setdefault(e.compas, e.long_compas)
    inicio_viejo = {}
    for e in ev:
        if e.compas in set(cs) and e.compas not in inicio_viejo and not e.gracia:
            inicio_viejo[e.compas] = e.t - e.pos
    for e in ev:
        if e.compas in set(cs) and e.compas not in inicio_viejo:
            inicio_viejo[e.compas] = e.t - e.pos
    nuevo, t = {}, 0.0
    for i, c in enumerate(cs, 1):
        nuevo[c] = (i, t)
        t += largo[c]
    res = []
    for e in ev:
        if e.compas not in nuevo:
            continue
        i, t0 = nuevo[e.compas]
        e2 = az.Evento(e.pentagrama, e.voz, e.midi_inst, i, e.pos, e.long_compas, t0 + (e.t - inicio_viejo[e.compas]),
                       e.gracia, e.tipo, list(e.valores))
        res.append(e2)
    return res, len(cs)


def textura_propia(a, mel, bajo) -> dict:
    """Medidas sencillas, mías, para las razones que más repite G1 (piano delgado, acompañamiento de fórmula,
    solista sin respirar, molde rítmico): no salen de ninguna herramienta."""
    r = {}
    notas = {p.pentagrama: p.notas for p in a.partes if p.notas}
    pianos = [p for p in notas if p not in mel]
    # voces simultáneas del piano en cada pulso (alturas distintas que suenan), con melodía sonando
    u = a.unidad
    voces, ataques_md, huecos = [], [], []
    for c in a.compases:
        t0, L = a.inicio[c], a.largo[c]
        k = max(1, round(L / u))
        for j in range(k):
            t = t0 + j * u + 1e-4
            son = {n.midi for p in pianos for n in notas[p] if n.t <= t < n.t + n.dur}
            voces.append(len(son))
            sol = [n.midi for p in mel for n in notas.get(p, []) if n.t <= t < n.t + n.dur]
            if son and sol:
                huecos.append(min(sol) - max(son))
    r["piano_voces_media"] = sum(voces) / max(1, len(voces))
    r["piano_3voces_pct"] = 100 * sum(v >= 3 for v in voces) / max(1, len(voces))
    r["piano_1voz_pct"] = 100 * sum(v <= 1 for v in voces) / max(1, len(voces))
    # hueco medio entre el agudo del piano y el grave del solista (semitonos; negativo = el piano por encima)
    r["hueco_piano_solista"] = sum(huecos) / max(1, len(huecos)) if huecos else None
    # registro: distancia media entre la nota más grave del bajo y la más aguda del resto del piano
    abiertos = []
    for c in a.compases:
        t0, L = a.inicio[c], a.largo[c]
        k = max(1, round(L / u))
        for j in range(k):
            t = t0 + j * u + 1e-4
            b = [n.midi for p in bajo for n in notas.get(p, []) if n.t <= t < n.t + n.dur]
            o = [n.midi for p in pianos if p not in bajo for n in notas[p] if n.t <= t < n.t + n.dur]
            if b and o:
                abiertos.append(max(o) - min(b))
    r["ambito_piano"] = sum(abiertos) / max(1, len(abiertos)) if abiertos else None
    # el solista: silencios (fracción del tiempo sin sonar, con la obra en marcha) y molde rítmico por compás
    sol = sorted((n for p in mel for n in notas.get(p, [])), key=lambda n: n.t)
    if sol:
        tot = sum(a.largo[c] for c in a.compases)
        suena = 0.0
        fin = -1.0
        for n in sol:
            ini = max(n.t, fin)
            if n.t + n.dur > ini:
                suena += n.t + n.dur - ini
                fin = max(fin, n.t + n.dur)
        r["solista_silencio_pct"] = 100 * (1 - suena / max(1e-6, tot))
        rit = defaultdict(list)
        for n in sol:
            rit[n.compas].append(round((n.t - a.inicio[n.compas]) * 48))
        moldes = Counter(tuple(v) for v in rit.values() if v)
        r["mel_molde_top_pct"] = 100 * moldes.most_common(1)[0][1] / max(1, sum(moldes.values()))
        r["mel_moldes_por_compas"] = len(moldes) / max(1, sum(moldes.values()))
        alt = [n.midi for n in sol]
        r["mel_ambito"] = max(alt) - min(alt)
        saltos = [abs(b - a_) for a_, b in zip(alt, alt[1:])]
        r["mel_saltos_grandes_pct"] = 100 * sum(s > 7 for s in saltos) / max(1, len(saltos))
        r["mel_grado_pct"] = 100 * sum(1 <= s <= 2 for s in saltos) / max(1, len(saltos))
        # cima: en qué fracción de la pieza cae la nota más aguda (1.ª vez)
        cima = max(alt)
        r["cima_posicion"] = next(n.t for n in sol if n.midi == cima) / max(1e-6, tot)
        r["cima_veces"] = sum(1 for x in alt if x == cima)
    # patrón de ataques del acompañamiento: el más frecuente por compás
    pat = defaultdict(set)
    for p in pianos:
        for n in notas[p]:
            pat[n.compas].add(round((n.t - a.inicio[n.compas]) * 48))
    pats = Counter(tuple(sorted(v)) for v in pat.values())
    if pats:
        r["acomp_patron_top_pct"] = 100 * pats.most_common(1)[0][1] / max(1, sum(pats.values()))
        r["acomp_patrones_por_compas"] = len(pats) / max(1, sum(pats.values()))
    # densidad: ataques por compás del piano y del solista
    r["piano_ataques_compas"] = sum(len(notas[p]) for p in pianos) / max(1, len(a.compases))
    r["solista_notas_compas"] = len(sol) / max(1, len(a.compases))
    # «choques»: una nota que se ataca en un pulso y forma semitono (2.ª menor, 7.ª mayor, 9.ª menor) con otra que
    # suena; «sin resolver» si la siguiente nota de su pentagrama (la más cercana en altura entre las que atacan
    # después) no está a 1–2 semitonos (la apoyatura resuelve por grado; el choque de G1 no)
    todas = [(p, n) for p in notas for n in notas[p]]
    sig = {}
    for p in notas:
        ns = sorted(notas[p], key=lambda n: (n.t, n.midi))
        for i, n in enumerate(ns):
            j = i + 1
            while j < len(ns) and ns[j].t <= n.t + 1e-6:
                j += 1
            if j < len(ns):
                t1 = ns[j].t
                cand = [m.midi for m in ns[j:] if abs(m.t - t1) < 1e-6]
                sig[id(n)] = min(cand, key=lambda x: abs(x - n.midi))
    choques = sin_res = pulsos = 0
    for c in a.compases:
        t0, L = a.inicio[c], a.largo[c]
        k = max(1, round(L / u))
        for j in range(k):
            t = t0 + j * u
            pulsos += 1
            atacan = [(p, n) for p, n in todas if abs(n.t - t) < 1e-4]
            suenan = [n for _, n in todas if n.t <= t + 1e-4 < n.t + n.dur]
            hay = res = False
            for p, n in atacan:
                if any(m is not n and (abs(m.midi - n.midi) % 12 in (1, 11)) for m in suenan):
                    hay = True
                    s = sig.get(id(n))
                    if s is None or not (1 <= abs(s - n.midi) <= 2):
                        res = True
            choques += hay
            sin_res += res
    r["choques_pulso_pct"] = 100 * choques / max(1, pulsos)
    r["choques_sin_resolver_pct"] = 100 * sin_res / max(1, pulsos)
    return r


def medir_pieza(pid: str, d: dict) -> dict:
    ev0 = pe._eventos(RAIZ / d["ly"])
    ev, n = fragmento(ev0, d["spec"])
    mel, bajo, pulso = d["mel"], d["bajo"], d["pulso"]
    r: dict = {"id": pid, "encargo": d["encargo"], "papel": d["papel"], "real": d["real"], "compases": n}
    errores = {}

    def intento(nombre, f):
        try:
            f()
        except BaseException as e:  # noqa: BLE001
            errores[nombre] = f"{type(e).__name__}: {e}"

    # 1. repetición
    def rep():
        m = ar.medir(ev, mel, bajo, pe.unidad_pulso(pulso))
        for k, v in ar.planas(m).items():
            r[f"rep.{k}"] = v
        cf = ar.configuraciones(m)
        for grupo in ("tema", "regresos", "repeticiones"):
            xs = cf[grupo]
            for c in ("literal-nuevo", "variada-quieta", "variada-nuevo", "copia"):
                r[f"rep.cfg_{grupo}_{c}"] = (sum(x == c for x in xs) / len(xs)) if xs else None
        r["rep.compas_mismo_ritmo"] = m["compas"]["mismo_ritmo"]
    intento("repeticion", rep)

    az._tempo_negra = float(d["tempo_negra"]) if d.get("tempo_negra") else None
    plan = {"obra": {"unidad_tempo": pulso, "caracter": ""}}
    a = Analisis(az.construir_partes(ev), ev, plan, az.Hallazgo)
    a._mel, a._bajo = mel, bajo
    largo = sum(a.largo[c] for c in a.compases)
    minutos = 4 * largo / float(d["tempo_negra"]) if d.get("tempo_negra") else None

    def bajo_():
        rb = ab.medir(a, mel, bajo)
        for k in ESC_BAJO:
            v = rb.get(k)
            if isinstance(v, (int, float)) or v is None:
                r[f"bajo.{k}"] = v
        for k in ("n_pares", "b_repite", "b_cambia_pc"):
            r[f"bajo.clavado_{k}"] = rb.get("clavado", {}).get(k)
        r["bajo.saltarin_iv_otro"] = rb.get("saltarin", {}).get("iv_otro")
    intento("bajo", bajo_)

    def forma():
        rf = af.medir(a, mel, minutos, d.get("tempo_negra"), pulso)
        for k in ESC_FORMA:
            v = rf.get(k)
            if isinstance(v, (int, float)) or v is None:
                r[f"forma.{k}"] = v
    intento("forma", forma)

    def oficio():
        m_, acomp, b_ = of.pentagramas(a, mel, bajo)
        n0 = max(1, len(a.compases))
        figs = of.figuras(a, acomp)
        r["oficio.figura"] = max((len(x) for rs in figs.values() for x in rs), default=0)
        r["oficio.figura_pct"] = max((100 * sum(len(x) for x in rs if len(x) >= 4) / n0 for rs in figs.values()),
                                     default=0)
        rs, comun = of.ritmo_bajo(a, b_)
        r["oficio.bajo_racha"] = max((len(x) for x in rs), default=0)
        r["oficio.bajo_comun"] = comun
        reg = of.regresos(a, m_, b_)
        r["oficio.regreso_bajo"] = 100 * sum(len(t) for t, _, _ in reg) / n0
        r["oficio.regreso_igual"] = 100 * sum(len(t) for t, _, igual in reg if igual) / n0
        r["oficio.calco_pct"] = 100 * len({c for t, _, misma in reg if not misma for c in t}) / n0
        r["oficio.encima"] = of.encima_del_solista(a, m_)[0]
        for k, v in of.melodia_huella(a, m_).items():
            r[f"oficio.{k}"] = v
        r["oficio.par_int_100"] = 100 * len(of.paralelas_interiores(a)) / n0
        r["oficio.escalera"] = max((len(x) for x in of.escaleras(a, m_)), default=0)
        if a.segmentos:
            r["oficio.sept_int"] = len(of.septimas_interiores(a))
            r["oficio.colores"] = len(of.catalogos(a))
            r["oficio.inversion"] = 100 * sum(s.acorde.bajo != s.acorde.fundamental for s in a.segmentos) / len(a.segmentos)
    intento("oficio", oficio)

    def glob():
        m = gl.medir(a, mel, bajo, minutos)
        ci = m["cima"]
        if ci:
            r["global.cima_antes"] = len(ci["fuera"])
            r["global.cima_igual"] = len(ci["iguales"])
            r["global.escalon"] = ci["escalon"]
        ep = m["formulas"]["episodios"]
        tot = sum(len(v) for v in ep.values())
        r["global.formulas_100c"] = 100 * tot / max(1, len(a.compases))
        for k in ("cad64", "alberti", "dim7_pedal", "sexta_al_v", "secuencia"):
            r[f"global.{k}"] = len(ep[k])
        fr = m["frases"]
        if fr:
            r["global.frases_sin_cambio_pct"] = 100 * sum(not x["cambio"] for x in fr) / len(fr)
            r["global.frases_sin_culm_pct"] = 100 * sum(not x["clara"] for x in fr) / len(fr)
            r["global.compas_a_compas_pct"] = 100 * sum(x["compas_a_compas"] for x in fr) / len(fr)
        cr = m["cadencias"]
        if cr["n_todas"] >= 4:
            r["global.cad_lit"] = cr["repetidas_literal_pct"]
        if cr["n"] >= 4:
            r["global.cad_rep"] = cr["repetidas_pct"]
        from herramientas.calibrar_global import medir_piano
        for k, v in medir_piano(a.partes, ev, plan, pulso).items():
            if not k.startswith("_"):
                r[f"piano.{k}"] = v
    intento("global", glob)

    def voz():
        vz = vi.medir(a, mel, bajo)
        if vz:
            r["voz.interior_pct"] = vz["pct"]
    intento("voz", voz)

    def propia():
        for k, v in textura_propia(a, mel, bajo).items():
            r[f"tex.{k}"] = v
    intento("textura", propia)

    def avisos():
        # el analizador entero: avisos y errores por comprobación, por cada 10 compases
        orig = of.pentagramas

        def pentagramas(a_, m=None, b=None):
            return orig(a_, m if m is not None else mel, b if b is not None else bajo)
        of.pentagramas = pentagramas
        try:
            hs, _ = a.ejecutar()
        finally:
            of.pentagramas = orig
        n0 = max(1, len(a.compases))
        cnt = Counter()
        for h in hs:
            cnt[f"{h.nivel}:{h.comprobacion}"] += 1
            cnt[f"{h.nivel}:_total"] += 1
        r["_avisos"] = dict(cnt)
        r["aviso.errores_10c"] = 10 * cnt["error:_total"] / n0
        r["aviso.avisos_10c"] = 10 * cnt["aviso:_total"] / n0
    intento("avisos", avisos)

    r["_errores"] = errores
    return r


def main():
    ps = piezas()
    usados = set()
    for l in (RAIZ / "evaluacion/juicios.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            j = json.loads(l)
            if j.get("juez") == "G1":
                usados |= {j["a"], j["b"]}
    extra = [k for k in ps if k.startswith("examen-") and ("@m31" in k or "@m29" in k)]   # sin juicio: solo para ver
    res = {}
    for pid in sorted(usados | set(extra)):
        if pid not in ps:
            print("SIN FICHA", pid)
            continue
        try:
            res[pid] = medir_pieza(pid, ps[pid])
            print(pid, res[pid]["compases"], "errores:", list(res[pid]["_errores"]), flush=True)
        except BaseException as e:  # noqa: BLE001
            traceback.print_exc()
            print("FALLA", pid, e)
    (AQUI / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    main()
```

### `medir_ly.py`

```python
"""(Reanudable: no repite lo ya medido en medidas_ly.json.) Las medidas que leen la partitura entera (no el fragmento): idiolecto, superficie y evaluador de banda.

    python medir_ly.py     -> medidas_ly.json

Ojo: en las referencias con fragmento (compases de referencias.toml) miden la pieza entera, no lo que vio G1.
"""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

RAIZ = Path("<repo>")
sys.path.insert(0, str(RAIZ))
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from medir_frag import piezas  # noqa: E402


def main():
    from herramientas import idiolecto as idl
    from herramientas import superficie as sup
    from herramientas import evaluador as ev
    ps = piezas()
    med = json.loads((AQUI / "medidas.json").read_text(encoding="utf-8"))
    previo = json.loads((AQUI / "medidas_ly.json").read_text(encoding="utf-8")) if (AQUI / "medidas_ly.json").exists() else {}
    oy = None
    out = {}
    for pid in med:
        d = ps[pid]
        ly = RAIZ / d["ly"]
        r, err = {k: v for k, v in previo.get(pid, {}).items() if not k.startswith("_")}, {}
        if "idio.mel" not in r:
          try:
            oy = oy or idl.Oyente()
            x = oy.medir(ly, d["tonalidad"], d["pulso"], d["mel"], d["bajo"])
            r["idio.mel"], r["idio.bajo"] = x["mel"], x["bajo"]
          except BaseException as e:  # noqa: BLE001
            err["idiolecto"] = repr(e)
        if "sup.puntuacion" not in r:
          try:
            x = sup.evaluar(ly, d["tonalidad"], d["pulso"], d["mel"], d["bajo"])
            r["sup.puntuacion"], r["sup.posicion"] = x["puntuacion"], x["posicion"]
          except BaseException as e:  # noqa: BLE001
            err["superficie"] = repr(e)
        try:
            x = ev.evaluar(ly, d["tonalidad"], d["pulso"], d["mel"], d["bajo"])
            for k, v in x["resumen"]["ajustes"].items():
                r[f"eval.{k}"] = v
            for k, v in x["resumen"]["familias"].items():
                r[f"eval.fam_{k}"] = v
        except BaseException as e:  # noqa: BLE001
            err["evaluador"] = repr(e)
        r["_errores"] = err
        out[pid] = r
        print(pid, {k: round(v, 2) for k, v in r.items() if isinstance(v, float)}, err, flush=True)
    (AQUI / "medidas_ly.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
```

### `predice.py`

```python
"""¿Qué medidas de la partitura predicen lo que elige G1?

    python predice.py [--todos]      (--todos: también los juicios que atribuyen una obra; por defecto, estricto)

Lee medidas.json (medir_frag.py) y medidas_ly.json (medir_ly.py) y los juicios de G1 de evaluacion/juicios.jsonl.
Escribe resultados.json y imprime las tablas.

Tres conjuntos de juicios:
- NN: nuestra frente a nuestra (pares de versiones del mismo encargo);
- NR: nuestra frente a real, separado en frente al maestro (G1 elige siempre la real: no hay varianza que predecir)
  y frente al menor (la única parte de NR donde G1 a veces elige la nuestra);
- RR: maestro frente a menor (el anclaje).
Para cada medida, «acierto» = fracción de juicios en que la pieza con el valor MÁS ALTO es la que elige G1 (0,5 = no
predice; cerca de 0 = predice al revés). Los empates de la medida (|Δ| < 1e-9) no cuentan.
IC al 95 % por bootstrap de pares (cada par lleva sus dos órdenes). Corrección por comparaciones múltiples: permutación
del máximo (se invierte el ganador de pares enteros al azar y se toma el máximo, sobre todas las medidas, de la z
binomial |aciertos − n/2| / √(n/4), para que las medidas con pocos juicios no dominen).
"""
from __future__ import annotations

import json
import math
import random
import sys
import tomllib
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np

RAIZ = Path("<repo>")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from herramientas import escala_bt as BT  # noqa: E402

ESTRICTO = "--todos" not in sys.argv
RNG = random.Random(20261216)

# Hipótesis a priori (estudio de la repetición y m31): signo esperado de «más alto gana».
HIPOTESIS = {
    "rep.frase2_lit": -1, "rep.frase2_lit_5_8": -1, "rep.tema_lit_5_8": -1, "rep.tema_lit_1_4": +1,
    "rep.frase2_patron": +1, "rep.tema_patron": +1, "rep.reg_patron": +1, "rep.rep_patron": +1,
    "rep.cfg_regresos_literal-nuevo": -1, "rep.cfg_tema_literal-nuevo": -1, "rep.eco": +1, "rep.reg_capas": -1,
    "rep.tema_dif": +1, "rep.reg_dif": +1,
}
# Hipótesis sacadas de las razones de G1 (razones.py), antes de mirar estas medidas: el perdedor tiene acompañamiento
# de fórmula, molde rítmico, repetición literal, choques sin resolver, piano delgado.
HIPOTESIS_G1 = {
    "tex.acomp_patron_top_pct": -1, "piano.formula": -1, "oficio.figura_pct": -1, "tex.mel_molde_top_pct": -1,
    "forma.celula_dom": -1, "oficio.calco_pct": -1, "rep.frase2_lit": -1, "tex.choques_sin_resolver_pct": -1,
    "tex.piano_voces_media": +1, "voz.interior_pct": +1, "tex.piano_1voz_pct": -1, "piano.socio": +1,
}


def cargar():
    med = json.loads((AQUI / "medidas.json").read_text(encoding="utf-8"))
    p = AQUI / "medidas_ly.json"
    if p.exists():
        for k, v in json.loads(p.read_text(encoding="utf-8")).items():
            med[k].update({x: y for x, y in v.items() if not x.startswith("_")})
    refs = {r["id"]: r["papel"] for r in
            tomllib.loads((RAIZ / "examen/referencias.toml").read_text(encoding="utf-8"))["referencia"]}
    js = []
    for l in (RAIZ / "evaluacion/juicios.jsonl").read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        j = json.loads(l)
        if j.get("juez") != "G1" or not j["valido"]:
            continue
        if ESTRICTO and j["motivo"]:
            continue
        j["encargo"] = j["kit"].split("/")[1]
        j["perdedor"] = j["b"] if j["ganador"] == j["a"] else j["a"]
        j["par"] = j["kit"] + "|" + "~".join(sorted((j["a"], j["b"])))
        ra, rb = j["a"].startswith("real:"), j["b"].startswith("real:")
        if ra and rb:
            j["tipo"] = "RR"
        elif ra or rb:
            real = j["a"] if ra else j["b"]
            j["tipo"] = "NR-maestro" if refs[real] == "maestro" else "NR-menor"
        else:
            j["tipo"] = "NN"
        js.append(j)
    return med, refs, js


def medidas(med) -> list[str]:
    ks = set()
    for r in med.values():
        ks |= {k for k, v in r.items() if "." in k and isinstance(v, (int, float)) and not isinstance(v, bool)}
    return sorted(ks)


def val(med, p, k):
    v = med.get(p, {}).get(k)
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    return float(v)


def acierto(med, js, k, flips=None):
    """(aciertos, n) de «más alto gana»; flips: pares cuyo ganador se invierte (permutación)."""
    h = n = 0
    for j in js:
        g, p = (j["perdedor"], j["ganador"]) if flips and j["par"] in flips else (j["ganador"], j["perdedor"])
        vg, vp = val(med, g, k), val(med, p, k)
        if vg is None or vp is None or abs(vg - vp) < 1e-9:
            continue
        n += 1
        h += vg > vp
    return h, n


def bootstrap(med, js, k, B=2000):
    pares = defaultdict(list)
    for j in js:
        pares[j["par"]].append(j)
    claves = list(pares)
    xs = []
    for _ in range(B):
        muestra = [j for c in (RNG.choice(claves) for _ in claves) for j in pares[c]]
        h, n = acierto(med, muestra, k)
        if n:
            xs.append(h / n)
    xs.sort()
    if not xs:
        return None, None
    return xs[int(0.025 * len(xs))], xs[int(0.975 * len(xs)) - 1]


def perm_max(med, js, ks, P=5000):
    """Distribución nula del máximo |acierto − 0,5| sobre las medidas (invirtiendo pares enteros)."""
    pares = sorted({j["par"] for j in js})
    if len(pares) <= 14:
        combos = [set(c for c, f in zip(pares, bits) if f) for bits in product((0, 1), repeat=len(pares))]
    else:
        combos = [set(c for c in pares if RNG.random() < 0.5) for _ in range(P)]
    maxs, por_medida = [], defaultdict(list)
    for fl in combos:
        m = 0.0
        for k in ks:
            h, n = acierto(med, js, k, fl)
            d = abs(h - n / 2) / math.sqrt(n / 4) if n >= 4 else 0.0
            por_medida[k].append(d)
            m = max(m, d)
        maxs.append(m)
    return maxs, por_medida


def auc(xs, ys):
    """P(x > y) + ½ P(x = y): x reales, y nuestras."""
    if not xs or not ys:
        return None
    s = sum((x > y) + 0.5 * (x == y) for x in xs for y in ys)
    return s / (len(xs) * len(ys))


def spearman(x, y):
    from scipy.stats import spearmanr
    r = spearmanr(x, y)
    return float(r.correlation)


def main():
    med, refs, js = cargar()
    ks = medidas(med)
    # quitar las que no varían entre nuestras versiones lentas ni entre reales
    conj = {t: [j for j in js if j["tipo"] == t] for t in ("NN", "NR-maestro", "NR-menor", "RR")}
    print(f"Juicios ({'estricto' if ESTRICTO else 'todos los válidos'}):",
          {t: (len(v), len({j['par'] for j in v})) for t, v in conj.items()}, "medidas:", len(ks))

    # ---------------------------------------------------------------- BT de G1 por encargo (nuestras versiones)
    todos = BT.filtrar([j | {"pregunta": "examen"} for j in js], pregunta=None)
    fuerza = {}
    for e in sorted({j["encargo"] for j in todos}):
        aj = BT.ajustar([j for j in todos if j["encargo"] == e])
        for p in aj.piezas:
            fuerza[p] = float(aj.s[aj.idx(p)])
    nuestras_lentas = sorted(p for p in fuerza if p.startswith("examen-lento"))
    print("Fuerza BT de G1 (0 = media de las reales del encargo):")
    for p in nuestras_lentas:
        print(f"  {p:32s} {fuerza[p]:+.2f}")

    # ---------------------------------------------------------------- por medida
    filas = {}
    for k in ks:
        f = {"medida": k}
        for t, v in conj.items():
            h, n = acierto(med, v, k)
            f[t] = (h, n)
        # NN por pares (pares partidos = 0,5)
        por_par = defaultdict(list)
        for j in conj["NN"]:
            vg, vp = val(med, j["ganador"], k), val(med, j["perdedor"], k)
            if vg is None or vp is None or abs(vg - vp) < 1e-9:
                continue
            por_par[j["par"]].append(vg > vp)
        f["NN_pares"] = [sum(x) / len(x) for x in por_par.values()]
        # procedencia: AUC real > nuestra dentro de cada encargo con las dos (media ponderada)
        num = den = 0.0
        for e in {med[p]["encargo"] for p in med}:
            xs = [val(med, p, k) for p in med if med[p]["encargo"] == e and med[p]["real"]]
            ys = [val(med, p, k) for p in med if med[p]["encargo"] == e and not med[p]["real"]
                  and (any(j["a"] == p or j["b"] == p for j in js))]
            xs, ys = [x for x in xs if x is not None], [y for y in ys if y is not None]
            a = auc(xs, ys)
            if a is not None:
                num += a * len(xs) * len(ys)
                den += len(xs) * len(ys)
        f["proc_auc"] = num / den if den else None
        # fuerza BT de nuestras versiones lentas: Spearman dentro de cada encargo, media
        rhos = []
        for e in ("lento-chelo", "lento-violin"):
            ps = [p for p in nuestras_lentas if p.startswith(f"examen-{e}@")]
            xs = [(val(med, p, k), fuerza[p]) for p in ps if val(med, p, k) is not None]
            if len(xs) >= 5 and len({x for x, _ in xs}) > 1:
                rhos.append(spearman([x for x, _ in xs], [y for _, y in xs]))
        f["rho_bt"] = sum(rhos) / len(rhos) if rhos else None
        filas[k] = f

    # ---------------------------------------------------------------- permutación del máximo (NN y RR)
    utiles_nn = [k for k in ks if filas[k]["NN"][1] >= 6]
    utiles_rr = [k for k in ks if filas[k]["RR"][1] >= 10]
    maxs_nn, pm_nn = perm_max(med, conj["NN"], utiles_nn)
    maxs_rr, pm_rr = perm_max(med, conj["RR"], utiles_rr, P=2000)
    for k in ks:
        f = filas[k]
        for t, maxs, pm in (("NN", maxs_nn, pm_nn), ("RR", maxs_rr, pm_rr)):
            h, n = f[t]
            if n and k in pm:
                d = abs(h - n / 2) / math.sqrt(n / 4)
                f[f"p_{t}"] = sum(x >= d - 1e-12 for x in pm[k]) / len(pm[k])          # sin corregir
                f[f"pfw_{t}"] = sum(x >= d - 1e-12 for x in maxs) / len(maxs)          # corregido (máximo)
    # bootstrap solo de las que importan (hipótesis y las 25 mejores en NN)
    orden_nn = sorted((k for k in utiles_nn), key=lambda k: -abs(filas[k]["NN"][0] / filas[k]["NN"][1] - 0.5))
    for k in set(orden_nn[:25]) | set(HIPOTESIS) | set(HIPOTESIS_G1):
        if k not in filas:
            continue
        for t in ("NN", "RR", "NR-menor"):
            filas[k][f"ic_{t}"] = bootstrap(med, conj[t], k, B=1000)

    out = {"estricto": ESTRICTO, "n": {t: (len(v), len({j['par'] for j in v})) for t, v in conj.items()},
           "n_medidas": len(ks), "n_utiles_nn": len(utiles_nn), "n_utiles_rr": len(utiles_rr),
           "fuerza": fuerza, "filas": filas,
           "umbral_nn_5": sorted(maxs_nn)[int(0.95 * len(maxs_nn))], "umbral_rr_5": sorted(maxs_rr)[int(0.95 * len(maxs_rr))]}
    nombre = "resultados.json" if ESTRICTO else "resultados-todos.json"
    (AQUI / nombre).write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")

    def fmt(f, t):
        h, n = f[t]
        return f"{h}/{n}={h / n:.2f}" if n else "—"
    print(f"\nMedidas probadas: {len(ks)} (NN con ≥ 6 juicios útiles: {len(utiles_nn)}; RR con ≥ 10: {len(utiles_rr)})")
    print(f"Umbral del máximo al 5 % (z binomial = |aciertos − n/2| / √(n/4)): NN {out['umbral_nn_5']:.3f}; RR {out['umbral_rr_5']:.3f}")
    print("\n== Hipótesis a priori (signo esperado de «más alto gana») ==")
    for k, s in HIPOTESIS.items():
        if k not in filas:
            print(k, "sin datos")
            continue
        f = filas[k]
        print(f"{k:34s} {s:+d}  NN {fmt(f, 'NN'):12s} p={f.get('p_NN', float('nan')):.3f} ic {f.get('ic_NN')}  "
              f"RR {fmt(f, 'RR'):12s} NR-menor {fmt(f, 'NR-menor'):10s} NR-maestro {fmt(f, 'NR-maestro'):12s} "
              f"proc {f['proc_auc'] if f['proc_auc'] is None else round(f['proc_auc'], 2)} rho_bt {f['rho_bt'] if f['rho_bt'] is None else round(f['rho_bt'], 2)}")
    print("\n== Las 25 que más separan en NN ==")
    for k in orden_nn[:25]:
        f = filas[k]
        print(f"{k:34s} NN {fmt(f, 'NN'):12s} p={f.get('p_NN', 1):.3f} pFW={f.get('pfw_NN', 1):.3f} "
              f"pares={[round(x, 2) for x in f['NN_pares']]}  RR {fmt(f, 'RR'):12s} NR-menor {fmt(f, 'NR-menor'):10s} "
              f"proc {f['proc_auc'] if f['proc_auc'] is None else round(f['proc_auc'], 2)} rho_bt {f['rho_bt'] if f['rho_bt'] is None else round(f['rho_bt'], 2)}")
    print("\n== Hipótesis de las razones de G1 ==")
    for k, sg in HIPOTESIS_G1.items():
        if k not in filas:
            print(k, "sin datos")
            continue
        f = filas[k]
        print(f"{k:34s} {sg:+d}  NN {fmt(f, 'NN'):12s} ic {f.get('ic_NN')}  RR {fmt(f, 'RR'):12s} ic {f.get('ic_RR')} "
              f"NR-menor {fmt(f, 'NR-menor'):10s} NR-maestro {fmt(f, 'NR-maestro'):12s} "
              f"proc {f['proc_auc'] if f['proc_auc'] is None else round(f['proc_auc'], 2)} rho_bt {f['rho_bt'] if f['rho_bt'] is None else round(f['rho_bt'], 2)}")

    # transferencia: dirección elegida en un conjunto, probada en otro
    def acc(k, t):
        h, n = filas[k][t]
        return (h / n if n else None), n
    trans = {}
    for origen, destino, umbral in (("RR", "NN", 0.25), ("NN", "RR", 0.25), ("RR", "NR-menor", 0.25), ("NN", "NR-menor", 0.25)):
        sel = []
        for k in ks:
            a, n = acc(k, origen)
            b, m = acc(k, destino)
            if a is None or b is None or n < (6 if origen == "NN" else 10) or m < 4:
                continue
            if abs(a - 0.5) >= umbral:
                sg = 1 if a > 0.5 else -1
                sel.append((k, a, b if sg > 0 else 1 - b, m))
        if sel:
            media = sum(x[2] for x in sel) / len(sel)
            acuerdo = sum(x[2] > 0.5 for x in sel)
            iguales = sum(x[2] == 0.5 for x in sel)
            trans[f"{origen}->{destino}"] = {"n": len(sel), "media": media, "acuerdan": acuerdo, "empatan": iguales,
                                              "medidas": sel}
            print(f"\nTransferencia {origen} -> {destino}: {len(sel)} medidas con |acierto − 0,5| ≥ {umbral} en {origen}; "
                  f"en {destino}, acierto medio en esa dirección {media:.2f}; {acuerdo} por encima de 0,5, {iguales} en 0,5")
            for x in sorted(sel, key=lambda x: -abs(x[1] - 0.5))[:12]:
                print(f"   {x[0]:34s} {origen} {x[1]:.2f}  {destino} (misma dirección) {x[2]:.2f} (n={x[3]})")
    out["transferencia"] = trans
    (AQUI / nombre).write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")

    orden_rr = sorted(utiles_rr, key=lambda k: -abs(filas[k]["RR"][0] / filas[k]["RR"][1] - 0.5))
    print("\n== Las 20 que más separan en RR (maestro frente a menor) ==")
    for k in orden_rr[:20]:
        f = filas[k]
        print(f"{k:34s} RR {fmt(f, 'RR'):12s} p={f.get('p_RR', 1):.3f} pFW={f.get('pfw_RR', 1):.3f}  NN {fmt(f, 'NN'):12s} "
              f"proc {f['proc_auc'] if f['proc_auc'] is None else round(f['proc_auc'], 2)}")


if __name__ == "__main__":
    main()
```

### `razones.py`

```python
"""Clasifica las razones de G1 (las 143 respuestas en bruto y las 14 críticas) por tema y por a quién se refieren.

    python razones.py        -> razones.json y tablas en pantalla

Cada respuesta se parte en frases; cada frase se atribuye a la pieza A o B que nombra («**A**», «Pieza A», «la A»,
«A resulta…»); si no nombra ninguna, hereda la de la frase anterior del mismo párrafo. Un tema cuenta una vez por
juicio y lado (ganador / perdedor). Se usa el análisis entero y, aparte, solo el «Por qué».
Es un recuento por palabras clave: aproximado (se validó a mano con 12 respuestas; ver el informe).
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path("<repo>")
AQUI = Path(__file__).resolve().parent
RESP = RAIZ / "docs/investigacion/juez-gemini/respuestas"
CRIT = RAIZ / "docs/investigacion/juez-gemini/critico"

TEMAS = {
    "repetición literal / calco": r"literal|calc[aoó]|copi[ae]|idéntic|nota por nota|clónic|se repite|repite (?:casi )?(?:la|el|los|las|nota|tal)|reiter|duplica (?:el|la|los)|vuelve intact|reproduce",
    "acompañamiento mecánico / de fórmula": r"mecánic|fórmula|formular|machac|invariabl|plantilla|alberti|patr[oó]n(?:es)? (?:fij|rígid|idéntic|invariab|clónic)|martill|monóton[oa] (?:acompa|arpeg)|arpegio plano|rutinari",
    "textura: voces interiores, densidad, registro": r"voz interi|voces interi|voz intern|voces intern|polifon|delgad|vac[ií][oa]|hueco|registro medio|relleno|densidad|empastad|embarrad|desnud|esquelétic|ralo|pobre (?:textur|armon)",
    "diálogo / imitación / camerístico": r"diálog|dialog|camerístic|imitaci|imitativ|intercambi|interlocutor|protagonismo|réplica|contracanto|canon\b|responde",
    "canto / línea larga / fraseo": r"canto\b|cantab|cantabil|línea (?:larga|melódica)|melodía larga|aliento|respir|orgánic|fraseo|lírico|lirismo|arco\b",
    "ritmo: célula, molde, cuadratura": r"célula|molde|cuadr(?:ad|icul)|rígid|bloques? de (?:un|dos) compás|obsesiv|misma (?:figura|fórmula) rítmica|monotonía rítmica|flexibilidad rítmica|variedad rítmica",
    "armonía: color, modulación, cromatismo": r"armon[ií]|modula|cromátic|napolitan|enarmón|mediante|sexta aumentada|dominante secundaria|modal|plan tonal",
    "choques / conducción / sin resolver": r"choque|chocan|choca\b|paralel|sin resolver|no resuelve|sin prepar|conducción de voces|torpe|áspero|errónea|cruce|quintas? (?:y|u) octavas|tritono",
    "clímax / culminación": r"clímax|climax|culmina|punto culminante|\bcima\b|ápice|cumbre",
    "regreso / reexposición": r"reexposici|regreso|retorno|vuelta del tema|reaparec|recapitul|vuelve el tema",
    "forma / transiciones / proporción": r"transici|yuxtapon|brusc|abrupt|costura|arquitectura|proporci|asimétric|simétric|cuadratur|forma\b|formal",
    "cadencias": r"cadenc",
    "bajo": r"\bbajo (?:melódic|cromátic|descendente|ascendente|activ|independ|estátic|inmóvil|caminante|fluye|pedal)|línea de(?:l)? bajo|bajos? muy bien|conducción de(?:l)? bajo|pedal",
    "desarrollo / economía motívica": r"motív|desarroll|germin|transforma|elabora|economía|variaci[oó]n",
    "escritura idiomática": r"idiomátic|pianístic|violinístic|para (?:el )?(?:violonchelo|violín|piano)|tesitura|escritura",
}
RX = {k: re.compile(v, re.I) for k, v in TEMAS.items()}
NEG = re.compile(r"\bA (?:diferencia|lo largo|partir|pesar|veces|su vez|la |los |las |un |una |cada|menudo|medida|modo|tal|ello|esto|ese|este|esa|esta)", re.I)
FORMA = re.compile(r"\b[AB][′'’]|\b[ABC](?:\s*[–-]\s*[ABC][′'’]?){1,4}\b|\bABA\b|\b[Ss]ecci[oó]n(?:es)? [AB]\b|\b[Pp]arte [AB]\b|\bla [AB] (?:central|contrastante)\b")
LADO = re.compile(r"(?<![\w`#])([AB])(?![\w`′'’])")
CABECERA = re.compile(r"^\s*(?:#+|\*\*\d|\d+\.\s+\*\*|[-*]\s+\*\*|\*\*)")


def _limpia(t: str) -> str:
    t = re.sub(r"`[^`]*`", " ", t)                 # notas y acordes
    t = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", t)     # enlaces [A.md](...)
    t = FORMA.sub(" ", t)
    return NEG.sub(" ", t)


def frases(texto: str):
    """(trozo, lado) con lado 'A'/'B'/None. Las cabeceras («### Pieza A», «- **A**:») fijan el lado de lo que sigue;
    dentro de una frase, cada mención de la otra pieza abre un trozo nuevo («B resuelve…, mientras A choca…»)."""
    out = []
    ctx = None
    for linea in texto.splitlines():
        if not linea.strip():
            continue
        limpia = _limpia(linea)
        if CABECERA.match(linea):
            m = LADO.search(limpia[:60])
            if linea.lstrip().startswith("#") or re.match(r"^\s*\*\*\d|^\s*\d+\.", linea):
                ctx = m.group(1) if m else None
            elif m:
                ctx = m.group(1)
        lado = ctx
        for f in re.split(r"(?<=[.;:])\s+", linea):
            fl = _limpia(f)
            cortes = [(m.start(), m.group(1)) for m in LADO.finditer(fl)]
            if not cortes:
                out.append((f, lado))
                continue
            # trozos: antes de la 1.ª mención, con el lado vigente; luego, cada mención abre su trozo
            if cortes[0][0] > 0:
                out.append((fl[:cortes[0][0]], lado))
            for i, (pos, l) in enumerate(cortes):
                fin = cortes[i + 1][0] if i + 1 < len(cortes) else len(fl)
                out.append((fl[pos:fin], l))
                lado = l
    return out


def partir(texto: str):
    """(análisis, por qué) de una respuesta."""
    m = re.search(r"^Por qué:\s*(.*?)(?=^¿Reconoces|\Z)", texto, re.M | re.S)
    porque = m.group(1) if m else ""
    cuerpo = texto.split("\nMejor:")[0]
    cuerpo = re.sub(r"^Tras leer.*?\n", "", cuerpo, count=1)
    return cuerpo, porque


def temas_por_lado(texto: str) -> dict[str, set[str]]:
    res = {"A": set(), "B": set()}
    for f, lado in frases(texto):
        if lado not in res:
            continue
        for k, rx in RX.items():
            if rx.search(f):
                res[lado].add(k)
    return res


def main():
    js = {}
    for l in (RAIZ / "evaluacion/juicios.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            j = json.loads(l)
            if j.get("juez") == "G1":
                js[j["fuente"].replace("\\", "/")] = j
    cuenta = {"todo": defaultdict(Counter), "porque": defaultdict(Counter)}
    por_juicio = []
    for fuente, j in sorted(js.items()):
        t = (RAIZ / fuente).read_text(encoding="utf-8")
        cuerpo, porque = partir(t)
        g = "A" if j["ganador"] == j["a"] else "B"
        ra, rb = j["a"].startswith("real:"), j["b"].startswith("real:")
        tipo = "RR" if ra and rb else ("NN" if not (ra or rb) else "NR")
        if tipo == "NR":
            gana_real = j["ganador"].startswith("real:")
            tipo = "NR (gana la real)" if gana_real else "NR (gana la nuestra)"
        fila = {"fuente": fuente, "tipo": tipo, "ganador": j["ganador"], "perdedor": j["b"] if g == "A" else j["a"]}
        for parte, texto in (("todo", cuerpo + "\n\n" + porque), ("porque", porque)):
            tl = temas_por_lado(texto)
            p = "B" if g == "A" else "A"
            for k in tl[g]:
                cuenta[parte][(tipo, "ganador")][k] += 1
                cuenta[parte][("todos", "ganador")][k] += 1
            for k in tl[p]:
                cuenta[parte][(tipo, "perdedor")][k] += 1
                cuenta[parte][("todos", "perdedor")][k] += 1
            fila[parte] = {"ganador": sorted(tl[g]), "perdedor": sorted(tl[p])}
        por_juicio.append(fila)
    n_tipo = Counter(f["tipo"] for f in por_juicio)
    n_tipo["todos"] = len(por_juicio)
    print("juicios por tipo:", dict(n_tipo))
    for parte in ("todo", "porque"):
        print(f"\n=== {parte}: tema · ganador / perdedor (n.º de juicios), todos y por tipo ===")
        for k in TEMAS:
            fila = [f"{k:45s}"]
            for tipo in ("todos", "NN", "NR (gana la real)", "NR (gana la nuestra)", "RR"):
                fila.append(f"{tipo[:6]} {cuenta[parte][(tipo, 'ganador')][k]:3d}/{cuenta[parte][(tipo, 'perdedor')][k]:3d}")
            print("  ".join(fila))
    # críticas: temas en la sección de nuestra pieza
    reg = [json.loads(l) for l in (CRIT / "registro.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    crit = Counter()
    n_crit = 0
    for f in sorted(CRIT.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        partes = re.split(r"^## Pieza ([AB])\s*$", t, flags=re.M)
        # el registro no dice qué fichero es cuál: la nuestra es la que tiene más «Qué falla» en las críticas de
        # G1 de este proyecto; se toma la sección cuyo nombre coincide con borrador_es del registro por fecha
        secciones = {partes[i]: partes[i + 1] for i in range(1, len(partes) - 1, 2)}
        if not secciones:
            continue
        nuestra = None
        m = re.search(r"m(\d\d)-(lento-\w+)-critica-g1-(\d)", f.name)
        cands = [r for r in reg if f"m{m.group(1)}/{m.group(2)}" in r["borrador"]]
        k = int(m.group(3)) - 1
        if k < len(cands):
            nuestra = cands[k]["borrador_es"]
        if nuestra not in secciones:
            continue
        n_crit += 1
        falla = "\n".join(re.findall(r"\*\*Qué falla:\*\*(.*)", secciones[nuestra]))
        titulos = "\n".join(re.findall(r"^\d+\. \*\*(.*?)\*\*", secciones[nuestra], re.M))
        for kk, rx in RX.items():
            if rx.search(falla + "\n" + titulos):
                crit[kk] += 1
    print(f"\n=== críticas ({n_crit}): temas en «Qué falla» de nuestra pieza ===")
    for kk in TEMAS:
        print(f"{kk:45s} {crit[kk]:2d}/{n_crit}")
    (AQUI / "razones.json").write_text(json.dumps({"n_tipo": n_tipo, "por_juicio": por_juicio,
                                                   "cuenta": {p: {f"{a}|{b}": dict(c) for (a, b), c in d.items()}
                                                              for p, d in cuenta.items()},
                                                   "criticas": {"n": n_crit, "temas": dict(crit)}},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
```

### `pares.py`

```python
"""Los 12 pares de versiones nuestras que juzgó G1, con el resultado y el Δ (nueva − anterior) de las medidas clave.

    python pares.py      -> tabla en Markdown (pares.md)
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

RAIZ = Path("<repo>")
AQUI = Path(__file__).resolve().parent

CLAVE = [("rep.frase2_lit", 100, "a′ literal"), ("rep.frase2_lit_5_8", 100, "a′ c. 5–8 lit."),
         ("rep.frase2_patron", 100, "a′ patrón ="), ("rep.tema_lit_1_4", 100, "regr. c. 1–4 lit."),
         ("rep.tema_lit_5_8", 100, "regr. c. 5–8 lit."), ("rep.tema_patron", 100, "regr. patrón ="),
         ("rep.eco", 100, "eco"), ("tex.acomp_patron_top_pct", 1, "patrón top %"),
         ("tex.mel_moldes_por_compas", 1, "moldes/c."), ("tex.choques_pulso_pct", 1, "choques %"),
         ("bajo.b_cambia_pc", 1, "bajo cambia"), ("sup.posicion", 1, "superficie")]


def main():
    med = json.loads((AQUI / "medidas.json").read_text(encoding="utf-8"))
    ly = AQUI / "medidas_ly.json"
    if ly.exists():
        for k, v in json.loads(ly.read_text(encoding="utf-8")).items():
            med[k].update(v)
    pares = defaultdict(list)
    for l in (RAIZ / "evaluacion/juicios.jsonl").read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        j = json.loads(l)
        if j.get("juez") != "G1" or j["a"].startswith("real:") or j["b"].startswith("real:"):
            continue
        pares[tuple(sorted((j["a"], j["b"]), key=lambda p: p.split("@")[1]))].append(j)
    filas = ["| Par (anterior → nueva) | G1: gana la nueva | " + " | ".join(t for _, _, t in CLAVE) + " |",
             "|---|---|" + "---:|" * len(CLAVE)]
    for (vieja, nueva), js in sorted(pares.items(), key=lambda kv: (kv[0][0].split("@")[0], kv[0][1])):
        g = sum(j["ganador"] == nueva for j in js)
        celdas = []
        for k, esc, _ in CLAVE:
            a, b = med[vieja].get(k), med[nueva].get(k)
            if a is None or b is None:
                celdas.append("—")
            else:
                celdas.append(f"{esc * a:.0f}→{esc * b:.0f}" if esc == 100 else f"{a:.2f}→{b:.2f}")
        enc = vieja.split("@")[0].removeprefix("examen-")
        filas.append(f"| {enc} {vieja.split('@')[1]} → {nueva.split('@')[1]} | {g} de {len(js)} | " + " | ".join(celdas) + " |")
    t = "\n".join(filas)
    (AQUI / "pares.md").write_text(t + "\n", encoding="utf-8")
    print(t)


if __name__ == "__main__":
    main()
```

### `compuesto.py`

```python
"""¿Sirve una combinación de medidas como filtro previo entre versiones nuestras? Validación honesta con 12 pares.

    python compuesto.py

1. Voto a priori: las medidas de HIPOTESIS_G1 (sacadas de las razones de G1, no de estos pares), cada una con su
   signo; gana la versión con más votos. Se prueba en los 12 pares NN.
2. Voto aprendido, dejando un par fuera: con los otros 11 pares se eligen las k medidas que más aciertan (≥ 10
   juicios útiles) y su signo; votan en el par apartado. Es la estimación honesta de un proxy elegido con datos.
3. Lo que predicen esos dos votos para m31 frente a m29 y m30 (predicción registrada antes de que vuelva G1).
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.argv = [sys.argv[0]]          # estricto
import predice as P  # noqa: E402


def voto(med, a, b, signos: dict[str, int]):
    """(+1 gana a, −1 gana b, 0 empate), votos a favor de a y de b."""
    va = vb = 0
    for k, s in signos.items():
        x, y = P.val(med, a, k), P.val(med, b, k)
        if x is None or y is None or abs(x - y) < 1e-9:
            continue
        if (x - y) * s > 0:
            va += 1
        else:
            vb += 1
    return (1 if va > vb else -1 if vb > va else 0), va, vb


def main():
    med, refs, js = P.cargar()
    ks = P.medidas(med)
    nn = [j for j in js if j["tipo"] == "NN"]
    pares = defaultdict(list)
    for j in nn:
        pares[j["par"]].append(j)
    res = {}

    def evaluar(nombre, elegir):
        filas, acierto, decisivos = [], 0.0, 0
        for par, jj in sorted(pares.items()):
            a, b = sorted({jj[0]["a"], jj[0]["b"]}, key=lambda p: p.split("@")[1])   # a = anterior, b = nueva
            gana_b = sum(j["ganador"] == b for j in jj)
            signos = elegir(par)
            v, va, vb = voto(med, b, a, signos)       # +1: el voto elige la nueva
            real = 1 if gana_b == len(jj) else (-1 if gana_b == 0 else 0)
            if real != 0:
                decisivos += 1
                acierto += 1 if v == real else (0.5 if v == 0 else 0)
            filas.append((a.split("@")[0].removeprefix("examen-"), a.split("@")[1], b.split("@")[1],
                          f"{gana_b}-{len(jj) - gana_b}", v, va, vb))
        print(f"\n== {nombre}: acierto en los {decisivos} pares decisivos = {acierto:.1f} ==")
        for f in filas:
            print(f"  {f[0]:13s} {f[1]}→{f[2]}  G1 {f[3]}  voto {'nueva' if f[4] > 0 else 'anterior' if f[4] < 0 else 'empate'}"
                  f" ({f[5]} a {f[6]})")
        res[nombre] = {"acierto": acierto, "decisivos": decisivos, "filas": filas}

    evaluar("Voto a priori (razones de G1)", lambda par: P.HIPOTESIS_G1)
    evaluar("Voto a priori (hipótesis de la repetición)", lambda par: P.HIPOTESIS)

    for k_top in (1, 3, 5):
        def elegir(par, k_top=k_top):
            resto = [j for j in nn if j["par"] != par]
            cand = []
            for k in ks:
                h, n = P.acierto(med, resto, k)
                if n >= 10:
                    cand.append((abs(h - n / 2) / (n / 4) ** 0.5, k, 1 if h > n / 2 else -1))
            cand.sort(reverse=True)
            return {k: s for _, k, s in cand[:k_top]}
        evaluar(f"Voto aprendido dejando un par fuera (k = {k_top})", elegir)

    # predicciones para m31 (y para la danza, el vals, el rápido y el neoclásico m29 frente a m24)
    print("\n== Predicción de los votos para pares aún sin juzgar ==")
    elegidas = []
    for k in ks:
        h, n = P.acierto(med, nn, k)
        if n >= 10:
            elegidas.append((abs(h - n / 2) / (n / 4) ** 0.5, k, 1 if h > n / 2 else -1))
    elegidas.sort(reverse=True)
    top5 = {k: s for _, k, s in elegidas[:5]}
    print("  top-5 con todos los pares:", top5)
    pred = {}
    for nueva, vieja in (("lento-chelo@m31", "lento-chelo@m29"), ("lento-chelo@m31", "lento-chelo@m30"),
                         ("lento-violin@m31", "lento-violin@m29"), ("lento-violin@m31", "lento-violin@m30"),
                         ("vals@m29", "vals@m24"), ("rapido-brillante@m29", "rapido-brillante@m24"),
                         ("danza-compuesta@m29", "danza-compuesta@m24"), ("neoclasico@m29", "neoclasico@m24")):
        a, b = "examen-" + nueva, "examen-" + vieja
        fila = {}
        for nombre, signos in (("razones G1", P.HIPOTESIS_G1), ("repetición", P.HIPOTESIS), ("top-5 NN", top5)):
            v, va, vb = voto(med, a, b, signos)
            fila[nombre] = f"{'nueva' if v > 0 else 'anterior' if v < 0 else 'empate'} ({va} a {vb})"
        pred[f"{nueva} frente a {vieja}"] = fila
        print(f"  {nueva:22s} frente a {vieja:22s}", fila)
    res["predicciones"] = pred
    res["top5"] = top5
    (AQUI / "compuesto.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
```
