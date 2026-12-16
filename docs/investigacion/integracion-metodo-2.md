# Integración del método 2: qué cambió en la skill y qué lo respalda

Fecha: 15-12-2026. Rama `h9`. Este documento recoge la reescritura del método de composición
(«versión de método 2») con lo que sobrevivió a la investigación de H9. Detrás están la tercera
revisión de [vision-de-conjunto.md](vision-de-conjunto.md) (§4, lo que se integra) y los estudios que
cita cada fila. Las herramientas (`analisis_bajo.py`, `validar_plan.py`, `artefactos/plan.toml`) las ha
cambiado otro agente a la vez; aquí solo se documentan.

**Método 2.1** (mismo día, tras el Scherzo del reloj): el principio de §1 se reescribe como «identidad
reconocible, capas que cambian debajo», con techos de repetición, suelos de vocabulario y la elección entre
particellas enteras. Cada cambio, su fichero y su dato, en el §7.

**Método 2.2** (tras el Vals del último baile): el ancla del tema, la escala de cada regla y el clímax que
conserva el carácter, en el §8.

**Método 2.3** («por carácter», tras el Nocturno de las dos orillas): lo lento se lee aparte, en el §9.

**Método 2.4, «canon»** (el mismo día, tras la revisión experta): una refactorización sin contenido musical nuevo.
Un solo canon de reglas con sus cifras, `SKILL.md` sin historia, paquetes de lectura por carácter, planes modelo
lento y rápido, y el registro común de juicios con la escala Bradley–Terry como única vía para decir que una obra
gana a otra. En el §10.

## 1. La idea

El maestro está en una **banda**, entre dos rivales que fallan por lados opuestos:
- **el compositor menor** repite de más, deja el bajo clavado en I–IV–V y gasta la cima;
- **el pastiche de LLM** lo varía todo, arpegia, rearmoniza cada repetición y pasea el bajo.

El método 2 compone **de arriba abajo**, escribe **la melodía y el bajo juntos como dúo** dentro de la
banda, mantiene **la superficie quieta y la estructura activa**, pone **el esfuerzo donde se oye** y
**elige entre versiones** en lugar de pulir.

| Fase | Método 1 | Método 2 |
|---|---|---|
| F1 | 3 rasgos técnicos | además, la obra real de andamio y su mapa de repeticiones; un rasgo del bajo |
| F2 | concepto, clímax, escalones de registro | además, la idea germinal (con 3 derivadas); un clímax que se gana y no corona |
| F3 | secciones | además, el mapa de repeticiones: qué bloque vuelve y la única cosa que cambia |
| F4 | plan armónico: cifrar y sacar el bajo resultante | **dúo**: plan del bajo (`[secciones.bajo]`), línea de fondo, nota contra nota, armonía leída con la regla de la octava |
| F5 | candidatos sobre la armonía; puntuar 1–5 | candidatos **como dúo**; elegir con `evaluador.py --frente-a` y J2 |
| F6 | textura; particella de melodía y bajo | particella = el dúo de toda la obra, con candidatos en la costura y el clímax; la quietud del bajo se justifica con una capa que se mueve |
| F7 | escribir sección a sección | igual; las repeticiones se copian y cambian solo lo del mapa |
| F8 | analizador | además, los avisos de bajo y el informe del evaluador (diagnóstico) |
| F9 | crítico con la rúbrica | crítico con la pregunta de autenticidad, ejemplos de los dos lados, el informe del evaluador y un aviso sobre su sesgo de movimiento; cada revisión pasa la compuerta |
| F10–F11 | entrega y escucha | igual; el cuestionario queda preparado, sin pedir la escucha para validar |

## 2. Cambios, fichero a fichero

