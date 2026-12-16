# Revisión experta del sistema compositor (15-12-2026)

Encargo del usuario: con contexto nuevo y sin interferir en el hilo que compone, analizar a fondo el compositor y
**todo el sistema** (conocimiento, método, evaluadores, obras, sonido, partitura e infraestructura), como lo haría un
experto externo. Ordenar las ideas y proponer qué hacer para darle más completitud, calidad y profesionalidad.
El usuario subraya que los evaluadores son una pieza clave.

**Cómo se hizo.** Solo lectura:
- lectura propia del núcleo: `vision-de-conjunto.md` (5 revisiones), `hoja-de-ruta-maestria.md`, `SKILL.md`, catálogo,
  memoria, J2, la evaluación del Nocturno y el comienzo del Vals v4;
- cuatro auditorías independientes en paralelo (conocimiento, evaluación, obras y sonido/código).

Las afirmaciones de más peso las he comprobado en el repositorio:
- 111 commits de `h9` sin subir;
- 62 licencias en el Rondó;
- 0 arcos escritos en todas las obras;
- 19 `\key c \minor` en el Vals v4;
- `evaluador.py` importa de `docs/`;
- los generadores `gen_*.py` (3.879 líneas);
- los tempos de `caracteres.md` por encima del techo;
- `esquemas-de-frase.md` sin citar.

No se ha tocado ningún fichero salvo este.

Es una revisión de conjunto, en la línea de `vision-de-conjunto.md`, pero hecha desde fuera. Conviene leerla junto a su
quinta revisión.

---

## 0. Resumen en una página

**Lo que hay es muy bueno, y raro.** Es un sistema de composición con plan, compuertas, conocimiento medido en
corpus, avisos calibrados, jueces validados con un banco de cambios controlados y una costumbre poco común: documentar
los resultados negativos (memorabilidad, esquemas, evaluador de obra, Codex, Audiobox). La curva de obras sube:
- la línea base estaba en 2,0;
- las obras actuales, en 3,5–3,75 en el crítico;
- a ciegas, el crítico atribuyó tres de nuestras obras al repertorio del XIX;
- el usuario oye mejora (Rondó, y después el Vals).

**Pero el sistema ha llegado a un techo, y tiene cinco causas:**

1. **El cuello de botella ya no es la forma: es la superficie.** El método 2.x da la forma de un maestro, pero no da la
   textura del piano, el ritmo del tema ni la escritura idiomática. Lo dicen el Vals («estructura de maestro, superficie de
   compositor menor») y el Nocturno («el 2.2 da la forma, no la textura»), y Schumann lo gana por «el dúo en décimas».
2. **La evaluación mide la doctrina, no la calidad.** En todas las compuertas que deciden, Claude juzga a Claude, con el
   mismo material que estudia el compositor:
   - el banco FLIP/STAY codifica las reglas del método;
   - las muestras son de 1–2 pares («gana 2–0»; el intervalo al 95 % va de 0,34 a 1);
   - el ruido del crítico (±0,3) es mayor que las diferencias que se le piden;
   - el crítico no ordena las obras como el usuario.

   Con lo que hay, **no se puede distinguir un 3,6 de un 4**.
3. **Las reglas se acumulan sin gobierno.** El método pasa del 2 al 2.3 por parches, cada uno aprendido de **una**
   obra:
   - la misma cifra está en hasta 11 ficheros, y hay contradicciones;
   - el plan modelo contradice el método vigente;
   - componer exige leer unos 90 mil tokens.

   Nada comprueba que una regla nueva no estropee lo que ya funcionaba.
4. **La partitura se escribe con un generador en Python**, desde el Scherzo: una tabla por compás (violín, m.d., m.i.,
   cifrado). La rejilla de un acorde por compás, la m.d. muda y el tema en blanca–negra son, en parte, la forma de esos
   datos.
5. **Lo que se oye y lo que se entrega está a medio camino:**
   - el sonido es una buena maqueta (≈ 6/10);
   - el intérprete no se ha validado con grabaciones del mismo repertorio;
   - la partitura no es aún una edición para músicos: sin particellas, sin arcos, sin digitación y con armaduras
     repetidas;
   - **la única verdad humana es un oyente, que no es músico**.

**Lo más importante que proponemos, por orden:**
1. Asegurar el trabajo: subir `h9`.
2. **Romper el juez circular**:
   - un conjunto retenido congelado (la «bóveda»);
   - una escala Bradley–Terry con intervalos;
   - un juez que no sea Claude;
   - músicos externos.
3. **Consolidar el método**:
   - un canon único de reglas;
   - lecturas por fase y carácter;
   - un **examen fijo de encargos** que haga de prueba de regresión del método.
4. **Atacar la superficie** con material en notación sacado de las lecturas (texturas de piano, ritmo del tema, cuerda
   idiomática) y decidir qué escribe el generador y qué no.
5. Solo después, **ampliar el oficio**: plan tonal, cromatismo, contrapunto y desarrollo. Es el camino a la obra mayor.

---

## 1. Lo que funciona y hay que conservar

