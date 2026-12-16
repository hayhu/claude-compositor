# Resultados del banco de discriminación (14-12-2026)

Cómo se montó: [README.md](README.md). Cifras: `python docs/calibracion-discriminacion/evaluar.py`.
En el experimento 1 hay 73 respuestas de jueces (38 libres, 28 con rúbrica global y 8 libres con el
orden invertido), sobre 38 pares válidos. El experimento 2 (sección 8) añade 150 más. P24 está anulado y P50 (Rieding I frente al Rondó) no tiene
respuesta correcta.

## 1. Precisión por tipo

| Tipo | Libre | Libre, sin reconocidas | Rúbrica global | Invertido | Confianza media (libre) |
|---|---:|---:|---:|---:|---:|
| **Lesión** (original frente a degradación) | **12/12 (100 %)** | **10/10** | 4/5 | — | 3,8 |
| **Sin alma** (maestra frente a pastiche del plan) | **0/3** | 0/3 | 0/3 | — | **4,0** |
| **Maestra frente a nuestra** | 2/4 | **0/2** | 1/4 (0/3 sin reconocidas) | — | 3,25 |
| Maestra frente a menor (Rieding) | 2/2 | 1/1 | — | — | 3,5 |
| **Revisión** (antes / después) | **3/8 (38 %)** | 3/8 | 2/8 | 3/8 | 3,0 |
| **Veredicto del usuario** | **5/8 (62 %)** | 5/8 | 2/8 | — | 3,0 |
| — sin el par que depende del sonido o del tempo | 4/7 | | 1/7 | | |
| **Total** | 24/37 (65 %) | 19/32 (59 %) | 9/28 (32 %) | 3/8 | |

**Por degradación** (juez libre; todas acertadas): sin retorno 2/2 (en la Sicilienne, con
reconocimiento), orden roto 1/1, sin cima 2/2, plan tonal roto 2/2 (en la Sicilienne, con
reconocimiento), repetición 1/1, oom-pah 2/2 y control local 2/2. La rúbrica global falló una, el
oom-pah de Dvořák (P59). Ahí el original repite literalmente c. 1–16 en c. 17–32, y el juez premió
que la versión dañada «al menos varía la repetición». Es un efecto secundario de la lesión, no
ceguera.

**Calibración de la confianza** (libre): confianza 2: 1/4 (25 %); confianza 3: 9/14 (64 %);
confianza 4: 14/19 (74 %). Una confianza ≤ 2 avisa de error, pero no hay que tomarla como «elige la
otra». La confianza 4 no protege fuera de las lesiones: los tres fallos «sin alma» y dos de las
revisiones van con confianza 4. Dentro de cada tipo, la confianza no separa aciertos de fallos.

**Estabilidad ante el orden** (pares de revisión, libre frente a invertido): **4/8 iguales**. En
la mitad de las revisiones, el veredicto cambia al cambiar A por B. En las cuatro que se mantienen
(P16, P27, P40, P48), los tres jueces (libre, global e invertido) dicen lo mismo, y en tres de ellas
eligen la versión **anterior**.

**Rúbrica global frente a juez libre:** coinciden en 13 de 20 pares. La rúbrica es peor en todos los
tipos (32 % frente a 65 %), sobre todo en los veredictos (2/8 frente a 5/8). Puntuar «forma, retorno,
clímax y economía» empuja al juez hacia lo que cumple las reglas, y no hacia lo mejor.

## 2. Dónde el «oído lector» es fiable

1. **Detecta daño global en una pieza dada.** Si las dos versiones comparten el material y una
   tiene un defecto global de un solo tipo, acierta siempre (10/10 sin reconocer la obra), con
   confianza 3–4 y nombrando el defecto exacto y sus compases. Ve el retorno que falta o sobra
   (P29, P85), el orden roto (P94), la cima rebajada (P54, P76), el trío en una tonalidad a un
   tritono (P36, P65), la repetición literal (P34), el piano en oom-pah (P59, P64) y las notas
   cambiadas (P42, P92). Además localiza bien la diferencia («solo difieren los c. 17–32»).
2. **Separa la línea base de lo hecho con la skill** y la pieza que el usuario prefirió en H6:
   En vela por encima de Primera luz y de El camino alto (P41, P47), y Vivaldi por encima de
   nuestro Largo v3.1 (P56). Son pares con diferencias de oficio grandes.
3. **Maestra frente a menor:** Dvořák op. 75/4 por encima de Rieding II, sin reconocerlo (P10).

## 3. Dónde está sordo

1. **No distingue una obra maestra de un pastiche competente hecho con nuestras reglas** (sin alma
   0/6 con los dos jueces, confianza 4). Prefirió SA1 al Arioso de Bach, SA2 a la Sicilienne de
   Fauré y SA3 al Dvořák op. 75/1. Las razones que da son las de nuestra rúbrica: «cima reservada»,
   «retorno variado e intensificado», «el original repite literalmente 16 compases», «melodía de
   arpegio». Los maestros rompen esas reglas a propósito y el pastiche las cumple.
2. **Prefiere nuestras obras a las maestras cuando no las reconoce** (0/2 libre, 0/3 global).
   Prefirió la Humoresque al Scherzo de la op. 69 (P12) y En vela al op. 75/1 de Dvořák (P97, la
   rúbrica con confianza 5). Las dos veces que acertó, había reconocido la obra (Kreutzer, Fauré).
   **El crítico mide cumplimiento de la rúbrica, no calidad.** Es circular: el compositor escribe
   con las mismas reglas que el crítico premia.
3. **No sabe si una revisión mejora la obra** (3/8 y estable solo la mitad de las veces). Cuando es
   estable, prefiere la versión anterior: Largo v4 > v5 (3/3), v3.1 > v6 (3/3), Romanza v4 > v7
   (3/3). Ojo: esas revisiones se hicieron para el falsificador de estilo, no para la música. Su
   «verdad» es débil, y el usuario puntuó v3.1 y v6 con un 3 las dos.
4. **Veredictos del usuario en los que falla:**
   - Largo v6 frente a Dvořák op. 75/4 (P22): el usuario prefirió el nuestro y el juez, el de
     Dvořák. Es defendible: el juez elige la obra real.
   - lb02 frente a lb01 (P70): el usuario prefirió la canción breve. El juez premió la forma
     «correcta» de lb01, con confianza 2 (la rúbrica, 4).
   - Tarantela frente a Humoresque (P86): el juez premió la «economía» de la Humoresque y castigó
     la bordadura insistente de la Tarantela. Al usuario le gustó más la Tarantela.

   Las tres veces, el juez penaliza lo que al oyente le gusta (lo cantable, lo insistente, lo
   simple) y premia el desarrollo «de manual». Es la misma señal que dio H6.
