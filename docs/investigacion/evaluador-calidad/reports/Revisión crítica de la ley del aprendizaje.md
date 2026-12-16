# Revisión crítica de la «ley del aprendizaje jerárquico»

*16-12-2026. Revisa el informe [Teorías matemáticas de la belleza musical](Teor%C3%ADas%20matem%C3%A1ticas%20de%20la%20belleza%20musical.md). Esta vez se leyeron completos los artículos clave y se comprobó la matemática con cálculos propios. Las notas de lectura y los scripts están en `research_notes/Lectura crítica de la ley del aprendizaje/`.*

## Veredicto en una línea

**La ley, tal como se formuló, es falsa en su matemática y débil en su apoyo empírico.** Sobrevive una pieza (la sorpresa que se cobra después, medida como PIR con un oyente ya entrenado), y el conjunto deja una lección de segundo nivel más útil que la ley: el agrado medido en experimentos lo dominan la previsibilidad y la familiaridad, y lo que tiene la partitura explica a lo sumo un 0,3–12 % del agrado.

## 1. La matemática: la cifra central premia el azar

La ley medía la calidad por A, la suma de las sorpresas bayesianas sobre los parámetros del modelo del oyente. El informe afirmaba que A vale cero en la repetición y en el azar y tiene un máximo en medio. **No es así.** Lo comprobaron, por separado, un cálculo mío y una derivación independiente.

**Cálculo propio** (`sintetico.py`). Aprendiz de bigramas con prior de Dirichlet, 12 símbolos y 400 notas:

| Secuencia | A (nats) | η |
|---|---|---|
| Repetición literal | 13,2 | 0,053 |
| Motivo con un 5 % de variación | 37,4 | 0,097 |
| Motivo con un 30 % de variación | 89,1 | 0,122 |
| Markov, 2 sucesores posibles | 31,9 | 0,076 |
| Markov, 4 sucesores | 67,4 | 0,095 |
| **Azar uniforme (12 sucesores)** | **142,6** | **0,135** |

**Por qué.** Un oyente que no conoce los parámetros también «aprende» que todo es igual de probable. Cada contexto aporta en esperanza unos ((k₊−1)/2)·ln n nats, donde k₊ es el número de sucesores posibles. Así que A crece con el desorden: en el azar uniforme, A ≈ 66·ln N, con una pendiente medida de 65,9 frente a la teórica de 66 (`abdallah_bialek.md`). El rendimiento η no arregla nada: tiende a 0 en todas las fuentes, y con otro prior su máximo es la repetición literal.

**El error de fondo.** El informe confundió dos cosas que se llaman igual:

- la información predictiva del **proceso** con los parámetros conocidos, que vale cero en el azar;
- la del **aprendiz** que no los conoce, que es máxima en el azar.

La identidad que lo aclara es esta: la PIR del aprendiz es igual a la sorpresa bayesiana esperada más la PIR con los parámetros conocidos. **A es justo lo que hay que restar para que la medida valga cero en el azar**, no lo que hay que sumar.

**Lo que sí vale cero en los dos extremos es la PIR de Abdallah con los parámetros conocidos** (`pir.py`, cadenas de Markov exactas):

| Sucesores posibles | 1 | 2 | 3 | 4 | 6 | 8 | 12 (azar) |
|---|---|---|---|---|---|---|---|
| PIR exacta | 0 | 0,58 | 0,75 | **0,82** | 0,60 | 0,39 | **0** |
| PIR estimada con 400 notas | 0 | 0,57 | 0,78 | 0,88 | 0,92 | 1,09 | **1,19** |

La forma de U existe en teoría. **Pero estimada con la estadística de una obra corta, desaparece**: el sesgo de muestra le da al azar 1,19 cuando el valor real es 0. A escala de frase o de sección, con 20–50 sucesos, es peor todavía. Solo se puede medir con un oyente fijo, entrenado de antemano con el corpus, que juzgue la obra sin reestimarse con ella.

## 2. Los pilares empíricos, leídos a fondo

