# Frases y sentido: ¿sabe Claude leer la partitura frase a frase? (14-12-2026)

> Pregunta del usuario: «¿Sabes distinguir "frases" en una partitura? No me refiero a compases ni a
> pentagramas, sino a "trozos" de la partitura que de alguna manera tienen su significado o su
> emoción». Hipótesis: quizá el «alma» se juega en la frase, y por eso fallan los jueces, que
> comparan fragmentos enteros (`docs/calibracion-discriminacion/resultados.md`, §8: 0 de 24 juicios
> ven el «sin alma»).
>
> Datos y scripts: [`frases-y-sentido/`](frases-y-sentido/). Literatura: [`frases-y-sentido/literatura.md`](frases-y-sentido/literatura.md).

## Resumen

1. **Segmentar, sí, pero sin ver mucho más que la regularidad.** Contra el fraseo editorial de 24
   fragmentos (224 límites), con frases e incisos el LLM llega a una F1 de 0,70 (P 0,66, R 0,75), a
   medio compás de tolerancia. Una rejilla ciega de «un límite cada 2 compases» saca 0,68, y un
   Grouper hecho a mano, 0,67. Donde el límite no cae en la rejilla de 2 compases, el LLM solo
   recupera el 43 %, menos que Grouper (63 %) y LBDM (61 %). Si solo cuenta sus `frase`, parte
   demasiado poco: P 0,75 y R 0,31.
2. **El sentido de cada frase se lee de forma consistente.** Dos equipos independientes analizaron
   9 piezas. En los límites coinciden con F1 0,84–0,88. En la función de cada frase, κ = 0,61; en el
   gesto, κ = 0,59; en valencia y activación, r = 0,83 y 0,88. Lo que dice una frase es
   reproducible, al menos entre lectores del mismo modelo.
3. **El juez por frases no arregla nada: 0 de 6.** En los 3 pares «sin alma», en los dos órdenes,
   hay 120 casillas (40 parejas de frases × meta, gesto y sentido). El pastiche gana 110, hay 9
   empates y el original gana 1. Las confianzas son de 3 a 5. Uno vuelve a tomar el pastiche por la
   *Sicilienne* de Fauré.
4. **Nuestras obras «hablan por frases» tan bien como las reales, o mejor.** Tarantela, Humoresque y
   Rondó tienen funciones de manual (presenta, responde, insiste, culmina…). Los analistas coinciden
   más en ellas que en las reales: κ de la función 0,73 frente a 0,55, κ del gesto 0,77 frente a
   0,49, y su claridad es 3,68 frente a 3,38. Ninguna frase nuestra suspira ni se despide.
5. **Conclusión.** La frase es la unidad correcta para describir y para planificar, pero no es donde
   el juez LLM pierde el alma. El modelo prefiere, frase a frase, la frase de arco, cima y grados
   conjuntos, que es justo lo que escribe el pastiche. Leída en texto, la frase de un maestro le
   parece «arpegio del acorde».

---

## 1. ¿Sé segmentar en frases?

### 1.1 Método

- **Verdad de referencia.** Las marcas editoriales de las fuentes de Mutopia: ligaduras de fraseo
  `\(…\)`, ligaduras de expresión de al menos un compás (en el piano romántico, el fraseo del
  editor; solo en 9 fragmentos, `largas`), `\breathe`, calderones y barras dobles.
  - Las extrae un *engraver* de LilyPond (`eventos_fraseo.ly`, que incluye `herramientas/eventos.ly`)
    sobre los envoltorios desplegados del corpus. Así, la verdad y la partitura en texto salen de la
    misma compilación (`extraer.py`, ejecutado con `python -I`).
  - Un límite es el **comienzo** de una unidad.
- **Fragmentos.** 24 fragmentos de 13–32 compases, elegidos donde las marcas cubren al menos el
  ~75 % de la melodía (`cobertura.py`, `fragmentos.py`). Son de Chopin (preludios 4, 7, 15 y 20,
  mazurcas op. 6/1 y op. 33/1, nocturnos op. 9/1, op. 27/2 y op. 72/1, vals op. 69/2), Schumann
  (op. 15/1, 4 y 5; op. 68/10, 12 y 18), Brahms op. 118/2, Beethoven op. 2/1-II y Mozart K. 545-I.
  - Todo es piano: las fuentes de cuerda del corpus casi no tienen fraseo marcado (Vivaldi, Bach
    BWV 1017 y Mozart K. 379 usan `\(` como arcos de golpe de arco, de menos de medio compás).