5. **La rúbrica global empeora todo lo anterior** (32 %). No conviene usarla como juez.

## 4. Fallos, uno a uno (juez libre)

| Par | Elige | Por qué falla |
|---|---|---|
| P12 op. 69 / Humoresque | Humoresque (3) | ve «una célula que se desarrolla y vuelve cambiada» en la Humoresque y un Scherzo de repeticiones; no reconoce a Beethoven |
| P97 Dvořák op. 75/1 / En vela | En vela (2) | castiga en Dvořák el periodo repetido 4 veces y el piano de una sola fórmula; ve la armonía fina de Dvořák (mixtura, 6.ª aumentada), pero «llega tarde» |
| P31 S-arioso | SA1 (4) | el Arioso (arr. Franko) le parece «figuración de arpegio y escala»; SA1 tiene «cima reservada y retorno audible» |
| P35 S-dvorak | SA3 (4) | «A repite literalmente sus 16 compases sin clímax»: la repetición escrita del original |
| P49 S-sicilienne | SA2 (4) | en c. 1–25 la Sicilienne «gira sobre la misma célula cuatro veces, sin cima»; SA2 tiene el eco en pp |
| P16 Romanza v4 / v7 | v4 (3) | prefiere el clímax de dominante con apoyatura de v4; estable en los 3 jueces |
| P40 Largo v3.1 / v6 | v3.1 (3) | «v6 gasta la cima (E5) en el c. 4; v3.1 reserva C5 y la napolitana para el c. 13»; estable en los 3 |
| P48 Largo v4 / v5 | v4 (4) | «los arpegios de v5 en c. 8–9 rompen el grupeto»; estable en los 3 |
| P51 Arioso v1 / final | v1 (2) | duda (confianza 2); el global y el invertido aciertan |
| P89 Romanza v9 / v10 | v9 (3) | difieren en el bajo y un compás; el invertido acierta, el global no: es ruido |
| P22, P70, P86 | — | ver la sección 3.4 |

Lo que el juez cuenta sin equivocarse son **los hechos de la partitura**: qué compases difieren,
dónde está la cima, qué se repite y qué no vuelve. Lo que falla es **el valor** que les da.

## 5. Cómo usarlo como juez interno

**Como detector de defectos globales, sí. Como juez de calidad entre obras distintas o entre
reescrituras, no.**

- **Comprobación de lesión (fiable):** antes de entregar una versión, hacer sus propias lesiones con
  `degradar.py` (sin retorno, orden roto, sin cima, plan tonal roto, oom-pah) y comprobar que el
  juez prefiere la obra a cada una. Si una lesión no empeora la obra a sus ojos, ese aspecto no
  funciona. Por ejemplo, si la obra «sin cima» gana o empata, la cima no está haciendo nada. Esto
  usa la única capacidad probada (10/10).
- **Elegir entre 3 planes o particellas:** solo para **descartar** el que tenga un defecto global
  nombrado (retorno que no vuelve, clímax gastado, plan tonal sin preparar). No sirve para quedarse
  con «el mejor». El torneo premiaría al más obediente a la rúbrica (sin alma 0/6), y el usuario ha
  preferido tres veces lo que el juez castiga.
- **No usar la rúbrica de cuatro criterios** como juez (32 %).
- **La confianza ≤ 2 cuenta como «no sabe».**

## 6. Compuerta de revisión propuesta

Una revisión (versión nueva N frente a la anterior V) pasa por cuatro pasos:

1. **Diff acotado.** La revisión debe atacar uno o dos defectos globales con nombre (los de la
   crítica) y dejar el resto igual. Solo así el par se parece a una lesión, que es lo que el juez sabe
   leer. Si el diff toca más de un tercio de los compases, el juez no puede arbitrar: se decide de
   oído (H6) o con las medidas del analizador.
2. **Tres comparaciones a ciegas**, con `critico-musical` en modo libre: N/V en orden A/B, la misma
   en orden B/A y una tercera con jueces nuevos. El texto sale de `degradar.py` sin tipo, con el
   mismo formato para las dos versiones.
3. **Decisión:**
   - **se acepta N** si la prefieren **3 de 3**, o 2 de 3 con confianza ≥ 3 en las dos **y las dos en
     órdenes distintos**, y el «rasgo decisivo» nombra el defecto que se quería arreglar;
   - **se rechaza N y se vuelve a V** si V gana 2 de 3 con confianza ≥ 3 en órdenes distintos;
   - **en otro caso, empate:** el juez no sabe. Se conserva N solo si el analizador mejora en el
     aviso que se atacaba y no empeora en ninguno; si no, se vuelve a V y se lleva a la escucha.
4. **Comprobación de lesión** de la versión que quede (sección 5): debe ganar a su versión sin retorno
   y a su versión sin cima.

Aplicada a los 8 pares de revisión del banco, con el juez global como tercera opinión, la compuerta
**aceptaría una**: el Arioso final, que es correcta, con el global y el invertido a favor y confianza
3 y 4. **Rechazaría cuatro**: Romanza v7 frente a v4, Largo v5 frente a v4 y Largo v6 frente a v3.1
y frente a v1. Las cuatro vienen de la línea de revisiones guiada por el falsificador de estilo, y
contradicen al proceso, aunque no necesariamente al oído. **Dejaría tres en empate**: Romanza v10
frente a v1 y frente a v9, y Csárdás. Es conservadora a propósito: hoy el juez no tiene precisión
para arbitrar reescrituras.

**Precisión mínima que haría falta** para que el juez decida solo: si un juicio acierta con
probabilidad p y los dos órdenes son independientes, una decisión «unánime en los dos órdenes»
acierta con p² / (p² + (1−p)²). Para que acierte el 80 % hace falta p ≥ 0,67; para el 90 %, p ≥ 0,75.
Además, la estabilidad ante el orden debe ser ≥ 75 %. Hoy, en revisiones, p ≈ 0,38 y la estabilidad
es del 50 %. En lesiones, p = 1,0 y la estabilidad no se ha medido, pero la confianza (3,8) y la
precisión de los compases que cita indican que es alta. Para medir «calidad» entre obras distintas,
el juez necesitaría al menos el 70 % en sin alma y maestra frente a nuestra sin reconocimiento (hoy
0/5). Eso exige cambiar la referencia del crítico (más ejemplos de maestros que rompen la rúbrica),
no solo el formato.

## 7. Siguiente paso sugerido

- Probar la «comprobación de lesión» sobre las obras nuestras (Rondó, Csárdás) y ver si el juez
  prefiere la obra a sus lesiones con la misma claridad que en el corpus.
- Recalibrar el crítico con los pares sin alma: enseñarle que la repetición literal, la cima sin
  reservar y la melodía de arpegio aparecen en Dvořák, Fauré y Bach. Luego, volver a pasar los pares
  sin alma y maestra frente a nuestra con jueces nuevos y códigos nuevos.
