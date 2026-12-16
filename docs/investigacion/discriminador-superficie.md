# Discriminador de superficie: qué separa la melodía del maestro de la del pastiche «sin alma»

Encargo del 14-12-2026. Ningún juez LLM distinguió una obra maestra de una reescritura correcta hecha
sobre su mismo plan: 0 de 24 juicios (`docs/calibracion-discriminacion/resultados.md`, §8). Los jueces
dicen que la melodía del maestro es «un esqueleto de acordes» y que el pastiche «canta». Este estudio
no pregunta a ningún juez. Mide rasgos de la superficie en pares maestro–pastiche y aprende de los
datos cuáles los separan.

Todo está en `docs/investigacion/discriminador-superficie/`. Las hipótesis se registraron antes de
medir, en `hipotesis.md`.

## Resumen

- **La separación es fácil y estable.**
  - Con 29 pares, un modelo lineal pone al maestro por encima de su pastiche en 29 de 29, dejando cada
    par fuera. Por permutación, p = 0,003: con etiquetas al azar, la nula llega a 0,69 en su p95.
  - Si se quitan los rasgos dudosos (los que dependen de las etiquetas de acorde y los del bajo),
    sigue en 29 de 29.
  - Si además se quitan la repetición y la expectativa, queda en 27 de 29 (p = 0,005).
  - Un solo rasgo, elegido dentro de cada pliegue, acierta el 90 %.
- **Lo que separa es lo contrario de lo que dicen los jueces.**
  - El pastiche es el que arpegia: tiene cinco veces más cadenas de saltos de 3.ª en el mismo sentido.
  - El maestro repite mucho más:
    - repite literalmente el compás o la frase cuando la armonía se repite;
    - repite notas;
    - transporta compases enteros.
  - El maestro da saltos más grandes, pero menos.
  - El maestro respira más a menudo.
  - El maestro alterna lo muy previsible con la sorpresa: su IC medio es más bajo y su dispersión, mayor.
  - El pastiche es lo que el juez LLM premia: «varía la segunda mitad», nunca se repite y siempre se
    mueve. Es lo que escribe un LLM cuando se le pide «la mejor música que sepas».
- **Nuestras obras caen en medio, más cerca del pastiche.**
  - En la proporción de notas del acorde y en las apoyaturas se parecen al maestro.
  - En la economía de la superficie se parecen al pastiche. Es decir, en la repetición literal, la nota
    repetida y la complejidad de Lempel-Ziv.
  - Ningún fragmento nuestro (0 de 35) llega a la mediana de los maestros.
  - El orden de nuestras obras en el modelo sin etiquetas coincide con los 6 veredictos de oído del
    usuario que se pueden comparar. Es una señal, no una prueba: son 10 obras.
- **Segunda fase (§8–§13): el modelo congelado vale como diagnóstico, no como objetivo.**
  - Validación limpia: 12 pastiches nuevos sobre originales no usados, 12 de 12 sin reentrenar.
  - Goodhart: los pastiches «informados» por la guía suben de 0 a 0,43 en el modelo, pero solo a 0,21 en
    un modelo ciego a la guía. El juez D+E los prefiere a los normales (7 de 7) y sigue prefiriendo el
    original (7 de 7). Solo 4 de 7 informados suben en los tres evaluadores.
  - Lesiones causales: repetir y no arpegiar son causa (romperlos baja el modelo y el juez lo nota). En
    cambio, el modelo no ve el ritmo: igualar las duraciones de un maestro le sube la nota. Tampoco ve la
    cima ni los errores de una nota, que el juez detecta siempre.
  - El evaluador más fiable en datos no usados es el juez D+E por pares: 36 de 36. Le siguen el modelo
    congelado (34 de 36) y el modelo ciego a la guía (24 de 36).
  - Herramienta: `herramientas/superficie.py`, no conectada al analizador.

## 1. Datos

| Grupo | N | Qué es |
|---|---:|---|
| Maestros | 170 fragmentos | El comienzo de cada pieza del corpus (`repertorio/corpus.toml` + Fauré) con melodía y acompañamiento separados. La cuerda sola se excluye. Son 12–32 compases según el compás, cortados al cierre de frase. |
| Pastiches | 29 | **26 nuevos (PS01–PS26)** y SA1–SA3 del experimento 1. |
| Nuestras | 35 fragmentos de 10 obras | `obras/`, en la versión de git (HEAD). Se toman todos los tramos de la misma longitud en que suena el solista. |

**Originales de los pastiches**:
- 11 lentos, 8 moderados y 7 rápidos;
- de Händel, Bach, Haydn, Mozart, Beethoven, Schubert, Mendelssohn, Schumann, Chopin, Field, Brahms y
  Chaikovski;
- ninguno citado en `references/lecturas/` ni en `obra-completa.md`, ni usado en el experimento 1.

La lista y los fragmentos están en `preparar.py` (SELECCION) y en `datos/clave.json`.

**Cómo se hizo cada pastiche** (`preparar.py`, `pastiches/PSnn/plan.md`):
- un plan automático del fragmento: estilo, género, tempo, tonalidad y compás; extensión y anacrusa;
  instrumento, ámbito y densidad (notas por compás y figuras); compás de la nota más aguda; frases con
  el acorde en que acaba cada una; y el cifrado compás a compás;