| Cambio | Fichero | Estudio que lo respalda |
|---|---|---|
| F4 pasa a «Dúo»: plan del bajo, línea de fondo, nota contra nota y armonía leída; reglas 8–10 nuevas | `SKILL.md` | `bajo-como-linea.md` §4–§5 (con el método, 3 medidas fuera de banda frente a 23; más cerca del maestro en 6 de 6) |
| El método del dúo: bandas del bajo por pulso y estructurales, tipos de línea, regla de la octava, pedales con medida, la quietud justificada, la repetición del bloque, los avisos | `references/dos-voces.md` (nuevo) | `bajo-como-linea.md` §1–§5, `bajo-como-linea/metodo-dos-voces.md`, `discriminador-armonia-capas.md` §5, `sencillez-justa.md` |
| Candidatos para las frases clave; evaluador por pares; J2 en dos órdenes; compuerta de revisión; el esfuerzo donde se oye | `references/elegir-versiones.md` (nuevo) | `evaluador-banda.md` (20/20 frente al LLM; 5/10 frente al menor; J2 al 71 %), `calibracion-discriminacion/resultados.md` §5–§6 |
| Ejemplos resueltos de los dos lados para el crítico, sin obras de la prueba apartada (lista de exclusiones) | `references/ejemplos-resueltos.md` (nuevo) | `calibracion-discriminacion/resultados.md` §8–§10 (autenticidad con ejemplos: 6/8; sin ellos 4/7; la pregunta de calidad, 0/24), fichas N1, N2 y P08 de `sencillez-justa/`, `exp3/ejemplos-resueltos.md`, `evaluador-banda/datos/particion.json` |
| La melodía, reescrita: línea de fondo (prolongar 1–3 notas), la primera frase gira, miembros de Reicha emparejados, la duración como expresión, el salto del maestro, el arpegio con oficio, la cima que no corona, repetir y cambiar en el sitio conocido; F5 con candidatos como dúo | `references/melodia-y-motivo.md` | `teoria-melodia.md` §3.3 y §6 (38 pares), `melodias-nota-a-nota.md` (P1–P12; §7), `discriminador-superficie.md` |
| Quitado el «salto de 6.ª con recuperación» (salto del pastiche); la forma de arco ya no es la norma | `melodia-y-motivo.md` §1, §3, §10; `estilos/romantico.md` §3; `anticliches.md` | `teoria-melodia.md` §3.3 y §6 |
| Contrario u oblicuo, sin preferir el contrario; el contrario, colocado en la llegada | `conduccion-voces.md` §1, §4, §5; `melodia-y-motivo.md` §9 | `bajo-como-linea.md` §2 (pastiche 0,44 frente a 0,30 del maestro; sin oblicuo) |
| La armonía se lee en el dúo (regla de la octava); el pedal se declara en el bajo; el 5 cromático, una vez por período | `armonia.md` §8 | `bajo-como-linea.md` §1–§2 (465 cadencias: 22 % frente a 8 %) |
| La repetición inmediata es del bloque entero, con un cambio colocado; la rearmonización, una decisión; matiz del género solista con piano; «superficie quieta, estructura activa» | `forma.md` §3 (rondó), §6, §9; `obra-completa.md` §4, §12.3; `melodia-y-motivo.md` §4, §8 | `discriminador-armonia-capas.md` (23 pares a 0; 64 % frente a 19 %), `sencillez-justa.md` (`estructura`: menor 0,64 < maestro 0,77 < pastiche 1,08) |
| El estribillo ya no se «varía en cada regreso» | `forma.md` §3; `caracteres.md` §8.3; `estilos/romantico.md` §7 | `anatomia-obras-redondas-corpus.md` (71 % de regresos literales) |
| La cima: no gastarla ni rondarla sin el tema; puede volver con él; no corona con todo a la vez; se gana con una línea o por sorpresa; el récord de registro, en un punto formal | `obra-completa.md` §9, §15; `composicion-global.md` §3, §4, §6; `melodia-y-motivo.md` §3; `enganche.md` §4, §7; `anticliches.md`; `rubrica.md` | `melodias-nota-a-nota.md` P6 (19 de 28), `sencillez-justa.md` E2 (Burgmüller, 2/2), `exp3/ejemplos-resueltos.md` (Q60, Q94), `gramatica.md` §17–§18, `gramatica-tanda2.md` T26–T27 |
| La frase: pocas olas, miembros emparejados; ya no «una culminante al 60–75 % de cada frase» | `composicion-global.md` §4 | `teoria-melodia.md` §6.4–§6.5 |
| La particella es el dúo de toda la obra; 7 preguntas (nueva: el bajo en banda y la quietud justificada) | `composicion-global.md` §6; `SKILL.md` F6 | `bajo-como-linea.md` §3–§5 |
| Rúbrica: el regreso literal no resta; el clímax coronado de manual, 3 como mucho; la pregunta de autenticidad; el sesgo de movimiento; comprobaciones 13–15 (bajo, repetición, evaluador) | `references/rubrica.md` | `resultados.md` §8–§10; `bajo-como-linea.md` §3 (el juez prefiere el dúo del pastiche 9/12); `evaluador-banda.md` §4 |
| El crítico lee primero los ejemplos resueltos, contesta la pregunta de autenticidad, lee `evaluador.txt` y vigila su sesgo de movimiento | `.claude/agents/critico-musical.md`; `artefactos/critica.md` | los mismos |
| Vara del crítico: «regreso transformado» → «reconocible con un cambio colocado»; el bajo que se queda con sentido | `repertorio-referencia.md` §2 (Bach) y §4 | `anatomia-obras-redondas-corpus.md`; `bajo-como-linea.md` |
| Vicios nuevos: bajo inquieto, bajo clavado, plantilla de bajo, contrario por sistema, textura separada, rearmonizar cada repetición, cadencia cromática en cada período, salto de manual, arpegio en cada compás, cima coronada | `anticliches.md` | `bajo-como-linea.md`, `discriminador-armonia-capas.md`, `teoria-melodia.md` |
| «Transformado» en el modelo barroco = entero en otra tonalidad o registro (ritornello), no variado en cada vuelta | `autenticidad.md` §1; `SKILL.md`, modo modelo | `autenticidad.md` §2 (bloques transportados) |
| Notas de fusión: cómo se lee cada patrón con el método 2 | `lecturas/gramatica.md`, `lecturas/gramatica-tanda2.md` (solo la nota) | — |
| Artefactos: `tematico.md` con candidatos como dúo y comparaciones; `investigacion.md` con la obra de andamio y su bajo; `encargo.md` con la versión del método | `artefactos/` | — |
| Manual: referencias nuevas, orden del proceso, §14 (dúo primero, elegir, el esfuerzo donde se oye), §15 (cinco contradicciones nuevas), §16, §17 | `obra-completa.md` | los de arriba |

## 3. Campos y avisos nuevos (los ha hecho el agente de herramientas)

**`plan.toml`.** `[obra] version_metodo = 2` y, al final de cada sección, `[secciones.bajo]`:

| Campo | Qué es |
|---|---|
| `salida` | nota de salida del bajo, en español con octava: `"re3"`, `"fa#2"` |
| `meta` | nota de llegada (la de la cadencia) |
| `grave` | punto más grave de la sección |
| `tipo` | `grados` · `pedal` · `arpegio` · `cromatico` · `saltos` · `mixto` |
| `duo` | cómo se relaciona con la melodía (texto) |
| `repite_de` | opcional: la sección anterior cuyo bloque se repite |

`validar_plan.py` comprueba las alturas, el catálogo de tipos y `repite_de`. Avisa si falta el bajo
en una sección con método 2, o si todas las secciones tienen el mismo tipo.

**`analizar.py`** (`herramientas/analisis_bajo.py`, con umbrales por carácter de los maestros del
corpus):

| Aviso | Qué mide |
|---|---|
| `[bajo inquieto]` | el lado del LLM: cambia en demasiados pulsos, casi nunca repite, o va en contrario de manual sin oblicuo |
| `[bajo clavado]` | el lado del menor: repite de más o casi no cambia; no cuenta `tipo = "pedal"` |
| `[bajo saltarín]` | demasiados tritonos, 6.as y 7.as; no cuentan `saltos` ni `arpegio` |
| `[plantilla de bajo]` | la misma progresión lineal en casi todas las frases distintas |
| `[repetición rearmonizada]` | la mayoría de las repeticiones de la melodía cambian de armonía |

Se retiró `UMBRAL_LITERAL` de `analisis_oficio.py`, que castigaba repetir sin cambio la melodía y el
bajo. `[regreso]` queda solo para el bajo calcado **bajo otra melodía**.

## 4. Contradicciones resueltas

| Regla vieja | Dónde estaba | Qué queda |
|---|---|---|
| Movimiento contrario como preferencia general | `conduccion-voces.md` §1 y §4; `melodia-y-motivo.md` §7 | Contrario u oblicuo (Fux completo); el oblicuo, en 1 de cada 3–4 pulsos estructurales; el contrario, en la llegada |
| «Salto de 6.ª con recuperación por grado» | `melodia-y-motivo.md` §1, §2 y §8; `estilos/romantico.md`; `anticliches.md` | El salto del maestro: 5.ª–8.ª, a contratiempo, a nota breve, de vuelta al centro; el de manual es un vicio |
| Rearmonizar las repeticiones para darles interés | `melodia-y-motivo.md` §6; `forma.md` §6 | Se repite el bloque; la rearmonización, una vez y colocada |
| Variar cada regreso o el estribillo | `forma.md` §3; `caracteres.md` §8.3; `estilos/romantico.md`; `rubrica.md`; `repertorio-referencia.md` | El tema vuelve reconocible con un cambio audible y colocado; el regreso literal no resta |
| Escalera de cimas de sección; un único culminante reservado | `composicion-global.md` §3; texto de `[cima reservada]`; `melodia-y-motivo.md` §2 | Récords de registro en puntos formales (a menudo la cima del tema en otra octava); no gastar ni rondar la cima sin el tema; no coronar con todo a la vez |
| Una culminante por frase, al 60–75 % | `composicion-global.md` §4; `melodia-y-motivo.md` §2 | Pocas olas, una dirección; miembros emparejados |
| Forma de arco como norma | `melodia-y-motivo.md` §2 | Una opción; la primera frase gira en ámbito estrecho |
| El cifrado como entrada y el bajo como resultado | `SKILL.md` F4; `armonia.md` §8 | El dúo primero; el cifrado se lee en él |
| El clímax «suma la cima en registro, dinámica, armonía y densidad» | `rubrica.md`; `enganche.md` §4 | Los ejes los suma el pasaje, no una nota; la cima se gana |