| Pieza | Por qué es valiosa |
|---|---|
| Flujo F0–F11 con artefactos y compuertas | Lo que no está escrito no existe: cualquier sesión retoma una obra |
| Conocimiento **medido** en el corpus | La repetición, los regresos, el bajo como línea, el dúo, los suelos de superficie y la voz interior (2.3) son de lo mejor de la base: tienen cifras, fuente y aviso. `piano.md` §8 es el modelo de cómo debe estar escrita una referencia |
| La tesis de la **banda** (maestro entre el LLM y el menor) | Es el hallazgo teórico central y explica casi todo lo observado. Corrige el péndulo «más repetición o menos» |
| El banco FLIP/STAY | La idea de validar un juez con cambios de respuesta conocida antes de usarlo es correcta y poco común |
| Las lecturas de obras reales (`references/lecturas/`, ~60 fichas) | Compás a compás y con alturas: es el mejor material del proyecto, y el menos usado |
| Los resultados negativos documentados | Memorabilidad (preregistrada, con Holm), esquemas, evaluador de obra, Codex y Audiobox: evitan repetir caminos muertos |
| El intérprete y la cadena de sonido | Sala por convolución, mezcla por pistas, latencia compensada, calibración tecla a tecla, respiraciones por nivel. Como ingeniería, está por encima de la mayoría de cadenas libres |

---

## 2. Diagnóstico de fondo: cinco tesis

### Tesis 1. La forma ya está en banda; la superficie, no

Evidencias convergentes:
- **Vals v4** (`vals-del-ultimo-baile-v4.ly`):
  - el tema A es blanca–negra en 11 de los 16 compases (c. 5–20), sin anacrusa ni nada más rápido que la negra;
  - B es un molde de 2 compases secuenciado;
  - el consecuente de A lleva una sola nota tenida por compás en la m.d.;
  - B tiene 14 compases de m.d. muda;
  - el ff del clímax son díadas en blancas: «un pianista diría: ¿esto es ff?».
- **Nocturno**: la m.d. callaba en el 61 % de los compases (los dúos reales, en el 0–5 %), y B es un coral de negras.
  Schumann op. 28/2 gana con confianza 4 por la voz interior.
- **Patrones de todas las críticas**: originalidad 3 sin excepción, idiomatismo en 3, cadencias de fórmula y el
  «oom-pah» (24–27 % frente al 0–9 % de Beethoven). Además, el IC rítmico del tema es de 1,14, frente al 1,74 del corpus.
- **Lectura propia y de la auditoría de obras**: el Vals vale ≈ 3,2 y el Nocturno ≈ 3,0 para un profesor de composición
  (el crítico dio 3,6 y 3,25). El progreso desde la línea base está en la forma, el bajo y el plan tonal. La huella que
  queda desde lb02 es **la melodía en blanca–negra y el piano como relleno de un acorde por compás**.

Consecuencia: invertir más en forma tiene rendimiento decreciente. La palanca está en la **textura del piano**, el
**ritmo del tema**, la **escritura idiomática de la cuerda** y el **vocabulario armónico y cadencial**. Es justo lo que
la base de conocimiento cubre peor, y en prosa, sin notación.

### Tesis 2. La evaluación mide si se cumple la doctrina, no si la música es mejor

Es la tesis más importante, porque el usuario está fuera del bucle y los evaluadores son el bucle.

**Circularidad, por gravedad:**
1. **Claude juzga a Claude** en todas las compuertas que deciden: el crítico, J2, el ancla y el falsificador.
   `critico-musical.md` no fija `model:`, así que hereda el modelo del compositor. El proyecto ya diagnosticó que el sesgo
   está en el gusto del modelo (0/24 de maestro frente a pastiche), y aun así J2 está arriba de la jerarquía. El juez de
   otra familia (Gemini, audio) solo desempata y vota en una minoría de pares.
2. **Compositor y jueces leen lo mismo.** El crítico lee `rubrica.md`, `ejemplos-resueltos.md`, `dos-voces.md`,
   `piano.md`, `obra-completa.md` y `anticliches.md`, como el compositor. Los ejemplos resueltos de J2 son los que estudia
   el compositor en F5–F7. Se premia el cumplimiento.
3. **El banco FLIP/STAY codifica el método.** Los FLIP son «regreso literal», «bajo clavado» o «B con el ritmo de A», lo
   que el método prohíbe. Pasar el banco (39/40) prueba que J2 comparte la doctrina y detecta diferencias locales: localiza
   el diff en 38 de 38. No prueba que la doctrina produzca mejor música. Además, el banco se construyó con las obras con
   las que se afinó el método.
4. **Las licencias son una vía de escape.** El compositor silencia avisos que él mismo justifica: 62 en el Rondó, 12 en
   el Nocturno. Nadie las audita.
5. **Hay umbrales puestos para que pase el andamio** (lento-canto por encima de Mendelssohn op. 30/6).

**Muestras y ruido:**
- «Gana 2–0» es un par en dos órdenes, con un intervalo al 95 % de [0,34; 1]. J2 frente al menor, 12/17, da [0,47; 0,87];
  J0, sin ejemplos, saca lo mismo (72 %).
- El crítico tiene un ruido de unos ±0,3: la segunda ronda con un crítico nuevo **baja** la nota (Nocturno 3,5 → 3,25;
  Largo 3,4 → 3,1; Romanza 3,5 → 3,1). La diferencia entre 3,5 y 3,6 no significa nada.
- **El crítico no ordena como el usuario:**

  | Obra | Crítico | Usuario |
  |---|---|---|
  | En vela | 3,25 | 4,0, su favorita |
  | Primera luz | 3,5 | 2,6 |
  | Csárdás frente al Rondó | 3,75 frente a 3,6 | prefiere el Rondó |
  | Humoresque y Rondó | 3,6 las dos | los separa claramente |

  A ciegas, puso 3,9 a las tres nuestras, que el usuario distingue bien.
- **No hay ningún conjunto retenido** para el panel, ni intervalos de confianza sistemáticos, ni registro de la versión del
  modelo que juzga. Un cambio de versión de Claude cambiaría a la vez compositor y juez, y nadie lo notaría.

