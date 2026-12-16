# El cuaderno de bocetos: muchos candidatos de tema, filtrados antes de elegir

Encargo (14-12-2026): construir la palanca 3 de `docs/hoja-de-ruta-maestria.md`. Hasta ahora el
compositor escribía 3–5 candidatos de tema en F5 y elegía a ojo. Ahora escribe muchos, una
herramienta quita los que están mal hechos y propone los 3 más distintos entre sí, y el oyente
decide cuál se le queda.

**Resultado.**
- `herramientas/cuaderno.py` mide cada candidato de un `bocetos.ly`, propone 3 finalistas y monta
  un kit a ciegas con ellos.
- La prueba sembrada (`herramientas/pruebas/test_cuaderno.py`) caza la copia, el arpegio y las
  células que no vuelven, y elige los 3 correctos.
- El piloto tiene 12 candidatos en mi bemol mayor:
  - pasan los filtros 11 de 12;
  - el que cae es el arpegio;
  - finalistas: **c03 (puntillo), c07 (síncopas) y c09 (descenso)**;
  - kit montado, sin enviar.
- **Hallazgo de método.** Los avisos de melodía del analizador están calibrados con obras enteras.
  Aplicados a un tema de 8 compases rechazarían a muchos temas de autor:
  - el umbral de 3.as, al 23 %;
  - el de células exactas, al 55 %;
  - el del culminante único, al 21 %.
  
  El cuaderno usa por eso umbrales medidos en los temas de autor, con el mismo número de notas (§2).

## 1. Método

### Los candidatos

- `bocetos.ly` sigue las convenciones del proyecto (plantilla, `\fixed`, un compás por línea con
  `% c. N`).
- Cada candidato es un tramo de compases:
  - **uno por marca de ensayo**: cada `\mark` abre un candidato en el compás del `% c. N` de su
    línea o de la siguiente; el texto que sigue es su nombre;
  - o los rangos de un `candidatos.toml` (formato en el docstring).
- **La armonía.** Cada candidato se mide como una obra de un solo tramo, con un plan propio. Su
  armonía sale de, por este orden:
  - el candidato, si la da (`seccion`, `plan_compases` o `armonia` explícita);
  - `[comun]` de `candidatos.toml`;
  - `--seccion`;
  - si no hay nada, la **primera sección del plan con tantos compases como el candidato** y la
    melodía fuera del piano. Es el caso típico de F5: todos los candidatos sobre la armonía del tema.
- **Cada candidato en su propio .ly.** Es una copia de `bocetos.ly` cuyas variables de partitura
  (`partitura`, `audio`) se recortan con `\recortarCompases`, una función de LilyPond nueva
  (`herramientas/lib/recortar.ly`):
  - el candidato empieza en el c. 1 y conserva el tempo, la tonalidad y la dinámica que tenía;
  - la última dinámica de cada voz anterior al tramo se pasa a su primera nota;
  - así no hay que copiar compases a mano;
  - el mismo .ly sirve para el análisis y para el kit.

### Las medidas

**Filtros duros.** Si un candidato falla uno, no es finalista.

| Filtro | Cómo | Herramienta |
|---|---|---|
| Errores | Errores del analizador en el candidato, con su plan propio. Los de compilación y de comentarios se miran en `bocetos.ly` entero y se reparten por compases, porque el recorte puede dejar una ligadura cortada en el borde | `analizar.py` |
| Arpegio | % de 3.as por encima del **percentil 95 de los temas de autor** con el mismo número de notas | `repertorio/temas/` (48 temas) |
| Células que no vuelven | % de células de 4 notas que vuelven por debajo del **percentil 5** de esos temas. Una célula vuelve si se repiten sus intervalos **o** su contorno con su ritmo | ídem |
| Escalera | El aviso `[escalera]` del analizador (4 compases o más transportados) | `analisis_oficio.py` |
| Copia | 2 células de 6 notas, o una de 9, con los mismos intervalos y ritmo que un modelo. Se compara con 69 modelos: el corpus, Fauré y los temas | `no_copia.py` |
| No se reaprovecha | IC a corto plazo (STM) más de +1 DE por encima del corpus, a igual número de notas | `expectativa.py` |
| Cadencia que no cierra | La nota en que se posa la melodía en una cadencia del plan con IC alto (≥ 5,34 bits, el percentil 90 del corpus). Es la última nota que se ataca mientras suena el acorde de llegada. No cuenta la cadencia rota | `expectativa.py` |

