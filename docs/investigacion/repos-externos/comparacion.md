# Sistemas externos frente a nuestro método: comparación a ciegas

Fecha: 15-12-2026. Rama `h9`. Análisis de cada sistema: [music-skill.md](music-skill.md),
[music-build.md](music-build.md), [music-composition-skills.md](music-composition-skills.md).

## Pregunta

¿Componen mejor que nuestro método (versión m24 del examen fijo) los sistemas públicos de composición con LLM? Y, si
no, ¿hay algo en ellos que nos sirva?

## Competidores

| Clave | Sistema | Cómo compuso | Paso a nuestro formato |
|---|---|---|---|
| `ext-solo` | Claude sin skill (control) | Un subagente con el encargo y nada más, escribiendo LilyPond | Directo |
| `ext-mbd` | music.build (servidor MCP en Java, 56 herramientas) | Su servidor: escalas, acordes, `harmonize`, `comp`; exporta MIDI | `herramientas/notas_a_ly.py` desde su MIDI |
| `ext-msk` | music-skill (Agent Skill: composición, revisión y audio) | Su flujo completo (`round`, revisiones, `steady`), JSON de notas | `notas_a_ly.py` desde su JSON |
| `ext-mcs` | music-composition-skills (29 skills de texto, pop) | Sus skills cargadas por orden (§5 de su análisis), ABC escrito a mano | `notas_a_ly.py` desde el MIDI de su ABC |

Cada sistema compuso **los mismos tres encargos del examen fijo** (`examen/obras/ext/encargos-ext.md`): lento
cantabile para violonchelo y piano, vals para violín y piano y allegro brillante para violín y piano. Las obras, su
proceso y sus ficheros intermedios están en `examen/obras/ext/<sistema>/<encargo>/`.

## Método

- Cada obra entra en `examen/obras.toml` como una versión más del examen, con `cuenta = false` (no altera la
  historia del método) y `orden = 1.5` (su «anterior» es m24).
- `examen.py montar <versión> --rivales …` (opción nueva) la empareja con tres rivales por encargo: **nuestra obra
  m24**, el **maestro** y el **compositor menor** del encargo. 3 encargos × 3 rivales × 2 órdenes = 18 juicios por
  sistema.
- Juez J2 (`docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`): un subagente nuevo por juicio, que lee las
  dos partituras en texto (`partitura_texto.py`) sin nombres ni metadatos. Antes de juzgar, búsqueda de fugas en el kit
  (nombres de sistema, de compositor, de fichero).
- `examen.py recoger` lleva los juicios a `evaluacion/juicios.jsonl`, y `examen.py informe` los pone en la escala
  Bradley–Terry con intervalos (`examen/obras/ext/informe-ext.md`).

## Resultados

### Duelos directos (J2, los dos órdenes)

| Frente a… | Claude sin skill | music.build | music-skill | music-composition-skills |
|---|---|---|---|---|
| **Nuestra obra (m24)** | **pierde 6 de 6** | **pierde 6 de 6** | **pierde 6 de 6** | **pierde 6 de 6** |
| Maestro | pierde 6 de 6 | pierde 6 de 6 | pierde 6 de 6 | pierde 6 de 6 |
| Compositor menor | gana 2 de 6 | gana 3 de 6 | gana 4 de 6 | gana 2 de 6 |

Frente al menor, por encargo (ganadas de 2):

| Encargo (menor) | Claude sin skill | music.build | music-skill | music-composition-skills |
|---|---|---|---|---|
| Lento (Müller, *Siciliano*) | 0 | 1 | 0 | 1 |
| Vals (Streabbog, *Étoiles* n.º 1) | 2 | 1 | 2 | 1 |
| Allegro (Vanhal, op. 42/1) | 0 | 1 | 2 | 0 |

**Nuestra obra ganó los 24 duelos directos, sin una sola división de orden.** La confianza media del juez en esos
duelos es 3,9 de 5.

### Escala Bradley–Terry (log-fuerza frente a los maestros del encargo; IC 95 % en `informe-ext.md`)

Calculada con todos los juicios del registro (también los del examen m24 frente a otros maestros, que hizo otra línea de
trabajo el mismo día).

| Encargo | Maestro del duelo | **m24** | music-skill | music.build | music-comp.-skills | Claude sin skill | Menor |
|---|---|---|---|---|---|---|---|
| Lento | +0,99 (Schubert) | **−0,35** | −2,37 | −1,46 | −1,46 | −2,64 | −1,62 |
| Vals | +1,52 (Zemlinsky) | **+0,26** | −1,36 | −1,53 | −1,53 | −1,36 | −3,03 |
| Allegro | +0,89 (Lang) | **−0,72** | −1,75 | −2,49 | −3,37 | −3,37 | −2,48 |

En el lento, m24 queda por encima de dos de los cinco maestros de la escala (Field, Brahms op. 7/3), y por debajo
de Schubert, Viardot y Chopin.

Contraste con m24 (diferencia en la escala, `examen.py informe`):