**Corpus de calibración, con sesgos:**
- es de Mutopia y sobre todo piano solo (~101 de 186; cuerda y piano, ~32);
- la clase «menor» es piano pedagógico (82 de 83 piezas son de piano), así que el eje maestro–menor confunde calidad con
  dificultad e instrumentación;
- la clase «LLM» son pastiches de Claude: el negativo es «Claude en otro proceso»;
- hay transcripciones tecleadas por Claude entre los maestros (Vivaldi/Nachez, Fauré);
- Rieding, un menor, está entre los maestros;
- hay casillas de carácter con 9 o 15 obras, donde el P90 es la segunda obra más alta.

**Lo que no mide nadie:**
- el idiomatismo instrumental (solo se miden registros);
- la legibilidad para un intérprete;
- la calidad del plan tonal;
- el desarrollo motívico a gran escala;
- el interés de la interpretación;
- que el audio realice lo escrito (balance real);
- el carácter reconocible;
- el ritmo dentro del tema;
- la originalidad, o «nombre»;
- la fiabilidad entre oyentes humanos;
- la deriva de los jueces.

En una frase (auditoría de evaluación): **el proyecto mide muy bien si una versión cumple su doctrina y si deja de sonar a
LLM. Todavía no mide, con muestras suficientes ni con jueces independientes, si es mejor música.**

### Tesis 3. Las reglas crecen por parches aprendidos de una sola obra

- `SKILL.md` (533 líneas) es una crónica: 2 → 2.1 (Scherzo) → 2.2 (Vals) → 2.3 (Nocturno). Cada versión nace de **una**
  obra y corrige el defecto de la anterior leída «a la escala equivocada». Es el péndulo que el propio proyecto describe:
  la «superficie quieta» del 2 se leyó como «superficie pobre».
- **La misma cifra, en muchos ficheros**: «2 veces en 32 c.» está en 11, «3,5 ritmos» en 7 y «≥ 2,5 c.» en 6. Eso trae
  deriva y contradicciones:
  - la regla de la octava, en tres versiones (la de F4 es la simplificada);
  - el techo de tempo de 144, cuando `caracteres.md` propone hasta 152–168;
  - el tema que vuelve «≥ 3 veces» o «≥ 2»;
  - la cima «nueva, una 3.ª por encima» o «que vuelve con el tema»;
  - correcciones de `esquemas-de-frase.md` sin aplicar a `esquemas.md`;
  - avisos «por construir» que ya existen.
- **El plan modelo** (`artefactos/plan.toml`), que el LLM imita, **contradice el método vigente**: la m.d. sin voz
  interior, el regreso rearmonizado con N6 ff, octavas y registro agudo (el clímax que corona con todo) y un comentario que
  solo conoce el 2.1.
- **Carga de contexto**: el SKILL, las 19 referencias de la tabla y la memoria suman ~4.300 líneas, 315 KB y ~90 mil
  tokens. Solo F6 nombra 11 referencias. A eso se suman los **40–80 juicios J2 por obra**, cada uno un subagente.
- **Ninguna prueba de regresión del método.** Cuando el 2.3 entra para lo lento, nadie comprueba que el Vals o el Rondó
  no habrían salido peor. Eso choca con dos memorias: «no conformarse… no fijar reglas a la primera» y «visión global, no
  microarreglos».

### Tesis 4. El generador en Python como medio de escritura

Desde el Scherzo, las obras se escriben con scripts: `gen_obra.py`, `gen_v3.py` y `gen_v4.py` (3.879 líneas en 15
ficheros). Cada compás es un registro con `v` (violín), `d` (m.d.), `i` (m.i.), `h` (cifrado), `p`, `ped` y `t`
(cabecera de `gen_v4.py`).

**Ventajas:**
- las versiones salen baratas, lo que encaja con «elegir, no pulir»;
- el bloque que se repite es idéntico de verdad;
- la tabla de cifrados va alineada.

**Riesgos:**
- La **unidad de pensamiento es el compás vertical**: una celda por instrumento y por compás. Las líneas que cruzan la
  barra, las voces interiores que se mueven a otro ritmo, las anacrusas, las imitaciones desfasadas y las figuraciones que
  cambian dentro del compás son incómodas en ese formato.
  - Es exactamente la superficie que critican los jueces: «el bajo de A ataca una vez por compás», la m.d. muda, el tema
    en blanca–negra.
  - No es una prueba de causalidad, pero el formato y el defecto coinciden.
- Los generadores viven en `obras/*/candidatos/`, sin pruebas ni biblioteca común (`lyb.escribir`).

No hay que prohibirlo: hay que **decidir qué escribe el generador** (el esqueleto, la forma, los bloques que se repiten) y
**qué se escribe como línea** (la melodía, la voz interior, la figuración), y medir la diferencia (§4, H3.4).

### Tesis 5. Lo que se oye y lo que se entrega

- **Sonido ≈ 6/10 frente a una grabación de cámara.** Los límites son de las muestras:
  - Sonatina tiene una sola capa de dinámica: p y f cambian el volumen, no el timbre;
  - el vibrato del violín es un LFO fijo de ±30 cents;
  - el del violonchelo está grabado y no se controla;
  - el legato es un fundido;
  - el piano SF2 no tiene muestras de *release*, ruido de pedal ni medio pedal;
  - hay una sola IR para todas las fuentes;
  - **la viola suena con GeneralUser**, y los dos violines del cuarteto usarían la misma muestra.