## 5. Lo que no entra

- **Las «notas decisivas» como teoría.** Cambiar la nota decisiva por la «correcta» se nota menos que
  cambiar una de control (16/24 frente a 21/24, `melodias-nota-a-nota.md` §7). Queda como patrón de
  forma: repetir y cambiar en el sitio conocido.
- **Larson y Hindemith como reglas.** Las fuerzas de Larson (magnetismo, inercia) no separan al
  maestro del pastiche (`teoria-melodia.md` §3.1), y el «fondo que avanza por grados» de Hindemith no
  se repite en validación (§6.3): sirven para describir, no como discriminadores
  (`vision-de-conjunto.md`). La línea de fondo queda como indicio, sin medida que perseguir.
- **El juez LLM solo, para el bajo.** Premia el movimiento (`bajo-como-linea.md` §3). El bajo se valida
  con las bandas y, si hay juez, con la pregunta de capas.
- **El evaluador como objetivo o para ordenar obras enteras.** Es un diagnóstico para escoger entre
  versiones del mismo pasaje; contradice al usuario en lo rápido (`evaluador-banda.md`).

## 6. Pendiente, fuera del alcance de esta reescritura

- `memoria/errores-frecuentes.md` aún dice «Regreso de A copiado una octava más alto → al menos 2
  procedimientos de `forma.md` §6». Debe decir: un cambio colocado, uno o dos procedimientos.
- `artefactos/plan.toml` (del agente de herramientas): su `[motivo]` de ejemplo empieza con «un salto de
  6.ª ascendente en anacrusa», el salto de manual. Conviene cambiarlo por un motivo que gire en torno a
  una nota o con un salto de maestro.
- El texto del aviso `[cima reservada]` (`analisis_global.py`) aún sugiere «cimas de sección que suban
  en escalones». La skill lo manda leer como «cada récord en un punto formal»; mejor cambiar el texto.
- `docs/investigacion/calibracion-bajo.md` (umbrales de `analisis_bajo.py`): lo cita la herramienta y
  lo escribe el agente de herramientas.
- `evaluador.py` no tiene una opción para guardar el informe: se redirige a
  `salida/<slug>/evaluador.txt`.
- Falta validar el método 2 con una obra completa: dúo, candidatos, crítico nuevo y la compuerta de
  revisión, y comparar a ciegas con las obras del método 1.

## 7. Método 2.1 (15-12-2026)

**Qué pasó.** La primera obra del método 2, el Scherzo del reloj
(`obras/2026-12-15-scherzo-del-reloj/evaluacion.md`), corrigió el sesgo de la máquina y se pasó al lado del
compositor menor: repetición anidada, regresos sin cambio debajo, bloques todos múltiplos de 8 y una superficie
pobre (pocos ritmos en el bajo, poca armonía por compás, nada más rápido que la negra). Evaluador −2,63 (Rondó
−2,41), J2 prefiere el Rondó en los dos órdenes, crítico 3,0 en tres rondas (Rondó 3,6). El estudio
[metodo-2-1.md](metodo-2-1.md) lo mide contra el corpus rápido (22 maestros, 20 menores) y propone 8 cambios (§8);
aquí se integran. La causa, en una frase: el Scherzo no repite más que un maestro en total; repite **a la vez** y
**sin mover nada debajo**.

**El principio, dicho de nuevo.** «Superficie quieta, estructura activa» se leyó como «superficie pobre». Queda
como **identidad reconocible, capas que cambian debajo**, escrito en las dos direcciones (no lo cambies todo; no lo
repitas todo igual) y con **vocabulario rico dentro de su banda, por carácter**. `version_metodo` sigue en 2: el
validador pide un entero y el 2.1 no añade campos obligatorios (solo `cambia`, opcional).