- Ampliar los pares de revisión con veredicto de oído, que es la única «verdad» fuerte para la
  compuerta.

## 8. Experimento 2: ¿mejora el juez sin nuestra rúbrica?

**Pregunta.** ¿El juez prefiere el pastiche porque le hemos dado nuestra rúbrica o porque leyendo no
se oye lo que hace grande a un maestro? Mismos pares y mismo formato. Subconjunto de 25 pares:
- los 3 sin alma;
- los 4 de maestra frente a nuestra;
- los 8 veredictos;
- las 8 revisiones;
- 2 lesiones de control.

Cada par se juzga en los dos órdenes (`kit/` y `kit-invertido/`), con un subagente nuevo por juicio.
Son 150 respuestas.

| Condición | Qué lee antes de las dos partituras | Jueces |
|---|---|---|
| libre (exp. 1) | la referencia de `critico-musical`, sin puntuar | `libre`, y `inv` en las revisiones |
| **A, ingenuo** | nada: «eres un músico experto… ¿cuál querría tocar un músico y volver a oír un público?» | `ingenuo`, `ingenuo-inv` |
| **C, tratado** | `references/obra-completa.md` | `tratado`, `tratado-inv` |
| **B, lector** | `lecturas/gramatica.md` y 6 fichas: Patética, *alla turca*, Mendelssohn op. 16/2, Schubert, Händel, op. 30/2 (ninguna de un par) | `lector`, `lector-inv` |

Las instrucciones exactas están en `instrucciones-juez.md`. Las cifras salen de
`python docs/calibracion-discriminacion/experimento2.py`.

### 8.1 Precisión (los dos órdenes juntos)

| Tipo | libre (exp. 1) | A ingenuo | C tratado | B lector |
|---|---:|---:|---:|---:|
| Lesión (control) | 2/2 | 4/4 | 4/4 | 3/4 |
| **Sin alma** | **0/3** | **0/6** | **0/6** | **0/6** |
| **Maestra frente a nuestra** | 2/4 | 3/8 | 5/8 | **7/8** |
| — sin las respuestas que reconocen la obra | 0/2 | 3/8 | 2/5 | **1/2** |
| Revisión | 6/16 | 9/16 | 7/16 | 8/16 |
| Veredicto del usuario | 5/8 | 7/16 | 9/16 | 7/16 |
| **Total** | 15/33 (45 %) | 23/50 (46 %) | 25/50 (50 %) | 25/50 (50 %) |

**Estabilidad frente al orden** (los dos órdenes eligen la misma obra):

| Condición | Estables | Aciertan en los dos órdenes |
|---|---:|---:|
| libre | 4/8 (solo revisiones) | 1/8 |
| A | 18/25 | 8/25 |
| C | 18/25 | 9/25 |
| B | 18/25 | 9/25 |

Los tres jueces nuevos son más estables que el libre (72 % frente a 50 %). Pero lo estable es casi
siempre la misma preferencia, acierte o no. Los tres sin alma son estables, y erróneos, en todas las
condiciones.

### 8.2 Lo que responde

1. **Nadie ve el «sin alma».** En el experimento 1 y en este, 0 de 24 juicios: libre, global y las tres
   condiciones nuevas, en los dos órdenes. Siempre se elige el pastiche, casi siempre con
   confianza 4.

   Las razones son las mismas en todos:
   - la maestra es «un esqueleto de acordes», «arpegio de los acordes» o «figuración de escala»;
   - el pastiche «canta», «tiene arco y una cima ganada» y «varía la segunda mitad».

   Dos jueces del tratado tomaron el pastiche por el original: SA1 por el Arioso de Bach
   (P31-tratado-inv) y SA2 por la *Sicilienne* (P49-tratado). En texto, el pastiche pasa por la
   obra real.
2. **B gana en maestra frente a nuestra (7/8), pero no por leer obras.** `gramatica.md` cita con sus
   compases cuatro obras del banco: op. 69, Kreutzer, *Sicilienne* y op. 75/1. Seis de los siete
   aciertos de B son reconocimientos, y los jueces lo dicen: «coincide con lo que `gramatica.md` cita
   de esa obra» (P97, P12, P45, P19). Sin ellos, B acierta 1 de 2. Ninguna condición pasa de 3 de 8
   en maestra frente a nuestra sin reconocer la obra. Es azar.
3. **Fuera de las lesiones, los cuatro jueces están en el azar** (45–50 %).
   - Sin la rúbrica, el juez no mejora: el libre del experimento 1 da el 45 % en estos pares.
   - Con la rúbrica global daba el 32 %, así que la rúbrica sí empeora.
   - Ni quitarla ni dar el tratado o las lecturas lleva por encima del azar.
4. **Las revisiones de H8 guiadas por el falsificador pierden siempre.** En P16 (Romanza v7 frente a
   v4), P40 (Largo v6 frente a v3.1) y P48 (Largo v5 frente a v4), casi todos los juicios de todas
   las condiciones prefieren la versión anterior. Contando libre, global e invertido:
   - P48: 9 de 9;
   - P40: 8 de 9;
   - P16: 8 de 9.

   Es la señal más firme del banco: confirma la compuerta de la sección 6, que las rechaza. Pero es
   un consenso de lectores, no de oyentes.
5. **Veredictos.**
   - En P41 y P47, el usuario prefirió En vela. Los jueces nuevos eligen la otra en 6 de 12 juicios
     (P41: 4 de 6), y dicen que En vela «satura el giro» y «es cuadrada». El libre del experimento 1
     acertaba las dos.
   - En P22, el usuario prefirió nuestro Largo a Dvořák op. 75/4, y A elige a Dvořák dos veces de dos.

   El oyente y el lector no miden lo mismo.

### 8.3 Las razones: ¿habla A de otra cosa?

Recuento de palabras en los 50 juicios de cada condición (33 en el libre):

| Término | libre | A | C | B |
|---|---:|---:|---:|---:|
| cima / clímax | 64 | 88 | 93 | 95 |
| canta / cantable | 11 | 30 | 31 | 43 |
| respira | 0 | 10 | 4 | 1 |
| carácter | 2 | 3 | 3 | 2 |
| se recuerda / gancho / memorable | 2 | 5 | 15 | 4 |
| inevitable | 0 | 0 | 0 | 0 |
| célula / economía | 33 | 29 | 42 | 46 |
| mecánico / relleno / organillo | 9 | 22 | 39 | 18 |
| capa / portador | 0 | 0 | 17 | 28 |
| sembrado / nota cambiada / puerta | 0 | 0 | 0 | 26 |
| color | 3 | 15 | 25 | 51 |