- **El intérprete** es sólido en lo grueso (Todd, Friberg y jerarquía de fronteras), pero:
  - el carácter sale de **buscar palabras** en el plan («vals», «tarantela»);
  - sus referencias son de piano solo;
  - el CV del tempo (6–8 %) queda por debajo del publicado (13–20 %);
  - nunca se ha comparado con grabaciones del mismo repertorio, y eso que `alinear_audio.py` ya lo permitiría;
  - si falla, entra el intérprete anterior **en silencio**.
- **La partitura es de trabajo, no una edición:**
  - sin particellas (ningún `\book` en el repositorio);
  - 0 arcos escritos y sin digitaciones;
  - el pedal impreso no coincide con el que suena;
  - armaduras repetidas sin cambio de tonalidad (19 en el Vals v4);
  - `composer = "Compositor"`;
  - número de compás en cada compás;
  - el vals marcado en negra;
  - ninguna comprobación de tocabilidad según el tempo (largo del arco, cambios de posición y saltos por segundo).

  Un músico real no podría tocarla sin rehacer la edición.
- **La verdad humana** es un oyente, que no es músico, con kits de 4 a 6 piezas. Además, el Scherzo, el Nocturno, el Vals
  v4 y la Csárdás revisada están sin escuchar, y los cuestionarios numéricos de cinco obras escuchadas están vacíos.

---

## 3. Lagunas del conocimiento (lo que vería un profesor de composición)

| Tema | Estado | Qué falta |
|---|---|---|
| Plan tonal y modulación | Superficial (`armonia.md:86-101`) | Transición modulante compás a compás, enarmonía por la 7.ª disminuida y la 6.ª aumentada, nota común entre mediantes, neutralización, secuencia modulante, cómo elegir la región de B |
| Cromatismo romántico tardío | Superficial (8 viñetas) | Conducción por semitono, ómnibus, 7.ª disminuida de nota común, relaciones PLR, la 6.ª aumentada como bisagra, pedales cromáticos. Hoy no alcanza para Fauré, Franck o Brahms |
| Contrapunto imitativo y desarrollo | Casi nulo | Canon breve, fugato, stretto, combinación de motivos, la sección de desarrollo (pre-núcleo, núcleo, retransición). **Requisito de la obra mayor** |
| Ritmo y métrica | Superficial en la skill (Krebs solo en `docs/`) | Hipermetro, hemiolia con intención, disonancia métrica y **el ritmo dentro del tema** |
| Transiciones, retransiciones y codas | Cifras sin procedimiento | Tipos de transición, la cesura media; las técnicas T20–T22 y T29–T31 se quedaron en `oficio-forma-global.md` |
| Cuerda idiomática | Superficial–media | Posiciones y cambios, reparto del arco según dinámica y registro, *bariolage*, acordes viables, viola, armónicos artificiales |
| Piano | Medio (§8 excelente) | Pedal: medio pedal, *una corda*, *sostenuto*, pedal según el registro. Figuraciones por género con su tocabilidad |
| Géneros lentos | Superficial | No hay un `caracteres.md` de lo lento: nocturno, romanza, elegía, berceuse, siciliana, canción sin palabras. Las cifras de lo lento siguen siendo [H] |
| Estilos | Solo `estilos/romantico.md` | Neoclásico (el perfil del usuario lo pide), clásico y barroco fuera del modo modelo |
| Balance de conjunto | Superficial | Trío con piano, viola y piano, cuarteto (8 líneas) |
| Dinámica y agógica escritas | Delegadas en `interpretar.py` | Dónde va el regulador en la frase, jerarquía de *rit.*, indicaciones de carácter |
| **Notación** | Casi inexistente | Ni un par «antes y después» en LilyPond. Las reglas son de banda o negativas: sirven para comprobar, no para generar |

**Lo que hay y no se usa:**
- `esquemas-de-frase.md` no lo cita nadie;
- `estilos/romantico.md` solo entra por un comodín;
- las ~60 lecturas solo entran a través de `gramatica.md`.

---

## 4. Qué hacer: hoja de mejoras por horizontes

Cada mejora lleva el coste (B bajo, M medio, A alto) y cómo se valida. El orden dentro de cada horizonte es el de
impacto.

### H0. Asegurar y ordenar (horas)

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 0.1 | **Subir `h9` a GitHub** y abrir la PR a `main`. Hoy 111 commits viven solo en este disco. Después, *push* al cerrar cada sesión | minutos | `git ls-remote` muestra `h9` |
| 0.2 | Corregir el catálogo: el Nocturno tiene 64 compases, no 151 (son segundos); el Vals ya se escuchó; la Csárdás revisada | B | Lectura |
| 0.3 | CLAUDE.md al día: H7 ya está fusionada, `revelar h6` está hecho, el estado dice 14-12 y cuenta cosas del 15 | B | Lectura |
| 0.4 | Las deudas de medida: cuestionarios vacíos (Humoresque, Tarantela, Rondó, Csárdás, Vals), el kit `ejes-piloto` sin revelar, las obras sin escuchar | B (y el tiempo del usuario, cuando quiera) | `resultados.md` por kit |
| 0.5 | Limpiar los dos `.idx` huérfanos de `.git` | B | `git count-objects -v` sin avisos |

### H1. Medir de verdad: romper el juez circular (la prioridad)