| Pilar citado | Lo que dice el texto completo |
|---|---|
| **Gold 2019, Cheung 2019** («la sorpresa en contexto seguro gusta») | El efecto más repetido es que **más sorpresa da menos agrado** (Gold 2019 y 2023, Cheung 2019 y 2024, Mas-Herrero 2025, Kathios 2024). La U de la sorpresa es casi toda pendiente: el término cuadrático añade un punto de R² (del 25,3 al 26,3 %) y no se replica en 2023. La interacción entre sorpresa e incertidumbre no es significativa en Gold 2019 (p = 0,06). En Cheung depende de extrapolar a ±4 DT, y en 2025 se invierte, aunque las dos direcciones se leen como «aprendizaje». **Nadie midió el aprendizaje.** |
| **Brielmann y Dayan 2022** («valor = recompensa + aprendizaje») | Su «aprendizaje» es una regla delta, no bayesiana, y **premia acercarse al ideal propio: es tipicidad**. Sumado sobre una obra, se reduce a estado final menos estado inicial. Hay una sola prueba (59 personas, imágenes de perros): el término de aprendizaje es significativo en 9 de las 59. |
| **Van de Cruys** («placer = velocidad a la que baja el error») | Su única prueba directa es nula (F = 0,07, p = 0,79). |
| **Schmidhuber** | Llama «ingenua» a la sorpresa bayesiana. En 2026 la separa del progreso de compresión (arXiv 2605.14831, que no trata de música ni de personas). Nunca se ha probado con humanos. |
| **PIR y Melody Triangle** | El piloto (6 personas) no halla preferencia por la PIR alta. En la app, con 173 «me gusta», se prefiere la mitad predecible. |
| **U invertida** («50 de 57 estudios») | Cuenta como «compatible» cualquier curva que solo suba o solo baje. **La U completa aparece en 15.** Con obras reales y analizando a cada oyente, es débil o desaparece: la complejidad en U explica R² = 0,003 del agrado. |
| **Peso de la gran escala** | Reordenar las secciones **casi nunca cambia el agrado**, aunque sí la coherencia que se percibe. El regreso tonal abstracto no se oye más allá de unos 11–20 s; lo que se reconoce de lejos es una superficie que vuelve. La unidad percibida sale de la previsibilidad, no de la repetición temática (Hall y Pearce 2025: r = −0,61 y −0,78 frente a −0,03). Y en Chen-Plotkin et al. 2025, **Mozart es el que antes pierde la memoria entre notas**. |
| **Familiaridad** | El agrado sube de forma monótona con la escucha repetida, sea cual sea la complejidad. El mejor predictor es haber oído música parecida (β = 0,55, frente a 0,23 de la complejidad). La misma grabación cambia de valoración según la etiqueta del intérprete. |

## 3. Qué cae y qué se sostiene

**Cae:**

- A como medida de calidad;
- η;
- el peso creciente de los niveles altos para predecir el agrado;
- la memoria lenta como firma del maestro, porque Mozart la contradice;
- la predicción de que la ley prefiera el original en las 18 revisiones. Sin una ley válida, esa predicción no se sostiene.

**Se sostiene, con menos ambición:**

1. **La PIR con un oyente fijo entrenado** (el «cobro» de la sorpresa). Es la única cantidad del informe que vale cero en los dos extremos. No tiene apoyo de oyentes, y es una candidata para predecir **coherencia**, no agrado.
2. **El peso de la frase** está bien fundado. El de la sección debería ser moderado y referido a la coherencia. El cierre tonal global no debería pesar casi nada.
3. **El regreso de una superficie reconocible** sí se oye a distancia. Respalda la regla del método 2 de repetir en bloque con un cambio colocado.

## 4. La lección de segundo nivel

Lo que mide la ciencia como «agrado» es casi todo **previsibilidad y familiaridad**: crece con lo esperado, con lo oído antes y con lo parecido a lo conocido. Eso explica tres cosas del proyecto que parecían inconexas:

- **por qué el juez Claude prefiere la «mejora» de Claude sobre Brahms** (14 de 18): la revisión es más fluida y más previsible, y un medidor de agrado ingenuo debería preferirla;
- **por qué nadie predice el par célebre frente a olvidada leyendo la partitura** (10 de 18 y 6 de 18): la fama no está en la partitura;
- **por qué la unidad percibida favorecería al compositor menor**, que es más previsible.

Por tanto, **lo que distingue al maestro no es que guste más en una primera escucha a ciegas**: con los datos publicados, eso apenas se puede leer en la partitura. Si se puede leer algo, es otra cosa:

- coherencia;
- ausencia de defectos;
- una sorpresa que se cobra;
- un regreso reconocible.

Y debe medirse frente a obras reales del mismo carácter.

**Consecuencias para el evaluador:**

- **Comparar versiones:** medir coherencia, defectos y PIR con un oyente fijo. No pedir «cuál gusta más», porque esa pregunta premia lo fluido y lo previsible, que es el sesgo que ya vimos en el juez Claude.
- **Calidad frente a obras reales:** mantener la escala frente a maestros del mismo carácter con jueces de otra familia. Aceptar que el «engancha y gustaría» tiene un techo bajo en la partitura (0,3–12 %), porque el resto es familiaridad, interpretación y fama.

## 5. Siguiente prueba, pequeña y falsable

1. **Un oyente fijo:** un modelo de n-gramas con varios puntos de vista y suavizado, entrenado con el corpus del carácter y dejando fuera a los compositores de prueba.
2. **PIR puntual de cada obra bajo ese oyente,** calibrada antes con secuencias sintéticas: tiene que salir cero en el azar y en el bucle literal, también con obras de 400 notas.
3. **Contrastes con la procedencia fija y un signo fijado de antemano:** las 18 revisiones (original frente a revisada), el banco FLIP/STAY, y maestro frente a compositor menor con compositores apartados.
4. **Si no supera el azar en las 18 revisiones** (hace falta al menos 13 de 18), se abandona.

## Erratas del informe anterior

- La ley y sus predicciones (§«La banda sería la sombra de un máximo») quedan refutadas como se formularon; ver §1 de este documento.
- «La música clásica decae exponencialmente entre 1 y 10 notas»: Chen-Plotkin et al. solo ajustaron esa forma, sin corregir el sesgo del estimador ni comparar con sustitutos.
- «50 de 57 estudios compatibles con la U»: la U completa aparece en 15.
- La interacción de sorpresa e incertidumbre (Gold 2019) no es significativa (p = 0,06), y su dirección se invierte en Mas-Herrero 2025.