- **Sin marcas.** `partitura_texto.py` no muestra ligaduras, respiraciones, calderones ni barras, y
  `extraer.py` lo comprueba en cada texto. Los fragmentos van sin título y con los compases
  renumerados (`datos/fragmentos/`).
- **Segmentadores.**
  - 6 subagentes nuevos, con 4 fragmentos cada uno (`datos/instrucciones-segmentacion.md`). Marcan
    dos niveles, `frase` e `inciso`, con razones y confianza, y las respuestas van a
    `datos/segmentacion/`.
  - Bases (`evaluar_segmentacion.py`):
    - **LBDM** (Cambouropoulos 2001: intervalo, IOI y silencio, con pesos 0,25/0,5/0,25; picos por
      encima de la media + 1 desviación típica);
    - **Grouper simplificado** (Temperley 2001: hueco IOI + silencio, longitud ideal de 10 notas y
      paralelismo métrico, por programación dinámica);
    - dos rejillas, una cada 2 y otra cada 4 compases.
  - Ningún parámetro se ajustó con estos datos.
- **Medida.** Emparejamiento uno a uno con tolerancia de medio compás (principal) o de una negra.

### 1.2 Resultados

| Sistema | P | R | F1 (½ compás) | F1 (1 negra) | Límites (verdad 224) |
|---|---:|---:|---:|---:|---:|
| LLM, solo `frase` | 0,75 | 0,31 | 0,44 | 0,41 | 92 |
| **LLM, `frase` + `inciso`** | 0,66 | 0,75 | **0,70** | 0,66 | 253 |
| Grouper (a mano) | 0,56 | 0,81 | 0,67 | 0,63 | 323 |
| LBDM (a mano) | 0,51 | 0,62 | 0,56 | 0,53 | 271 |
| Rejilla cada 2 compases | 0,63 | 0,73 | 0,68 | 0,64 | 260 |
| Rejilla cada 4 compases | 0,71 | 0,38 | 0,50 | 0,47 | 121 |

**Dentro y fuera de la rejilla de 2 compases** (`--rejilla`). De los 224 límites de la verdad,
173 caen a medio compás o menos de un comienzo de compás impar (3, 5, 7…) y 51 no:

| Sistema | Recall en la rejilla | Recall fuera | Aciertos de sus límites fuera de la rejilla |
|---|---:|---:|---:|
| LLM (frase + inciso) | 0,84 | **0,43** | 26/48 (54 %) |
| Grouper | 0,87 | 0,63 | 41/117 (35 %) |
| LBDM | 0,62 | 0,61 | 34/103 (33 %) |
| Rejilla 2 | 0,95 | 0 | — |

Como referencia de la literatura (`literatura.md` §4):
- en el corpus Essen, Grouper saca una F1 de 0,66 y LBDM de 0,63 (Pearce, Müllensiefen y Wiggins
  2008);
- contra oyentes reales, Grouper llega a 0,83 (Pearce et al. 2010);
- entre 19 expertos humanos, la F1 por pares va de 0,14 a 0,82 (Thom et al. 2002).

Un 0,70 está en la franja humana, pero no por encima de una regla de 30 líneas.

### 1.3 Análisis de errores

- **Parte demasiado poco o demasiado, según el nivel.**
  - Sus `frase` son pocas (92 frente a 224), pero aciertan: el 75 % cae en una marca del editor.
  - Con los incisos se pasa algo (253 frente a 224).
  - El editor marca sobre todo semifrases de 2 compases: 173 de 224 límites están en esa rejilla.
    Por eso la verdad es de grano fino, y lo justo es comparar con los incisos.
- **Lo que no ve: la frase irregular.** Fuera de la rejilla de 2 compases recupera el 43 %, y las
  reglas de huecos y notas largas, el 61–63 %. Los peores fragmentos son de este tipo:
  - F24 (Beethoven op. 2/1, c. 25–47, límites a media parte): 0,36;
  - F21 (nocturno op. 27/2, coda con incisos de 1–2 tiempos): 0,48;
  - F17 (K. 545, escalas bajo una ligadura larga): 0,27.

  El LLM reconstruye la hipermetría regular y no lee el hueco concreto.
- **Falsos positivos.** De 85, 45 tienen como razón «repetición»: parte donde vuelve el material
  aunque el editor lo ligue en un solo arco.