**Diagnóstico.** No filtra:
- el IC medio y el del STM, con su z;
- los picos de IC y dónde caen;
- el % de 3.as y de células, con su umbral; las células exactas, aparte;
- el ámbito y la culminación;
- la distancia al estilo: las medidas de melodía de `perfil_estilo.py` frente a `dvorak-lirico`,
  sin las que dependen de la longitud (ámbito, reaparición de células, culminante, frase), porque el
  perfil es de obras enteras;
- los demás avisos del analizador;
- las **anomalías** de `memorabilidad.py`: los rasgos fuera del percentil 5–95 de los 46 temas de
  autor a igual número de notas. Es el único uso que permite `memorabilidad-temas.md` §9. Una
  anomalía no puntúa: pide mirar dos veces.

**Diversidad.** Se mide entre cada par, de 0 (iguales) a 1:
- **contorno**: (1 − r) / 2, con la altura muestreada en 48 puntos;
- **ritmo**: media de la distancia de Jaccard entre los ataques (en una rejilla de 1/48 de
  redonda) y la variación total entre los histogramas de duraciones;
- **intervalos**: media de la variación total entre los histogramas de intervalos y la distancia
  de Jaccard entre los tríos de intervalos.

El total es la media de las tres.

**Elección.** De los que pasan, los 3 con la mayor distancia mínima entre ellos (en empate, la
mayor suma). **No hay puntuación de enganche.** Ningún rasgo medible lo predice
(`memorabilidad-temas.md`), y los esquemas tampoco discriminan (`esquemas-detector.md`). El
cuaderno solo quita lo defectuoso y asegura que los 3 que se oyen sean distintos de verdad.

**Kit.** `kit <nombre>` llama a `evaluacion_ciegas.montar` con los .ly de los finalistas:
- da un MP3 por candidato, con el volumen igualado, sin metadatos y con letras al azar;
- cambia el cuestionario por la pregunta **«¿se te queda?»**, que se responde tras unos minutos,
  intentando tararear;
- `revelar <nombre>` dice qué candidato era cada letra.

`evaluacion_ciegas.py` no cambia: el cuaderno sobrescribe el cuestionario y trae su propio
`revelar`, porque el de H6 espera las 5 preguntas de la escucha de obras.

## 2. Calibración: los avisos del analizador no valen para un tema

**Los umbrales del analizador.** Los avisos de melodía (`analisis_oficio.py`) se calibraron con
obras enteras (`calibracion-h9.md`):
- ≤ 25 % de 3.as;
- ≥ 40 % de células exactas que reaparecen;
- y un culminante único.

**Qué pasa en un tema.** En un tema de 8 compases hay menos ocasiones de repetir. Se midieron los
8 primeros compases de los 48 temas de `repertorio/temas/temas.toml` (célebres y controles: todos
de autor) con el mismo cálculo que el analizador:

| Medida (8 primeros compases) | Mediana | p5 | p95 | Temas de autor que el aviso del analizador rechazaría |
|---|---:|---:|---:|---:|
| % de 3.as | 17 % | 0 % | 37 % | 11 de 47 (23 %) con más del 25 % |
| % de células exactas que reaparecen | 35 % | 0 % | 85 % | 26 de 47 (55 %) con menos del 40 %; 6 con 0 % (la Canción de cuna de Brahms, la Marcha militar n.º 1 de Schubert, el Nocturno op. 9 n.º 2 de Chopin, el Toreador…) |
| % de células que vuelven por intervalos o por contorno y ritmo | 60 % | 8 % | 94 % | — |
| Culminante en más de un lugar | — | — | — | 10 de 48 (21 %) |
| IC STM a igual longitud, z | −0,08 | — | +1,12 | 7 de 46 (15 %) con z > +1 (Träumerei, el Ave María de Schubert, el Canon de Pachelbel…) |

**Decisión.**
- **3.as y células se filtran frente a los temas de autor, con el mismo número de notas.** El
  umbral se calcula en cada ejecución con las primeras n notas de cada tema: el percentil 95 de
  3.as y el percentil 5 de células.
- **Una célula «vuelve» también si vuelve variada:** el mismo contorno con el mismo ritmo y otros
  intervalos. Es la variación motívica de `melodia-y-motivo.md` §6.