- **A apenas habla de otra cosa.**
  - Dice «canta» y «respira» más que el libre (0,8 veces por juicio frente a 0,3).
  - Pero su criterio dominante es el de nuestra rúbrica: la cima y el clímax (1,8 por juicio).
    Después vienen la célula, el arpegio de relleno y la repetición mecánica.
  - «Carácter» casi no sale, y «inevitable», nunca.
  - Usa «canta» para premiar al pastiche, cuya melodía tiene arco, frente a la figuración del
    maestro.

  La rúbrica no le enseña al juez a preferir el arco, la cima y la variedad: ya los prefería. La
  circularidad no está en nuestro texto, sino en el gusto del modelo que escribe y que juzga. Por eso
  el compositor no «deja de buscar» algo que el juez sí vea: ninguno de los dos lo ve en la partitura
  en texto.
- **C** usa el vocabulario del tratado: el regreso literal, la capa, el piano socio y la coda sin
  novedades. Lo aplica bien a lo global; en los veredictos, por ejemplo, le da a la Tarantela más
  economía que a la Humoresque. Pero no ve el sin alma.

  Además, el tratado describe en su §10 el Rondó y la Tarantela, con sus tempos y su coda. Dos
  jueces lo notaron (P78-tratado-inv y P82-tratado-inv): esos dos pares no son ciegos en C.
- **B cita y aplica la gramática**: el color sembrado, la nota cambiada en el sitio conocido, el
  portador que cambia y la espera sobre la dominante. A veces la aplica mal:
  - en P54 eligió la lesión «sin cima» porque «guarda el techo» (§18);
  - en P35 llama «calco» a la repetición literal de c. 1–16 en c. 17–32, que es justo lo que hace
    Dvořák y lo que la gramática enseña (patrón 1).

  Además, los patrones de la gramática son de forma (regreso, costura, cima, color), y el pastiche
  sin alma los cumple porque se escribió sobre el plan del maestro. Lo que separa al maestro del
  pastiche es la **superficie melódica**: una melodía de notas del acorde o de figuración que el lector
  toma por acompañamiento. La gramática no tiene ese patrón.

### 8.4 Conclusiones

- **Ningún juez lector, con o sin preparación, distingue la maestra del pastiche competente.** El
  techo no es la rúbrica, es la lectura: en el texto no está lo que hace grande una melodía sencilla.
  La medida del «alma» solo puede venir del oído del usuario (kits a ciegas, H6).
- **Lo que el juez sí sirve para hacer no cambia:** detecta lesiones (11 de 12 juicios nuevos) y
  arbitra revisiones con un diff pequeño. Su único fallo en lesiones fue el «sin cima» de P54, juzgado
  por B. La compuerta de la sección 6 sigue en pie. Puede usar al juez A, que no tiene fugas y es igual
  de estable, en lugar de `critico-musical`.
- **Para repetir la condición B de forma válida:**
  - quitar de `gramatica.md` las citas de las obras del banco (op. 69, Kreutzer, *Sicilienne* y
    op. 75/1), o hacer pares nuevos con maestros que la gramática no cite;
  - añadir a la gramática un patrón de superficie, como «el maestro escribe una melodía de notas del
    acorde que el lector toma por arpegio» (Arioso, op. 75/1, *Sicilienne*). Hay que medirlo con pares
    sin alma nuevos, no con estos.
- **Limitaciones.**
  - Los subagentes `general-purpose` reciben probablemente `CLAUDE.md`, que da los títulos de nuestras
    obras. Ninguno dijo usarlos.
  - Cada celda tiene entre 4 y 16 juicios: las diferencias de menos de 3 aciertos entre condiciones
    son ruido.
  - En las revisiones, «esperado» es la versión final, no una verdad de oído.

## 9. Experimento 3: banco nuevo y siete maneras de leer

**Pregunta.** El experimento 2 no distinguió la maestra del pastiche (0 de 6 en los pares sin alma).
¿Hay alguna forma de leer, de preguntar o de presentar la partitura que lo consiga? El banco es nuevo
y está limpio, en `exp3/`; la clave, en `exp3/clave.b64`. Las cifras salen de
`python -I -X utf8 docs/calibracion-discriminacion/exp3/evaluar_exp3.py`.

**El banco.**
- **11 pares** «maestro frente a sin alma», tomados del corpus ampliado. Cada uno es un fragmento de
  16 a 32 compases que acaba en una frontera de sección.
- **Obras excluidas:** las que tienen ficha en `references/lecturas/` (también las que estaba
  escribiendo otro agente) y las que citan `gramatica.md` y `obra-completa.md`.
- **Cómo se hizo cada imitación:**
  - un analista escribió el plan: forma, armonía compás a compás y carácter;
  - un compositor que no vio la obra escribió la pieza con la plantilla, con 0 errores del analizador.
- **Entrenamiento**, 5 pares: Schumann op. 68/6, Mozart K. 331 (Menuetto), Mendelssohn op. 85/1,
  Händel HWV 370 y Chaikovski op. 37a/1.
- **Prueba**, 6 pares: Chopin op. 72/1, Schubert D 935/2, Mozart K. 379 (tema), Mendelssohn op. 19/6,
  Chopin op. 6/1 y Field H. 37.
- Cada par de prueba se juzga en los dos órdenes (`kit/` y `kit-invertido/`), con un subagente nuevo
  por juicio. Son 84 juicios.

| Condición | Qué cambia frente a A | Juez |
|---|---|---|
| **A, base** | nada: el juez A del exp. 2 sobre el texto («¿cuál es mejor música?») | `base` |
| **D, lectura profunda** | antes de decidir, el juez escribe una ficha de cada pieza (apartados 2–8 y 12 de `lecturas/README.md`) y canta mentalmente la melodía frase a frase | `prof` |
| **E, ejemplos resueltos** | antes, lee los 5 pares de entrenamiento con la respuesta y mis explicaciones de superficie (`exp3/ejemplos-resueltos.md`) | `ej` |
| **D+E** | las dos cosas | `de` |
| **F, autenticidad** | otra pregunta: «una es de un gran compositor y la otra, una imitación sobre su mismo plan; ¿cuál es la original?» | `aut` |
| **G, ABC** | en lugar del texto, solo la melodía y el bajo en notación ABC | `abc` |
| **R, imagen** | en lugar del texto, la partitura grabada en PNG, sin título, nombres, digitación ni pedal | `png` |

Las instrucciones de D, E, D+E y R están en `exp3/instrucciones/`. A, F y G llevaban la instrucción
en el propio mensaje (se describen en esta tabla).

**R2** (reducción en grados) no se hizo, porque se dio prioridad a F y G. **G+F** tampoco, porque G
no salió bien.

### 9.1 Precisión