Sin esto, todo lo demás se optimiza a ciegas. El principio, que ya está en `vision-de-conjunto.md`, es: **lo que funciona
compara con obras reales**. Falta aplicarlo a los propios jueces.

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 1.1 | **Escala Bradley–Terry global con intervalos.** Todas las obras, versiones y referencias reales en una sola escala. Acumula los juicios de J2, del audio y de los humanos, con un sesgo por juez (orden, familia). Los pares se eligen de forma adaptativa (la máxima información por juicio). **Ninguna afirmación de mejora sin un intervalo que excluya el empate**: se acabó el «gana 2–0» | M | Predecir juicios fuera de muestra (log-loss) mejor que el azar y que el crítico |
| 1.2 | **La bóveda: un conjunto retenido congelado.** Unos 60 pares con respuesta conocida por vías ajenas a Claude: maestro frente a menor **de la misma instrumentación**, revisiones con veredicto humano externo y FLIP diseñados por alguien que no ha leído el método. Va fuera del árbol que leen los subagentes, con hash en el repositorio y un script que solo devuelve agregados. Sirve para **aceptar** un juez o un prompt, nunca para afinarlo | B–M | Registro de accesos; la brecha entre el acierto en la bóveda y en el banco mide el sobreajuste |
| 1.3 | **Un juez que no sea Claude.** Candidatos: verosimilitud bajo un modelo simbólico preentrenado en música clásica (NotaGen o un transformer sobre ABC/MIDI); *embeddings* de CLaMP 3 con un clasificador ligero de maestro, menor y LLM; otro LLM de otra familia **con corrección del sesgo de orden** (Codex se descartó por elegir el primero el 83 % de las veces; contar solo los juicios coherentes en los dos órdenes quizá lo salve). Solo entra en el panel si pasa el banco, la bóveda y la correlación con humanos | M | Banco FLIP/STAY, bóveda (1.2) y humanos (1.4) |
| 1.4 | **Músicos externos (5–10).** Alumnos de conservatorio superior o profesores. Pares a ciegas con la misma cadena de audio y, aparte, el PDF. Unos 40 pares por ronda, con obras reales poco conocidas para que no las reconozcan. No es el usuario: respeta «usuario fuera del bucle» y da por fin una verdad con la que medir J2, el crítico y el evaluador | M–A (logística o dinero: **decisión del usuario**) | Alfa de Krippendorff ≥ 0,4; un 10 % de pares repetidos |
| 1.5 | **Independencia de materiales.** Lo que lee el compositor y lo que leen los jueces se separa: los ejemplos resueltos de J2 no pueden ser los que estudia el compositor, y el crítico no debe leer `obra-completa.md` ni `anticliches.md` (que juzgue la música, no el cumplimiento). Además, las rutas y claves de los kits, fuera de las carpetas que leen los subagentes | B | Repetir la calibración del crítico (H4 y obras reales) y comparar |
| 1.6 | **El ruido de cada juez, medido.** Test-retest del crítico (la misma obra 3 veces) y de J2. Una diferencia por debajo de ese ruido no se usa para decidir | B | Desviación típica por juez, publicada en el tablero |
| 1.7 | **Tablero longitudinal con canarios.** Por obra y versión: avisos, z por familia, la posición en la escala 1.1, crítico, licencias por cada 100 c., LUFS y PQ, **con la versión de cada modelo juez y la fecha**. Diez pares canario que se vuelven a juzgar en cada cambio de modelo o de prompt | B–M | Alarma si un canario cae fuera de su intervalo |
| 1.8 | **Presupuesto y auditoría de licencias.** Licencias por cada 100 compases en el tablero, con un tope (el P90 de las obras aceptadas). Un juez ciego revisa una muestra (compás y aviso, sin la justificación) | B | Fracción de licencias rechazadas; el Rondó, con 62, es el primer caso |
| 1.9 | **Preregistro** de cada calibración nueva (métrica, percentil, n mínima ≥ 30 por casilla; si no, aviso «informativo») y Holm o FDR cuando se exploran muchos rasgos, como ya se hizo en memorabilidad | B | Qué fracción de las reglas actuales sobreviviría |
| 1.10 | **Pruebas de mutación del analizador.** Mutaciones automáticas sobre obras **del corpus**, no nuestras: quintas sembradas, bajo clavado graduado, figura repetida. Sensibilidad y especificidad por aviso, a qué intensidad salta. Los avisos sin sensibilidad pasan a informativos. Las regresiones que hoy se saltan solas si falta el JSON, que fallen | B–M | Sensibilidad ≥ 0,8 a la lesión perceptible mínima |
| 1.11 | **Rehacer el corpus de calibración.** La cuerda con piano, al menos un tercio (OpenScore CC0, IMSLP de dominio público con conversión a MusicXML). Menores de **cuerda y piano** (Dancla, Seitz, Küchler, Bériot, Hermann), no piano pedagógico. Fuera de los maestros, las transcripciones tecleadas por Claude y Rieding. ≥ 30 obras por casilla | M | Recalibrar `calibracion-caracter` y ver cuántos umbrales se mueven más de un 20 %; AUC maestro–menor por instrumentación |

**Cambio de objetivo que se sigue de esto.** La meta «crítico ≥ 4» se sustituye por **«en la escala 1.1, el intervalo de
nuestra obra se solapa con el de las reales del mismo carácter, también para los jueces externos (1.3 y 1.4)»**. La nota
del crítico sigue sirviendo para **encontrar defectos**, no para medir el nivel.