| Cambio | Ficheros | Dato que lo respalda (`metodo-2-1.md`) |
|---|---|---|
| El principio, en las dos direcciones: el bloque se reconoce y en cada regreso interno cambia al menos una capa debajo de la melodía, el bajo primero, unas 2 de media; la repetición inmediata dentro del tema sigue repitiendo el bloque con un cambio hacia la meta | `SKILL.md` (cabecera, regla 9, F3.2); `obra-completa.md` §4 y §15; `forma.md` §6 (procedimiento 8: bajo nuevo); `dos-voces.md` §7; `enganche.md` §6; `anticliches.md` | §3: en 60 regresos internos de los maestros, el 15 % sin ningún cambio (menores, 46 %); bajo 75 %, textura 62 %, armonía 58 %; media 2,35 capas (menores 1,35). §6: J2 y el evaluador eligen la particella que cambia una capa en cada regreso (c > b > a) |
| Techo de densidad: la misma unidad de 4 c., idéntica en todas las capas, ≤ 2 veces en 32 c. (scherzo, minueto), ≤ 3 en un rondó; la de 8, ≤ 2 en 64; nada de repetición anidada | `SKILL.md` F3.3 y tabla; `obra-completa.md` §4 (tabla); `forma.md` §6 y §9; `caracteres.md` §0 (tabla por tipo); `composicion-global.md` §6 (pregunta 3) | §3: P90 de los maestros 2,9 (scherzo 2, minueto 2,2, rondó 3); Scherzo v2, 4; particella c, 1 |
| Asimetría: una unidad que no sea múltiplo de 4 en cada sección de ≥ 16 c. (atasco, compresión, extensión, elisión) | `SKILL.md` F3.3; `forma.md` §7 y §9; `composicion-global.md` §4; `anticliches.md` | §2: op. 69, 6 de 11 unidades no múltiplo de 4; v2, ninguna; b y c, 62 % de frases no múltiplo de 4, y los jueces citan el atasco y la reexposición comprimida |
| Suelos de vocabulario por 16 c., en lo rápido: bajo ≥ 3,5 ritmos; armonía que cambia en ≥ 80 % de los compases (sin pedales); ninguna figura en > 60 % de los tramos; una capa más rápida que el pulso, al menos antes del clímax | `SKILL.md` regla 9 y F6.4; `obra-completa.md` §12.3 (tabla); `dos-voces.md` §5; `caracteres.md` §0; `anticliches.md` | §4: maestros P10 3,55 / 0,79 / P90 0,63; v2 y v3, 2,7–2,9 / 0,70–0,74 / 0,67–0,70; el crítico y los dos J2 de la v3, «138 compases de negras» |
| En lo rápido, la sorpresa va en la forma, no en la nota | `SKILL.md` F3.3; `enganche.md` §6; `obra-completa.md` §12.3 y §15; `rubrica.md` | §4: entropía de la predicción, maestros rápidos 2,10 frente a menores 2,69 |
| Elegir a gran escala: 2–3 particellas con mapas distintos de repetición, de asimetrías y de qué capa cambia en cada regreso, con J2 en los dos órdenes y el evaluador; es la elección que más pesa | `SKILL.md` regla 10 y F6.1; `elegir-versiones.md` (cabecera, §3, §7 nuevo); `obra-completa.md` §14; `composicion-global.md` §6; `artefactos/tematico.md` (tabla de particellas) | §6: a, b y c con el mismo material; J2 c > b > a en los dos órdenes, sin reconocimiento; el evaluador, igual (forma −1,02 → +0,46 → +0,69) |
| Las elecciones locales (tema, costura, clímax) se quedan, pero decide J2: el evaluador no las distingue | `SKILL.md` regla 10 y F5.5; `elegir-versiones.md` §2; `melodia-y-motivo.md` §10; `obra-completa.md` §14 y §16 | `evaluacion.md`, punto 3: Δ 0,00 en tres clímax, empates en la costura y la puerta |
| F5, prueba de potencial de desarrollo (fragmentar, secuenciar, cambiar de modo) como aviso de riesgo; el tema tiene que dar material; no elegir solo por el dúo de 16 c. | `SKILL.md` F5.4–F5.5; `melodia-y-motivo.md` §1, §2, §10, §11 (nuevo); `artefactos/tematico.md`; `anticliches.md` | §5: el tema elegido quedó 10.º y 12.º de 12 (1,5); B, 2,5; alturas distintas de la cabeza ~ potencial, ρ +0,73 (dirección +0,59, ámbito +0,57); no separa maestros de nuestros temas (2,75 frente a 2,92): aviso, no filtro |
| El clímax se gana con una línea que sube; nada del acompañamiento por encima de la cima; no ocho compases de pedal con una melodía que baja | `SKILL.md` F2.4; `obra-completa.md` §9; `composicion-global.md` §6 (pregunta 1) | §7: mejora 1 del crítico de la v3; J2, «clímax sin preparar» |
| J2 siempre con el texto sin `--plan`, las dos versiones generadas igual, y una búsqueda que comprueba que el kit es ciego | `SKILL.md` (herramientas, J2, F9.1); `elegir-versiones.md` §4 (pasos 1–2) | §7: con etiquetas del plan, el Rondó gana en los dos órdenes y un juez avisó del kit; sin ellas, empate |
| El crítico comprueba la densidad, qué cambia en cada regreso y el vocabulario por carácter, y no premia la repetición sin cambio debajo (el sesgo contrario al del movimiento) | `.claude/agents/critico-musical.md`; `rubrica.md` (nota 2.1, coherencia formal, comprobaciones 8 y 16–18, sesgo contrario); `artefactos/critica.md` (bloque «Repetición y superficie»); `SKILL.md` F9.3 | §3–§4 y las tres críticas del Scherzo (3,0): «19 frases de 8», «la misma figura de estudio», «138 compases de negras» |
| Ejemplo resuelto N3: la v2 del Scherzo frente a su particella c (repetición anidada frente a un mapa con capas que cambian); el Scherzo, apartado de futuras pruebas | `ejemplos-resueltos.md` (N3, nota de P08, tabla III con filas de forma y superficie, tercera pregunta, lista de apartadas) | §6: J2 en los dos órdenes y evaluador de acuerdo; la trampa por los dos lados (la c sigue siendo del menor en la superficie) |
| Campo opcional `cambia` en las secciones que regresan: qué capas cambian debajo y dónde | `artefactos/plan.toml`; `obra-completa.md` §4 | — (el validador no lo comprueba; no da error) |

**Lo que no entra.**
- **Bandas por carácter en el evaluador** (§8 del estudio): es de `herramientas/evaluador.py`, que mantiene otro
  agente. La skill ya pide leer las cifras por carácter (`obra-completa.md` §12.3, `caracteres.md` §0).
- **Cifras para lo lento.** El estudio solo midió lo rápido. En lo lento vale el principio; los números, como
  orientación.
- **Un aviso automático de densidad, de regreso sin cambio y de vocabulario.** Hoy se cuentan a mano (F8.4) o con
  el guion del estudio (`docs/investigacion/metodo-2-1/capas_m21.py`). Queda en `obra-completa.md` §17 como
  comprobación por construir.

**Pendiente.**
- Validar el 2.1 con una obra nueva, con las particellas alternativas desde F6 y los suelos de vocabulario desde la
  primera versión, y compararla a ciegas con el Rondó (sin usar el Scherzo, que ya es ejemplo).
- `memoria/errores-frecuentes.md`: añadir la repetición anidada y la superficie pobre del Scherzo (fuera del
  alcance de esta integración).
- La instrucción de J2 (`docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`) podría pedir la pregunta de
  «qué cambia debajo en cada regreso» junto a la de capas.

## 8. Método 2.2 (15-12-2026)

**Qué pasó.** El Vals del último baile (`obras/2026-12-15-vals-del-ultimo-baile/evaluacion.md`) es la primera obra
del 2.1.
- La forma queda en banda: el evaluador da +0,99 en forma.
- Empata con el Rondó, pero pierde 0 a 2 con un vals real.
- El crítico le da 3,5 y responde «no» a la pregunta de autenticidad.

Los jueces y la crítica señalan cuatro cosas: el tema es una fórmula transportada, las cadencias llegan todas igual,
el piano cambia de papel cada 1,6 compases y la apoteosis pierde el vals en bloques. La cuarta revisión de
[vision-de-conjunto.md](vision-de-conjunto.md) (§3) lo resume: el cuello de botella ha pasado de la forma a la
gramática local y al tema, y las reglas se leen a la escala equivocada.

**El ancla, probada antes de implantarla** ([ancla-tema.md](ancla-tema.md)).
- **La prueba.** Los tres candidatos de F5 y el A1 final, cada uno frente a dos mazurcas de Chopin (op. 6 n.º 1 y
  op. 33 n.º 1), con J2 en los dos órdenes: 16 juicios.
- **Los reales ganan los 10 juicios válidos.** Ningún candidato habría pasado el ancla, así que F5 habría escrito
  otros en lugar de elegir A: otra decisión.
- **Por qué se descarta también la atribución equivocada.** Los 3 juicios que eligieron A lo tomaban por una obra
  célebre (*Mascarada* dos veces, Chaikovski una).