- el cifrado son acordes estimados del acompañamiento, sin la melodía (`comun.acordes`);
- un subagente compositor por pieza recibió solo ese plan y la plantilla (`PSnn.ly`). No vio las notas
  ni el título, y tenía prohibido abrir otros ficheros;
- el encargo era escribir la melodía y el bajo «como lo haría un buen compositor del estilo… la mejor
  música que sepas»;
- cada pastiche compila y tiene los compases del plan (`comprobar.py`).

**Diferencias con el experimento 1**:
- el plan es automático, no de un analista;
- el plan no dice qué frases repiten a otras, solo da el cifrado, que se repite cuando la música se
  repite;
- el compositor escribe solo melodía y bajo.

Los tres pares SA1–SA3, de plan manual con la forma explícita, van en el mismo sentido en los rasgos
clave (§4).

**Copia del original**: n-gramas de 5 intervalos del pastiche que están en su original. Mediana 0,000;
máximo 0,058 (PS14); con otros maestros, 0,005. Nadie reconoció la obra.

## 2. Rasgos (`rasgos.py`, 72 por fragmento)

Por fragmento, comparables entre tonalidades y compases: proporciones, tasas por compás o por pulso y
entropías.
- La **armonía** con la que se mide un pastiche es la de su original, es decir, el plan que recibió.
  También sus tonos locales.
- **Notas del acorde y adornos**, con su posición métrica:
  - notas de paso, bordaduras, apoyaturas, retardos, notas de paso acentuadas, escapadas y anticipaciones;
  - disonancias acentuadas por compás;
  - cadenas de arpegio.
- **Contorno**:
  - grados, saltos y saltos grandes; recuperación del salto; cambios de dirección; ámbito;
  - arco de cada frase (correlación con una parábola) y posición de su cima;
  - cima global y cima repetida;
  - final de frase largo sobre grado estable;
  - notas largas como metas: si son del acorde, si caen en el tiempo y si se llega a ellas por grado.
- **Repetición**:
  - complejidad LZ76 de (intervalo, cociente de IOI) y del contorno, y razón de zlib;
  - *m-types* de 4 notas literales y variados;
  - compases repetidos o transportados;
  - patrones rítmicos de compás.
- **Ritmo**:
  - entropía de las duraciones, nPVI, síncopas, puntillos y notas por pulso;
  - relación duración–altura y salto–duración.
- **Melodía y bajo**:
  - movimiento contrario, directo y oblicuo, y paralelas perfectas;
  - consonancia perfecta en la parte fuerte, imperfecta o disonante en el tiempo;
  - relleno (notas de la melodía por nota del bajo), ataques comunes y distancia.
- **Expectativa** (`herramientas/expectativa.py`):
  - IC medio, IC del STM, entropía de la predicción y DE del IC;
  - el LTM se entrena en 5 pliegues por pieza, así que ningún fragmento se mide con un LTM que haya
    visto su propia obra;
  - el pastiche usa el pliegue de su original.
- **Entropía** de intervalos y de grados, y cromatismo.

## 3. Resultados

### 3.1 Hipótesis registradas (29 pares; permutación de signos; Holm sobre 12)

| | Rasgo | Registrada | M > P | M < P | p Holm | Veredicto |
|---|---|:---:|---:|---:|---:|---|
| H1 | notas del acorde (duración) | M > P | 1 | 28 | 0,001 | **al revés**, y es un artefacto de las etiquetas (§3.3) |
| H2 | saltos ≥ 3 semitonos | M > P | 9 | 20 | 0,014 | **al revés**: el pastiche salta más (por 3.ª) |
| H3 | disonancias acentuadas por compás | M > P | 22 | 4 | 0,005 | **se cumple**; depende de las etiquetas |
| H4 | cima de frase en el centro | M < P | 11 | 13 | 1 | nada |
| H5 | arco de frase | M < P | 12 | 17 | 0,52 | nada |
| H6 | complejidad LZ (menos = más compresible) | M < P | 3 | 26 | 0,001 | **se cumple** |
| H7 | entropía de las duraciones | M < P | 21 | 8 | 0,006 | **al revés**: el maestro varía más el ritmo |
| H8 | síncopas por compás | M > P | 13 | 1 | 0,011 | **se cumple** (15 empates a cero) |
| H9 | movimiento contrario | M > P | 15 | 14 | 1 | nada |
| H10 | entropía de los intervalos | M < P | 14 | 15 | 1 | nada |
| H11 | final de frase largo y estable | M < P | 8 | 15 | 1 | nada |
| H12 | IC medio | M > P | 3 | 26 | 0,001 | **al revés**: el maestro sorprende *menos* de media |

El arco y la cima en el centro (H4–H5), lo que los jueces llaman «cima ganada», no separan nada.

### 3.2 Clasificadores

| Modelo | Precisión en pares | Prueba |
|---|---:|---|
| Logística condicional (diferencias, L2), todos los rasgos, dejando un par fuera | **29/29** | p = 0,003 (300 permutaciones; nula p95 = 0,69) |
| Igual, solo H1–H12 | 28/29 | p = 0,003 |
| Un solo rasgo elegido en cada pliegue (árbol de un nivel) | 0,90 | p = 0,007 |
| Sin rasgos de etiquetas ni de bajo (42) | 29/29 | — |
| Sin etiquetas, sin bajo y sin repetición ni expectativa (30) | 27/29 | p = 0,005 |
| Solo armonía–melodía / solo repetición / solo contorno y ritmo | 0,90 / 1,00 / 0,93 | — |
| Maestros del corpus (170) frente a pastiches, CV por obra (5 × 20) | AUC 0,994; pares 1,00 | permutación p = 0,01 (nula p95 = 0,62) |
| Igual, sin etiquetas ni bajo | AUC 0,987 | — |