### H2. Consolidar el método (antes de añadir más reglas)

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 2.1 | **Canon único de reglas** (`references/reglas.toml` o `.md`). Una entrada por regla: id, escala, carácter, cifra, fuente, solidez ([S]/[H]/[P]) y el aviso que la comprueba. Los demás ficheros citan el id y no repiten la cifra. Las crónicas «Corregido el…» pasan a `integracion-metodo-2.md`. Se resuelven las contradicciones del §2, tesis 3 | M | Ninguna cifra duplicada (grep); una prueba que compare el canon con los umbrales de `herramientas/` |
| 2.2 | **`SKILL.md` sin historia y con paquetes de lectura** por fase y por carácter (lento y rápido), de ≤ 600–800 líneas cada uno, extraídos del canon | M | Líneas leídas por obra: de ~4.300 a ≤ 2.000, sin que empeoren los avisos de F8 ni la posición en la escala |
| 2.3 | **Planes modelo nuevos**: `plan-lento.toml` y `plan-rapido.toml`, que cumplan el método vigente y estén realizados en un `.ly` que pase el analizador | B–M | `validar_plan` y `analizar` sin avisos de voz interior ni de rearmonización |
| 2.4 | **El examen fijo de encargos: prueba de regresión del método.** Son 4–6 encargos cortos (32–48 c.) y fijos: lento cantabile, vals, rápido brillante, danza en compás compuesto, y uno de violonchelo y otro de violín. Cada versión del método **los vuelve a componer todos** y se miden en la escala 1.1 frente a reales del mismo carácter. Una regla nueva entra solo si el examen no empeora en ningún carácter. Es lo que separa «aprender de una obra» de «sobreajustarse a una obra» | M–A (tokens) | El mismo examen versión a versión; la curva por carácter con sus intervalos |
| 2.5 | **Contabilidad de coste**: tokens y juicios por obra, y por fase. Hoy son 40–80 J2 por obra. El panel se puede abaratar con pares adaptativos (1.1) y con el juez no-Claude (1.3) como primer filtro | B | Coste por obra en el tablero |

### H3. Subir la superficie (la palanca musical)

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 3.1 | **Biblioteca de texturas en notación**, sacada de las lecturas. Por género y carácter, 4–8 compases de LilyPond de dominio público: el dúo tenor–bajo en 10.as bajo un halo, la figura con la nota que canta, el contracanto en los huecos, el tema en el piano con la cuerda en contrapunto, el vals de concierto con la m.d. viva, el ff de cámara (acordes completos, bajo en octavas). Con cada una, su versión «nuestra» (el Nocturno, el Vals) y lo que cambia. Es la forma de `piano.md` §8 llevada a notas | M | Experimento con y sin la biblioteca en F6, medido en la escala 1.1 y con el aviso `[piano socio]` |
| 3.2 | **El ritmo del tema, calibrado.** Un aviso sobre la variedad de figuras de la melodía principal (IC rítmico del tema, figuras distintas por 8 c., anacrusa y síncopa), calibrado por carácter. En F5, un suelo: el Vals pasó el ancla con blanca–negra en 11 de 16 compases. Lo pide la quinta revisión (§5.3) | B–M | El aviso salta en el Vals v4 y no en ≥ 90 % de los temas del corpus de anclas |
| 3.3 | **Cuerda idiomática y partitura que se toca.** Arcos (`\upbow`/`\downbow` al empezar las frases), la ligadura de arco distinta de la de fraseo, una cuerda como color (sul G, sul C), dobles cuerdas expresivas, posiciones; avisos de largo de arco según la dinámica y de cambios de posición o saltos por segundo, con pruebas sembradas | M | Pruebas sembradas; idiomatismo del crítico ≥ 4; la lectura de un instrumentista (1.4) |
| 3.4 | **Generador: esqueleto sí, superficie a mano.** Experimento: el mismo esqueleto (forma, bajo y cifrado) en dos versiones, la superficie generada por compás y la superficie escrita como líneas (melodía, voz interior y figuración que cruzan la barra). Se miden en la escala 1.1. Si gana la escrita, el generador se limita al esqueleto y a los bloques repetidos, en una biblioteca común con pruebas | M | Escala 1.1 con intervalo; `[piano sin voz interior]` |
| 3.5 | **Vocabulario cadencial y armónico.** Graduar las llegadas: la Cad64 y la 6.ª aumentada solo en las cadencias fuertes, ≤ 2 por obra. Usar los esquemas (Prinner, Fonte, Monte, cadencia evitada) desde `esquemas-de-frase.md`, hoy sin citar | B | `[cadencia de fórmula]`, `[fórmulas]` y la originalidad de los jueces externos |
| 3.6 | **Voz propia.** Un rasgo armónico o rítmico elegido y cultivado de obra en obra (la hoja de ruta lo deja pendiente desde el 14-12). A la vez, `huella.py` vigila que la «mano» no se vuelva receta | B | El usuario deja de oír «hechas igual»; la huella sin desviaciones compartidas de \|z\| > 1 |
| 3.7 | **Llevar una obra querida a su techo** antes de abrir otra: el Vals v4 o el Rondó, con 3.1–3.3 y la compuerta de revisión | M | Escala 1.1 frente a valses reales; la escucha del usuario cuando quiera |

### H4. Ampliar el oficio (camino de la obra mayor)

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 4.1 | `references/plan-tonal.md`: modulación paso a paso, con cifrados; secuencias modulantes; cromatismo por voces; plantillas de regiones para 2–5 min. Hay que destilar T8 y T23 de `oficio-forma-global.md` | M | Banda de `[diatonismo plano]` y `[cromatismo de catálogo]`; jueces externos |
| 4.2 | `references/caracteres-lentos.md`, a la par que `caracteres.md`, con modelos de cámara (Fauré, Dvořák op. 75, Schumann op. 28 y op. 73) y las [H] de lo lento convertidas en [S] | M | El próximo lento, en la escala, a la altura de Schumann op. 28/2 |
| 4.3 | `references/desarrollo.md`: imitación entre la cuerda y el piano, canon breve, fugato, stretto, combinación de motivos y forma sonata en pequeño, con ejemplos de las lecturas (Beethoven op. 69, la *Kreutzer*) | M | Un desarrollo de 30–40 c. frente a desarrollos reales en la escala 1.1 |
| 4.4 | `references/ritmo-y-metrica.md` y procedimientos para las costuras (transición, retransición, coda) | B–M | Costuras juzgadas en pares; menos «cambios que no entendí» |
| 4.5 | **Diversidad deliberada**:<br>- estilo neoclásico (el perfil del usuario lo pide; hoy no hay ni un perfil);<br>- piano solo, trío con piano y viola (con su sonido, §H5);<br>- más obras en mayor (9 de 13 están en menor);<br>- más violín, que es lo que el usuario prefiere. | M | Catálogo; la huella entre obras |
| 4.6 | **Obra mayor** (sonata o suite con material compartido entre movimientos), **cuando el examen 2.4 muestre dos caracteres a la altura de las reales en la escala 1.1**, no cuando el crítico pase de 3,6 | A | Escala 1.1 por movimiento y jueces externos |