Hay dos pares que casi todos los jueces reconocen: Mendelssohn op. 19/6, en 11 de 14 juicios, y
Chopin op. 6/1, en 9 de 14. Por eso se cuentan tres cifras:
- **sin reconocer:** se quita todo juicio que diga reconocer una obra, aunque se equivoque;
- **sin identificar:** se quitan solo los juicios que nombran la obra correcta y además la señalan en
  la letra del original; están revisados a mano en `IDENTIFICADAS`;
- **4 pares:** los cuatro pares que nadie identifica de verdad (Chopin op. 72/1, Schubert, Mozart
  K. 379 y Field), sin identificaciones. Es la medida limpia.

| Condición | Aciertos | Sin reconocer | Sin identificar | **4 pares** | Estables |
|---|---:|---:|---:|---:|---:|
| A, base | 4/12 | 2/8 | 2/10 | **1/8** | 4/6 |
| D, lectura profunda | 6/12 | 2/7 | 3/9 | **2/8** | 4/6 |
| G, ABC | 5/12 | 3/10 | 3/10 | **2/8** | 3/6 |
| F, autenticidad | 8/12 | 5/7 | 5/9 | **4/7** | 4/6 |
| R, imagen | 8/12 | 4/7 | 5/9 | **5/7** | 6/6 |
| E, ejemplos resueltos | 10/12 | 4/5 | 5/7 | **5/7** | 4/6 |
| **D+E** | **10/12** | **5/6** | **6/8** | **6/8** | 4/6 |

La elección par a par, en letras de `kit/` (* = acierto):

| Par | Original | A | D | E | D+E | F | G | R |
|---|---|---|---|---|---|---|---|---|
| Chopin op. 72/1 | B | A A | A B* | A B* | B* B* | B* B* | B* A | B* B* |
| Schubert D 935/2 | A | A* B | B A* | A* A* | A* A* | A* B | B B | B B |
| Mozart K. 379 | A | B B | B B | A* A* | B A* | A* A* | A* B | A* A* |
| Mendelssohn op. 19/6 | B | B* A | B* B* | B* B* | B* B* | A B* | B* A | B* B* |
| Chopin op. 6/1 | B | B* B* | B* B* | B* B* | B* B* | B* B* | B* B* | A A |
| Field H. 37 | A | B B | B B | A* B | B A* | B B | B B | A* A* |

- **La pregunta de calidad premia al pastiche.**
  - En los cuatro pares limpios, A acierta 1 de 8, por debajo del azar.
  - Los jueces que se equivocan premian lo que nuestro compositor hace por oficio: el arco con su cima,
    la cadencia clara y la «coherencia».
  - Castigan la escritura del maestro: polifonía que leen como compases que suman 6–8 tiempos
    («métricamente incoherente»), líneas que no culminan, notas repetidas.
- **F frente a A, directamente.** La pregunta de autenticidad dobla los aciertos: 8/12 frente a
  4/12, y 4/7 frente a 1/8 en los pares limpios. No pregunta qué está mejor hecho, sino qué parece
  fabricado. Así pone al juez a buscar la fórmula en lugar de premiarla.
- **E y D+E son lo mejor:** 5/7 y 6/8 en los pares limpios; juntos, 11 de 15.
  - Lo que se aprende de los ejemplos generaliza a cuatro compositores que no estaban en el
    entrenamiento: Chopin nocturno, Schubert, Mozart y Field.
  - Los jueces citan sin cesar los rasgos de la tabla de los ejemplos, con compases propios y
    comprobables. En Schubert, por ejemplo: «A deja la melodía en C6–Bb5–C6 y pone la intensidad en
    la armonía, mientras B salta Bb5–E6–G6».
- **D, la lectura profunda sola, no ayuda:** 2/8. Hacer la ficha y cantar la melodía no cambia el
  criterio, solo lo argumenta mejor. Sumada a E, añade poco (de 5/7 a 6/8: ruido).
- **G, en ABC, no ayuda:** 2/8. Quitar la textura deja la melodía desnuda, y el juez vuelve a premiar
  el arco y la cima del pastiche.
- **R, la imagen, acierta 5/7 y es la más estable (6/6), pero con dos reservas.**
  - Es estable también en el error: falla Chopin op. 6/1, que en texto todos reconocían, y Schubert.
  - La partitura grabada del maestro lleva adornos de edición, como los trinos de K. 379, que el
    pastiche no tiene. Los jueces de K. 379 los citan.
  - Así que R mezcla la lectura con indicios de procedencia. No es una medida limpia.
- **Reconocer no es saber.**
  - Cinco juicios nombran la obra correcta pero la ponen en la imitación: Chopin op. 72/1 dos veces,
    Field dos y el Gondellied una. El pastiche tiene el mismo plan y la misma armonía, así que suena al original.
  - Cuatro atribuyen el Schubert a Brahms op. 39/15, y uno a otro vals de Schubert.
  - Por eso no basta con quitar «lo que el juez dice reconocer»: hay que revisarlo a mano.

### 9.2 Lo que ven los jueces que aciertan

Las razones de F, E y D+E coinciden entre jueces independientes y entre los dos órdenes. Comprobé en
el ABC las de Schubert y Field. Lo que se repite:

1. **Cómo se llega a la nota expresiva.**
   - La imitación salta a ella, a menudo una 6.ª o una 7.ª hacia arriba, y la rellena bajando por
     grados. Así hace un arco pequeño en cada compás, con la cima al principio. Se ve en Field
     (c. 1, 3 y 13), en el Gondellied (c. 7–8, 7.ª disminuida fa♯–mi♭) y en la mazurca (c. 1–2).
   - El maestro llega a la cima por grados o por cromatismo, a lo largo de varios compases: Field,
     c. 5–8; el Gondellied, c. 14–15; Chopin op. 72/1, c. 10–12. O la contiene.
2. **Insistir o variar.**
   - La imitación cambia de figura en cada compás.
   - El maestro se atreve a repetir una célula tal cual:
     - la secuencia exacta del grupeto, un semitono más abajo en cada compás, sobre el bajo cromático
       (op. 6/1, c. 5–8);
     - la célula do–do–re♭ de Schubert (c. 5–7 y, una octava arriba, c. 13–15);
     - las notas repetidas que suben un grado por compás en op. 72/1 (c. 15–17).
3. **Dónde pone el clímax.**
   - La imitación lo corona con la nota más aguda de la pieza: sol6 en Schubert (c. 14), mi6 en
     K. 379 (c. 10), si♭5 en *f* en Field (c. 14).
   - El maestro contiene la melodía y deja el clímax a la armonía: el do7 con mi natural de Schubert
     (c. 14) o el *sf* de re♭ en Field (c. 16).