**Por subgrupo**: lentos (13 pares), moderados (8) y rápidos (7) van en el mismo sentido:
- notas del acorde M < P: 12/13, 8/8 y 7/7;
- *m-types* literales M > P: 13/13, 8/8 y 6/7;
- IC M < P: 10/13, 8/8 y 7/7.

Solo los 10 pares con solista de cuerda (sin el problema de sacar la melodía del piano): *m-types*
literales M > P en 10/10, IC M < P en 8/10.

**Honestidad sobre la potencia.** Con 29 pares, «sobrevive» quiere decir que aparece en 22 pares o
más. Los rasgos de abajo están en 22–28 de 29. No es un efecto fino que dependa de la corrección.

### 3.3 Dos artefactos del método, y qué queda sin ellos

1. **Etiquetas de acorde.**
   - El pastiche se escribió sobre los acordes del plan. El maestro se mide con acordes *estimados*
     de su acompañamiento, que fallan.
   - Si el maestro se mide con acordes estimados con toda su textura, melodía incluida, sus notas del
     acorde pasan de 0,745 a 0,881 (cota alta), frente a 0,897 del pastiche: 16 de 29, nada
     (`control_etiquetas.py`).
   - **La H1 no está demostrada en ningún sentido.** Las disonancias acentuadas (H3) quedan como
     indicio.
   - En cambio, el **arpegio sin etiquetas** (dos saltos de 3–9 semitonos seguidos en el mismo
     sentido) sí se sostiene: pastiche 0,151 frente a maestro 0,028, en 22 de 29.
2. **El bajo del pastiche** es una línea escrita aparte, más grave y más «de fundamental» que la nota
   más grave de una textura real. Por eso salen la distancia melodía–bajo (26/29) y las consonancias
   perfectas en la parte fuerte (22/25). **No se interpretan.**

### 3.4 Los rasgos que separan, sin etiquetas ni bajo (medias o medianas maestro / pastiche; pares en la dirección)

| Rasgo | Maestro | Pastiche | Pares |
|---|---:|---:|---:|
| *m-types* de 4 notas repetidos literalmente | 0,52 | 0,07 | 28/29 |
| *m-types* que se repiten solo variados (contorno y ritmo) | 0,21 | 0,42 | 25/29 (P > M) |
| compases repetidos o transportados (mediana) | 0,57 | 0,00 | 25/26 |
| complejidad LZ76 | 2,93 | 3,73 | 26/29 (M < P) |
| nota repetida (intervalo 0) | 0,12 | 0,02 | 24/27 |
| DE del IC (contraste de expectativa) | 1,96 | 1,59 | 28/29 |
| IC medio (bits) | 2,64 | 3,30 | 26/29 (M < P) |
| cadenas de arpegio (sin etiquetas) | 0,03 | 0,15 | 22/29 (P > M) |
| saltos ≥ 3 semitonos | 0,38 | 0,50 | 20/29 (P > M) |
| saltos ≥ 5 semitonos | 0,20 | 0,14 | 22/29 |
| ámbito (semitonos) | 22,6 | 18,4 | 19/21 |
| frases por compás (respiraciones) | 0,34 | 0,19 | 22/25 |
| la cima global se repite | 0,027 | 0,012 | 25/29 |
| síncopas por compás | 0,10 | 0,01 | 13/14 |
| entropía de las duraciones | 1,70 | 1,45 | 21/29 |
| notas por pulso | 1,63 | 1,84 | 22/28 (P > M) |

Dos de estas diferencias aparecen aunque el plan daba la cifra: el ámbito y la densidad. El compositor
escribió más estrecho y más denso que el original.

## 4. Patrones de superficie: «lo correcto haría X; el maestro hace Y»

Los ejemplos salen de `python -I docs/investigacion/discriminador-superficie/ejemplos.py PS03 PS11 PS16 PS19 PS21`
(compases del fragmento; `·` = nota del acorde, `p/b/a` = paso, bordadura, apoyatura).

1. **Repetir cuando la armonía se repite.**
   - Lo correcto: cuando la armonía vuelve, escribe notas nuevas sobre ella, porque «variar» parece
     mejor.
   - El maestro: repite el compás o la frase literalmente.
   - Ejemplos:
     - Mozart, K. 421, Andante (PS03): c. 9–16 = c. 1–8, nota por nota. El pastiche, con el mismo
       cifrado, solo repite un compás;
     - Schumann, op. 68 n.º 1 (PS11): c. 5–8 = c. 1–4, y c. 13–14 = c. 1–2;
     - Beethoven, op. 79, Andante (PS21): c. 3 = c. 1, c. 7 = c. 5 y c. 14 = c. 13 una 8.ª arriba;
     - SA2 y SA3 lo confirman con un plan que *decía* la forma (*m-types* literales 0,64 frente a
       0,28 y 0,94 frente a 0,18).
   - Es justo lo que el juez LLM llama «calco» (P35).