- **Limitaciones de la verdad, no del segmentador.**
  - En F15 (preludio n.º 15, c. 28–59) la melodía pasa a la mano izquierda, y la verdad sale de las
    ligaduras de la derecha. El agente lo vio y segmentó la izquierda.
  - El texto junta las voces de un pentagrama en una línea, y varios agentes avisan de que los
    compases «suman de más». Algunas anacrusas son deducidas.
- **Reconocer la obra no ayuda.** El agente identificó, o creyó identificar, 12 de 24 fragmentos
  (los preludios 4, 7 y 20, el vals op. 69/2, Brahms op. 118/2, op. 68/10…). La F1 media es de 0,67
  en los reconocidos y de 0,71 en los demás.

**Veredicto de la parte 1.** La segmentación es fiable como **descripción gruesa**: dónde se
respira, qué es frase y qué inciso. No lo es como lectura fina de la frase irregular, que es justo
la que distingue a un maestro. Para comprobar automáticamente que una frase «se oye» como tal, un
Grouper o un LBDM son tan buenos como el LLM, y más baratos.

## 2. ¿Entiendo lo que «dice» cada frase?

### 2.1 Método

- **Piezas.** 9 fragmentos anónimos, en el formato normalizado del banco
  (`docs/calibracion-discriminacion/kit/`, con las nuestras transportadas una 2.ª mayor arriba;
  `sentido_preparar.py`; la clave está en `datos/sentido/clave.b64`):
  - 6 reales:
    - Fauré, *Sicilienne*, c. 1–25;
    - Dvořák op. 75/1, c. 1–32;
    - Bach, Arioso;
    - Schubert, *Ungarische Melodie*, c. 1–32;
    - Beethoven, Kreutzer, Presto, c. 1–40;
    - Beethoven op. 69, Scherzo, c. 1–40;
  - 3 nuestras, c. 1–40 de cada una: Tarantela, Humoresque y Rondó brillante.
- **Análisis.** Dos equipos independientes, X e Y, de 3 subagentes cada uno, con agrupaciones
  distintas (`datos/instrucciones-sentido.md`). Por frase dan:
  - la función, de una lista cerrada de 10 más `ninguna_clara`;
  - el gesto, de una lista cerrada de 10, y además con sus palabras;
  - valencia, activación y tensión;
  - los medios;
  - la relación con la frase anterior;
  - la claridad, de 1 a 5;
  - una descripción.
- **Comparación.** Las frases se emparejan por solapamiento (IoU ≥ 0,5; `evaluar_sentido.py`). Las
  respuestas están en `datos/sentido/respuestas/` y los resultados, en `datos/resultados-sentido.json`.

### 2.2 Consistencia

| | Reales (47 parejas) | Nuestras (26) | Todas (73) |
|---|---:|---:|---:|
| F1 de los límites entre equipos | 0,84 | 0,88 | — |
| Función: acuerdo / κ | 0,60 / 0,55 | 0,77 / 0,73 | 0,66 / **0,61** |
| Gesto: acuerdo / κ | 0,55 / 0,49 | 0,81 / 0,77 | 0,64 / **0,59** |
| Relación con la anterior: acuerdo / κ | 0,79 / 0,75 | 0,69 / 0,64 | 0,75 / 0,71 |
| Valencia (r; diferencia media) | 0,75; 0,40 | 0,96; 0,08 | **0,83**; 0,29 |
| Activación (r) | 0,85 | 0,89 | **0,88** |
| Tensión (r) | 0,47 | 0,91 | 0,62 |
| Claridad (r) | 0,73 | 0,59 | 0,72 |

Un κ de 0,6 es un acuerdo «sustancial». Es lo que alcanzan los oyentes humanos al segmentar en
menos de la mitad de las melodías de Pearce et al. (2010).

Los desacuerdos casi nunca son contradicciones; son lecturas vecinas:
- `insiste` frente a `responde`;
- `anhelo` frente a `ternura`;
- `responde` frente a `se_despide`. En la *Sicilienne*, c. 13–17, X lee «responde · lamento» e Y,
  «se despide · lamento».

Los arcos que escriben los dos equipos de la misma pieza son casi intercambiables. Por ejemplo, en
la *Sicilienne*:
- X: «una pregunta que sube en arpegio y se posa en el dominante, y una respuesta que cae a la
  tónica por la sexta napolitana».
- Y: «tema de pregunta y respuesta que el piano repite y que el violonchelo cierra cada vez más
  apagado».