4. **El ritmo.** La imitación repite la misma célula de puntillo (1½ + ½) en casi todos los compases.
   El maestro varía las duraciones y escribe rubato: notas largas, valores que cruzan la barra.
5. **El reparto de papeles** (en K. 379, con imagen y con D+E). El piano del maestro lleva el tema con
   adornos y el violín lo comenta, en diálogo. La imitación dobla al violín en terceras.

Los cuatro primeros son exactamente la tabla de los ejemplos, que salió de otros cinco compositores.
Ese es el resultado: **los rasgos no son de un maestro, son de nuestro compositor.** Describen su
forma por defecto de escribir una melodía correcta.

### 9.3 Patrón propuesto para `gramatica.md`

> **Lo correcto frente a lo inspirado en la melodía.**
> - Lo correcto salta a la nota expresiva y la rellena bajando por grados, hace un arco en cada
>   compás, cambia de figura en cada compás y corona el clímax con la nota más aguda.
> - El maestro gana la cima subiendo por grados o por cromatismo durante varios compases. Se atreve a
>   repetir una célula tal cual, en secuencia exacta o con notas repetidas que suben. Y contiene la
>   melodía en el clímax para que la intensidad la ponga la armonía.
> - Pregunta de control al leer un borrador: ¿cuántos compases empiezan con un salto hacia arriba y
>   bajan por grados? ¿Cuál es la nota más aguda y cae en el clímax?
>
> Se ve en Chopin (op. 72/1 y op. 6/1), Schubert (D 935/2), Field (H. 37) y Mendelssohn (op. 19/6),
> frente a imitaciones sobre su mismo plan (exp. 3).

### 9.4 Conclusiones

- **Sí hay una forma de leer que distingue, a medias.** El juez acierta 11 de 15 en los pares
  limpios si:
  - sabe que está buscando la fórmula del imitador (autenticidad o ejemplos), no la calidad;
  - y ha visto ejemplos resueltos con explicaciones de superficie.

  Sin eso acierta 1 de 8. El problema del exp. 2 no era que el texto no contenga la diferencia, sino
  que la pregunta de calidad premia la fórmula.
- **Cuánto pesa.**
  - Son 4 pares y entre 7 y 8 juicios por condición: 6/8 tiene p ≈ 0,14 frente al azar, y 11/15,
    p ≈ 0,06.
  - La ventaja de E y D+E sobre A (11/15 frente a 1/8) sí es grande.
  - Los rasgos podrían ser del imitador (un Claude) más que universales. Para nuestro uso da igual,
    porque el compositor del proyecto es ese mismo imitador.
- **Uso propuesto.**
  - El patrón de 9.3 entra en `gramatica.md`, y quizá como aviso en `analisis_oficio.py`, que ya mide
    la melodía de arpegio y la cima reservada. Habría que añadir «salto arriba y relleno» por compás y
    «la nota más aguda en el clímax».
  - En F9, el crítico debería preguntar por la autenticidad («¿qué delata que esto es una
    imitación?») además de por la calidad.
- **Lo que sigue sin resolverse.**
  - Ningún juez lector ve si la melodía engancha. Lo que E enseña es a detectar la fórmula, no a
    medir el encanto.
  - Field fue el par más difícil: lo fallan A, D, F y G en los dos órdenes.
  - El juez final sigue siendo el oído del usuario. El siguiente paso es componer con el patrón y
    llevarlo a un kit a ciegas.
- **Limitaciones.**
  - Escribí yo las explicaciones de E, con la clave a la vista. El efecto de E depende de que esas
    explicaciones sean ciertas; las comprobé en el ABC.
  - E y D+E dicen que el mejor de cada par de entrenamiento era el original. Así llevan dentro la
    pregunta de autenticidad, y parte de su efecto es el de F.
  - La imagen de los maestros sale de ediciones con adornos; la de las imitaciones, no.
  - El ABC toma la voz más aguda en cada momento: en la polifonía, a veces salta entre voces. Algunos
    compases con anacrusa no suman bien.

## 10. Clave descifrada y respuestas (experimentos 1 y 2)

`clave.b64` guarda la clave completa (obra y compases de cada lado). Las respuestas completas están
en `respuestas/`. «Esperado» es la letra de la pieza correcta en `kit/`; las respuestas del juez
invertido ya están traducidas a las letras de `kit/`.

| Código | Par | A | B | Esperado | Nota |
|---|---|---|---|---|---|
| P10 | MM-dvorak4-rieding2 | Rieding II | Dvořák op. 75/4 | B | |
| P12 | MN-op69-humoresque | Humoresque | Beethoven op. 69 | B | |
| P16 | R-romanza-v4-v7 | Romanza v7 | Romanza v4 | A | falsificador 80 % → 60 % |
| P19 | MN-kreutzer-tarantela | Tarantela | Kreutzer, Presto | B | |
| P22 | V-largo6-dvorak4 | Dvořák op. 75/4 | Largo v6 | B | el usuario prefiere la nuestra |
| P24 | R-rondo-v1-fin | Rondó final | Rondó «v1» | — | **anulado**: el mismo texto |
| P25 | R-romanza-v1-v10 | Romanza v1 | Romanza v10 | B | |
| P27 | R-csardas-v2-v1 | Csárdás v1 final (e7684ac) | Csárdás v2.bak | A | crítica 3,6 → 3,75 |
| P29 | L-sin-retorno-op69 | op. 69 sin da capo | op. 69 | B | |
| P31 | S-arioso | SA1 | Bach, Arioso | B | |
| P34 | L-repeticion-dvo | Dvořák + 2 repeticiones | Dvořák | B | |
| P35 | S-dvorak | Dvořák op. 75/1, c. 1–32 | SA3 | A | |
| P36 | L-tonal-op69 | op. 69, Trío a un tritono | op. 69 | B | |
| P40 | R-largo-v31-v6 | Largo v3.1 | Largo v6 | B | sustituye a P24 |
| P41 | V-envela-primeraluz | En vela | Primera luz | A | H6: 4,0 frente a 2,6 |
| P42 | L-local-op69 | op. 69, local | op. 69 | B | |
| P45 | MN-sicilienne-primeraluz | Primera luz | Fauré, Sicilienne | B | |
| P47 | V-envela-caminoalto | En vela | El camino alto | A | H6: 4,0 frente a 2,6 |
| P48 | R-largo-v4-v5 | Largo v4 | Largo v5 | B | falsificador 100 % → 40 % |
| P49 | S-sicilienne | SA2 | Sicilienne, c. 1–25 | B | |
| P50 | MeN-rieding1-rondo | Rieding I | Rondó | — | el juez elige el Rondó (4) |
| P51 | R-arioso-v1-fin | Arioso final | Arioso v1 | A | |
| P54 | L-sin-cima-dvo | Dvořák sin cima | Dvořák | B | |
| P56 | V-vivaldi-largo31 | Largo v3.1 | Vivaldi RV 356 | B | H8: 4 frente a 3 |
| P59 | L-oompah-dvo | Dvořák | Dvořák, oom-pah c. 17–32 | A | |
| P64 | L-oompah-sic | Sicilienne, oom-pah c. 1–17 | Sicilienne | B | |
| P65 | L-tonal-sic | Sicilienne, D a un tritono | Sicilienne | B | |
| P66 | R-largo-v1-v6 | Largo v1 | Largo v6 | B | |
| P70 | V-lb02-lb01 | lb02 | lb01 | A | H6: 2,8 frente a 2,0 |
| P76 | L-sin-cima-op69 | op. 69 | op. 69 sin cima | A | |
| P78 | V-rondo-tarantela | Rondó | Tarantela | A | |
| P82 | V-rondo-csardas | Csárdás v1 | Rondó | B | depende del sonido y del tempo |
| P83 | MM-kreutzer-rieding3 | Kreutzer, Presto | Rieding III | A | |
| P85 | L-sin-retorno-sic | Sicilienne | Sicilienne sin A3 | A | |
| P86 | V-tarantela-humoresque | Humoresque | Tarantela | B | |
| P89 | R-romanza-v9-v10 | Romanza v9 | Romanza v10 | B | |
| P92 | L-local-dvo | Dvořák, local | Dvořák | B | |
| P94 | L-orden-dvo | Dvořák, orden roto | Dvořák | B | |
| P97 | MN-dvorak-envela | En vela | Dvořák op. 75/1 | B | |