- Con estos umbrales, cada filtro rechazaría como mucho a 1 de cada 20 temas de autor.
- **El culminante repetido queda como diagnóstico.**
- **El filtro del STM se deja en +1 DE, como pedía el encargo.** Es más estricto que los demás:
  rechazaría al 15 % de los temas de autor. Si quita candidatos buenos, el umbral calibrado sería
  el percentil 95, +1,12 DE.

## 3. El piloto

**La obra.** `obras/2026-12-14-cuaderno-piloto/`:
- violín y piano, romántico, mi bemol mayor (no está en el catálogo), 4/4, negra = 66;
- plan mínimo válido (0 errores);
- tema de 8 compases sobre `I | V6 | vi | SC:V | I | V43/IV IV | ii65 V7 | CAP:I`;
- el piano es el mismo bajo los 12 candidatos (acordes en negras y bajo en blancas).

**Los candidatos.** Los 12 son de Claude y tienen enfoques distintos de contorno, ritmo, célula y
registro (ver `tematico.md`).

**Reproducir:**
`python -m herramientas.cuaderno elegir obras/2026-12-14-cuaderno-piloto/bocetos.ly --plan obras/2026-12-14-cuaderno-piloto/plan.toml`.
Tarda unos 35 s. Informe completo: `obras/2026-12-14-cuaderno-piloto/cuaderno/cuaderno.md`.

**Columnas de la tabla:**
- n.: número de notas;
- 3.as y células: % del candidato y, entre paréntesis, el umbral a su longitud;
- z STM y z IC: frente al corpus a igual longitud;
- cadencias: la nota y su IC en la semicadencia del c. 4 y en la cadencia perfecta del c. 8;
- estilo: distancia a `dvorak-lirico` (0 = dentro del margen).

| | Enfoque | n. | 3.as | células | z STM | Cadencias c. 4 / c. 8 | Copia | z IC | Cima | Estilo | Anomalías | Pasa |
|---|---|---:|---:|---:|---:|---|---|---:|---|---:|---|:-:|
| c01 | salto de 6.ª y suspiro | 23 | 17 (35) | 33 (13) | +0,14 | Re5 1,1 / Mi♭5 3,1 | no | +0,2 | Do6 c. 7 | 0,17 | — | sí |
| c02 | suspiros (apoyaturas que caen) | 25 | 28 (38) | 65 (16) | +0,03 | Si♭4 2,2 / Mi♭5 3,5 | no | +0,3 | Do6 c. 6 | 0,26 | contorno global p96 | sí |
| c03 | puntillo tras silencio | 24 | 33 (35) | 69 (13) | −0,00 | Re5 0,7 / Mi♭5 1,7 | no | −0,3 | Do6 c. 6 | 0,05 | nPVI p100 | **finalista** |
| c04 | arpegio que se rompe en grados | 27 | **44 (36)** | 32 (17) | +0,35 | Fa5 4,4 / Mi♭5 3,2 | no | −0,2 | Do6 c. 6 | 0,11 | — | **no**: arpegio |
| c05 | giro (bordaduras) | 32 | 17 (34) | 62 (15) | +0,01 | Re5 3,3 / Mi♭5 2,8 | no | −0,4 | Do6 c. 6 | 0,23 | — | sí |
| c06 | cuerda Sol, grave y por grados | 22 | 14 (37) | 45 (14) | +0,51 | Re4 3,3 / Mi♭4 2,3 | no | −0,2 | Do5 c. 6 | 0,10 | — | sí |
| c07 | síncopas | 26 | 35 (36) | 71 (18) | −0,19 | Re5 2,0 / Mi♭5 1,1 | no | −0,9 | Do6 c. 6 | 0,08 | nPVI p100 | **finalista** |
| c08 | tresillos | 33 | 6 (33) | 45 (18) | −0,40 | Re5 4,7 / Mi♭5 2,1 | no | −1,5 | Do6 c. 6 | 0,25 | grados conjuntos p98; pendiente entre giros p0 | sí |
| c09 | descenso desde lo alto | 21 | 10 (36) | 53 (12) | +0,13 | Re5 3,3 / Mi♭5 2,6 | no | −1,2 | Do6 c. 6 | 0,23 | notas por pulso p4 | **finalista** |
| c10 | notas repetidas | 29 | 25 (35) | 46 (16) | −1,49 | Fa5 3,1 / Mi♭5 1,9 | no | −0,9 | Do6 c. 6 | 0,16 | grados conjuntos, entropía de intervalos, distintividad y pendiente, p4 | sí |
| c11 | ondas en secuencia | 37 | 16 (34) | 69 (21) | −0,12 | Re5 4,5 / Mi♭5 1,7 | aviso: 1 célula de 6 notas con el RV 356 de Vivaldi | −0,5 | Do6 c. 6 | 0,13 | — | sí |
| c12 | notas largas | 14 | 29 (43) | 0 (0) | +0,59 | Fa5 3,5 / Mi♭5 3,0 | no | −0,1 | Do6 c. 6 | 0,10 | notas por pulso p2 | sí |