| Cambio | Ficheros | Dato que lo respalda |
|---|---|---|
| **Ancla del tema.** Cada candidato, frente a 2–3 temas reales del mismo carácter, con J2 en los dos órdenes. Los reales salen del corpus: el mismo carácter, fuera de `particion.json`, ni el andamio ni los célebres ni los ya reconocidos. Se transportan y se cortan a 16 c. Se descarta el juicio que nombra una obra. El que pierde con todos los reales no se elige; como mucho, dos tandas | `SKILL.md` (regla 11, F5.5, tabla); `elegir-versiones.md` §8 (nuevo), §2 y §6; `melodia-y-motivo.md` §10 (paso 6 y pregunta nueva); `artefactos/tematico.md` (tabla del ancla); `docs/investigacion/ancla-tema/montar_ancla.py` | `ancla-tema.md` §3–§4: 0 de 10 para los nuestros; el parecido con *Mascarada*, en F5 y no en F6; el tema final también pierde (0 de 3) |
| **La escala de cada regla**: una tabla con cada regla del método 2 y del 2.1 y su escala (nota, compás, frase, sección, regreso u obra), con la mala lectura conocida | `references/escalas.md` (nuevo); `SKILL.md` (regla 12, tabla F3 y F6); `obra-completa.md` (cabecera, §4, §11, §15); `composicion-global.md` §5 y pregunta 5 | Vals: la matriz leída compás a compás (el piano cambia de papel cada 1,6 c.; el corpus, cada 2,9); Scherzo: «repite el bloque» en todas las escalas |
| **La regla 9 frente a `[repetición rearmonizada]`.** El aviso mira la repetición inmediata dentro del tema, que repite el bloque; la regla 9, cada regreso interno de una sección, con el bajo o la textura primero, y la armonía solo por el bajo nuevo. La licencia del aviso va por compases, no en bloque | `SKILL.md` (regla 9, F8.1); `escalas.md`; `obra-completa.md` §4 y §15 | Vals: el aviso al 62 %, con licencia en bloque («es la regla 9») |
| **La matriz de contraste, por sección**: una fila por sección; la figura del piano, ≥ 2,5 c.; el cambio, en las costuras y los regresos | `SKILL.md` (F3.4, F6.3, F6.6); `composicion-global.md` §5; `obra-completa.md` §11 | El corpus: 2,9 c. por figura (lento 4,0; rápido 2,0); el Vals, 1,6 |
| **El clímax conserva el carácter en su textura** (en un vals, el bajo en el 1 y el acorde en el 2–3) y se escribe con 2–3 candidatos que decide J2 | `SKILL.md` (regla 10, F6.2, F7.4, tabla); `obra-completa.md` §9; `elegir-versiones.md` §2; `artefactos/tematico.md` (tabla del clímax) | Crítica 2 del Vals, mejora 1 (c. 77–88); el evaluador no separa clímax (Δ 0,00 en el Scherzo) |
| **Avisos de gramática en F8**: `[cadencia de fórmula]`, `[sin apoyaturas]`, `[diatonismo plano]`, `[cromatismo de catálogo]`, `[piano cambiante]`, `[salto de manual]`. Los ha hecho otro agente (`herramientas/analisis_gramatica.py`; umbrales en `calibracion-gramatica.md`); aquí solo se documentan | `SKILL.md` F8.1; `obra-completa.md` §17 | Vals: seis cadencias por Cad64–V7, un A1 diatónico, ninguna apoyatura en el tiempo fuerte, el salto de 6.ª 12–17 veces |
| **El crítico F9** comprueba si el tema tiene «nombre» o es una fórmula, la escala de los cambios, las cadencias de fórmula y que el clímax conserve el carácter | `.claude/agents/critico-musical.md`; `rubrica.md` (comprobaciones 19–22); `artefactos/critica.md` (bloque nuevo); `SKILL.md` F9.3 | Las dos críticas del Vals ya lo veían, pero sin una comprobación obligatoria. En la ronda 2 no se aplicó ninguna de sus 3 mejoras |

**`version_metodo`.** Sigue en 2. `validar_plan.py` acepta solo enteros de 1 a `METODO_ACTUAL = 2`, y el 2.2 no
añade campos obligatorios. Si las herramientas suben `METODO_ACTUAL`, la skill puede pedir `version_metodo = 3`.

**Lo que no entra.**
- **Un ancla para el clímax o la costura.** El dato solo cubre el tema. El clímax se elige entre candidatos propios,
  con J2.
- **Umbrales de escala nuevos.** La tabla de `escalas.md` asigna escalas a las reglas que ya existen; no añade
  cifras.

**Pendiente.**
- **Un control positivo del ancla.** Hay que pasar por ella el tema del Rondó o el de la Tarantela. Si tampoco ganan
  a ningún real, el ancla solo bloquea, y hay que relajarla: por ejemplo, que pase el que gana o empata en un orden
  con algún real.
- **Más valses y danzas en 3/4** fuera de la prueba en el corpus. Hoy solo quedan dos mazurcas de Chopin. Descargar
  requiere el permiso del usuario.
- **La instrumentación delata.** Los jueces ven «violín y piano» frente a «piano solo». Una reducción común
  (melodía, bajo y ritmo del acorde) lo evitaría, pero con dos voces J2 tiene sesgo de movimiento: hay que medirlo
  antes.
- **Vals v3** con el método 2.2: un tema nuevo que pase el ancla, el clímax con el vals debajo y las llegadas
  graduadas.

## 9. Método 2.3, «por carácter» (15-12-2026)

**Qué pasó.** El Nocturno de las dos orillas (`obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`) es el primer lento
del 2.2: la prueba de generalidad.
- La forma queda en banda.
- Gana a «En vela» (J2, 2 de 2 en preferencia) y pierde con Schumann, op. 28 n.º 2 (confianza 4).
- Crítica: 3,5 y después 3,25.

El método 2.2 da la forma, pero no la textura del dúo lento. Además, cuatro reglas sacadas de lo rápido chocan en lo
lento.

**Lo que se midió** (eventos del corpus; scripts sueltos, no herramientas):
- **La m.d. en los dúos lentos reales** (Dvořák, op. 75 n.º 1–4; Mozart, K. 379; Fauré, op. 16 y op. 78; Bach, BWV 1017;
  Händel, HWV 361 y 370):
  - muda en el 0–5 % de los compases (K. 478, cuarteto con piano: 15 %);
  - llena el 50–99 % de los pulsos en que el solista no ataca;
  - «En vela»: 0 % y 84 %. El Nocturno: **61 % y 18 %**.
- **El clímax en los lentos** (53 con dinámicas; medida gruesa: la nota más aguda con la dinámica máxima):
  - mediana 52 %, cuartiles 25–72 %; 8 pasan del 80 %;
  - los líricos con el clímax en el regreso, 68–79 % (Chopin, op. 27 n.º 2; Mendelssohn, op. 19 n.º 6 y 85 n.º 1;
    Schumann, op. 28 n.º 2; Dvořák, Largo).