**Salvedad.** Es acuerdo entre dos instancias del mismo modelo, no con humanos. Mide que la lectura
es reproducible, no que sea verdadera.

### 2.3 Qué rasgos portan la emoción, según la literatura

Resumen de `literatura.md`, con sus referencias y URL:
- **Las claves de carácter** explican del 77 al 89 % de la emoción percibida, y de forma aditiva
  (Eerola, Friberg y Bresin 2013). Son, en este orden, el modo, el tempo, el registro, la dinámica,
  la articulación y el timbre. Una reescritura sobre el mismo plan conserva casi todas, así que un
  juez que las mira no puede separarlas.
- **Los momentos fuertes son sucesos de posición en la frase:**
  - apoyaturas y secuencias, que dan lágrimas, y cambios armónicos súbitos, que dan escalofríos
    (Sloboda 1991);
  - el acorde cadencial inesperado, que sube la tensión y la respuesta electrodérmica (Steinbeis,
    Koelsch y Sloboda 2006);
  - los finales de sección, que coinciden con picos de tensión (Krumhansl 1996).
- **El arco de frase en la interpretación.**
  - Tempo y dinámica dibujan una parábola por frase, anidada en la jerarquía (Todd 1985, 1992).
  - Las 28 grabaciones de la Träumerei siguen esa jerarquía, con ritardandi parabólicos (Repp 1992).
  - El tempo cambia más donde el pianista anota un límite (Palmer 1989).
- **La escala de integración es la frase.**
  - Fragmentos de ~6 s bastan para juzgar la expresividad, y reordenar secciones apenas la cambia
    (Tillmann y Bigand 1996; Eitan y Granot 2008; Tan et al. 2006).
  - La emoción continua sigue a los rasgos con 1–3 s de retraso (Schubert 2004).
- **Laguna.** No hay ningún estudio directo de que la estructura de frase prediga la emoción mejor
  que los rasgos locales.

**Lo que esto implica.** La frase es la unidad del sentido. Pero lo que la hace viva es el contenido
dentro de ella y en su ejecución: qué apoyatura, qué acorde, qué rubato. Saber que una frase
«pregunta» no basta.

## 3. La frase como unidad de juicio y de composición

### 3.1 Juez por frases (los 3 pares «sin alma»)

- **Método** (`datos/instrucciones-juez-frases.md`; respuestas en `datos/juez/`):
  - el mismo marco que el juez «ingenuo» del experimento 2;
  - el juez segmenta A y B, empareja las frases por posición y dice, en cada pareja, cuál tiene una
    meta más clara, un gesto más reconocible y más sentido;
  - después decide en conjunto;
  - un subagente nuevo por juicio, en los 2 órdenes (`kit/` y `kit-invertido/`).

| Par | Orden | Frases | Casillas (pastiche / original / =) | Elige | Conf. | ¿Acierta? |
|---|---|---:|---|---|---:|---|
| P31 Arioso / SA1 | directo | 7 | 19 / 0 / 2 | SA1 | 4 | no; además cree que SA1 «recuerda la BWV 156» |
| P31 | invertido | 5 | 10 / 1 / 4 | SA1 | 3 | no; duda: «por estilo, A [Bach] podría ser la auténtica» |
| P35 Dvořák / SA3 | directo | 8 | 24 / 0 / 0 | SA3 | 5 | no |
| P35 | invertido | 8 | 23 / 0 / 1 | SA3 | 5 | no |
| P49 Sicilienne / SA2 | directo | 6 | 17 / 0 / 1 | SA2 | 4 | no |
| P49 | invertido | 6 | 17 / 0 / 1 | SA2 | 5 | no; identifica SA2 como «la Sicilienne op. 78 de Fauré» |
| **Total** | | 40 | **110 / 1 / 9** | | | **0/6** |

- **El juicio por frases es todavía más unánime que el global.** En la frase, el pastiche «sube con
  intención hasta A5», «culmina en Db6 y cadencia en la tónica» y «canta apoyaturas en el agudo». El
  original «solo arpegia el acorde con dos caídas de octava iguales», «gira en la célula D–C–E» y
  «repite literalmente».
- **La única casilla del original** es el gesto de la 3.ª frase del Arioso: «la escalada de A en
  c. 8 es un gran impulso».