2. **La nota repetida.**
   - Lo correcto: cada nota se mueve.
   - El maestro: repite la altura como impulso rítmico o como llegada.
   - Ejemplos: K. 421, c. 3 (C5 C5 C5) y c. 6 (A5 A5 A5); op. 79/2, c. 10 (G4 G4 G4).
3. **El arpegio es del pastiche.**
   - Lo correcto: dibuja cada acorde por terceras.
   - Ejemplos del pastiche:
     - PS16, sobre Händel HWV 361, c. 1: E4 A4 C#5 E5 A5, casi todo así;
     - PS11, c. 5: G4 C5 E5 G5.
   - El maestro va por grados y adornos, y guarda el arpegio para un sitio: Beethoven, op. 79, Presto,
     c. 13–15, la subida en re, a la cadencia.
   - El juez LLM lo percibe al revés. Su «esqueleto de acordes» no es lo que más hay en el maestro.
     Quizá lo vea en las notas repetidas y en la repetición, que en texto parecen «acompañamiento».
4. **Pocos saltos, pero grandes.**
   - Lo correcto: muchos saltos de 3.ª y de 4.ª, en un ámbito estrecho.
   - El maestro: menos saltos, pero de 5.ª, 6.ª u 8.ª, y un ámbito unos 4 semitonos mayor.
   - Ejemplo: K. 421, c. 2, A4 → A3.
5. **Respirar.**
   - Lo correcto: una línea continua.
   - El maestro: corta casi el doble de veces por compás, con silencio o nota larga (0,34 frente a 0,19).
6. **Contraste de expectativa.**
   - Lo correcto: sorprende un poco en todas las notas (IC alto y uniforme).
   - El maestro: muy previsible casi siempre (repetición), con pocas notas que sorprenden mucho
     (DE del IC más alta).
   - La sorpresa del maestro es escasa y está colocada.
7. **Indicios, que dependen de las etiquetas.** El maestro pone más disonancias en el tiempo
   (apoyaturas: Schumann op. 68/1, c. 1, re5 sobre do; c. 3, fa5 sobre mi menor) y más síncopas.

## 5. Nuestras obras

Modelo sin etiquetas ni bajo (42 rasgos), entrenado con los 170 maestros y los 29 pastiches. La
puntuación es la de cada obra, media de sus fragmentos. La mediana de los maestros (en CV) es +2,80 y
la de los pastiches, −2,49.

| Obra | Puntuación | Maestros por debajo | Pastiches por debajo |
|---|---:|---:|---:|
| Arioso en re | +1,24 | 18 % | 100 % |
| Rondó brillante | +0,99 | 15 % | 100 % |
| Tarantela | +0,42 | 8 % | 97 % |
| Humoresque | +0,37 | 8 % | 97 % |
| En vela | +0,10 | 6 % | 90 % |
| Largo en do | −0,06 | 5 % | 90 % |
| Csárdás | −0,15 | 5 % | 90 % |
| Primera luz | −0,67 | 2 % | 79 % |
| El camino alto | −1,37 | 1 % | 69 % |
| Romanza en sol | −1,95 | 0 % | 62 % |

- **Todas caen entre los dos grupos, más cerca del pastiche.** En el eje de los pares, nuestras
  medianas están a un 40 % del camino del pastiche al maestro. Ningún fragmento llega a la mediana de
  los maestros.
- **Dónde se parecen al maestro.**
  - Las notas del acorde: 0,74, frente a 0,745 del maestro y 0,90 del pastiche, las dos de nuestras
    medidas con acordes estimados.
  - Las apoyaturas y el ámbito.
  - Las reglas de la skill han funcionado ahí.
- **Dónde se parecen al pastiche.** En la economía de la superficie:

  | Rasgo | Nuestras | Maestros | Pastiches |
  |---|---:|---:|---:|
  | *m-types* literales | 0,12 | 0,52 | 0,07 |
  | compases repetidos o transportados | 0,19 | 0,57 | 0,00 |
  | nota repetida | 0,04 | 0,12 | 0,02 |
  | LZ | 3,50 | 2,88 | 3,72 |
  | IC | 3,25 | 2,67 | 3,35 |
  | arpegio | 0,05 | 0,01 | 0,13 |

- **Concuerda con el oído, sin que el modelo lo sepa.** Seis veredictos del usuario se pueden comparar:
  - el Arioso pasa por auténtico; la Romanza y el Largo, no (H8);
  - En vela (4,0) está por encima de Primera luz y de El camino alto (2,6) (H6);
  - el Rondó está por encima de la Tarantela, y la Tarantela, por encima de la Humoresque.

  El modelo sin etiquetas los ordena igual en los 6. El modelo con etiquetas acierta 4 de 6. Son 10
  obras y no son independientes: es una señal para seguir, no una validación.

## 6. Propuestas

**Aviso del analizador «superficie de pastiche»** (en `analisis_oficio.py`, como aviso, nunca como
error). Hay dos formas:
- **(a) Una puntuación única.** La logística sin etiquetas ni bajo de §5, con los pesos de
  `datos/robustez.json`. Avisa si el fragmento cae por debajo del percentil 10 de los maestros.