- **El contraste rítmico de B en los lentos**: 0,37 [P10 0,13], ya en `calibracion-forma.md`. Muchos maestros lentos no
  cambian el ritmo en B.
- **Lectura de partituras** (`partitura_texto.py`) de Schumann, op. 28 n.º 2; Dvořák, op. 75 n.º 4; Mendelssohn, op. 19
  n.º 6; Chopin, op. 27 n.º 2; Mozart, K. 379, Adagio, y Fauré, *Sicilienne*. Salen cuatro técnicas:
  - el dúo tenor–bajo en 10.as bajo un halo;
  - la figura que lleva la armonía con una nota que canta;
  - el contracanto en los huecos;
  - el tema en el piano con la cuerda en contrapunto.

  Y los B de Schumann, Dvořák y Mendelssohn contrastan por textura y segunda voz con la misma célula.

| Cambio | Ficheros | Dato que lo respalda |
|---|---|---|
| **La voz interior del piano en lo lento, por sección.** Cada sección dice qué hace la m.d. con una línea propia: voz interior por grados, nota que canta en la figura, contracanto en los huecos o el tema. Se mueve cuando el solista se queda, al pulso estructural o más lenta, y no dobla la melodía en su ritmo. El aviso `[piano sin voz interior]` lo ha hecho otro agente (`herramientas/analisis_voz_interior.py`; umbrales en `calibracion-caracter.md`): aquí solo se documenta | `piano.md` §8 (nuevo), §3; `SKILL.md` (F1.2, F6.3, tabla F6, F8.1); `escalas.md`; `obra-completa.md` §11; `dos-voces.md` §6 | La m.d. muda: 0–5 % en los dúos reales, 61 % en el Nocturno; las dos críticas y tres jueces; Schumann gana por «el dúo en décimas» |
| **El contraste de B por carácter.** En lo rápido, el pie propio; en lo lento, al menos dos columnas de la matriz, una de ellas la textura con una segunda línea que canta. El ritmo propio, opcional | `escalas.md` (fila y § «Por carácter»); `SKILL.md` F3.5 y F8.1 | B lento: 0,37 [P10 0,13]; Schumann, Dvořák y Mendelssohn; el coral de negras del Nocturno (c. 25–37) y las dos críticas |
| **La primera exposición del tema no cuenta** para «una unidad no múltiplo de 4 por sección»; en lo lento, el período 8 + 8. El crítico no lo penaliza | `SKILL.md` F3.3; `escalas.md`; `obra-completa.md` §4; `rubrica.md` 17; `artefactos/critica.md` | Nocturno: A1 8 + 8 y nadie lo reprocha; el resto, 6, 13, 13 y 10 |
| **El clímax en lo lento**: en B (~40–60 %) o en el regreso del tema (~68–85 %, con una coda ≥ 10 %). No se adelanta para entrar en el 60–75 % del validador | `SKILL.md` F2.4; `escalas.md`; `obra-completa.md` §9; `rubrica.md` 22 | Mediana lenta 52 %; los líricos con el clímax en el regreso, 68–79 %; el Nocturno, 81 %, sin reproche |
| **El color en lo lento**: el color de paso (dominantes secundarias, iv prestado, el semitono de la voz interior), por 16 c.; el color firma, una vez en el clímax, y antes como mucho sembrado como nota | `SKILL.md` F4.4; `escalas.md`; `piano.md` §8 | Nocturno: quitar la N6 de c. 16 dio `[diatonismo plano]` 3,8 < 3,9 |
| **El ancla en lo lento**: nunca en la tonalidad del andamio ni con su figura. 9 reales lentos nuevos en `corpus-anclas.toml`: 6 en 6/8 o 12/8 y 3 cantabile de cámara | `SKILL.md` F5.5; `elegir-versiones.md` §8; `repertorio/corpus/anclas-lista.toml`; `repertorio/corpus-anclas.toml` | Nocturno: 5 de 12 juicios descartados por el op. 30/6; un solo real lento, menor y compuesto fuera de la prueba |
| **El crítico** comprueba en lo lento la voz interior del piano por sección y el contraste de B por textura (comprobaciones 23–24), y no penaliza la exposición cuadrada ni el clímax tardío en el regreso | `.claude/agents/critico-musical.md`; `rubrica.md` 17, 22–24; `artefactos/critica.md` | Las dos críticas del Nocturno ya lo veían, sin una comprobación que lo pidiera |

**Las anclas nuevas** (Mutopia, dominio público; tubería `repertorio/corpus/anclas.py`; Scheme revisado: solo
`define-music-function` de maquetación y una tabla de volúmenes MIDI en D 774):
- **6/8 y 12/8:**
  - Mozart, K. 428, II, y K. 498, I (el clarinete, transportado a sonido real, como violín);
  - Schubert, D 774, D 120 y D 162 (lieder; la voz, como melodía, en un pentagrama rehecho con `musica`);
  - Bach, BWV 1031, II (flauta y guitarra; la guitarra, como bajo).
- **Cantabile de cámara:** Mozart, K. 458, III; Haydn, op. 76 n.º 4, II, y n.º 5, II.
- **Descartados:**
  - Schubert, D 498, y Schumann, op. 48 n.º 5: 4/4 y 2/4, de 10–11 compases;
  - Fauré, op. 56: 2/4, *Allegretto*;
  - Schubert, D 296, y Mozart, K. 519: no compuestos;
  - y los de `temas.toml`: Ries, D 882 y la Romance op. 36 de Saint-Saëns.

**`version_metodo`.** Sigue en 2: el 2.3 no añade campos obligatorios.

**Pendiente.**
- **El validador** avisa del clímax fuera del 60–75 % también en lo lento. Debería mirar el carácter, o el sitio del
  regreso (herramientas).
- **`interpretar.py`** toma «più mosso» como *stretta* también en lo lento (`evaluacion.md`, punto 7).
- **Los avisos de bajo y acompañamiento en la barcarola** (`[bajo]` rejilla, `[acompañamiento]` ≥ 12 c.) castigan al
  propio andamio: recalibrarlos por carácter es del agente de herramientas.
- **Probar el 2.3**: el Nocturno v2 (la voz interior en A1 y la TR sin romper el bloque, la segunda línea en B y
  el ancla con los reales nuevos) o un lento nuevo. Éxito: no perder con Schumann, op. 28 n.º 2, en J2.
- **Las medidas del clímax y de la m.d.** salen de scripts sueltos: si el 2.3 se sostiene, pasarlas a una
  calibración por carácter.

## 10. Método 2.4, «canon» (15-12-2026)