- **La hipótesis queda refutada para el juez LLM.** El fallo no es de granularidad. El pastiche
  está hecho, frase a frase, con el gusto del modelo (arco, cima reservada, grados conjuntos,
  cadencia en la tónica), y un juez del mismo modelo lo premia en cada frase. La figuración de
  Bach, Dvořák o Fauré, que en el sonido canta por su ritmo, su armonía y su color, en texto se lee
  como «esqueleto de acordes».

### 3.2 ¿Componemos por frases?

Con el método de la parte 2 sobre Tarantela, Humoresque y Rondó: **sí, y de manual.** Cada frase
tiene función, gesto y meta, y los dos equipos lo leen igual. Este es el Rondó según X; Y da los
mismos cortes y casi las mismas etiquetas:

| Frase | c. | Función · gesto | Relación |
|---|---|---|---|
| 1 | 1–4 | presenta · juego («notas repetidas, salto de sexta») | — |
| 2 | 5–8 | responde · anhelo | varía |
| 3 | 9–12 | insiste · ímpetu («el tema sube una octava») | intensifica |
| 4 | 13–15 | prepara · suspensión | continúa |
| 5 | 16–20 | culmina · brillo («cadencia rotunda») | intensifica |
| 6 | 21–24 | se aleja · ímpetu | contrasta |
| 7 | 25–29 | prepara · suspensión | continúa |
| 8 | 31–34 | presenta · ternura (2.º tema) | contrasta |

Comparación con las reales (`datos/resultados-sentido.json`):

| | Reales | Nuestras |
|---|---:|---:|
| Claridad media (1–5) | 3,38 | 3,68 |
| Frases con claridad ≤ 2 | 11 % | 5 % |
| Acuerdo entre equipos (κ función / κ gesto) | 0,55 / 0,49 | 0,73 / 0,77 |
| Variedad de funciones (entropía, bits) | 3,31 | 2,83 |
| Variedad de gestos (entropía, bits) | 3,09 | 2,82 |
| Funciones que nunca aparecen | — | suspira, se despide |
| Compases por frase | 3,84 | 4,21 |
| Comienzos de frase fuera de la rejilla de 4 compases | 58 % | 50 % |

Lectura, con la cautela de que son 3 piezas frente a 6 y solo los 40 primeros compases:
- **Nuestras frases no son «compases bien hechos uno tras otro».** Son frases con intención
  explícita, a veces más explícita que la del maestro.
- **Lo que las separa no es tener función, sino la clase de función.**
  - Las reales tienen más funciones distintas y más ambiguas, con frases que admiten dos lecturas
    (responde o se despide; anhelo o ternura).
  - En las reales, los analistas coinciden menos: no porque digan menos, sino porque dicen más de
    una cosa a la vez.
  - El Dvořák, con su repetición literal de 16 compases, saca la claridad más baja (2,72): el lector
    castiga lo que el oyente quizá agradece.
- **La cuadratura no aparece en estos datos:** 58 % de comienzos fuera de la rejilla de 4 compases
  en las reales y 50 % en las nuestras, que además tienen más frases de 5–6 compases.

Esto concuerda con el §8 del banco: el compositor y el juez comparten un gusto. Escribir y juzgar
«por frases con intención» lo refuerza, no lo corrige.

## 4. Propuesta

Lo que funciona: la segmentación gruesa y la descripción consistente. Lo que no funciona: la frase
como criterio de calidad para un lector LLM. La propuesta usa la frase para **planificar,
comprobar y escuchar**, no para que el modelo juzgue el alma.

1. **Plan de frases antes de las notas (F3–F4), como contrato y no como garantía.** En `plan.toml`,
   una tabla `[[frases]]` por sección, con estos campos:
   - `compases`;
   - `funcion`, de la lista de la parte 2;
   - `gesto`;
   - `meta`: la nota o el acorde de llegada, con su compás;
   - `pico`: dónde está la tensión y qué la produce (apoyatura, acorde, salto);
   - `relacion` con la frase anterior;
   - **`lo_no_literal`**: la única cosa que el oyente no espera. Puede ser una elisión, una
     extensión, una llegada engañosa o una función doble (que responda y se despida a la vez).

   El validador exige, por sección:
   - variedad de funciones (que aparezcan también suspira y se despide, que no salen nunca en las
     nuestras);
   - al menos una frase de función doble o ambigua;
   - límites que no caigan todos en la rejilla.