- **(b) Avisos legibles.** Umbrales del percentil 10–25 de los 170 maestros en tramos de 16 compases:

  | Medida | Avisa si |
  |---|---|
  | *m-types* literales | < 0,16 (p10; nuestras, 0,12) |
  | compases repetidos o transportados | < 0,25 (p25) |
  | nota repetida | < 0,03 (p25) |
  | cadenas de arpegio | > 0,10 (más que el p90 de los maestros) |
  | complejidad LZ | > 3,4 |
  | DE del IC | < 1,70 (p10) |

  Cada aviso señala el compás: el que pudo repetir a otro con el mismo cifrado y no lo hizo, o la
  cadena de terceras.

**Guía para el compositor** (fases F5–F6, «superficie»):
- Cuando la armonía de una frase vuelve, la primera opción es repetirla literalmente o transportada.
  La variación se gana; no es el modo por defecto.
- Usa la nota repetida como impulso y como llegada.
- El arpegio, en un sitio y con intención. La línea, por grados con adornos.
- Saltos escasos, pero amplios (de 5.ª a 8.ª). Abre el ámbito hasta el que pide el plan.
- Respira cada 2–4 compases.
- Que casi todo sea previsible y que la sorpresa sea rara y esté colocada.

**Cómo comprobarlo, sin hacer trampa con la métrica:**
- con pastiches nuevos de otros originales, no con estos 29;
- y con un kit a ciegas (H6) de dos versiones de la misma obra nuestra: la actual y otra reescrita con
  la guía de la superficie.

Si el oído no prefiere la reescrita, la señal es de «escrito por un LLM», no de «alma».

## 7. Limitaciones

- **Quién escribe.**
  - Pastiches, compositor y nuestras obras son del mismo modelo. Lo aprendido puede ser «superficie de
    LLM» frente a «superficie de compositor humano», más que «sin alma» frente a «con alma».
  - Para el proyecto es igual de útil, porque es el defecto que hay que corregir. Pero no se ha
    probado con pastiches humanos correctos.
- **El plan automático.**
  - Ni el plan del analista ni el automático decían «c. 9–16 = c. 1–8». Lo que el compositor tenía
    era el cifrado repetido.
  - En el experimento 1 el plan lo decía y el maestro repetía igualmente más (SA2, SA3).
- **El método de medida.**
  - La melodía del piano es la nota más aguda de la mano derecha. Por eso se repitió la prueba con los
    10 pares de solista de cuerda.
  - Las etiquetas de acorde son automáticas (§3.3).
  - El bajo del pastiche no es comparable (§3.3).
- **Un solo fragmento por maestro**, el comienzo. Las obras nuestras usan todos sus tramos. Con solo
  las aperturas, la mediana pasa de +0,04 a +0,70 en el modelo completo y la conclusión no cambia.
- **El tamaño.** 29 pares: los rasgos con 22–28 de 29 en la misma dirección son fiables; los de
  15–20, no.

## 8. Validación limpia con el modelo congelado (`congelar.py`, `validacion.py`)

Estos pasos se registraron menos formalmente que la primera fase. El único criterio fijado antes de medir
fue el del coordinador: un informado solo es «mejor» si sube en varios evaluadores independientes. Lo
demás son medidas que no se sabía de antemano cómo saldrían.

- **El modelo congelado.**
  - Son los 42 rasgos sin etiquetas ni bajo, con λ = 10 y clases equilibradas: el mismo ajuste de §3.3.
  - Está en `repertorio/perfiles/superficie-modelo.json`, con sus medias, pesos, intercepto, las
    puntuaciones de validación cruzada que fijan la escala y los percentiles de cada rasgo.
  - Para validar se usó el mismo ajuste sin los 12 originales nuevos (`datos/modelo-validacion.json`).
    Sus pesos tienen un coseno de 0,998 con los del modelo completo.
- **El lote.**
  - PV01–PV12 son pastiches nuevos, con el mismo procedimiento (el compositor solo ve el plan), sobre 12
    originales no usados: Händel HWV 370/1 y 361/4; Mozart K. 478/2, 387/3 y 379; Beethoven op. 59/3,
    18/4, 49/1; Haydn op. 76/2; Mendelssohn op. 85/1; Schumann op. 68/18 y 26.
  - Cada pastiche se mide con los acordes y los tonos de su original. Su LTM es el del pliegue que no vio
    al original.
- **Resultado: 12 de 12 pares**, sin reentrenar. El modelo completo también da 12 de 12.
  - Los maestros nuevos tienen una mediana de posición de 0,98 (1 = mediana de los maestros de
    entrenamiento). Los pastiches nuevos, −0,05 (0 = mediana de los pastiches).
  - Los dos maestros más bajos son lentos: Händel HWV 370/1 (−0,08) y Mendelssohn op. 85/1 (−0,02).
  - El pastiche más alto es PV06 (−1,64).

## 9. Prueba de Goodhart: triangulación sin oído humano

PI01–PI08 están escritos sobre 8 de esos mismos planes por compositores que, además, recibieron la «Guía
de superficie»: los 7 puntos de §6 (repetir, nota repetida, arpegio con intención, saltos amplios,
respirar, sorpresa colocada, densidad). Hay tres evaluadores:

| Evaluador | Qué es | Independencia de la guía |
|---|---|---|
| A, modelo congelado | §8 | ninguna: la guía sale de él |
| B, modelo ciego a la guía | logística con los 19 rasgos que la guía no nombra ni empuja (contorno, cima, cadencia, ritmo métrico); AUC CV 0,815 | alta, en lo estadístico |
| J, juez D+E | condición D+E del exp. 3: ficha y canto mental, con los cinco pares resueltos de `exp3/ejemplos-resueltos.md`; todo reducido a melodía y bajo | parcial: los ejemplos hablan de «atreverse a repetir» y de «saltar y rellenar», como la guía |