**Qué es.** Una consolidación, no un método nuevo. Ninguna regla se añade, se quita ni cambia de cifra, salvo para
resolver una contradicción entre ficheros; cada una se resolvió a favor de la fuente más reciente y mejor medida, y
se anota abajo. Lo pidió la revisión experta (`revision-experta-sistema.md`, H2.1–H2.3 y 1.5): el método estaba
repartido en 5.000 líneas, con la misma cifra escrita en varios sitios y a veces distinta, y la historia de cada
versión mezclada con las instrucciones.

### 10.1 El canon

- **`.claude/skills/compositor/references/reglas.toml`**: **119 reglas**, una entrada por regla, con su `id`
  (familias `proc`, `eleg`, `forma`, `rep`, `tema`, `mel`, `duo`, `bajo`, `arm`, `cad`, `tex`, `piano`, `sup`,
  `clim`, `coda`, `tempo`, `reg`, `eng`, `mod`), el enunciado, la escala, el carácter, la cifra, la solidez
  ([S] medida, [H] heurística, [P] provisional), las fuentes, las fases, el aviso que la comprueba y, si se conoce,
  la mala lectura a otra escala. 61 umbrales de `herramientas/` van atados a su regla.
- **Los demás ficheros citan el id** entre comillas invertidas y no repiten la cifra. `obra-completa.md` se queda
  como el tratado de las pruebas (las medidas del corpus de donde sale cada regla); su cabecera dice que, si una
  cifra suya difiere, manda el canon.
- **`herramientas/pruebas/test_canon.py`** comprueba:
  - que el TOML es válido, sin ids repetidos y con valores admitidos, y que las fuentes existen;
  - que cada umbral atado tiene en `herramientas/` el valor del canon (se leen las constantes y, para el
    validador, el texto de la condición), y que la cifra de la regla lo dice cuando la relación es «igual»;
  - que todo id citado en la skill y en el crítico existe;
  - que los bloques generados de los paquetes están al día (`--regenerar` los reescribe);
  - que no reaparecen fuera del canon las cifras que más se repetían (densidad, suelos de vocabulario, figura del
    piano, piano socio, voz interior, ideas por minuto, tempo por encima del techo, «gana 2–0»);
  - los presupuestos de lectura y que `artefactos/plan.toml` es el plan modelo lento.

### 10.2 Lectura por obra

- **`SKILL.md`**, de 533 a 347 líneas: el orquestador sin la crónica de versiones, con los ids en cada paso.
- **Paquetes por carácter**, `references/paquetes/lento.md` (514 líneas) y `rapido.md` (519): una guía de fase a
  fase de lo que cambia en ese carácter y el bloque del canon con sus reglas, generado.
- **Planes modelo**, `artefactos/plan-lento.toml` (el Nocturno en re menor, puesto al día: la voz interior de la
  m.d. en A, el contracanto en B, A2 como regreso interno con la melodía literal y otro bajo y otra textura, el
  clímax armónico con la N6 como color firma y la figura que sigue meciendo) y `artefactos/plan-rapido.toml` (un
  rondó en si♭ de 96 compases, con las cuentas de materiales, regresos y asimetrías en la cabecera). Los dos pasan
  `validar_plan.py` con 0 errores y 0 avisos. `artefactos/plan.toml` es copia exacta del lento: lo usa
  `test_validar_plan`.
- **Antes**: SKILL.md y todo lo que la tabla de fases mandaba leer (semillas, estilo, memoria, repertorio,
  obra-completa, enganche, anticliches, composicion-global, forma, caracteres, escalas, dos-voces, armonía,
  melodía, elegir-versiones, ejemplos, cuerdas, piano, convenciones, conducción y el plan): **4.977 líneas**
  (359 KB). **Ahora**: SKILL.md, el paquete, el plan modelo, las convenciones y la memoria: **1.395 líneas en lo
  lento y 1.412 en lo rápido** (~113 KB). Lo demás es de consulta, por sección, cuando el paquete lo nombra.

### 10.3 Contradicciones resueltas

| Contradicción | Resolución | Por qué |
|---|---|---|
| Techo de tempo ♩ ≈ 144 frente a `caracteres.md` (tarantela ♩. = 132–168 y cálculo a 150; rondó 120–152; moto perpetuo 126–152) | Se recortan las tablas al techo (`tempo.techo`): tarantela 132–144 y 216 compases en 3 min; rondó 120–144; moto perpetuo 126–144 | La escucha del usuario (la Csárdás) y el umbral `techo_pulso` del analizador, posteriores a las tablas |
| El tema «entero ≥ 3 veces» (`enganche.md` §2, `obra-completa.md` §3) frente a «≥ 2 (3 en lo rápido)» | Entero ≥ 2 veces, 3 en lo rápido de más de 3 min (`forma.tema-veces`) | `calibracion-forma.md`: 174 maestros; 2 de mediana en obras de 1,5–3 min |
| El tema en el 40–50 % de la obra ([Su]) frente al 25–30 % con regresos parciales | 25–30 %, nunca < 20 % (`forma.tema-veces`, umbral `tema_pct`) | `calibracion-forma.md`, la medida más amplia (27 % de mediana en 1,5–3 min) |
| «≤ 2 secciones por minuto» (`obra-completa.md` §2) frente a la corrección de `composicion-global.md` §5 | Se cuentan materiales que no vuelven, no secciones (`forma.materiales`, `forma.vuelve`) | Un rápido de maestro tiene 4,6 secciones por minuto |
| Grado conjunto «≈ 60–75 %» (`melodia-y-motivo.md`, sin fuente) frente a 55 / 30 / 10 % ([Su]) | La medida (`mel.grados`) | Era la única cifra sin fuente |
| `esquemas.md` frente a las correcciones de `esquemas-de-frase.md` §6 | Aplicadas: Sol-Fa-Mi con bajo 1–2 … 7–1 (o 5–1); Romanesca galante 1–7–6–3 con 1–5–1–1 (la de 1–7–6–5, variante por grados); Fonte, 7–1 local con 4–3; Fenaroli, segundo tema tras modular a V | Gjerdingen (2007), citado con página |
| Panel, paso 5: «si J2 se contradice, un tercer J2» frente a `escala-y-ruido.md` | Un 1–1 es «no se distinguen» y no se desempata con el mismo juez (`eleg.empate`); el juez de audio solo desempata si oye una diferencia, y su «iguales» no informa (`eleg.juez-audio`) | Uno de cada cinco pares de J2 cambia con el orden; el juez de audio solo ve el 34 % de los cambios del banco |
| `elegir-versiones.md` §7 («si J2 empata entre particellas, el evaluador en "forma"») frente al panel («el evaluador no vota si difieren en los regresos») | Las particellas difieren en los regresos: el evaluador no vota; sigue el panel | `panel-jueces.md`: el evaluador se invierte en los regresos; el §7 se apoyaba en un solo caso (el Scherzo) |
| «Obra que gana a otra» por un 2–0 de J2 (CLAUDE.md, hoja de ruta, `elegir-versiones.md`) | Solo con la escala (`eleg.veredicto`): «mejor» si el IC al 95 % excluye el 0; «frágil» si depende del prior | `escala-y-ruido.md`: con 2 juicios por par ningún veredicto de obra es firme; P = 0,75 pide ~17 juicios independientes |
| El validador da en lo rápido la ventana del clímax 0,55–0,80 y su mensaje dice «60–75 %»; los documentos, «60–80 %» en lo lírico | No es contradicción de regla: el sitio es por carácter (`clim.sitio`) y el aviso es orientativo. El mensaje del validador queda pendiente (herramientas) | — |