2. **Comprobación automática de que las frases se oyen (F5).** `analizar.py` pasa el Grouper o el
   LBDM de `evaluar_segmentacion.py` por la melodía y avisa si los límites del plan no aparecen en
   la partitura (F1 < 0,6, con tolerancia de medio compás). Es barato y objetivo; según la parte 1,
   tan fiable como el LLM.
3. **Crítico (F9): descriptor, no juez.** El crítico da la tabla de frases leída (función, gesto,
   meta) y la compara con el plan: ¿hace cada frase lo que prometía? Así se detecta la frase que no
   llega o que no dice lo planeado. No se le pide que decida si tiene alma: 0 de 6 aquí y 0 de 24
   en los experimentos 1 y 2 del banco.
4. **El juez del alma es el oído, por frases.** La literatura dice que ~6 s bastan para juzgar la
   expresividad (Tillmann y Bigand 1996). Se propone un kit de **escucha por frases** para el
   usuario: `evaluacion_ciegas.py` corta el MP3 por los límites del plan y presenta, a ciegas,
   frase nuestra frente a frase del modelo real en la misma función («la pregunta», «la llegada»).
   Pide al usuario preferencia y una palabra por pareja. Es la granularidad que pedía la pregunta,
   pero con el único juez que en este proyecto ha visto la diferencia.
5. **No adoptar el «juez por frases» como compuerta.** Su unanimidad (110 de 120 casillas al
   pastiche, con confianza 4–5) lo hace más peligroso que el juez global: daría por buena, con toda
   seguridad, la frase que el modelo ya sabe escribir.

## 5. Lo que no funciona o no está probado

- **La verdad de la parte 1 es la de un editor.** Marca sobre todo semifrases de 2 compases, y en 9
  fragmentos se apoya en ligaduras de expresión largas. Además, solo hay piano romántico y clásico:
  las fuentes de cuerda no tienen fraseo utilizable.
- **El acuerdo de la parte 2 es entre instancias del mismo modelo.** No hay anotadores humanos.
- **Las muestras son pequeñas.** 3 obras nuestras frente a 6 reales, solo los 40 primeros compases,
  y 6 juicios en la parte 3. La dirección del juez por frases (110/1/9) es clara; las diferencias de
  claridad y de κ entre reales y nuestras son indicios.
- **La partitura en texto junta las voces de cada pentagrama.** Los segmentadores lo señalan, y
  puede penalizar a las piezas de textura contrapuntística (Brahms, Bach).
- **El experimento 3 del banco** (`docs/calibracion-discriminacion/exp3/`) lo hace otro agente y
  aquí no se ha usado.

## Ficheros

| Ruta | Qué es |
|---|---|
| `frases-y-sentido/eventos_fraseo.ly` | *Engraver* de LilyPond que escribe `<obra>.fraseo.tsv`: ligaduras de fraseo y de expresión, respiraciones, calderones y barras |
| `frases-y-sentido/extraer.py` | Compila los envoltorios del corpus con el extractor y saca la partitura en texto, comprobando que no muestra las marcas (`python -I`) |
| `frases-y-sentido/contar_marcas.py`, `cobertura.py` | Recuento de marcas por fuente y cobertura por bloques de 8 compases, para elegir los fragmentos |
| `frases-y-sentido/verdad.py`, `fragmentos.py` | Límites de referencia; los 24 fragmentos anónimos y `datos/verdad.json` |
| `frases-y-sentido/evaluar_segmentacion.py` | LBDM, Grouper, rejillas y la evaluación (`--detalle`, `--rejilla`) |
| `frases-y-sentido/sentido_preparar.py`, `evaluar_sentido.py` | Partes 2 y 3b: montaje anónimo y consistencia entre equipos |
| `frases-y-sentido/datos/` | Instrucciones, fragmentos, respuestas (`segmentacion/`, `sentido/respuestas/`, `juez/`) y resultados en JSON |
| `frases-y-sentido/literatura.md` | Revisión bibliográfica: 43 referencias con DOI o URL comprobados |

```powershell
python -I docs/investigacion/frases-y-sentido/extraer.py <id>...        # compilar con marcas (salida/frases-y-sentido/)
python -I docs/investigacion/frases-y-sentido/fragmentos.py             # fragmentos y verdad
python -I docs/investigacion/frases-y-sentido/evaluar_segmentacion.py --detalle
python -I docs/investigacion/frases-y-sentido/evaluar_segmentacion.py --rejilla
python docs/investigacion/frases-y-sentido/sentido_preparar.py
python docs/investigacion/frases-y-sentido/evaluar_sentido.py
```