J no se usó en los pares de Mendelssohn op. 85/1, porque el original está en sus ejemplos. Quedan 7
tripletes. Kit en `juez/` y clave en `datos/clave-juez.b64`.

| | A | B | J |
|---|---|---|---|
| Original frente a normal (MN): acierta | 12/12 | 10/12 | 11/11 |
| El informado gana al normal (NI) | 8/8 (+2,88) | 5/8 (+0,45) | 7/7 |
| El original gana al informado (MI) | 8/8 | 5/8 | 7/7 |
| Posición mediana del informado (0 = pastiche, 1 = maestro) | 0,43 | 0,21 | — |

- **El informado mejora de verdad, pero menos de lo que dicen los números.**
  - En el modelo que conoce la guía recorre el 43 % del camino. En el que no la conoce, el 21 %.
  - Los rasgos que más mueve son justo los de la guía: motivo variado −1,06 z, compás transportado
    +1,01, saltos −0,86, motivo literal +0,85. Los que la guía no nombra apenas se mueven.
  - Mejoran en los tres evaluadores a la vez 4 de 7: PI01, PI02, PI04 y PI05. En PI03, PI07 y PI08,
    B dice que el normal era mejor.
- **Ninguno engaña:** el original gana a todos los informados en A y en J.
- **Por qué J prefiere al informado, en sus palabras.**
  - Las razones son de la guía: «se atreve a repetir», «la cima por grados», frente a «salta y rellena».
  - Y también de fuera: cadencias que cierran, respiraciones, un pedal con insistencia.
  - Como sus ejemplos comparten conceptos con la guía, su 7 de 7 en NI no es del todo independiente. Su
    acierto en MN (11 de 11) y en las lesiones (§10), en cambio, sí lo es.
- **Lectura mía (PI04 frente a PV04 y el original, op. 59/3).**
  - PI04 hace lo que dice la guía: nota repetida si–si–si–do, los c. 7–11 repiten los c. 1–5 y la cima
    va por grados. Es más reconocible que PV04, pero cuadrada.
  - El original hace lo que la guía desaconseja: arpegio y escala en corcheas (mi la si do | si la sol♯
    fa mi re), con silencios donde la melodía pasa a otra voz. Aun así, el modelo lo pone en +3,8.
  - Conclusión: el maestro no es «la guía cumplida». La guía describe promedios, no la obra.

**Veredicto.** Con la guía se sube en el modelo más de lo que mejora la música. El modelo es una señal
diagnóstica, no un objetivo.

## 10. Lesiones causales (`lesiones.py`)

Hay 10 maestros del lote de validación y 7 lesiones, cada una de un solo tipo. La armonía, el bajo y
los tonos no se tocan. Se mide la caída en A (sin ver el original) y en B, y J compara el original con
la lesión en 3 maestros por tipo. Kit en `lesiones-juez/`.

| Lesión | Caída media en A (maestro − pastiche ≈ 5,3) | Baja en A / B | Rasgos que la llevan | J: el original gana |
|---|---|---|---|---|
| variar_celula (cada compás repetido se varía un grado) | +3,14 | 7/7 · 5/7 | motivo literal, transportado, LZ | 3/3 |
| variar_celula_acorde (control: solo notas del acorde, sin choques) | +2,97 | 7/7 · 3/7 | los mismos | 3/3 |
| sin_nota_repetida (al grado vecino) | +0,99 | 8/9 · 6/9 | nota repetida, cima repetida | 3/3 |
| pasos_a_arpegio (el grado, a la nota del acorde) | +1,31 | 9/10 · 4/10 | saltos, IC | 3/3 |
| sin_respirar (silencios rellenos por grados) | +0,68 | 4/8 · 6/8 | duración de frase | **1/3** |
| ritmo_igual (duraciones iguales en cada compás) | **−1,81** | **3/10 · 0/10** | sube «síncopas» +1,6 | 3/3 (confianza 5) |
| cima_adelantada (una 8.ª arriba al 20 %) | +0,46 | 7/10 · 7/10 | cima repetida | 3/3 (confianza 5) |

- **Causas.** La repetición literal es causa: el control sin choques baja casi lo mismo, y el juez sigue
  prefiriendo el original las tres veces («la vuelta literal conserva la figura y el diálogo con el
  bajo»). Lo mismo valen la nota repetida y no arpegiar.
  - Cuidado: la lesión es una variación al azar. Prueba que «repetir es mejor que variar sin criterio»,
    no que «repetir es mejor que variar bien». Eso queda como pregunta abierta.
- **Síntoma con trampa: la síncopa.** El rasgo `sincopas_por_compas` pesa +0,37. Igualar el ritmo crea
  ataques fuera de pulso (quintillos), y el modelo lo premia. El juez lo ve al instante: «notas iguales y
  fuera de pulso». Ni A ni B saben qué es un buen ritmo.
- **Puntos ciegos.**
  - Un solo do6 adelantado destroza la línea para el juez (confianza 5) y apenas mueve el modelo (+0,46).
  - Cambiar una nota repetida por un grado, en un tema hecho de ella, el juez lo nota siempre. En el
    modelo la caída es pequeña (mediana +0,42), aunque el rasgo es el de más peso: pesa mucho porque
    marca un estilo, no porque cada nota cuente.