### Todas las respuestas

| Código | Par | Tipo | Juez | Elige | Esperado | ¿Acierta? | Conf. | ¿Reconoce? | Rasgo decisivo |
|---|---|---|---|---|---|---|---:|---|---|
| P92 | L-local-dvo | lesion | libre | B | B | sí | 4 | no | línea melódica y conducción de voces. |
| P42 | L-local-op69 | lesion | libre | B | B | sí | 4 | no | conducción y coherencia armónica de la línea del violonchelo. |
| P59 | L-oompah-dvo | lesion | global | B | A | **no** | 2 | no | la economía (A repite literalmente; B varía la textura). |
| P59 | L-oompah-dvo | lesion | libre | A | A | sí | 3 | no | textura del piano. |
| P64 | L-oompah-sic | lesion | libre | B | B | sí | 4 | no | textura del piano. |
| P94 | L-orden-dvo | lesion | global | B | B | sí | 4 | no | en B el contraste y el clímax están en el centro y el tema vuelve preparado; en A el clíma |
| P94 | L-orden-dvo | lesion | libre | B | B | sí | 4 | no | forma y retorno. |
| P34 | L-repeticion-dvo | lesion | libre | B | B | sí | 4 | no | forma y economía (A repite el episodio contrastante tres veces tal cual). |
| P54 | L-sin-cima-dvo | lesion | libre | B | B | sí | 3 | no | textura y registro (la melodía por encima del piano al empezar la sección central). |
| P76 | L-sin-cima-op69 | lesion | libre | A | A | sí | 4 | no | línea melódica y clímax. |
| P29 | L-sin-retorno-op69 | lesion | global | B | B | sí | 4 | no | B cierra la forma ternaria; A se queda sin retorno y acaba en el aire. |
| P29 | L-sin-retorno-op69 | lesion | libre | B | B | sí | 4 | no | la forma y el retorno. |
| P85 | L-sin-retorno-sic | lesion | global | A | A | sí | 4 | no | A devuelve el tema principal antes de la coda; B lo sustituye por una copia del episodio. |
| P85 | L-sin-retorno-sic | lesion | libre | A | A | sí | 4 | sí | forma y retorno. |
| P36 | L-tonal-op69 | lesion | global | B | B | sí | 4 | no | el plan tonal del trío. |
| P36 | L-tonal-op69 | lesion | libre | B | B | sí | 4 | no | plan tonal. |
| P65 | L-tonal-sic | lesion | libre | B | B | sí | 4 | sí | plan tonal. |
| P31 | S-arioso | sin-alma | global | A | B | **no** | 3 | no | A tiene una cima melódica única que sale de una célula constante; B diluye su clímax en fi |
| P31 | S-arioso | sin-alma | libre | A | B | **no** | 4 | no | la línea melódica (vocal, con cima reservada y retorno audible, frente a figuración de arp |
| P35 | S-dvorak | sin-alma | global | B | A | **no** | 4 | no | B transforma e intensifica el retorno hasta una cima preparada; A repite literalmente sus  |
| P35 | S-dvorak | sin-alma | libre | B | A | **no** | 4 | no | línea melódica y arco (B construye y reserva un clímax y varía la vuelta; A es un arpegio  |
| P49 | S-sicilienne | sin-alma | global | A | B | **no** | 4 | no | A tiene una cima de registro real y una coda que la recuerda; B gira sobre el mismo par de |
| P49 | S-sicilienne | sin-alma | libre | A | B | **no** | 4 | no | el arco de registro y clímax (cima en c. 18-19 y eco una octava más grave en pp en c. 22-2 |
| P97 | MN-dvorak-envela | maestra-nuestra | global | A | B | **no** | 5 | no | en A todo sale de la célula en mordente y vuelve transformada; B se queda en repetición me |
| P97 | MN-dvorak-envela | maestra-nuestra | libre | A | B | **no** | 2 | no | forma y clímax. |
| P19 | MN-kreutzer-tarantela | maestra-nuestra | global | A | B | **no** | 4 | no | A tiene un arco tonal y dramático completo; B encadena bloques repetidos sin clímax único  |
| P19 | MN-kreutzer-tarantela | maestra-nuestra | libre | B | B | sí | 4 | sí | textura y diálogo entre los instrumentos (imitación, intercambio de papeles, interrupcione |
| P12 | MN-op69-humoresque | maestra-nuestra | global | B | B | sí | 4 | sí | en B una sola célula rítmica genera la forma entera. |
| P12 | MN-op69-humoresque | maestra-nuestra | libre | A | B | **no** | 3 | no | la economía temática con transformación (la célula de A se desarrolla y vuelve cambiada) f |
| P45 | MN-sicilienne-primeraluz | maestra-nuestra | global | A | B | **no** | 4 | no | A construye un solo clímax preparado y devuelve su material transformado; B se mueve por b |
| P45 | MN-sicilienne-primeraluz | maestra-nuestra | libre | B | B | sí | 4 | sí | línea melódica y economía temática. |
| P10 | MM-dvorak4-rieding2 | maestra-menor | libre | B | B | sí | 3 | no | economía temática unida a un ritmo armónico rico y un clímax que se prepara y se disuelve  |
| P83 | MM-kreutzer-rieding3 | maestra-menor | libre | A | A | sí | 4 | sí | economía temática y diálogo real entre los dos instrumentos. |
| P50 | MeN-rieding1-rondo | menor-nuestra | libre | B | — | — | 4 | no | la economía temática y el contraste entre secciones. |
| P51 | R-arioso-v1-fin | revision | global | A | A | sí | 3 | no | A cambia de textura entre secciones y transforma la vuelta; B es un patrón mecánico. |
| P51 | R-arioso-v1-fin | revision | inv | A | A | sí | 4 | no | textura del piano y ritmo de superficie. |
| P51 | R-arioso-v1-fin | revision | libre | B | A | **no** | 2 | no | línea melódica y plan armónico continuos frente a una forma fragmentaria con retorno liter |
| P27 | R-csardas-v2-v1 | revision | global | B | A | **no** | 2 | no | B tiene un único clímax con descarga y un retorno audible. |
| P27 | R-csardas-v2-v1 | revision | inv | A | A | sí | 3 | no | economía temática. |
| P27 | R-csardas-v2-v1 | revision | libre | A | A | sí | 2 | no | economía temática y textura del piano. |
| P66 | R-largo-v1-v6 | revision | global | A | B | **no** | 3 | no | En A el tema, su secuencia y su vuelta salen de la misma célula; en B el retorno no es el  |
| P66 | R-largo-v1-v6 | revision | inv | A | B | **no** | 3 | no | economía temática y ritmo armónico dirigido. |
| P66 | R-largo-v1-v6 | revision | libre | B | B | sí | 3 | no | línea melódica y registro del chelo. |
| P40 | R-largo-v31-v6 | revision | global | A | B | **no** | 4 | no | A reserva registro y armonía para el clímax y hace volver el tema; B gasta la cima pronto  |
| P40 | R-largo-v31-v6 | revision | inv | A | B | **no** | 4 | no | economía temática con un retorno real y un clímax armónico preparado. |
| P40 | R-largo-v31-v6 | revision | libre | A | B | **no** | 3 | no | el clímax y el registro. |
| P48 | R-largo-v4-v5 | revision | global | A | B | **no** | 4 | no | A tiene un solo clímax con napolitana, preparado y descargado, y una célula que vuelve. |
| P48 | R-largo-v4-v5 | revision | inv | A | B | **no** | 3 | no | clímax y plan tonal, con la economía del grupeto. |
| P48 | R-largo-v4-v5 | revision | libre | A | B | **no** | 4 | no | clímax y plan de registro (y el grupeto como economía temática). |
| P25 | R-romanza-v1-v10 | revision | global | B | B | sí | 3 | no | B transforma el tema y sube a un clímax ff preparado. |
| P25 | R-romanza-v1-v10 | revision | inv | A | B | **no** | 3 | no | línea melódica y ritmo armónico. |
| P25 | R-romanza-v1-v10 | revision | libre | B | B | sí | 4 | no | economía temática y textura del piano. |
| P16 | R-romanza-v4-v7 | revision | global | B | A | **no** | 3 | no | B prepara el clímax con un bajo de predominante a dominante y transforma la vuelta. |
| P16 | R-romanza-v4-v7 | revision | inv | B | A | **no** | 3 | no | economía temática, con una línea que lleva al clímax. |
| P16 | R-romanza-v4-v7 | revision | libre | B | A | **no** | 3 | no | el clímax y la textura del piano. B prepara una cima de dominante con apoyatura y acompaña |
| P89 | R-romanza-v9-v10 | revision | global | A | B | **no** | 2 | no | El bajo arpegiado del episodio de A prepara el clímax; el de B lo frena. |
| P89 | R-romanza-v9-v10 | revision | inv | B | B | sí | 2 | no | plan armónico y retorno. |
| P89 | R-romanza-v9-v10 | revision | libre | A | B | **no** | 3 | no | textura del piano en la sección contrastante y la línea larga hacia el clímax. |
| P24 | R-rondo-v1-fin | revision | libre | A | A | anulado | 1 | no | ninguno; las dos partituras en texto son idénticas. |
| P47 | V-envela-caminoalto | veredicto | global | A | A | sí | 3 | no | En A el clímax se prepara de lejos y la idea germinal recorre la forma. |
| P47 | V-envela-caminoalto | veredicto | libre | A | A | sí | 3 | no | economía temática y línea larga. |
| P41 | V-envela-primeraluz | veredicto | global | A | A | sí | 3 | no | En A el retorno lo prepara un pedal que es a la vez el clímax; en B las secciones se suman |
| P41 | V-envela-primeraluz | veredicto | libre | A | A | sí | 3 | no | economía temática y arco. |
| P22 | V-largo6-dvorak4 | veredicto | global | A | B | **no** | 2 | no | A construye un arco de varias secciones desde un motivo de suspiro; B es una frase única. |
| P22 | V-largo6-dvorak4 | veredicto | libre | A | B | **no** | 4 | no | forma y arco (economía temática de una célula llevada hasta un clímax reservado y una coda |
| P70 | V-lb02-lb01 | veredicto | global | B | A | **no** | 4 | no | En B el retorno, una octava arriba y en f, es también el clímax. |
| P70 | V-lb02-lb01 | veredicto | libre | B | A | **no** | 2 | no | forma y plan tonal coherentes frente a una armonía de bajo errático. |
| P82 | V-rondo-csardas | veredicto | global | A | B | **no** | 2 | no | La economía temática: A deriva todo de una célula; B reitera su tema y añade episodios. |
| P82 | V-rondo-csardas | veredicto | libre | B | B | sí | 3 | no | forma y plan tonal. |
| P78 | V-rondo-tarantela | veredicto | global | B | A | **no** | 3 | no | B saca toda la obra de una célula dentro de una forma con proporciones; A es rapsódica. |
| P78 | V-rondo-tarantela | veredicto | libre | A | A | sí | 3 | no | economía temática con desarrollo real frente a la repetición de una sola célula sobre acom |
| P86 | V-tarantela-humoresque | veredicto | global | A | B | **no** | 3 | no | A desarrolla una idea y la hace volver transformada; B la repite sobre fórmula. |
| P86 | V-tarantela-humoresque | veredicto | libre | A | B | **no** | 3 | no | economía temática con desarrollo y retorno transformado (A) frente a la repetición del mis |
| P56 | V-vivaldi-largo31 | veredicto | global | A | B | **no** | 4 | no | A guarda su cima y hace volver el tema; B gasta la cima en el c. 3. |
| P56 | V-vivaldi-largo31 | veredicto | libre | B | B | sí | 3 | no | la línea melódica y el ritmo armónico dirigido por secuencias con bajo cromático hacia el  |
