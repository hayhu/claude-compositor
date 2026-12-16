# Preregistro del oyente entrenado (16-12-2026, antes de medir las revisiones)

Medida: PIR puntual bajo un oyente fijo (`oyente.py`): PIR(t) = IC con lo anterior − IC con toda la obra salvo la nota t,
con el modelo de `herramientas/expectativa.py` (LTM del corpus sin la obra medida + STM de la pieza), sobre la voz
superior de la melodía (Solista o, si no hay, Piano m.d.).

**Prueba 0 (condición de uso):** con 400 notas, la PIR media del azar y la del bucle literal deben quedar por debajo
de la de las secuencias con estructura intermedia (motivo con variación, Markov de 2–5 sucesores, forma A A' B A).
Si el azar o el bucle quedan arriba, la medida no vale y no se mira la prueba 1 como evidencia.

**Prueba 1 (revisiones aparentes):** medida primaria, la PIR total de la obra; predicción: **original > revisión**.
Se cuentan solo los pares cuya melodía cambia. Umbral: al menos 13 de 18 (o la proporción equivalente,
p < 0,05 unilateral con la binomial, si hay menos pares válidos). Secundarias, solo descriptivas: la PIR y el IC
de los compases cambiados.

## Añadido antes de medir la variante «generaliza» (H2), tras ver la prueba 1 y el banco con la PIR simple

La PIR simple premió los regresos literales del banco (F1) en 2 de 3 obras. H2: solo vale lo que se cobra **a través
de una variación**: al predecir cada nota, el oyente no puede usar las repeticiones literales de su pasaje (ventana
de ±4 notas, con su entorno). Prueba 0 ya pasada con H2 (azar 0,065; bucle −0,043; intermedias 0,16–0,49).
Predicciones: en el banco, PIR total menor que el original en F1 y F4 (las 3 obras); sin cambio en los STAY.
En las revisiones: original > revisión en al menos 12 de los 15 pares con melodía distinta (p < 0,05).

## Prueba 3, maestro frente a compositor menor (escrito antes de medir)

Corpus pedagógico (`repertorio/corpus-pedagogico.toml`: piezas breves de menores y de maestros escribiendo sencillo).
LTM: `corpus.toml` sin las obras del mismo compositor (prefijo del id). Medida: PIR media por nota (simple y H2) e
IC medio por nota. Predicción de H2: **PIR media mayor en los maestros** (Mann–Whitney unilateral, p < 0,05).
Predicción de la tipicidad, para contraste: IC medio **menor en los menores** (más previsibles: la inversión ya vista).

## Prueba 4, el bajo como línea (escrito antes de medir)

La misma medida (PIR H2, «generaliza») sobre la línea del bajo: la nota más grave de cada ataque de los pentagramas
`bajo` de la pieza (en el banco, `piano-izq`). El oyente del bajo tiene su propia memoria larga, entrenada con los
bajos de `corpus.toml` (sin el mismo compositor en la prueba con el corpus pedagógico).
Predicciones: (a) en el banco, F3 (bajo clavado) baja la PIR H2 total del bajo en las 3 obras y los STAY no la
mueven; (b) en el corpus pedagógico, PIR H2 media por nota del bajo **mayor en los maestros** (Mann–Whitney
unilateral, p < 0,05). Contraste: el IC medio del bajo, que el compositor menor debería tener más bajo (bajo clavado).

## Prueba 5, ¿ordena el oyente como G1? (escrito antes de medir)

Encargos lento-chelo y lento-violin del examen: 4 referencias reales (3 maestros, 1 menor) y nuestras versiones
m24–m28, con su fuerza en la escala Bradley–Terry de G1 (`examen/informe-G1.md`, 16-12-2026). Puntuación del oyente:
z(PIR H2 media de la melodía) + z(PIR H2 media del bajo), con z dentro de cada encargo. LTM sin el compositor de la
referencia. Predicciones: (a) Spearman positivo entre la puntuación y la fuerza G1 en los 18 elementos (dentro de
cada encargo); (b) solo nuestras versiones (10): Spearman positivo; (c) los 6 maestros por encima de nuestras 10
versiones (AUC > 0,5). Con n tan pequeño, solo efectos grandes serán significativos: se informa el valor, sea cual sea.

## Prueba 6, H6: distancia a la nube de maestros (escrito antes de medir)

Rasgos por pieza: IC medio y PIR H2 media de la melodía y del bajo (4 rasgos). Nube de maestros: las piezas de
`corpus.toml`, medidas con el LTM sin su compositor. Distancia de una pieza = distancia euclídea en z (media y DE de
la nube) al centroide de la nube, **sin las piezas del mismo compositor**. Predicciones: (a) corpus pedagógico:
distancia menor en los maestros que en los menores, AUC ≥ 0,70 (Mann–Whitney unilateral, p < 0,05), por encima de
cada rasgo suelo; (b) revisiones aparentes (solo melodía, 2 rasgos): el original más cerca que la revisión en al
menos 12 de 15.

## Resultado de la prueba 6 (para que conste): H6 falla. Distancia a la nube, AUC 0,40 (invertida); revisiones 10 de 15.

## Prueba 7, detector local de «sorpresa gratuita» (escrito antes de medir)

En 60 melodías de `corpus.toml` (las primeras por orden, con al menos 12 compases), se cambian las notas de 4
compases centrales por alturas al azar de la escala de la pieza a ±5 semitonos de la original (mismo ritmo). Se mide
con el LTM sin el compositor, en los 4 compases: ΔIC = IC(estropeada) − IC(original) y ΔPIR (H2). Predicción: la
PIR local baja en al menos el 75 % de las piezas (el IC sube casi por construcción: es el control). Además, el
detector conjunto (ΔIC > 0 y ΔPIR < 0) marca al menos el 70 %.

## Resultado de la prueba 7: PIR local baja en el 73 % (predicho ≥ 75 %: falla por poco); detector conjunto 72 % (≥ 70 %: cumple); IC sube en el 98 %.

## Prueba 8, H8: el idiolecto de la obra (escrito antes de medir)

Ganancia del idiolecto = IC medio con solo el LTM − IC medio con LTM + STM, sin que el STM pueda usar las copias
literales del pasaje (como en H2). Mide cuánto establece la obra sus propias normas, más allá del corpus y de la
repetición literal. Corpus pedagógico, melodía y bajo. Predicción: ganancia mayor en los maestros (Mann–Whitney
unilateral, p < 0,05), en la melodía y en la suma de z de melodía y bajo.

## Resultado de la prueba 8: H8 pasa (melodía AUC 0,64, p = 0,019; bajo 0,66, p = 0,007; suma 0,69, p = 0,002).

## Prueba 8b, H8 en las revisiones y frente a G1 (escrito antes de medir)

(a) Revisiones aparentes (melodía): idiolecto del original > el de la revisión en al menos 12 de 15.
(b) Examen (lento-chelo y lento-violin, 18 piezas): Spearman positivo entre la suma z de idiolecto (melodía + bajo,
z dentro del encargo) y la fuerza G1; maestros (6) por encima de nuestras versiones (10), AUC > 0,5.

## Prueba 9, el gusto del usuario (escrito antes de medir)

Los 16 pares en que el usuario escuchó y eligió (`docs/investigacion/juez-claude/lote-gusto.json`: 9 «revisión»,
¿mejoró la versión?; 7 «veredicto» entre obras, 2 de ellos imitación frente a su modelo real). Los jueces LLM
quedaron al azar aquí (5–8 de 16). Medida: idiolecto (H8) de melodía (la cuerda solista) + bajo (voz inferior de la
m.i.), suma de las dos medias en bits por nota; LTM sin el compositor real cuando lo hay (Dvořák, Vivaldi).
Predicción: la elegida por el usuario tiene más idiolecto en al menos 12 de 16 (binomial unilateral p = 0,038).
Secundarias, descriptivas: por tipo (revisión / veredicto), y con la PIR H2 y el IC.

## Resultado de la prueba 9: idiolecto 6 de 16 ✘ (PIR 8 de 16). Descriptivo: la elegida tiene **menos** IC en 11 de 16.

## Prueba 10, H10: gusta lo que se sigue con facilidad (escrito antes de medir)

Los 9 pares célebre frente a olvidada del mismo compositor (Spotify, mismo álbum; `juez-claude/celebres/clave.json`),
medidos desde su .ly del corpus con el LTM sin el compositor. Predicción: la célebre tiene **menor IC medio de la
melodía** en al menos 8 de 9 (binomial unilateral p = 0,02). Descriptivas: IC del bajo, idiolecto y PIR H2.

## Resultado de la prueba 10: H10 falla (célebre con menos IC: 2 de 9; al revés, 7 de 9 con más IC). Descriptivo: PIR H2 mayor en la célebre 7 de 9; idiolecto 5 de 9.

## Prueba 11, popularidad dentro de la colección (escrito antes de ver ninguna cifra de reproducciones)

Datos: reproducciones de Spotify por pista dentro de un mismo álbum (misma grabación), recogidas por un agente en
`../popularidad/reproducciones.json`. Para cada colección con al menos 3 piezas del corpus medidas, Spearman entre
log(reproducciones) y cada rasgo (si hay dos álbumes, la media de los log). Resumen: Spearman medio ponderado por
el número de piezas, y prueba de signos entre colecciones. Predicciones, sacadas del piloto de la prueba 10:
**PIR H2 de la melodía, positiva; IC de la melodía, positiva** (la popular sorprende más y lo cobra). Idiolecto,
IC y PIR del bajo: exploratorios. Se informa con y sin las 18 piezas de los pares célebre/olvidada.

## Resultado de la prueba 11: falla. PIR H2 de la melodía +0,03 (7 de 13 colecciones con signo +); IC de la melodía −0,17 (positiva solo en 3 de 13): si acaso, la más escuchada sorprende **menos**, como en el gusto del usuario (prueba 9) y al revés que en los 9 pares célebres (prueba 10, que no se replica). Idiolecto −0,13; IC del bajo −0,22 (2 de 13).

## Prueba 12, rasgos de «melodía pegadiza» (escrito antes de calcularlos)

Fuente: Jakubowski, Finkel, Stewart y Müllensiefen (2017), *Psychology of Aesthetics, Creativity, and the Arts*: las
melodías que se quedan pegadas son más rápidas, tienen un contorno global más común (arco) y una combinación de
intervalos menos común. Mismos datos y análisis que la prueba 11 (Spearman dentro de la colección con el log de las
reproducciones centrado por álbum, media ponderada y signos por colección). Medidas, adaptadas:

1. **Tempo:** notas de la melodía por segundo (con `tempo_negra` del manifiesto). Predicción: positiva.
2. **Arco:** proporción de ventanas de 4 compases cuya nota más aguda cae en el interior (ni la primera ni la última
   nota de la ventana). Predicción: positiva.
3. **Intervalos raros:** media de −log2 p(intervalo), con p la frecuencia de cada intervalo en todas las melodías del
   corpus. Predicción: positiva.

Pasa si al menos dos de las tres tienen la media ponderada con el signo predicho y al menos 8 de 13 colecciones con
ese signo. Exploratorias: duración en segundos (sospecha: las cortas se escuchan más), ámbito.

## Resultado de la prueba 12: falla. Tempo −0,14 (6 de 13); arco +0,17 (9 de 13, el único con el signo predicho); intervalos raros −0,11 (6 de 13). Exploratorias: duración +0,01; ámbito −0,18. Los signos de las pruebas 11 y 12 dibujan un racimo débil de «sencillez» (menos sorpresa, intervalos comunes, ámbito estrecho, arco), siempre por debajo de |0,2|.

**Fiabilidad de la verdad:** dos grabaciones de la misma colección ordenan sus pistas con ρ = 0,46 de media (41
pares de álbumes). La popularidad es una propiedad estable de la pieza, aunque ruidosa. Los rasgos de la partitura
probados hasta ahora no pasan de |ρ| ≈ 0,2.

## Prueba 13, G1 frente a la popularidad (escrito antes de lanzar)

G1 (Gemini por Antigravity, el juez lector no circular) lee los 9 pares célebre/olvidada de
`juez-claude/celebres/`, en los dos órdenes (18 juicios), con una pregunta de gusto del público (no de calidad ni de
autoría): las dos son de maestros. Las respuestas no van a `evaluacion/juicios.jsonl`, sino a
`../g1-popularidad/`. Predicción: elige la célebre en al menos 12 de 18 (Opus sacó 10, Sonnet 6). Se informa aparte
de los pares en que dice reconocer la obra.

## Prueba 14, H13: «por encima del oficio, gusta lo fluido», en datos de reserva (escrito antes de recoger las cifras)

Las pruebas 9, 11 y 12 dejan un racimo débil de sencillez. Lo convierto en un índice fijado **ahora**, antes de ver
los datos nuevos: **fluidez = z(−IC de la melodía) + z(−intervalos raros) + z(−ámbito) + z(arco)**, con la z
dentro de cada colección y los mismos cálculos que en las pruebas 11 y 12. Datos de reserva: las piezas de
colecciones del corpus con al menos 3 piezas que no estaban en la lista de la prueba 11
(`../popularidad/lista-reserva.tsv`, sobre todo movimientos de cuartetos, suites y sonatas), con las reproducciones
leídas en Spotify por un agente con el mismo método. Predicción: Spearman medio ponderado de la fluidez con la
popularidad > +0,10, con signo + en al menos el 60 % de las colecciones con 3 o más piezas. Lectura: si falla, la
sencillez de la prueba 11 era ruido; si pasa, es una señal débil pero real de gusto entre maestros.

## Resultado de la prueba 13 (incompleta): la cuota de Antigravity se agotó a los 5 juicios de 18 (se repone hacia el 22-12-2026). G1 eligió la célebre en 5 de 5, pero en los 5 dice reconocer la obra (Kinderszenen 1, vals op. 39/15, «Arabesque», «El invierno»): es reconocimiento, no lectura. Con pares tan famosos no se puede medir a G1; harán falta pares menos conocidos (los de la prueba 11, con diferencias de popularidad moderadas).

## Resultado de la prueba 14: H13 falla. Fluidez −0,06 (7 de 16 colecciones); el IC de la melodía cambia de signo (+0,10) respecto de la prueba 11. La «sencillez» de la prueba 11 era ruido. Solo el arco se repite, débil (+0,17 en los dos conjuntos: 9 de 13 y 9 de 16).

## Prueba 15, réplica de la alarma de «claudización» con 30 maestros nuevos (escrito antes de generar las revisiones)

La prueba 8b dio 13 de 15 (idiolecto de la melodía mayor en el original que en la revisión de Claude). Réplica:
30 piezas maestras nuevas del corpus (`revisiones2-lista.txt`, elegidas al azar con semilla 20261216, de 12 a 48
compases, como mucho 2 por colección). Un Opus aislado hace una revisión con el prompt de `juez-claude/revisar.py`
(cambiar de 3 a 6 compases para mejorarla). Se excluyen los pares con la melodía idéntica. LTM sin el compositor.
Predicción primaria: **el idiolecto de la melodía es mayor en el original en al menos el 70 % de los pares válidos**
(binomial unilateral p < 0,05). Secundarias: el idiolecto del bajo (en los pares en que cambia el bajo) y la PIR H2
de la melodía.

## Resultado de la prueba 15: falla por poco. Idiolecto de la melodía mayor en el original en 18 de 27 (67 %, p = 0,061; el umbral era el 70 %). Bajo 14 de 25 y PIR H2 15 de 27: azar. Exploratorio, sin preregistrar: medido solo en los compases cambiados, 20 de 27 (y 12 de 15 en el primer banco). Con los dos bancos juntos, 31 de 42 (74 %). El efecto existe, pero es moderado y menor que en el primer banco (13 de 15).

## Prueba 16, G1 como juez de versiones (escrito antes de lanzar; pendiente de la cuota, hacia el 22-12-2026)

Pares: las 45 revisiones aparentes con la melodía o el bajo cambiados (15 de `juez-claude/revisiones/`, 30 de
`oyente/revisiones2/`), en los dos órdenes, con el prompt neutro de G1 («¿Cuál es mejor música?», sin decir que una
es revisión). Respuestas fuera de `evaluacion/juicios.jsonl`. Predicción: G1 prefiere el original en al menos el
75 % de los juicios y es coherente entre los dos órdenes en al menos el 70 % de los pares. Se analizan aparte los
juicios en que reconoce la obra. Si pasa, G1 es el juez de versiones del objetivo (b), y el idiolecto, su segunda
opinión barata. Si no pasa, ningún juez disponible distingue una revisión plausible del original.

## Prueba 17, revisiones de autor (escrito antes de tener ningún par)

Pregunta: ¿el idiolecto mide coherencia (y entonces premia también una buena revisión) o solo castiga cualquier
cambio respecto de la versión de partida? Verdad: pares «primera versión / versión definitiva» del propio
compositor (`../revisiones-autor/`, los reúne un agente). Medida: idiolecto de la melodía (y del bajo si hay
pentagrama aparte), LTM sin el compositor. Predicción de H-coherencia: la definitiva tiene más idiolecto en al
menos el 60 % de los pares. Si sale en el 40 % o menos, el idiolecto solo castiga el cambio y no puede juzgar
versiones. Entre el 40 % y el 60 %, sin decidir. Con menos de 8 pares, el resultado será solo descriptivo.

## Pruebas 18 y 19, dos vías nuevas sobre la popularidad (escrito antes de calcular nada)

Datos: los dos conjuntos de popularidad juntos (prueba 11: 13 colecciones; prueba 14: 16 obras), con el mismo
análisis: Spearman dentro de cada colección con el log de las reproducciones centrado por álbum, media ponderada y
signos. Criterio de las dos: media ponderada > +0,10 y signo + en al menos el 60 % de las colecciones.

**Prueba 18: interacción incertidumbre × sorpresa** (Cheung et al., 2019, *Current Biology*: el placer es máximo
con sorpresa en contexto seguro o con lo esperado en contexto incierto). Por nota de la melodía, IC y entropía H
del modelo (`expectativa.predecir`, LTM sin el compositor + STM). Las z de H y de IC se calculan sobre todas las
notas de todas las piezas. Índice de placer de la pieza = −media(zH · zIC). Predicción: positiva. Secundaria,
descriptiva: U invertida, −(IC medio − IC medio de todas)².

**Prueba 19: distintividad** (Müllensiefen y Halpern, 2014: se recuerdan mejor las melodías con giros poco comunes
en el corpus). Los «m-types» son los n-gramas de 3 a 5 símbolos de intervalo × ritmo (`cpint×ioi`). Distintividad
= media, sobre las apariciones de m-types de la pieza, de log2(N / (1 + df)), con df el número de melodías del
corpus que contienen ese m-type, sin contar la propia pieza. Predicción: positiva. Secundaria: la misma medida con
df contado solo en las demás piezas de su colección («destaca entre sus hermanas»).

## Resultado de las pruebas 18 y 19: fallan las dos (176 piezas, 29 colecciones). Placer de Cheung −0,11 (+ en 11 de 29); U invertida +0,01 (13 de 29); distintividad frente al corpus −0,00 (13 de 29); distintividad frente a las hermanas −0,07 (13 de 29).

## Prueba 20, un modelo grande: el Anticipatory Music Transformer (escrito antes de medir ninguna pieza)

Modelo: stanford-crfm/music-medium-800k (360 M de parámetros, entrenado con Lakh MIDI), en `tools/amt/`, con todas
las voces de la partitura (`../amt/eventos.py`, `../amt/puntuar.py`). La comprobación de carga ya está hecha: una
pieza real cuesta 1,69 bits por evento y la misma con las alturas barajadas, 6,16. Dos medidas por pieza:

- **IC_amt:** bits medios por evento con contexto largo (ventanas de 341 eventos).
- **Ganancia de contexto:** bits con contexto corto (32 eventos) − bits con contexto largo. Es cuánto ayuda lo que
  la obra ya ha dicho más allá de lo inmediato: la versión del modelo grande del idiolecto.

Predicciones:

- (a) Oficio, en el corpus pedagógico: la ganancia de contexto es mayor en los maestros, con AUC ≥ 0,60 y p
  unilateral < 0,05. IC_amt, exploratorio.
- (b) Popularidad, en las 176 piezas de 29 colecciones con el análisis de la prueba 11: la ganancia de contexto da
  una media ponderada > +0,10 y signo + en al menos el 60 % de las colecciones. IC_amt, exploratorio.
- (c) Revisiones aparentes (las 45 de la prueba 16): el original tiene más ganancia de contexto en al menos el
  65 % de los pares, y menos IC_amt en al menos el 65 %, porque Claude añade sorpresa que no se cobra.

Los pares de revisiones de autor (prueba 17) se miden con las dos herramientas cuando estén convertidos.

**Enmienda a la prueba 17, antes de medir** (16-12-2026). El agente encontró 19 pares legibles: 18 de Bach, 10 de
teclado y 8 corales de órgano, y uno de Schubert en voz y piano. En 10 de los 18 de Bach la definitiva es mucho más
larga, y la ganancia de la memoria propia (idiolecto y ganancia de contexto del AMT) crece con la longitud. Por eso
el resultado principal se da en **los pares de longitud parecida, con una diferencia de compases ≤ 10 %**; los
demás se informan aparte. Las dos versiones se leen del MusicXML con los compases que da cada `fuente.md`. La
melodía y el bajo son la voz más aguda y la más grave en cada ataque. Medidas: idiolecto (melodía y bajo, LTM
completo, porque Bach apenas está en el corpus) y las dos del AMT. Mismos umbrales: H-coherencia si la definitiva
gana en al menos el 60 %; si gana en el 40 % o menos, la medida castiga el cambio.
Se excluye del grupo principal el preludio 872a → 872: su diferencia es sobre todo de notación (arpegios abreviados en la versión temprana), como avisa `fuente.md`.

## Resultado de la prueba 17, parte del idiolecto: sin decidir. Corales de igual longitud (8): la definitiva tiene más idiolecto de melodía en 4 de 8 (50 %), de bajo en 5 de 8 y en la suma en 5 de 8; todas las diferencias son pequeñas. Pares más largos (9, informe aparte): melodía 5 de 9. Lectura: el idiolecto no castiga cualquier cambio (con las revisiones del propio Bach queda en el 50 %, frente al 74 % a favor del original con las de Claude), pero tampoco premia la buena revisión. La parte del AMT, cuando termine de puntuar.

**Enmienda a la prueba 20, por tiempo de cálculo y antes de ver ningún resultado:** el corpus entero tardaría unas
5 horas, así que se miden solo **los primeros 1000 eventos de cada pieza**. Las 58 piezas ya puntuadas se recortan
igual. Los bits de un evento solo dependen de las ventanas anteriores, así que el recorte no los cambia.

## Resultado de la prueba 20 (AMT, 16-12-2026; detalle en `../amt/prueba20.md`)

- **(a) ✘** La ganancia de contexto no separa maestro de menor: AUC 0,50. *Exploratorio:* IC_amt sí, AUC 0,78
  (p < 0,001; 0,78 solo con piano; 76 % de los pares dentro del mismo carácter; 0,64 descontada la densidad de notas).
  Los menores son mucho más previsibles.
- **(b) ✘** Popularidad: ganancia de contexto −0,20 de media ponderada, con signo + en 9 de 29 colecciones (al revés
  de lo predicho); IC_amt +0,03.
- **(c) Mitad.** El original tiene menos IC_amt en el 71 % de los pares (34 de 48 ✔; mediana +0,07 bits en la
  revisión), pero más ganancia de contexto solo en el 56 % (✘).
- **Prueba 17 con el AMT:** sin decidir. En los corales de igual longitud, la definitiva gana en ganancia de contexto
  en 4 de 8 y tiene menos IC_amt solo en 3 de 8: la revisión de Bach **también** sube un poco la sorpresa (mediana
  +0,03). En los pares más largos, la ganancia gana 7 de 9, pero hay sesgo de longitud.
