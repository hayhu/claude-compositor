# Expectativa melódica: un «oído interno» para el compositor

Encargo (14-12-2026): investigar los modelos computacionales de la expectativa melódica (IDyOM, Huron),
su relación con el gusto y la memoria, y convertirlos en una función de puntuación para elegir entre
30–50 temas candidatos. Motivo: el oyente dijo de nuestras piezas «les faltaba algo original» y
«parece siempre lo mismo», y recordó las que «cambiaban más».

Marcas usadas abajo: **[L]** = valor o dirección tomado de la literatura; **[P]** = propuesta mía,
razonada pero sin respaldo empírico directo. Las cifras sin fuente no existen: donde no encontré un
valor, lo digo.

---

## 1. IDyOM (Marcus Pearce)

### Cómo funciona

- **Qué predice.** Para cada nota, una distribución de probabilidad sobre la siguiente, según el
  contexto y lo aprendido. Tiene **dos memorias**
  ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)): el **LTM** (*long-term
  model*), entrenado con un corpus grande del estilo, simula la enculturación del oyente; el **STM**
  (*short-term model*) se vacía al empezar cada pieza y aprende de ella nota a nota, así que capta
  sus motivos y repeticiones.
- **Markov de orden variable con PPM.** Guarda cuentas de *n*-gramas de todos los órdenes. Para
  predecir, mezcla linealmente todos los órdenes por debajo de un límite que se elige en cada
  contexto para reducir la incertidumbre, y da más peso a los órdenes altos
  ([Pearce y Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf)).
  Valores por defecto del programa ([wiki de IDyOM, *Parameters*](https://github.com/mtpearce/idyom/wiki/IDyOM-Parameters)):

  | Parámetro | LTM | STM |
  |---|---|---|
  | `order-bound` (orden máximo) | sin límite (PPM\*) | sin límite |
  | `mixtures` (interpolación de órdenes) | sí | sí |
  | `escape` (método de escape) | C | X |
  | `update-exclusion` | no | sí |

  IDyOM está escrito en Lisp, con licencia GPL-3 ([repositorio](https://github.com/mtpearce/idyom)).
- **Puntos de vista (*viewpoints*).** Cada uno es un modelo PPM sobre un atributo de la nota
  ([lista de *viewpoints*](https://github.com/mtpearce/idyom/wiki/List-of-viewpoints)):
  - básicos: `cpitch` (altura MIDI), `dur`, `onset`, `bioi`, `keysig`, `mode`;
  - derivados de la altura: `cpint` (intervalo en semitonos), `cpitch-class` (altura módulo 12),
    `cpintfref` (distancia a la tónica, es decir, el grado cromático), `cpintfip` (distancia a la
    primera nota de la pieza), `cpintfib` (distancia a la primera nota del compás), `contour`
    (−1/0/+1), `inscale`, `tessitura`;
  - derivados del ritmo: `ioi`, `ioi-ratio` (IOI dividido por el anterior), `dur-ratio`,
    `posinbar`, `metaccent`;
  - **enlazados** (⊗): pares de atributos como `cpint⊗cpintfref` o `cpintfref⊗ioi-ratio`. En la
    selección automática, `max-links = 2` por defecto.
- **Combinación por entropía.** Primero entre puntos de vista (en el LTM y en el STM por separado) y
  después LTM con STM, siempre con un producto ponderado y normalizado (media geométrica) que da más
  peso al modelo más seguro (menor entropía) en cada nota; las dos cosas mejoran la predicción
  frente a la suma sin pesos
  ([Pearce y Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf)). Un
  sesgo *b* acentúa esa preferencia; Langhabel et al. lo eligieron en la rejilla
  {0, 1, 2, 3, 4, 5, 6, 16, 32}
  ([2017](https://archives.ismir.net/ismir2017/paper/000163.pdf)). La altura y el ataque se predicen
  en paralelo y la probabilidad de la nota es la conjunta
  ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)).

### Qué miden el IC y la entropía

- **Contenido de información** (IC), *h* = −log₂ *p*(nota | contexto): cuánto sorprende la nota que
  llega, en bits.
- **Entropía**, *H* = −Σ *p* log₂ *p* sobre todas las continuaciones posibles: cuán incierta era la
  predicción antes de oír la nota.
- Son medidas distintas: una nota puede sorprender mucho en un contexto muy cierto (IC alto, *H*
  baja) ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)). El IC medio de una pieza
  es su **entropía cruzada**.

### Qué configuración funcionó mejor

- **Selección de puntos de vista frente a juicios humanos**, por búsqueda voraz hacia delante
  ([Pearce y Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf)): ganaron
  `Interval⊗Duration`, `ScaleDegree⊗Interval`, `ScaleDegree⊗DurRatio`, `Pitch⊗IOI` y los intervalos
  desde la primera nota (`IntFirstPiece`, `IntFirstBar`), según el experimento. Patrón común: el
  **intervalo enlazado con el grado** y algo de ritmo.
- **Configuración de referencia** de los estudios posteriores
  ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/), fig. 3):
  - un solo punto de vista enlazado, `cpint⊗cpintfref` (intervalo × grado);
  - LTM + STM;
  - LTM entrenado con **903 melodías y 50 867 notas**: 152 canciones de Nueva Escocia (8553 notas),
    185 corales de Bach (9227) y 566 canciones alemanas de la colección Essen (33 087)
    ([Pearce y Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf), tabla 2).
- **Valores de referencia de la predicción de la altura** (solo `cpitch`, *n*-gramas de IDyOM,
  media de 8 corpus: 1009 canciones populares y 185 corales)
  ([Langhabel et al. 2017](https://archives.ismir.net/ismir2017/paper/000163.pdf)):

  | Modelo | Bits por nota |
  |---|---|
  | LTM | 2,878 |
  | STM | 3,139 |
  | LTM + STM | 2,479 |
  | Mejor modelo de la comparativa (PULSE, no IDyOM), LTM + STM | 2,365 |

- **Orden.** Por defecto, sin límite. No pude leer la curva del error según el orden de la tesis
  ([Pearce 2005](https://openaccess.city.ac.uk/id/eprint/8459/)). Con nuestro corpus, el borrador
  `herramientas/expectativa.py` deja de mejorar en el orden 4 (2,77 bits con 4 y con 5).

### Cuánto predice el juicio humano

| Dato humano | IDyOM | Modelo de reglas (Schellenberg) | Fuente |
|---|---|---|---|
| Valoración de la nota de continuación tras 2 notas | R²aj = 0,72 | 0,68 (diferencia no significativa) | [Pearce y Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf) |
| Continuación tras fragmentos de canciones británicas | R²aj = 0,83 | 0,75 (*p* = 0,03) | ídem |
| Entropía estimada por apuestas en dos corales | R²aj = 0,63 | 0,13 | ídem |

- La revisión de Pearce resume que el IC explica **hasta el 83 %** de la varianza de las
  expectativas de altura ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)). El
  mismo artículo reúne los resultados siguientes:
  - el IC se correlaciona con la negatividad temprana (N1) del EEG en himnos;
  - los pasajes de IC alto dan **más activación y menos valencia** (Egermann et al. 2013);
  - en canciones populares, la imprevisibilidad rítmica pesó más que la de la altura;
  - en la memoria de secuencias artificiales, el IC explicó el **85 %** de la varianza del
    reconocimiento en la tercera sesión: se recuerda mejor lo previsible, una vez aprendido el
    estilo (Agres et al. 2018).
- **Enculturación.** Un LTM entrenado con 1136 canciones alemanas da 1,34 bits por símbolo en
  música alemana y 1,72 en música china
  ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)). El IC depende de quién
  escucha, es decir, del corpus.

**Implementaciones:** IDyOM en Lisp (GPL-3); `ppm` en R, con licencia MIT
([Harrison et al., PPM-Decay](https://github.com/pmcharrison/ppm)); en Python,
[IDyOMpy](https://github.com/GuiMarion/codeForPaper-IDyOMpy-),
[py2lispIDyOM](https://pypi.org/project/py2lispIDyOM/) y
[GraphIDyOM](https://arxiv.org/abs/2607.25787). El borrador `herramientas/expectativa.py` ya
reimplementa lo esencial: PPM-C interpolado, varios puntos de vista y LTM + STM.

---

## 2. Huron, *Sweet Anticipation* (ITPRA): lo operativo

- **ITPRA** ([Huron 2006, MIT Press](https://mitpressbookstore.mit.edu/book/9780262582780)): cinco
  respuestas a la expectativa, dos antes del suceso (*Imagination*, *Tension*) y tres después
  (*Prediction*, *Reaction*, *Appraisal*).
- **Efecto de predicción.** El agrado por lo familiar vendría de acertar, no de la mera exposición.
  Por eso la tónica gusta más que la dominante, aunque esta sea más frecuente (Huron 2006,
  pp. 131–139, según la [reseña de Aversa en *MTO* 2009](https://www.mtosmt.org/issues/mto.09.15.3/mto.09.15.3.aversa.php)).
  **Consecuencia [L]:** la mayoría de las notas deben ser previsibles; ese acierto es la fuente de
  placer básica.
- **Valencia contrastiva** (Huron 2006, cap. 2; no verifiqué la página): una sorpresa provoca una
  reacción rápida negativa y una valoración lenta neutra o positiva, y el contraste se vive como
  placer. **Consecuencia [P]:** una «sorpresa positiva» es una nota de IC alto que la continuación
  vuelve coherente enseguida: las notas siguientes son de IC bajo y resuelven.
- **Tipos de expectativa** (según Aversa): **esquemática** (el estilo), **verídica** (esta obra, ya
  oída), **dinámica** (lo aprendido dentro de la pieza) y consciente. Huron aconseja presentar pronto los **rasgos distintivos** de una obra y repetirlos a menudo,
  para que sus desvíos de la norma suenen intencionados (p. 265). La cadencia rota sigue
  sorprendiendo aunque se sepa que viene (p. 226). En IDyOM, la expectativa esquemática es el LTM y
  la dinámica, el STM.
- **Tendencias melódicas** (Huron 2006, cap. 5; tampoco verifiqué la página): proximidad, declinación
  por grado conjunto (se baja más por grado de lo que se sube), inercia del grado conjunto,
  **regresión melódica** y arco.
- **Regresión a la media frente a «salto y vuelta».** Los saltos tienden a llevar la melodía a los
  extremos de su ámbito, y desde allí casi solo puede volver. La «reversión tras el salto» se
  explicaría por la tesitura, no por una norma propia
  ([von Hippel y Huron 2000](https://scilit.com/publications/d61da2e28fb69e0f7a57e22fd7fd1969)).
  **Consecuencia [L]:** medir el regreso hacia la altura media, no solo «salto seguido de un paso
  contrario».
- **Arco.** Huron promedió casi 20 000 frases de la colección Essen y halló que la forma de arco es
  el contorno más típico ([Huron 1996](https://bibbase.org/network/publication/huron-themelodicarchinwesternfolksongs-1996);
  la cifra de frases procede de una fuente secundaria). Un trabajo reciente advierte de que las
  frecuencias de esa tipología no son fiables
  ([Cornelissen et al. 2026](https://arxiv.org/abs/2604.13119)). No encontré el porcentaje de arcos.
- **Dónde poner sorpresa y previsibilidad.**
  - En 245 cadencias clásicas, la **nota y el acorde finales** son más previsibles que fuera de las
    cadencias, y la previsibilidad **cae justo después**
    ([Sears et al. 2018](https://doi.org/10.1080/09298215.2017.1367010)). **[L]**: la cadencia, con
    IC bajo; el arranque de la frase siguiente puede sorprender.
  - El placer es mayor cuando la sorpresa llega en un contexto **cierto** (sección 3).

---

## 3. Complejidad, sorpresa y gusto

- **La U invertida.** Berlyne (1971, *Aesthetics and Psychobiology*) propuso que el agrado es máximo
  con una complejidad intermedia. En la revisión de Chmiel y Schubert, **50 de 57 estudios
  (87,7 %)** encajan con una U invertida, entera o en tramos, y 5 dan resultados mixtos
  ([Chmiel y Schubert 2017](https://researchers.westernsydney.edu.au/en/publications/back-to-the-inverted-u-for-music-preference-a-review-of-the-liter/)).
  Otros autores, con un criterio más estricto, cuentan solo 15 de los 57.
- **Gold et al. 2019** ([J. Neurosci.](https://doi.org/10.1523/JNEUROSCI.0428-19.2019)). Midieron
  el IC y la entropía con IDyOM; 43 participantes y una réplica con 27.
  - Efectos **cuadráticos** (U invertida) del IC y de la entropía sobre el agrado, mejores que los
    lineales.
  - **Interacción:** en contextos inciertos se prefieren las notas previsibles.
  - Repetir los estímulos siete veces bajó el agrado, pero no movió el óptimo intermedio.
  - No pude leer el texto completo. **No tengo los valores de IC o de entropía del máximo**, y
    aunque los tuviera, no se trasladarían: dependen del modelo y del corpus.
- **Cheung et al. 2019** ([Curr. Biol.](https://doi.org/10.1016/j.cub.2019.09.067)). Midieron
  80 000 acordes de 745 canciones del Billboard
  ([nota del Max Planck](https://www.cbs.mpg.de/music-pleasure-in-pop-songs)).
  El agrado forma una **silla de montar**: es alto con incertidumbre baja y sorpresa alta, o con
  incertidumbre alta y sorpresa baja. No encontré coeficientes accesibles.
- **Lo previsible da valencia positiva.** En música real, la valencia bajó con la imprevisibilidad,
  y volver más previsible una melodía subió la valencia. Pearce lo interpreta como el lado derecho
  de la U: los estímulos ya eran bastante complejos
  ([Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)).

**Lectura para nosotros.** El óptimo es **relativo al oyente**: «intermedio» solo se puede definir
en percentiles de un corpus que represente su enculturación. La regla que se desprende de Gold y de
Cheung [L] es poner **la sorpresa sobre un fondo cierto** y **la previsibilidad donde todo es
incierto**. El «parece siempre lo mismo» del oyente sugiere que nuestras piezas caen en el **lado
izquierdo** de la U, el demasiado previsible. Es una hipótesis que hay que medir: el borrador de
`expectativa.py` permite comparar el IC de nuestras obras con el del corpus.

---

## 4. Memorabilidad y *earworms*

| Estudio | Datos | Lo que predice el recuerdo (dirección) | Tamaño del efecto |
|---|---|---|---|
| [Jakubowski et al. 2017](https://research.gold.ac.uk/19405) | 100 *earworms* frente a 100 canciones de control, emparejadas en popularidad y estilo; 83 rasgos de FANTASTIC | contorno global **más común** respecto al corpus de pop (`dens.step.cont.glob.dir` > 0,326: el 80 % de esas canciones eran *earworms*); pendiente media entre puntos de giro **menos común** (`dens.int.cont.grad.mean` ≤ 0,421); tempo algo más rápido (124 frente a 116 ppm; marginal) | modesto: el bosque aleatorio acierta el **62,5 %** con validación cruzada (el azar es el 50 %) |
| [Müllensiefen y Halpern 2014](https://research.gold.ac.uk/id/eprint/10838) | 34 oyentes; 80 frases de pop desconocidas, de 6 a 13 notas | memoria explícita: motivos **raros respecto al corpus** y **repetidos** dentro de la melodía; memoria implícita: motivos únicos, menos repetición, intervalos más pequeños, contorno simple y ritmo complejo (resumen de Jakubowski et al. 2017); los motivos raros respecto al grupo de prueba predicen aciertos, y los raros respecto al corpus, falsos reconocimientos | explícita: R² = 0,49 en la muestra y **0,09** con validación cruzada; implícita: 0,77 y **0,25** |
| [Van Balen et al. 2015](https://archives.ismir.net/ismir2015/paper/000148.pdf) (*Hooked!*) | 973 jugadores; 1715 fragmentos de 321 canciones; 536 fragmentos de 99 canciones con transcripción | **repetitividad melódica**, es decir, menos entropía y productividad de motivos (β = 0,12, el mayor de los rasgos simbólicos); convencionalidad de los motivos de melodía y bajo (β = 0,07); en audio, la prominencia de la voz (β = 0,14) | pequeño: R² marginal 0,06–0,10; con la canción como efecto aleatorio, 0,47 |
| [Halpern y Bartlett 2010](https://link.springer.com/chapter/10.1007/978-1-4419-6114-3_8), [2011](https://digitalcommons.bucknell.edu/fac_journ/296) | revisión; diario de *earworms* con 18 personas | los *earworms* son frecuentes y van ligados a la **exposición reciente** a música que gusta; no miden rasgos melódicos; la memoria de melodías nuevas oídas una vez es modesta | — |
| Agres et al. 2018 (en [Pearce 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/)) | secuencias artificiales, tres sesiones | aprendido el estilo, **IC bajo → mejor reconocimiento** | 85 % de la varianza en la 3.ª sesión |

Según Jakubowski et al. (2017), el piloto que atribuía a los *earworms* notas más largas e intervalos
más pequeños **no se replicó**, y lo que la prensa llamó «intervalos inusuales» es en realidad la
pendiente entre puntos de giro. Seis audiciones dan más *earworms* que dos (Byron y Fowles 2013,
citados allí).

**Cómo se calculan los rasgos de FANTASTIC**
([Müllensiefen 2009](https://www.doc.gold.ac.uk/isms/m4s/FANTASTIC_docs.pdf)):
- `step.cont.glob.dir`: la melodía se remuestrea en 64 puntos, con cada nota repetida en proporción a
  su duración, y se correlaciona con el tiempo (−1, bajada; +1, subida);
- `int.cont.grad.mean`: la media del valor absoluto de las pendientes entre puntos de giro, sin
  contar las bordaduras;
- ***m-types***: *n*-gramas de 1 a 5 pares de notas con la clase de intervalo (19 clases) y la de
  duración (más corta, igual, más larga); de ellos salen la entropía, la productividad, la K de Yule
  y la D de Simpson, que miden la repetición;
- **de segundo orden**: `mtcf.mean.log.DF` mide cuán comunes son los *m-types* en el corpus; los
  `dens.*` dan la densidad de un rasgo en el corpus, con un núcleo gaussiano sobre los valores
  estandarizados.

**Síntesis [L].** Lo que se recuerda es **típico en lo global** (un contorno común, de arco) y
**distintivo en lo local** (un motivo poco común en el estilo), y ese motivo **se repite**. Todos
los efectos son **pequeños**, salen de música pop cantada y no hay ninguno medido en música
instrumental clásica.

---

## 5. Una función de puntuación para 30–50 candidatos

**Entrada:** cada candidato es un tema de 8 a 16 compases con su cifrado.

**Cálculo previo:**
- el perfil nota a nota de `expectativa.py`: el IC de la altura, el IC del ritmo y la entropía,
  primero con el LTM + STM y después **solo con el LTM**;
- los rasgos FANTASTIC de la sección 4;
- la segmentación en frases del plan, con la posición de cada cadencia.

**Regla general:** todo umbral se expresa en **percentiles del corpus de referencia** medidos con el
**mismo modelo**. Un valor absoluto en bits sacado de un artículo no vale con otro modelo ni con otro
corpus.

| # | Medida | Cómo se calcula | Banda objetivo inicial | Base |
|---|---|---|---|---|
| F1 | IC medio de la altura | media del IC LTM + STM, comparada con las primeras *n* notas de las piezas del corpus (el STM mejora cuanto más ha oído) | percentil 40–80 | [L] U invertida (Gold et al. 2019); la banda, [P], algo por encima de la mediana porque sospechamos ser demasiado previsibles |
| F2 | IC medio del ritmo | lo mismo, con el ritmo | ≤ percentil 70, y por debajo del percentil de F1 | [L] la imprevisibilidad rítmica baja más la valencia (Pearce 2018); la banda, [P] |
| F3 | Picos de sorpresa | notas con IC > percentil 90 de las notas del corpus (umbral ya calculado: `umbral_ic_alto`, 5,94 bits) | de 1 a 3 cada 8 compases; ninguno en la nota final de una cadencia; al menos uno en la segunda mitad de la frase, antes de la cadencia, o en la culminación | [L] cadencia previsible (Sears et al. 2018); recuento y posición, [P] |
| F4 | Sorpresa positiva | proporción de picos cuya entropía previa está por debajo de la mediana del corpus, y cuyas 2 notas siguientes tienen IC por debajo de la mediana | ≥ 50 % de los picos | [L] sorpresa sobre fondo cierto (Cheung et al. 2019) y valencia contrastiva (Huron 2006); el umbral, [P] |
| F5 | Cierre | IC medio de las 2 o 3 últimas notas de cada frase, y pendiente de la entropía en las 4 últimas | IC < percentil 30; pendiente ≤ 0 | [L] dirección (Sears et al. 2018); umbral, [P] |
| F6 | Repetición con variación | ganancia del STM, ΔIC = IC solo-LTM − IC LTM + STM, en la segunda mitad del tema; y repetición literal: proporción de *m-types* de 4 notas idénticos | ΔIC entre los percentiles 40 y 90 del corpus; repetición literal ≤ percentil 80 | [L] la repetitividad ayuda al reconocimiento (Van Balen et al. 2015); [P] el techo, para evitar «lo mismo» |
| F7 | Contorno global | densidad de `step.cont.glob.dir` en el corpus; posición de la nota más aguda | densidad ≥ mediana; culminación entre el 50 % y el 85 % del tema, y única | [L] contorno común (Jakubowski et al. 2017; Huron 1996); [P] la posición |
| F8 | Motivo distintivo | `mtcf.mean.log.DF` de los *m-types* del tema frente al corpus, más las apariciones de su motivo principal | DF ≤ mediana (más raro que el estilo) y motivo principal ≥ 3 veces, al menos una variada | [L] Müllensiefen y Halpern 2014; números, [P] |
| F9 | Novedad frente a nosotros mismos | IC con un **«modelo propio»**: el LTM entrenado con nuestras obras anteriores (`obras/`) | ≥ percentil 60 de nuestros propios temas, con F1 dentro de banda | [P] responde directamente a «siempre lo mismo» |
| F10 | Regresión | tras un salto de 5 o más semitonos que deje la nota a 1 desviación típica o más de la altura media del tema, ¿el movimiento siguiente vuelve hacia la media? | ≥ 70 % de los casos | [L] dirección (von Hippel y Huron 2000); umbral, [P] |

**Cómo combinarlas [P]:**
1. **Filtros duros:** F1 dentro de la banda ampliada (percentil 25–90), F5 y F10. Lo que no pasa, se
   descarta.
2. **Puntuación:** P = Σ wᵢ · dᵢ.
   - dᵢ = 1 dentro de la banda; fuera, exp(−distancia / ancho de la banda), con la distancia en
     percentiles.
   - Pesos iniciales iguales, salvo F3, F4, F8 y F9, que pesan el doble: son los que atacan «les
     faltaba algo original».
3. **Diversidad:** de los 8 mejores se eligen 3 que se diferencien entre sí: distancia entre perfiles
   de IC y distancia de edición entre sus *m-types*. Si no, salen tres variantes del mismo tema.
4. **Calibración con el oyente:** kit a ciegas de temas sueltos, de 8 compases y sin armonía, con dos
   preguntas: «¿te gusta?» y «¿se te queda?». Con unos 30–40 temas valorados, se ajustan los pesos
   con una regresión ordinal y se mira si aparece la U en F1. Hasta entonces, la función solo sirve
   para **ordenar y filtrar**; no es un juez.

---

## 6. Riesgos y limitaciones

- **Corpus pequeño.** El corpus de `expectativa.py` (las 19 piezas más 2 de Fauré) tiene **5603
  notas** (`repertorio/perfiles/expectativa-modelo.json`): el 11 % de las 50 867 del LTM estándar.
  Según el borrador, el LTM solo da 3,75 bits y el STM solo, 2,93: la pieza se predice sobre todo a
  sí misma, y muchos picos de IC pueden ser **contextos nunca vistos**, no sorpresas. Remedio [P]: un
  **LTM general** (Essen y corales de Bach: la enculturación tonal de un oyente no especialista)
  combinado por entropía con el **LTM de estilo** de nuestras piezas.
- **Estilo.** Essen son canciones vocales de ámbito estrecho; nuestras melodías son instrumentales,
  con saltos idiomáticos y cromatismo. Un LTM general solo inflará el IC de los saltos de violín:
  hay que combinarlo, no sustituir.
- **Sobreajuste (Goodhart).** Si el compositor optimiza contra la función que lo evalúa, aprenderá a
  «cumplir las bandas». Hacen falta jueces independientes: el falsificador, el crítico y la escucha.
- **Copia.** Citar el corpus baja el IC: la función debe ir siempre con `no_copia.py`.
- **Solo melodía.** Nuestro IC no ve la armonía, que cambia mucho la expectativa de cada nota (Cheung
  et al. midieron acordes).
- **Efectos pequeños y otra música.** La memorabilidad se ha estudiado en pop cantado, con aciertos
  del 62,5 % o R² con validación cruzada de 0,09–0,25. Los umbrales de la sección 5 son hipótesis.
- **Un solo oyente.** Su gusto es el juez, pero con un solo oyente no hay cómo separar el gusto
  personal del ruido sin muchas valoraciones.

**Corpus de dominio público o accesibles**

| Corpus | Tamaño | Licencia | Notas |
|---|---|---|---|
| Essen Folksong Collection | 8473 canciones ([KernScores](https://kernscores.stanford.edu)) | **dudosa**: music21 la distribuye en ABC con permiso para uso no comercial ([licencia](https://github.com/cuthbertLab/music21/blob/master/music21/corpus/essenFolksong/license.txt)) | base del LTM de IDyOM (la parte alemana); uso interno, sin redistribuirla |
| Corales de Bach (music21) | 414 ficheros en `corpus/bach`; IDyOM usa 185 melodías (9227 notas) | obras de dominio público; codificaciones distribuidas con permiso, algunas solo para uso no comercial ([licencia del corpus](https://github.com/cuthbertLab/music21/blob/master/music21/corpus/license.txt)) | la voz de soprano es la melodía |
| Corpus de music21 | también tiene Händel, O'Neill's 1850, Ryan's Mammoth, el conjunto de Nottingham y otras carpetas | software BSD; los datos, con la licencia de cada colección | se instala con `pip install music21` |
| KernScores / humdrum-data | 26 490 ficheros, unos 18,4 millones de notas ([humdrum-data](https://github.com/humdrum-tools/humdrum-data)) | según cada repositorio de origen | incluye Vivaldi, Corelli, cuartetos clásicos y Essen |
| Canciones de Nueva Escocia (Creighton) | 152 canciones, 8553 notas | no verificada | la usó Pearce |

---

## Recomendaciones para el ingeniero (por prioridad)

1. **Validar el borrador de `expectativa.py` contra una referencia externa.** Entrenarlo solo con
   `cpitch` y validación cruzada de 10 particiones en corpus de canciones populares y corales, y
   comprobar que su entropía cruzada es del orden de los 2,5–2,9 bits por nota de IDyOM (Langhabel
   et al. 2017, media de 8 corpus; no tengo el valor de cada corpus por separado). Si se desvía
   mucho, hay un fallo de implementación.
2. **Añadir un LTM general** (Essen alemana y corales de Bach, de music21) y combinarlo por entropía
   con el LTM de estilo de las 21 piezas (las 19 del corpus y las 2 de Fauré). Medir el IC con los dos por separado y combinados.
3. **Comprobar la hipótesis del lado izquierdo de la U:** ¿el IC medio de nuestras obras queda por
   debajo del corpus? ¿Tienen menos picos o una ganancia del STM más alta (más repetición)? Hacerlo
   como `calibracion-h9.md`: si la diferencia no aparece, F1 no sirve para nuestro problema.
4. **Implementar F1–F5 y F10** sobre el perfil nota a nota. Es barato, porque el perfil ya existe.
5. **Implementar los rasgos FANTASTIC (F6–F8)**, con los *m-types* y las densidades frente al corpus,
   reutilizando lo que haya en `huella.py` o `perfil_estilo.py`.
6. **El «modelo propio» (F9):** un LTM entrenado con `obras/`. Es lo más directo contra «siempre lo
   mismo».
7. **Ordenación, diversidad e informe** para 30–50 candidatos en F5 de la skill, con un texto por
   tema que diga dónde están sus picos, si son sorpresas positivas, cómo cierra y en qué percentiles
   cae.
8. **Kit de escucha de temas sueltos** con `evaluacion_ciegas.py`, y calibrar los pesos con 30–40
   valoraciones. Hasta entonces, los umbrales [P] son provisionales.
9. **No hacer:** fijar umbrales en bits sacados de artículos; usar la función como juez final; o
   optimizar contra ella sin `no_copia.py` y sin el falsificador.