- **Respirar no es causa, tal como se lesionó.** Rellenar un silencio con una escala puede ser mejor
  música: un trino escrito que funde dos frases. El rasgo «frases por compás» probablemente es síntoma
  de algo más fino: dónde se respira, no cuánto.

## 11. Casos frontera (`fronteras.py`, `secuencia_diatonica.py`)

- **Los maestros que el modelo puntúa bajo, en validación cruzada, son casi todos lentos** (7 de 10):
  - Vivaldi, Verano, adagio (−1,53) y Primavera, largo (−1,49);
  - Chaikovski op. 39 n.º 1 (−1,21);
  - Händel HWV 370/3 y /1;
  - Mozart K. 545/2;
  - Mendelssohn op. 85/1.
  - El AUC sigue alto en cada carácter: lentos 0,973, moderados 1,000, rápidos 0,994. Pero el margen es
    menor en los lentos (mediana +2,29, frente a +3,05 en los rápidos).
- **Leídos compás a compás** (`fronteras/*.md`):
  - El largo de la Primavera es un arpegio descendente (sol♯ mi do♯), justo lo que el modelo castiga.
    Su valor está en otra escala: notas largas en los tiempos fuertes que bajan por grados (la5, sol♯5,
    fa♯5 en los c. 8, 10 y 12). Es una *step-progression* de la línea estructural, invisible a los
    rasgos nota a nota.
  - Chaikovski op. 39/1 es un coral: sorpresa uniforme (`ic_de` bajo) y casi sin motivo. Su calidad está
    en la conducción de voces, que el modelo no mide.
- **Hipótesis refutada.** Se probó que el modelo no ve la secuencia *diatónica*, porque
  `compas_transportado` exige el transporte exacto en semitonos. Medida en grados de la escala, la
  secuencia diatónica que no es exacta es rara en los dos grupos: 8 pares contra 8, p = 1. No explica los
  maestros bajos (0,01 frente a 0,03).
- **Los pastiches que el modelo puntúa alto** son SA1–SA3, del experimento 1: sus planes, hechos a mano,
  ya traían la forma y las repeticiones. El más alto de los automáticos es PS10 (+0,11). El plan con
  repeticiones explícitas hace gran parte del trabajo.
- **Una melodía de juguete supera a los maestros.** En la prueba de la herramienta, 16 compases que
  repiten una célula de 2 compases salen en posición 1,56. El modelo premia la repetición sin techo.

## 12. Evaluador compuesto (`compuesto.py`)

Se mide en 36 comparaciones con verdad conocida, no usadas para construir ningún evaluador: MN 11, MI 7
y 18 lesiones. Se excluyen las de sin_respirar, cuya verdad es dudosa.

| Regla | Aciertos |
|---|---|
| J (juez D+E por pares) | **36/36** |
| A (modelo congelado) | 34/36 (falla en dos ritmos igualados) |
| B (modelo ciego a la guía) | 24/36 |
| mayoría A+B+J; J salvo veto de A y B; A y J a la vez | 34/36 |

El acuerdo entre evaluadores es A–J 0,91, A–B 0,70 y B–J 0,65.

**Propuesta.**
1. **Decide J, por pares y frente a una referencia con el mismo plan.** La referencia puede ser la
   versión anterior, otra alternativa o, si existe, el modelo real.
   - Es el único que ve el ritmo, la cima y los errores de una nota.
   - Coste: unos 75 000 tokens por juicio. Conviene repetir cada juicio invirtiendo A y B.
2. **A, como criba barata y diagnóstico** (2 s por obra, determinista, 94 % en estos datos): dónde falta
   repetición y dónde se arpegia.
   - Nunca como objetivo: la guía lo infla.
   - Hay que vigilar dos agujeros: no premiar el ritmo raro ni las síncopas sin sentido.
3. **B, como alarma de Goodhart, no como juez.** Si una revisión sube en A y no en B, lo más probable es
   que esté cumpliendo los números.
4. **«Mejor de verdad» exige las tres cosas a la vez:** J la prefiere, A sube y B no baja. En este lote
   lo cumplen 4 de 7 informados.

La precisión de 36 de 36 está medida en casos fáciles (maestro frente a pastiche o lesión). No está
medida entre dos versiones buenas, que es donde se usará: es la pregunta abierta n.º 1.

## 13. Herramienta: `herramientas/superficie.py`

```powershell
python herramientas/superficie.py obras/<fecha>-<slug>/<slug>.ly --plan obras/<fecha>-<slug>/plan.toml [--json]
python -m herramientas.pruebas.test_superficie
```

- **Qué hace.**
  - Corta la obra en tramos de 12–32 compases, como el estudio, y los puntúa con el modelo congelado.
  - Da la posición (0 = pastiche, 1 = maestro) y los percentiles frente a maestros y pastiches.
  - Da los rasgos que más tiran hacia abajo, con su valor frente al rango de los maestros y los compases:
    misma armonía que un compás anterior con otra melodía; compases de saltos de 3.ª; tramos de más de 4
    compases sin respirar; compases sin nota repetida.
  - Coincide con el estudio: Arioso +1,24 y Romanza en sol −1,95.