### 10.4 El registro común de juicios, obligatorio

Desde el commit 6d46fa2 (`evaluacion/juicios.jsonl`, `herramientas/juicios.py`, `herramientas/escala_bt.py`), y
según `escala-y-ruido.md`:
- **cada juicio se anota en cuanto se lee** (`eleg.registro`), con ids `<obra>@<versión>[:<parte>]` y `real:<id>`;
- **«A es mejor que B» solo con `escala_bt.py frente … --estricto`** (`eleg.veredicto`), con su intervalo y la marca
  «frágil»;
- **kits con nombres anónimos** (`p01/o1`) y la clave fuera (`eleg.kit-ciego`): dos juicios del Vals se perdieron
  por una carpeta llamada `frente-brahms-op39-15`;
- **el panel del paso 5** se ajustó a los datos medidos (`eleg.panel`, `eleg.empate`, `eleg.juez-audio`).

Ficheros: `elegir-versiones.md` §4 (pasos 2–6), §5, §7 y §8; `SKILL.md` (regla 13, herramientas, F5, F9, F10);
`artefactos/tematico.md`.

### 10.5 El crítico no lee las reglas del compositor

`.claude/agents/critico-musical.md` ya no lee `obra-completa.md`, `anticliches.md` ni `caracteres.md` §0, y se le
dice que no abra el canon ni los paquetes: juzga la música, no el cumplimiento (revisión experta, 1.5). Sus
comprobaciones 16–24 piden recuentos con compases, sin las cifras del método; la rúbrica y `artefactos/critica.md`
se ajustaron igual. Queda pendiente repetir su calibración (H4 y obras reales), como pide la revisión.

### 10.6 La crónica que salió de las referencias

Los párrafos «Método 2 / 2.1 / 2.2 / 2.3 (15-12-2026)» de `SKILL.md`, `obra-completa.md`, `rubrica.md`,
`escalas.md`, `dos-voces.md`, `melodia-y-motivo.md`, `elegir-versiones.md`, `ejemplos-resueltos.md`,
`caracteres.md` y los artefactos ya estaban contados en los §7–§9 de este documento; se quitaron sin más. Las notas
fechadas en cursiva, que estaban dentro de las tablas y del texto, se guardan aquí tal como estaban:

- `anticliches.md`:
  - «Medido el 15-12-2026 (método 2.1)»
  - «Corregido el 14-12-2026 y el 15-12-2026 (método 2.1)»
  - «Añadido el 15-12-2026»
  - «Añadido el 14-12-2026»
  - «Añadido el 14-12-2026»
  - «Añadido el 15-12-2026: el pastiche rearmoniza el 64 % de las repeticiones; el maestro, el 19 %»
  - «Matizado el 14-12-2026: antes el vicio era la célula en la mayoría de compases; ver `obra-completa.md` §12.3»
  - «Añadido el 15-12-2026 (método 2.1): el Scherzo del reloj»
  - «Corregido el 15-12-2026: antes pedía «saltos expresivos recuperados», que es el salto del pastiche»
  - «Añadido el 15-12-2026»
  - «Añadido el 15-12-2026»
  - «Matizado el 14-12-2026 y el 15-12-2026; ver `obra-completa.md` §9»
  - «Añadido el 14-12-2026: nosotros cambiamos cada 1,8 compases; el corpus, cada 2,9»
- `composicion-global.md`:
  - «Corregido el 15-12-2026 (método 2): antes pedía «una escalera que solo se supera en el clímax».»
  - «Matizada el 15-12-2026, método 2.2.»
  - «Añadida el 14-12-2026; `obra-completa.md` §2 y §10.»
  - «Añadida el 15-12-2026; `dos-voces.md` §8.»
  - «Añadido el 14-12-2026: es lo que mejor resuelve la forma en la composición por máquina; ver `obra-completa.md` §1.»
- `enganche.md`:
  - «Corregido el 14-12-2026. Antes decía «repetir variando», que era un criterio nuestro sin medida. El corpus repite literal el 35 % de los compases; nosotros, el 11 %.»
  - «Corregido el 14-12-2026: antes pedía «cada vez transformado», y los regresos del tema son literales en el 71 % de las obras reales y en el 13 % de las nuestras.»
  - «Matizado el 15-12-2026 (método 2).»
  - «Ampliado el 14-12-2026 con las medidas del corpus: la cima se ataca una mediana de 2 veces.»
  - «Añadido el 14-12-2026: nuestras codas ya duran lo que las reales (mediana 16 %), pero se llenan de cadenzas, tonalidades y tempos nuevos.»
  - «Corregido el 14-12-2026. Antes decía «literal < 20 %», un criterio nuestro sin medida. Las 13 obras del corpus están en el 35 %; nosotros, en el 11 %, y es la mayor distancia medida entre nuestras obras y las reales.»
- `forma.md`:
  - «Corregido el 15-12-2026: antes decía «variado en cada regreso»»
  - «Corregido el 14-12-2026 con las medidas del corpus: coda mediana 16 % (antes «8–15 %»); ver `obra-completa.md` §6, §9 y §10.»
  - «Corregido el 14-12-2026. Antes se titulaba «nunca literal» y pedía al menos dos procedimientos. En las obras reales, los regresos del tema son literales en el 71 % de los casos (nosotros, el 13 %), y 12 de 14 piezas medidas devuelven el tema nota a nota durante ≥ 8 compases. Ver `obra-completa.md` §4.»
  - «Matizado el 14-12-2026; ver `obra-completa.md` §3 y §5.»
- `romantico.md`:
  - «Corregido el 15-12-2026: antes decía «6.ª ascendente con recuperación por grado», que es el salto del pastiche.»

### 10.7 `version_metodo` y lo pendiente

- Sigue en 2: el 2.4 no añade campos obligatorios al plan (`[concepto]` admite `promesa` y `linea_fondo`, que el
  validador ignora).
- `CLAUDE.md` lo pone al día el coordinador.
- **Pendiente:**
  - el mensaje del aviso de clímax en lo rápido del validador («60–75 %») no coincide con su ventana (0,55–0,80);
  - las cifras de `obra-completa.md` que no están vigiladas por la prueba (por ejemplo, las tablas de §6 y §9)
    siguen junto a sus pruebas: si el canon cambia una, hay que revisar ese tratado;
  - repetir la calibración del crítico sin `obra-completa.md` ni `anticliches.md`.