### Qué filtró cada filtro

| Filtro | Resultado |
|---|---|
| Errores | Ninguno: `bocetos.ly` y los 12 recortes compilan sin errores. |
| **Arpegio** | **c04** (44 % de 3.as frente a un umbral de 36 %). Con el umbral del analizador (25 %) habrían caído también c02, c03, c07 y c12, que están dentro de lo normal en un tema de autor. |
| Células que no vuelven | Ninguno. Todos los candidatos repiten el ritmo de su célula, y el de menos repetición (c01) está en el 33 %, frente a un umbral de 13 %. Con el analizador (≥ 40 % de células exactas) habrían caído **los 12**. Con 14 notas (c12) el umbral es 0 y el filtro no puede actuar. |
| Escalera | Ninguno. La secuencia de c11 se rompe en el 3.er eslabón. |
| Copia | Ninguno. c11 da un aviso: una célula de 6 notas (+2 +2 +1 −1 −2, una escala que sube y vuelve) coincide con el Largo RV 356 de Vivaldi y su arreglo. No es copia. |
| IC STM | Ninguno. Todos entre −1,5 y +0,6. Es lo esperable: los 12 son períodos paralelos, con el c. 5 igual al c. 1. |
| Cadencia que no cierra | Ninguna. Las llegadas de los c. 4 y 8 tienen IC de 0,7 a 4,7 bits, por debajo del pico (5,34). Antes de fijar la regla de «la nota en que se posa la melodía», la primera versión tomaba la nota del primer pulso. Así marcaba como abiertas las apoyaturas de c08 y c11 sobre la V del c. 4, que sí resuelven. |

### Por qué esos 3

- **El criterio.** De las 165 combinaciones de 3 de los 11 válidos, c03, c07 y c09 tienen la
  mayor distancia mínima entre ellos (0,57).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c03–c07 | 0,14 | 0,80 | 0,78 | 0,57 |
| c03–c09 | 0,38 | 0,73 | 0,62 | 0,57 |
| c07–c09 | 0,38 | 0,76 | 0,74 | 0,63 |

- **Lo que los distingue:**
  - c03: el gesto con puntillo tras un silencio, con saltos de 4.ª y 3.ª hacia una blanca;
  - c07: la síncopa a contratiempo, con la nota larga a caballo del pulso;
  - c09: blancas que caen por grados desde lo alto, sin silencios.
- **Tres ritmos y tres perfiles de intervalos distintos.** Los pares más parecidos del cuaderno,
  c02–c09 y c04–c10 (0,38), no pueden ir juntos.
- **El contorno los separa poco** (0,14–0,38), y en todo el cuaderno pasa lo mismo:
  - los 12 suben a la misma cima (Do6 en el c. 6–7), porque el plan pone ahí el clímax y la
    armonía es la misma;
  - la diversidad sale del ritmo y de los intervalos.

  Si se quiere más variedad de contorno, hay que variar también dónde y en qué registro está la
  cima. Solo c06 (una 8.ª más grave) y c01 (cima en el c. 7) lo hacen.
- **Los finalistas en el diagnóstico.** Los tres tienen un rasgo fuera del rango de los temas de
  autor, y ninguno descalifica:
  - c03 y c07 tienen un nPVI máximo: el contraste largo–corto del puntillo y de la síncopa;
  - c09 tiene pocas notas por pulso: son blancas.

  Que el oyente diga si eso engancha o aburre.

**El kit.** Está montado y **no se ha enviado**:
- audio: `salida/evaluacion-cuaderno-piloto/` (pieza-A, pieza-B y pieza-C.mp3, de unos 31 s cada
  una, con el mismo piano);
- cuestionario: `docs/evaluacion-cuaderno-piloto/cuestionario.md`;
- clave: `clave.b64`;
- resultados, tras la escucha: `python -m herramientas.cuaderno revelar cuaderno-piloto`.