| Encargo | Claude sin skill | music.build | music-skill | music-comp.-skills |
|---|---|---|---|---|
| Lento | −2,30 empeora | −1,11 sin decidir | −2,03 alarma | −1,11 sin decidir |
| Vals | −1,63 alarma | −1,80 alarma | −1,63 alarma | −1,80 alarma |
| Allegro | −2,65 empeora | −1,77 alarma | −1,03 sin decidir | −2,65 empeora |

Con solo 6 juicios por obra externa, los intervalos son anchos: ninguna diferencia es favorable a un sistema
externo, pero varias no llegan a «empeora» con el IC 95 %. Los duelos directos (6 de 6 en cada sistema, 24 de 24 en
total) son la prueba más fuerte: con p = 0,5 por duelo, 24 de 24 tiene una probabilidad de 6·10⁻⁸ (aunque los dos
órdenes de un par no son independientes: 12 de 12 pares, p = 2·10⁻⁴).

Orden: **maestro > m24 > los cuatro externos ≈ menor**. Los sistemas externos están en la banda del compositor
menor; nuestro método, entre el menor y el maestro.

### Por qué pierden (lo que escribe el juez)

Las razones se repiten en casi todos los juicios, y son los defectos que nuestro método ya aprendió a evitar:

- **Bajo clavado en la fundamental**, un acorde por compás en posición fundamental, a menudo en «oom-pah» o
  «um-pa-pa» (los cuatro; en music-composition-skills, fundamental y quinta en cada medio compás).
- **Melodía de arpegio**: la línea sube y baja por las notas del acorde, con saltos de sexta rellenados, y cambia de
  figura en cada compás en vez de insistir en una célula (`melodia.arpegio`, `[melodía de arpegio]`).
- **Regresos calcados** o, al revés, reescritos sin motivo; el juez premia la célula que insiste y el regreso con un
  cambio colocado.
- **Clímax de catálogo**: arpegio sobre séptima disminuida en *f*, sin una cima preparada por etapas.
- **Piano de fórmula**: «oom-pah» o acordes repetidos sin voz interior.

Lo que salvan: frente al menor, a veces ganan por más variedad armónica (vals) o más empuje (allegro de music-skill).
La obra de music-composition-skills cumple sus 20 comprobaciones (ARR-SPEC) y su auditoría de rasgos de IA y aun así
pierde por las mismas razones: sus reglas son de arreglo pop (capas, rejilla, contraste de secciones) y no tocan el
bajo como línea ni la repetición con un cambio colocado.

### Sesgos y límites

- **Conversión.** Las obras de music.build, music-skill y music-composition-skills pasan por MIDI o JSON → `notas_a_ly.py`: sin ligaduras de
  expresión, sin tresillos y con la ortografía deducida de la tonalidad (algún sol♯ que debería ser la♭). El juez lee
  notas, dinámicas y reguladores, no ligaduras ni articulaciones; las dinámicas sí se conservaron. El sesgo es
  pequeño y va contra ellas; no explica 24 de 24.
- **Un solo intento por sistema y encargo**, sin elegir entre versiones: así trabaja cada sistema por defecto. Nuestra
  m24 tampoco se eligió entre varias.
- **Un solo juez (J2, Claude).** Es el juez decisivo del panel y pasa el banco FLIP/STAY, pero comparte modelo con
  los compositores. El control (Claude sin skill) ordena como se esperaba: es el último en lento y allegro.
- **El juez es circular respecto a m24 (el sesgo más importante).** Las instrucciones de J2 premian justo lo que
  enseña nuestro método: bajo como línea, cima reservada, regreso con una capa nueva. Y m24 se compuso para eso.
  Que los externos empaten con el menor (los dos con «oom-pah») es creíble; que m24 gane 24 de 24 puede estar
  inflado. La sesión del compositor está validando un juez de otra familia (Gemini, G1) con un prompt neutro:
  primero maestro frente a menor, y después sobre m24. Hasta entonces, el resultado firme es «los externos ≈ el
  menor < el maestro»; «m24 > externos» queda pendiente de que lo confirme G1.
- Algunos juicios atribuyen una pieza a Chaikovski (dos de music.build; en music-composition-skills, al Müller y al
  Streabbog, que no son suyos): son falsos reconocimientos; en modo estricto se filtran y el resultado no cambia.

## Qué nos llevamos

### Ya hecho

1. **Deriva del piano en FluidSynth** (de music-skill). FluidSynth reinicia su cuenta en cada evento de tempo y los
   redondeos se acumulan: en nuestras obras interpretadas (400–1200 eventos de tempo) el piano se adelantaba a la
   cuerda (sfizz) entre 1–8 ms (vals) y 17 ms al final (Tarantela). `compilar.py` aplana ahora el mapa de tempo antes de
   FluidSynth (`aplanar_tempo`: un solo tempo, 1 tick = 1/48 000 s); prueba en `test_mezcla.py`. SWAM no deriva (medido por la línea de sonido: 5274 cambios de tempo, −0,03 ms/min; `vst_render` pasa los
   segundos sin redondear por evento), así que no hace falta aplanar antes de pedalboard.