### H5. Lo que se oye y lo que se entrega

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 5.1 | **Partitura de edición**:<br>- particellas con `\book`, `\compressMMRests`, notas guía y pasos de página;<br>- sin armaduras repetidas (que lo avise el analizador);<br>- metadatos reales;<br>- números de compás por sistema;<br>- el pedal impreso igual al que suena;<br>- el vals en ♩. | B–M | PDF por instrumento; lectura de un músico (1.4) |
| 5.2 | **Exportar a MusicXML** (desde `eventos.tsv` o python-ly) para abrir las obras en MuseScore o Dorico, y para que las lean jueces y herramientas externas | M | Abrir en MuseScore sin errores |
| 5.3 | **El carácter como campo tipado** en `plan.toml`, validado, en lugar de palabras clave para el intérprete. Y que el intérprete **falle de forma visible**, sin el respaldo silencioso | B | `test_interpretar` igual; el validador rechaza un carácter desconocido |
| 5.4 | **Calibrar el intérprete con grabaciones reales** del mismo repertorio, con `alinear_audio.py`: mapas de tempo de 10–20 grabaciones de cuerda y piano. Como cota superior, el «trasplante de agógica» (el tempo humano sobre nuestro MIDI) | M | Correlación de las curvas de IOI por pulso; A/B a ciegas entre crudo, interpretado y trasplante |
| 5.5 | **Salamander en SFZ con sfizz** (*release*, ruido de pedal), con el pedal real del intérprete. Gratis, CC BY 3.0, ~700 MB. Ya estaba en la lista | B | Audiobox como alarma y A/B a ciegas |
| 5.6 | **Viola y dos violines distintos** (Sonatina «Violin» para el I, viola en SFZ calibrada). Es requisito de la plantilla de cuarteto | B | `soundfonts.py --pila` sin GeneralUser |
| 5.7 | **Salto de timbre** (**decisión del usuario**, porque cuesta dinero): SWAM para la cuerda (modelado, encaja con las curvas de CC del intérprete) o Pianoteq para el piano, con DawDreamer (GPL-3) como anfitrión sin pantalla. Antes de pagar, comprobar las licencias y el render por línea de órdenes. **No se adopta si no gana con claridad a ciegas** | M + licencias (~150–300 € por instrumento; precios por confirmar) | A/B a ciegas en 3 obras |
| 5.8 | FLAC de 24 bits para archivo y kits a ciegas; el limitador, a ≤ 2 dB en cámara | B | `medir_sonido.py` |

### H6. Ingeniería (sostener todo lo anterior)

| # | Mejora | Coste | Validación |
|---|---|---|---|
| 6.1 | **Núcleo común**: `nucleo/midi.py` (hoy dentro de `interpretar.py`), `eventos.py` y `estadistica.py`. `leer_eventos` está repetido 4 veces, `percentil` 7 y `_sonando` 5. Borrar `interpretar_anterior.py` (1.664 de sus 1.691 líneas están repetidas) | M | Todas las pruebas en verde; el MIDI interpretado, idéntico byte a byte con la semilla fija |
| 6.2 | **La producción no importa de `docs/`**: `evaluador.py`, `calibrar_bajo.py`, `calibrar_gramatica.py`, `banco_flip_stay.py` y `juez_audio.py` leen de `docs/investigacion/`. Hay que pasar a `herramientas/` el código y los datos que usan | B–M | grep: ningún `docs/` en los import de `herramientas/` |
| 6.3 | `pyproject.toml` con versiones fijadas y sin `sys.path.insert` (hay 33); `tools/manifest.json` con URL y SHA-256, comprobado al arrancar (la calibración depende de las muestras exactas) | B | Instalación limpia en otra carpeta y el mismo MP3 |
| 6.4 | pytest con el marcador «necesita tools» y una CI mínima. Que no fallen en silencio las pruebas que hoy se saltan. Sin `sys.exit` dentro de funciones de biblioteca (`compilar.py`) | B–M | CI en verde |
| 6.5 | `docs/ARQUITECTURA.md`: el flujo `.ly → eventos → MIDI → intérprete → pistas → sala`, qué módulo manda en qué y qué es experimental. Más un índice de `docs/investigacion/` que distinga lo vigente, lo superado y lo descartado | B | Una sesión nueva retoma el trabajo sin leer 65 ficheros |

---

## 5. Orden recomendado y qué no hacer