## 4. Límites y siguientes pasos

- **Los filtros son suelos, no jueces.** Con 12 candidatos escritos con cuidado sobre las notas del
  acorde, solo cae uno. El valor del cuaderno está en tres cosas:
  - obliga a escribir muchos y con enfoques distintos;
  - la diversidad elige 3 que suenan distintos;
  - el diagnóstico señala lo raro.

  Con variantes generadas en masa (la hoja de ruta habla de 30–50, con operadores de inversión,
  aumentación, desplazamiento…), los filtros trabajarán más. Ese generador es el paso natural
  siguiente.
- **El piano es provisional y común.** Los avisos de armonía, de sensible y de duplicación del
  diagnóstico vienen casi todos de él. Las paralelas de la tabla de bocetos entera se quitaron
  cambiando la disposición del piano.
- **Pocas notas, poca señal.** Con unas 14 notas, el umbral de células es 0 y la z del STM es
  ruidosa.
- **La diversidad es una medida nuestra.** Es simple y razonable, pero no está validada con
  oyentes. El kit «¿se te queda?» del piloto es la primera prueba.
- **Lo que viene.** Con los resultados de varios kits (30–40 temas valorados) se podrá repetir el
  estudio de memorabilidad con el recuerdo del usuario en lugar de la fama, como pide la palanca 1.

## Ficheros

- `herramientas/cuaderno.py`: la herramienta. Su docstring explica el formato y el método.
- `herramientas/lib/recortar.ly`: `\recortarCompases`, que saca un tramo como pieza propia.
- `herramientas/pruebas/test_cuaderno.py`, `cuaderno-sembrado.ly` y `cuaderno-sembrado.toml`: la
  prueba sembrada.
- `obras/2026-12-14-cuaderno-piloto/`: el piloto, con `plan.toml`, `bocetos.ly`, `cuaderno/`
  (informe, JSON y un .ly por candidato) y `tematico.md`.
- `.claude/skills/compositor/SKILL.md`, F5: el paso del cuaderno.

## Diseño de la escucha del piloto (14-12-2026)

El kit `cuaderno-piloto` tiene 6 temas, no 3:
- los 3 finalistas: c03, c07 y c09;
- 3 de control:
  - c04, el único que cayó en los filtros, por arpegio;
  - c10 y c12, que pasaron los filtros pero no fueron elegidos.

Las letras están al azar y la clave, en `docs/evaluacion-cuaderno-piloto/clave.b64`. La escucha
pone a prueba el método: si los finalistas no puntúan más que los de control en «¿se te queda?», la
elección por diversidad no aporta nada y hay que revisar los filtros. Ahora dejan pasar 11 de 12.

## Resultado de la escucha del piloto (14-12-2026)

| Candidato | Papel | ¿Se te queda? | z STM |
|---|---|---:|---:|
| c10 notas repetidas | control (pasó los filtros) | **4** | **−1,49** |
| c03 puntillo tras silencio | finalista | 3 | −0,00 |
| c07 síncopas | finalista | 3 | −0,19 |
| c12 notas largas | control (pasó los filtros) | 3 | +0,59 |
| c09 descenso desde lo alto | finalista | 2 | +0,13 |
| c04 arpegio que se rompe | control (filtrado: arpegio) | 2 | +0,35 |

- **La elección por diversidad no acierta.** Los finalistas sacan 2,67 de media y los de control, 3,0.
- **El filtro de arpegio coincide con el oído:** c04 saca un 2.
- **Pista (n = 6, no es prueba).** El tema que más se queda es el que más se repite a sí mismo: es el
  IC STM más bajo de los 12, con z −1,49. Encaja con dos datos anteriores:
  - el diagnóstico del oído interno: nuestras melodías se reaprovechan poco;
  - «En vela», la obra que más recordó el usuario, es la más repetitiva de las nuestras.
- **Comentario del usuario:** «me llaman la atención y se me quedan, pero sigo creyendo que aún
  parecen simplonas».

**Decisión.**
- **Elección.** `elegir` deja de buscar solo la diversidad y ordena también por el IC STM, prefiriendo
  la célula que vuelve. Es una hipótesis que hay que confirmar con más escuchas, no una regla.
- **Lo «simplón».** Se ataca en el siguiente experimento: el mejor tema (c10) enriquecido por ejes
  separados, para saber cuál cura la simpleza.