2. **`herramientas/notas_a_ly.py`**: de JSON o MIDI a nuestro LilyPond (`\fixed`, un compás por línea, hasta tres
   voces por pentagrama, ligaduras, anacrusa). Sirve para meter en el examen cualquier obra de otro sistema.
3. **`examen.py montar --rivales`**: montar una versión solo contra los rivales elegidos.

### Propuestas, por prioridad

Todas pasan el examen fijo antes de ser regla.

| # | Qué | De dónde | Defecto que ataca | Coste |
|---|---|---|---|---|
| 1 | **Liquidación progresiva**: fragmentos cada vez más cortos hacia la cadencia y en la coda; aviso «≥ 3 células idénticas seguidas sin acortarse» | music-composition-skills | Coda que repite; clímax de un tiempo | 6–7 h |
| 2 | **Oficio de la costura**: relevo de la melodía entre instrumentos con solape o con silencio; nota característica antes de la cadencia que confirma una modulación | music-composition-skills | Transiciones bruscas; modulación prometida que no está | 5–8 h |
| 3 | **Comprobar octava y notas mudas** en el audio de cada instrumento | music-skill | El violonchelo de SWAM sonó una octava baja sin que nada avisara | 2–3 h |
| 4 | **Reglas de la segunda línea** (cimas escalonadas, síncopas alternas, piano que dobla con otro ritmo), calibradas antes | music-composition-skills | El piano dobla al solista; B lento sin segunda línea | 7 h |
| 5 | **Plan congelado**: guardar el primer plan y avisar si el plan se reescribe para cuadrar con la partitura | music-skill | Plan ajustado a posteriori en F8 | 2 h |
| 6 | **Diff por compás entre versiones** | music-skill | Confirmar que una revisión tocó solo lo previsto | 3 h |
| 7 | **Variante que conserva el ritmo** (溯型) como alternativa a la secuencia | music-composition-skills | Escalera; tic rítmico | 1–2 h |
| 8 | **Retoques idiomáticos de cuerda y piano** (pizz., sordina, cuerda Sol bajo *f*, una corda) | music-composition-skills | Idiomatismo de cuerda | 1–2 h |
| 9 | **Microtiempo 1/f con corrección de fase** en el intérprete, decidido a ciegas | music-skill | Agógica mecánica | 3 h + kit |
| 10 | **Bitácora de llamadas por obra** (`bitacora.jsonl`) | music.build | No sabemos si el compositor siguió el método | 1–2 h |

### Lo que no conviene adoptar

- Los bancos de patrones de music-skill y de music.build (acompañamientos y progresiones de pop, un acorde por
  compás): producen justo el bajo clavado y el piano de fórmula que el juez castiga.
- El JSON como fuente de verdad (music-skill) o las herramientas MCP de notas (music.build): nuestra partitura en
  LilyPond, el plan y el analizador ya cubren eso con más control.
- Las skills de estilos pop, mezcla de voz y producción de music-composition-skills, y sus citas de libros (excluidas
  de su licencia MIT).

## Conclusión

Con nuestro juez J2, ninguno de los sistemas públicos probados compone a la altura de nuestro método: los tres sistemas (y el control) pierden todos los duelos
directos con m24 y se quedan en la banda del compositor menor. Lo que mejor hacen (music-skill, el flujo de
producción de audio; music-composition-skills, el conocimiento de oficio en texto) es complementario a lo nuestro.
De ahí salen la corrección de la deriva, ya aplicada, y diez propuestas para el examen fijo.
La ventaja de m24 hay que confirmarla con un juez que no comparta sus criterios (G1, en marcha): J2 es circular.

Decisión de la sesión del compositor (15-12-2026; `docs/investigacion/examen-m24-linea-base.md`, «Candidatos para la
versión m25»): candidatas a m25, por orden, la liquidación progresiva (propuesta 1), la costura (2) y la integridad
del proceso (5, 6 y 10). Quedan para después la segunda línea, 溯型, los retoques idiomáticos y el microtiempo. La
comprobación de octava (3) pasa a la línea de sonido, que ya la hizo (commit 97fe6b4): el control de calidad de SWAM
mide la octava de cada nota y las notas mudas y, si falla, vuelve a sfizz (`docs/investigacion/sonido-opciones-compra.md` §7.9).

## Ficheros

- Obras y procesos: `examen/obras/ext/` (`encargos-ext.md`, `<sistema>/<encargo>/`); escala: `examen/obras/ext/informe-ext.md`.
- Kits y claves: `examen/claves/<encargo>/ext-*-r1.*`; respuestas: `examen/respuestas/<encargo>/ext-*-r1/`.
- Juicios: `evaluacion/juicios.jsonl` (versiones `ext-solo`, `ext-mbd`, `ext-msk`, `ext-mcs`).
- Código nuevo: `herramientas/notas_a_ly.py`; `aplanar_tempo` en `herramientas/compilar.py`; `--rivales` en
  `herramientas/examen.py`.
- Lo descargado (código de los tres sistemas, sus venvs y sus salidas): `tools/externos/` (fuera de git).