**Secuencia propuesta** (las próximas tandas de trabajo; cada una con su medida):
1. **H0 entero.** El *push* de `h9`, que pide el usuario, es lo único urgente de verdad.
2. **Medir antes de mejorar (H1).** En este orden:
   - **1.1** (la escala), **1.6** (el ruido) y **1.7** (el tablero): son baratos y cambian cómo se leen todos los
     resultados;
   - **1.5** (la independencia), **1.8** (las licencias) y **1.2** (la bóveda);
   - **1.3** (el juez no-Claude) y **1.11** (el corpus);
   - **1.4** (los músicos externos), cuando el usuario lo decida.
3. **Consolidar (H2):** 2.1–2.3 y después **2.4, el examen de encargos**, que fija la línea base del método actual.
4. **Superficie (H3):** 3.1, 3.2 y 3.4 como experimentos medidos con el examen y la escala; 3.3 y 3.5 como reglas;
   después, 3.7.
5. **Oficio (H4)** y **edición y sonido (H5)** en paralelo, por líneas de investigación (memoria «línea paralela»): H5
   apenas choca con la composición. H6, poco a poco, a la vez que lo demás.

**Qué no hacer:**
- **No añadir reglas aprendidas de una sola obra** sin pasar el examen 2.4. El péndulo 2 → 2.3 es el aviso.
- **No perseguir la nota del crítico.** Su ruido es de ±0,3, no ordena como el usuario y comparte el material del
  compositor.
- **No abrir más estudios teóricos sueltos** mientras no exista el juez externo: su conclusión no se podría validar.
- **No dar por «ganada» una comparación sin intervalo**, ni a la obra real que el juez reconoce.
- **No adelantar la obra mayor.** Sin desarrollo, contrapunto y plan tonal en la base (H4) ni un juez fiable (H1), solo
  multiplicaría los defectos de superficie por tres movimientos.

---

## 6. Decisiones que son del usuario

**Tomadas el 15-12-2026:**
- **`h9` subida** a GitHub y PR a `main`.
- **Músicos externos (1.4): no, por ahora.** La verdad independiente de Claude se busca sin personas: el juez no-Claude
  (1.3), la bóveda (1.2) y la escala con intervalos (1.1). La concordancia con humanos queda sin medir; es el límite que
  hay que declarar en cada resultado.
- **Gasto en sonido (5.7): solo tras probar y oír, y empezando por lo barato** (matizado el mismo día). 300 € es mucho:
  primero, opciones gratuitas o de 10–20 €, y pruebas temporales que se oigan en una comparación a ciegas.
  Investigado en [sonido-opciones-compra.md](sonido-opciones-compra.md): Accurate-Salamander 6.3 (gratis, en sfizz),
  SWAM v3 en su prueba de 15 días (99 $ por instrumento si gana) y Pianoteq en prueba como techo del piano.
  Se compra solo lo que gane a ciegas. Mientras tanto siguen 5.5, 5.6, 5.4 y 5.8.
- **Estilo neoclásico (4.5): sí.**
- **Cambio de meta: sí.** Ya no se persigue «crítico ≥ 4». La meta es que, en la escala 1.1, nuestras obras se acerquen a
  las reales del mismo carácter, también para los jueces que no son Claude. El crítico sirve para encontrar defectos.

Las preguntas originales eran:

1. **Subir `h9` y abrir la PR** a `main`.
2. **Músicos externos (1.4)**: si se buscan (alumnos o profesores de conservatorio, conocidos, un panel de pago) y con
   qué presupuesto. Es la única forma de tener una verdad independiente de Claude y del propio oyente.
3. **Gastar en sonido (5.7)**: SWAM o Pianoteq, tras una prueba a ciegas.
4. **La diversidad de estilo (4.5)**: abrir el neoclásico, que el perfil inicial incluía, o seguir en el romántico.
5. **Si la meta pasa** de «crítico ≥ 4» a la escala frente a reales con jueces externos (H1, «cambio de objetivo»).

---

## 7. Indicadores del sistema (para el tablero)

| Indicador | Hoy | Meta |
|---|---|---|
| Posición de cada obra en la escala Bradley–Terry frente a reales del mismo carácter | no existe | intervalo que se solapa con el de las reales |
| Concordancia de cada juez con los músicos externos | no medible | conocida para cada juez; en el panel solo los que superen un umbral fijado antes |
| Acierto de cada juez en la bóveda frente al banco | no existe | brecha dentro del intervalo |
| Ruido del crítico y de J2 (test-retest) | desconocido (~±0,3 estimado) | medido; ninguna decisión por debajo de él |
| Licencias por cada 100 compases | Rondó ~34; Nocturno ~19 | ≤ P90 de las obras aceptadas |
| Tokens y juicios por obra | ~90 mil de lectura y 40–80 J2 | la mitad, con paquetes de lectura y pares adaptativos |
| Examen de encargos (2.4), por carácter | no existe | no empeora con ninguna versión del método |
| Cuerda con piano en el corpus de calibración | ~17 % | ≥ 33 % |
| Partituras con particellas y arcos | 0 | todas las entregadas |
| Commits sin subir | 111 | 0 al cerrar cada sesión |

---

## Fuentes de esta revisión

- Documentos: `docs/investigacion/vision-de-conjunto.md`, `docs/hoja-de-ruta-maestria.md`,
  `.claude/skills/compositor/SKILL.md`, `obras/catalogo.md`, `memoria/*.md`,
  `docs/investigacion/panel-jueces.md`, `integracion-metodo-2.md` §9, `docs/calibracion-obras-reales/resultados.md` y
  `obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`.
- Cuatro auditorías de solo lectura (conocimiento, evaluación, obras y sonido/código), con citas de ruta y línea; las
  afirmaciones de más peso se comprobaron a mano (lista al principio).
- Comprobaciones con git: `git rev-list --count origin/main..h9` = 111; `git ls-remote` sin `h9`.