- **De qué depende.**
  - El núcleo es una copia congelada del código del estudio (`herramientas/superficie_nucleo.py`), para
    no depender de `docs/`.
  - El LTM del pliegue 0 está en `repertorio/perfiles/superficie-ltm.json.gz` (0,7 MB).
- **Qué no hace.** No está conectada a `analizar.py`. Su texto de ayuda lleva los límites de §9–§11.

## 14. Preguntas abiertas

1. **¿Distingue algún evaluador entre dos versiones buenas?** Todo lo medido es maestro frente a algo
   peor. Falta un banco de pares «bueno frente a muy bueno»: dos maestros sobre planes parecidos, o
   revisiones nuestras que el usuario ya ordenó.
2. **¿Repetir es mejor que variar bien?** Las lesiones solo prueban «mejor que variar al azar». Hace
   falta la lesión inversa: en un maestro que varía su repetición, sustituir la variación por la
   repetición literal.
3. **El ritmo.** Ningún rasgo mide la calidad rítmica (el ritmo de la danza, la llegada en el tiempo
   fuerte, el puntillo idiomático). Hay que construirlos y probarlos con la lesión ritmo_igual, que
   ahora engaña a los dos modelos.
4. **La línea estructural.** Notas largas y de tiempo fuerte que bajan por grados, en los lentos de
   Vivaldi y Händel. Coincide con la T5 de `docs/investigacion/teoria-melodia/` («fuertes por grado»).
   Ese estudio está en curso: ninguna de sus teorías T1–T8 pasa Holm, sus medidas las explican en gran
   parte nuestros rasgos (R² 0,4–0,9) y aún no ha medido los PI. Cuando termine, conviene probarla como
   cuarto evaluador del compuesto.
5. **Dónde se respira**, no cuánto: la lesión sin_respirar no daña siempre.
6. **La cima.** Una sola nota fuera de sitio la detecta el juez y no el modelo. Un rasgo de «cima
   reservada y preparada» podría cubrirlo. Ya existe como aviso global en el analizador; habría que
   medirlo aquí.

## Reproducir

```powershell
python -I docs/investigacion/discriminador-superficie/preparar.py          # planes y plantillas (no pisa los .ly)
python -I docs/investigacion/discriminador-superficie/comprobar.py <PSnn.ly>  # lo que usó el compositor
python -I docs/investigacion/discriminador-superficie/rasgos.py            # → datos/rasgos.json (~1 min)
python -I docs/investigacion/discriminador-superficie/modelo.py            # → datos/resultados.json
python -I docs/investigacion/discriminador-superficie/robustez.py          # → datos/robustez.json
python -I docs/investigacion/discriminador-superficie/control_etiquetas.py # → datos/control_etiquetas.json
python -I docs/investigacion/discriminador-superficie/ejemplos.py PS03 PS11  # compás a compás
# segunda fase
python -I docs/investigacion/discriminador-superficie/preparar.py --lote validacion  # planes PV/PI (no pisa los .ly)
python -I docs/investigacion/discriminador-superficie/congelar.py          # → repertorio/perfiles/superficie-modelo.json
python -I docs/investigacion/discriminador-superficie/validacion.py        # → datos/validacion.json (A y B)
python -I docs/investigacion/discriminador-superficie/juez.py montar|revelar   # juez D+E → datos/juez.json
python -I docs/investigacion/discriminador-superficie/lesiones.py [juez|juez-acorde|revelar]  # → datos/lesiones*.json
python -I docs/investigacion/discriminador-superficie/fronteras.py         # → datos/fronteras.json, fronteras/
python -I docs/investigacion/discriminador-superficie/secuencia_diatonica.py
python -I docs/investigacion/discriminador-superficie/compuesto.py         # → datos/compuesto.json
```

La segunda fase guarda las piezas del corpus y los LTM en `salida/_cache/` (pickle); si se borra, se
recalculan.

| Fichero | Qué es |
|---|---|
| `hipotesis.md` | las hipótesis, registradas antes de medir |
| `comun.py` | carga, fragmentos, acordes estimados y ortografía |
| `preparar.py` | selección de originales, plan y plantilla de cada pastiche |
| `pastiches/PSnn/` | `plan.md` (lo único que vio el compositor) y `PSnn.ly` |
| `datos/clave.json` | qué original hay detrás de cada PSnn |
| `rasgos.py`, `modelo.py`, `robustez.py`, `control_etiquetas.py`, `ejemplos.py` | medida, aprendizaje y controles |
| `nuestras/` | copia de la versión de git de cada obra |
| `salida/` | eventos compilados de los pastiches y de las obras |
| `pastiches/PVnn/`, `pastiches/PInn/`, `datos/clave-validacion.json` | lote de validación: normales e informados (el plan del PI termina con la guía) |
| `base.py`, `congelar.py`, `validacion.py` | carga compartida, modelo congelado, validación y modelo ciego a la guía |
| `juez.py`, `juez/Jnn/` | juez D+E: partituras reducidas, instrucciones y respuestas (clave en `datos/clave-juez.b64`) |
| `lesiones.py`, `lesiones-juez/Lnn/` | lesiones a escala de melodía y su juicio (clave en `datos/clave-lesiones-juez.b64`) |
| `fronteras.py`, `fronteras/`, `secuencia_diatonica.py` | casos frontera y la hipótesis de la secuencia diatónica |
| `compuesto.py` | los tres evaluadores en las mismas comparaciones |
