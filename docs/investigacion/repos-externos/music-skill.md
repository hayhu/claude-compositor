# music-skill: una skill de agente que compone, interpreta, mezcla y masteriza (análisis y prueba)

## Ficha

| | |
|---|---|
| Repositorio | https://github.com/owoevan-dev/music-skill (~440 ★) |
| Commit analizado | `3c62360c25cad1df75af68085714dea7a9234edb` (15-12-2026 03:48 +08:00, «0.16.0: a render cache that reads code, not its layout; a linter and one layout (#33)») |
| Fecha del análisis | 15-12-2026 |
| Licencia | **MIT** el código y las guías; **GPL-3.0-or-later** solo `scripts/surge_host.py`, `surgefx_host.py` y `vst3_host.py` (procesos aparte). Bancos de sonido: CC0 (VSCO 2 CE, VCSL, Karoryfer), permiso «sin restricciones» de la Universidad de Iowa, Unlicense (steel drum). MS Basic, MIT |
| Qué permite | Copiar, adaptar y redistribuir el código MIT con su aviso de copyright; los tres *hosts* GPL, no (ni hacen falta). Tomar ideas no obliga a nada. Lo renderizado con sus bancos no pide crédito (VSCO pide uno «si se puede») |
| Tamaño | 352 ficheros; ~51 400 líneas de Python (`scripts/`, 80 módulos en `musiclib/`), ~10 500 líneas de guías (`references/`, 60 ficheros .md), ~300 pruebas en CI (Ubuntu, macOS, Windows) |
| Requisitos | Python ≥ 3.10 con NumPy 2.1.2 (por hash); FluidSynth 2.6.3 y FFmpeg 9.0.2 portables (los baja `bootstrap.py` y comprueba su SHA-256); Surge XT opcional |
| Copia local | `tools/externos/music-skill/` (repo), `tools/externos/music-skill-venv/` (NumPy), `tools/externos/msrt/` (FluidSynth, FFmpeg, bancos; 2,0 GB), `tools/externos/msrt-config/` (configuración) |
| Salida de las pruebas | `tools/externos/music-skill-salida/prueba-propia/` y `tools/externos/music-skill-salida/vals-prueba/` |

**En una frase:** es un sistema de producción completo y muy cuidado como software (hashes, caché, contratos de
salida, informes JSON, CI en tres sistemas), pensado para música de juego, cine y pop; su conocimiento de la música
clásica es de manual (Open Music Theory) y su sonido de piano y cuerda es **peor** que el nuestro. Lo valioso para
nosotros no es componer con él, sino **cuatro o cinco piezas de oficio**, y una de ellas destapa un defecto real de
nuestra cadena: **FluidSynth adelanta el piano hasta ~44 ms al final de una obra con un mapa de tempo denso**, como el
de nuestro MIDI interpretado (medido aquí; ver «Propuestas», P1).

## Qué ofrece

- **La partitura como JSON** (`song.json`, esquema `music-production/v1`) escrita por un **guion de Python del agente**
  (`compose.py`) sobre `musiclib.builder`: notas por compás y tiempo (desde 1, la negra como unidad), cada una con un
  id estable y su entrada de interpretación; la armonía se escribe una vez (`song.harmony(c, t, "C7")`) y la revisión
  lee las partes contra ella.
- **Partitura e interpretación separadas**: `tracks[].notes[]` = altura, inicio y duración **escritos**;
  `tracks[].performance.notes[id]` = velocidad, `timing_ms`, `gate`. La humanización y los «defectos por omisión» se
  aplican sobre una copia en el render (`effective.json`), sin tocar la partitura.
- **Un flujo de 10 pasos** en `SKILL.md`: preparación, encargo, «las palabras de la pieza» (12 palabras al azar que se
  enlazan en una escena para decidir lo que el encargo deja abierto), forma y tema (plan con secciones, cima y final),
  fichero de proyecto, interpretación, tratamiento de mezcla, rondas de revisión, escucha del usuario y entrega.
- **Comandos** (`scripts/studio.py`): `doctor`, `words`, `start`, `validate`, `review`, `round`, `render`, `analyze`,
  `compare`, `profile`, `audition`, `effects`, `vocabulary`, `excerpt.py`, `export-midi`, `video`, `clean`, y los de
  VST3, SFZ y *plugins*.
- **Sonido**: 31 bancos (25 construidos por el autor desde VSCO 2 CE, VCSL, Iowa MIS, Karoryfer…; 6 de FreePats), un
  sintetizador propio, Surge XT con 3008 *patches*, cajas de ritmo, VST3 y SFZ propios del usuario.
- **Mezcla y masterización**: buses por rol, cuatro espacios generados (sala, placa, *hall*, iglesia), escenario con
  reflexiones tempranas (`depth_m`), claridad C80 pedida (`c80_db`), compresión, limitador de pico verdadero, objetivo
  LUFS, versión binaural para auriculares, bucles para juegos.
- **Géneros con guía propia**: juego, escena de novela visual, cine, *opening* de anime, pop y balada, rock y metal,
  electrónica, *beats*, jazz y funk, barroco, piano y cámara, orquesta, órgano; doce «mapas de estilo» con siete ejes
  cada uno (tempo, armonía, melodía, ritmo, timbre, forma, mezcla) y sus fuentes. En `orchestral/` hay Barroco,
  Clasicismo, **Romántico**, Impresionismo, postonal, Neoclasicismo, Minimalismo y cine.

## Arquitectura

```
compose.py (del agente) ──musiclib.builder──► song.json ──► validate ─► review (preguntas con id)
                                                   │                         │
                                                   │        decisions.md ◄───┘ (respuesta = cambio o decisión «id: razón»)
                                                   ▼
                                        render: copia «efectiva» (perform.py: director de tempo, pedal,
                                        swells, rasgueo) ─► MIDI por parte (steady.py: un solo tempo) ─►
                                        FluidSynth / sintetizador / Surge / sfizz / VST3 ─► stems (float32)
                                        ─► buses + espacios + escenario ─► premezcla ─► máster ─► MP3/FLAC
                                                   │
                                        analyze (por sección) · compare (qué cambió, dónde, en compases)
                                        round = validate + review + render borrador + analyze + compare
```

- **Caché por contenido** (`codekey.py`, `render.py`): la clave de cada parte incluye notas, interpretación, reloj,
  hashes de FluidSynth y del banco **y el código de síntesis tal como lo analiza Python** (un comentario no invalida
  nada). Un cambio de mezcla no vuelve a sintetizar; un cambio de notas solo resintetiza esa parte.
- **Contrato de salida** (`report.json` con `outputs` y `status`: `TECHNICAL_PASS_AUDITION_PENDING`): el render nunca
  dice que algo «suena bien»; `direct_audio_listening_performed: false` en cada informe.
- **Nada se sobrescribe**: cada ronda, render y revisión va a una carpeta nueva; `clean` borra solo lo que la
  herramienta creó, por sus registros.
- **Seguridad**: todo lo descargado va con tamaño y SHA-256 fijados (`runtime-lock.json`, `soundbank-lock.json`);
  la configuración nombra los programas que se ejecutan; los proyectos ajenos son datos; los *plugins*, solo con
  permiso del usuario. (Detalle: `bootstrap.py` no funciona con `python -I`, porque importa `musiclib` desde su
  carpeta; se ejecutó con `-E -s` y desde fuera del repo.)

## Conocimiento musical que trae

Es **de manual, citado y prudente**. Casi todo viene de Open Music Theory (Gotham et al.), *Understanding Music*
(Clark et al.), Rimsky-Korsakov para orquestación, y de investigación de percepción y ejecución (Repp, Friberg y
Sundberg, Goebl, Huron, Sloboda, McAdams). Cada número dice si es de una fuente o «elección de la skill». Ejemplos:

- **Cima** (`climax-and-melody.md`): reservar la nota más aguda sostenida, la textura más llena, el registro más ancho
  y la dinámica más fuerte para la cima del plan; prepararla con una reducción; combinar tres o cuatro recursos
  (entrada de una voz nueva, apertura del registro, armonía inesperada, apoyatura en la nota cima…); después, dejar
  que se asiente (Goodchild, Wild y McAdams 2019: la intensidad percibida sigue alta tras una reducción).
- **Melodía**: oración y período (Caplin), salto y vuelta (von Hippel y Huron 2000), Narmour, arco de frase (Huron
  1996), lo «pegadizo» como contorno común con intervalos poco comunes (Jakubowski et al. 2017).
- **Barroco** (`baroque.md`): regla de la octava (Fenaroli), esquemas galantes (romanesca, Prinner, Fonte, Monte,
  Ponte, Meyer, Indugio) con bajo y melodía por grados, formas binaria, ritornello y fuga.
- **Piano y cámara** (`piano-and-chamber.md`): extensión de la mano (décima rota en arpegio), intervalos cerrados en el
  grave, melodía 8–15 puntos de velocidad por encima, pedal sincopado, rubato por la estructura de frase (Repp 1992,
  *Träumerei*), «cuerdas como intérpretes» (legato por fundido, portamento en saltos, cambios de arco).
- **Mapa romántico** (`style-map-orchestral.md`): siete ejes en una tabla, con fuentes, más «vecinos» y «variantes».
- **Vocabulario por estilo** (`studio.py vocabulary`): progresiones y recursos documentados (mixtura, napolitana,
  sextas aumentadas, mediantes cromáticas, ómnibus…), en un orden que sortea la semilla de la obra.

Lo que **no** trae: nada calibrado con un corpus de obras reales; ninguna noción de bajo como línea, de economía
temática, de regresos con un cambio, de voces interiores, de piano «oom-pah» frente a piano socio, de catálogo de
fórmulas, de cadencias repetidas; ninguna evaluación contra obras reales. Lo de forma es de pop (estrofa, estribillo,
*drop*).

## Control de calidad

1. **`validate`**: el esquema (enteros, rangos, notas en teclas con muestra), campos desconocidos como aviso.
2. **`review`** (`musiclib/review.py`, 3155 líneas): «preguntas, nunca notas», cada una con un **identificador
   estable** (`outside_chord.accompaniment`, `sections_alike:hoist+dangle`, `stiffness:piano_der`, `plan:a2`…):
   - partitura frente al **plan** (`sounds`, `leads`, `register`, `harmony` más rápida o lenta, `dynamics` más fuerte,
     `builds`, `fades`): cuenta los compromisos que se pueden leer de la partitura;
   - notas fuera del acorde escrito y no resueltas por grado; quintas y octavas paralelas entre partes; segundas y
     novenas menores sostenidas; intervalos cerrados por debajo de su límite grave; notas lejos de su muestra;
   - repetición: bloques idénticos de 16+ compases, bucles de 24+, regresos literales, llegadas más delgadas que lo
     anterior, secciones vecinas iguales en densidad y dinámica, acordes que siempre atacan en bloque;
   - mezcla: filtro paso alto que se come la fundamental, filtros paso bajo generalizados, piano que no es el
     Steinway.
   - Cada pregunta se **contesta** con un cambio o con un párrafo de `decisions.md` que empieza por su id
     («`stiffness:piano_der: kept. …`»); entonces no se vuelve a preguntar, **pero** la ronda guarda una huella de
     los lugares (`place_digest`) y avisa en `answered_moved` si lo contestado se ha movido o ha crecido.
   - Dice de cada umbral si viene de una fuente o es «nuestro» (14 de 21 lo son).
3. **`round`** guarda el **plan tal como se escribió primero** (`plan_first`) y señala `plan_changed`: un plan
   reescrito para que cuadre con la partitura queda a la vista.
4. **`analyze`** (del audio): sonoridad por sección, bandas, correlación L/R, plegado a mono, **presencia de la
   melodía** (bus de la melodía frente al resto, nivel, mediana en 24 bandas y % de energía enmascarada), grupo de
   la melodía con sus doblajes y **cuánto bajar cada parte** que se le acerca, pendiente espectral frente a la de
   grabaciones comerciales, C80 de la mezcla.
5. **`compare`** entre dos renders: qué cambió en el proyecto, qué partes se resintetizaron y, para cada stem, bus,
   retorno, premezcla y máster, **en qué compases difiere el audio** (igualado antes en nivel), separando lo que solo
   «sigue» a un cambio de nivel de una parte. Sirve para comprobar que una revisión tocó solo lo que debía.
6. **`profile`**: descriptores de la partitura por sección (Yang y Lerch 2020): densidad, registro, entropía de
   clases de altura, frases de la melodía, compases que repiten otro…
7. **Auto-prueba** del software (`selfcheck.py`, 40 min con bancos) y CI.

No hay crítico, ni jueces, ni evaluación contra obras reales, ni escucha a ciegas: la escucha «es del usuario»
(paso 8), y la skill insiste en no decir nunca cómo suena algo.

## Sonido

| Aspecto | music-skill | Nosotros |
|---|---|---|
| Piano | Steinway B de VCSL: **42 notas cada tono entero, 3 capas fabricadas a partir de la fuerte**, sin muestra con pedal (el CC64 alarga, sin resonancia simpática). Descartan Salamander solo porque CC BY pide crédito | Salamander Grand (16 capas, cada 3 semitonos), con crédito |
| Violín | Iowa MIS (anecoico, 3 dinámicas, notas en bucle, afinadas de nuevo: los intérpretes se desviaban ~20 cents) o VSCO (cada tercera, 2 dinámicas) | SWAM Violin (modelado, continuo) o Sonatina 4.0 SFZ con *keyswitches* y vibrato CC21 |
| Violonchelo | Karoryfer × bigcat (4 dinámicas, arcos arriba y abajo) o Iowa | SWAM Cello o Sonatina SFZ |
| Dinámica en cuerda | `performance.dynamics`: cada nota en la capa grabada más próxima y **un filtro aprendido de las propias capas** que mueve el timbre a lo largo de la curva («take mode»); o fundido entre capas | SWAM (continuo) / CC en sfizz |
| Legato | presets de legato (banco 32+k) que entran pasada la parte de ataque, fundido de potencia constante; portamento en saltos ≥ 3.ª; cambio de arco cada 3–5 s en notas largas | SWAM (nativo); sfizz con keyswitch de legato |
| «Carácter» | resíntesis armónicos + ruido (SMS, Serra) de un solo de cuerda o viento con otro cuerpo, ruido y vibrato | — |
| Sala | 4 IR **generadas** (ruido con decaimiento por bandas; *hall* 2,2 s) + escenario con fuentes imagen de segundo orden (`depth_m`) + C80 pedido | IR **real** por convolución (Jack Lyons, OpenAIR), escenario y ecualización propios |
| Interpretación | «Director» de tempo pequeño (fin 0,8 en orquestal, 0,97 antes de cada sección, empuje ≤ 1,5 % hacia la nota más aguda de cada frase), modelo de tiempo **por corrección de fase** (Repp 2005, α = 0,4) + retardo motor, sonoridad con deriva 1/f, acordes con la nota superior adelantada, pedal por cambio de acorde | `interpretar.py`: jerarquía de fronteras (frase, período, sección, final), perfiles por sección (vals, danza, cantabile, rapsódico, stretta), arco de clímax, rubato que devuelve el tiempo, CC11/CC1 en cuerda |
| Máster | −14 LUFS por omisión (Spotify), −18 en lo orquestal con `dynamics: "wide"` sin compresores | −18 LUFS y limitador |

**Medidas de la prueba** (Audiobox, `herramientas/medir_audiobox.py`; solo alarma de defectos gruesos, no de gusto):

| Audio | PQ | PC | CE | CU | Lectura |
|---|---|---|---|---|---|
| su vals (violín Iowa + Steinway VCSL), `vals-prueba/final_2/preview.mp3` | 7,87 | 4,68 | 7,45 | 7,79 | dudoso |
| su pieza de piano, `prueba-propia/final/preview.mp3` | 7,82 | 3,52 | 7,40 | 7,85 | dudoso |
| nuestro Vals del último baile v4 (interpretado) | 7,93 | 4,28 | 7,71 | 7,99 | sin defectos gruesos |

Su propio `analyze` marcó el vals como **mucho más brillante que una grabación** (−0,7 dB/octava entre 100 Hz y 4 kHz,
frente a −4,5 a −5): el violín de Iowa es anecoico y cercano; un estante de −3 dB desde 4 kHz lo dejó en −0,9. No es
una comparación justa de cadenas (otras notas); la prueba justa (las mismas notas por las dos cadenas) queda
preparada: ver «Receta», paso 8.

## Prueba realizada

### Instalación (15-12-2026)

| Paso | Qué | Tiempo | Tamaño |
|---|---|---|---|
| venv | `python -m venv tools/externos/music-skill-venv` + `pip install -r requirements.txt` (NumPy 2.1.2 por hash) | ~1 min | 68 MB |
| `bootstrap.py --no-surge` | FluidSynth 2.6.3 (2,7 MB), FFmpeg 9.0.2 essentials (115 MB), MS Basic SF3 (51 MB), comprobados por hash | 50 s | ~0,5 GB |
| `fetch_soundbanks.py --only vcsl,iowa_strings,vsco,cello_bigcat --delete-sources` | prebuilt `.sf2.xz` del release `soundbanks-1`: vcsl 213/721 MB, vsco 339/608, iowa_strings 97/163, cello_bigcat 57/82 (descarga/instalado) | ~5 min | 0,7 GB bajados, 1,5 GB instalados |
| `studio.py doctor` | vuelve a hashear todo | 8 s | — |

Sin Surge XT (no hace falta para piano y cuerda). Ni `piano_osiris` ni el resto de bancos (todos: 3,6 GB de bajada,
8,2 GB instalados).

### 1. Pieza propia, en su terreno (`tools/externos/music-skill-salida/prueba-propia/`)

Encargo: pieza breve para piano solo, ~45 s, tranquila y juguetona. Seguí su flujo al pie de la letra:
`brief.md` → `studio.py words` (salió: *urchin, dissolve, yoyo, quarry, babble, frizzy, puddle, stump, dangle, hoist,
screech, otter*) → escena («una nutria se iza a un tocón junto a una cantera inundada…») que decidió forma (cuatro
escenas: *hoist, dangle, screech, dissolve*), melodía (motivo «yoyó»: sexta arriba, grado abajo) y armonía (el
«chillido»: La♭ mayor, el único acorde fuera de do, c. 11) → `studio.py start` → notas en `compose.py` (Steinway VCSL
en dos partes, `expression.apply`, plan con cima e intensidades) → `review` → `round r1` → `round r2 --previous r1
--clip` → `render final` → `clean`.

- `review_a`: 2 preguntas. `outside_chord.accompaniment` (el Do pedal bajo Sol7 del c. 8: contestada con una decisión,
  es el pedal buscado) y `sections_alike:hoist+dangle` (misma densidad y dinámica: cambié la dinámica a un
  crescendo 56→76 y luego la contesté con una decisión porque la diferencia es de textura, que el chequeo no lee).
- `r1` (23 s): `analyze` puso la mano izquierda a −4,2 dB de la melodía y propuso bajarla 1,8 dB; la bajé 2 dB.
- `r2` (29 s): `compare` confirmó que solo cambió el nivel de la izquierda y la cola; MP3 «antes-después».
- `final` (16 s, todo de la caché): −18,5 LUFS, pico −1,2 dBTP, LRA 8,5 LU, `TECHNICAL_PASS_AUDITION_PENDING`.
- Ficheros: `compose.py`, `song.json`, `decisions.md`, `revisions.md`, `association.json`, `final/preview.mp3`,
  `final/master.flac`, `final/score.mid`, `final/composition.mid`, `final/midi/*.mid`, `final/stems/`.

### 2. El vals del encargo (`tools/externos/music-skill-salida/vals-prueba/`)

«Vals para violín y piano, la menor, 3/4, ♩ = 144, 48 compases, A(16)–B(16 en do mayor)–A′(16)». Violín `iowa_strings
0:40`, piano `vcsl 0:0` en dos partes (`piano_der`, `piano_izq`), armonía con `song.harmony`, voces con
`voicing.voice_lead`, arcos de frase con `phrasing.sing`, plan con la cima (Fa6, c. 44) en A′.

- `review_a`: `stiffness:piano_der` (el 100 % de los acordes en bloque: es el «oom-pah-pah»; contestada como idioma),
  `plan:b` (B cambia de acorde más deprisa que A: corregí el plan), `plan:a2` (A′ no es más fuerte que B: subí
  velocidades). Tras `r1`, `analyze` avisó del brillo; tras `r2`, 6 de 6 compromisos del plan; `r3` y `final_2`
  (20 s): −18 LUFS, pico −4,4 dBTP, LRA 7,8 LU.
- **Error mío, instructivo**: escribí los acordes de la derecha con `duration` 0,8 (para que sonaran cortos). En
  `song.json` la duración es la **escrita**: al pasarlo a LilyPond salió `<c e a>8.~ <c e a>32 r32 r32`. La forma
  correcta es duración de notación (1) y `gate` 0,8 en la interpretación. Corregido en `r3`; `compare` mostró que el
  audio solo cambió en el c. 48 (0,8 × 1 = 0,8: lo mismo).
- Interpretación aplicada (`final_2/effective.json`): tempo en 20 tramos (1 final, 2 fronteras, 9 finales de frase,
  8 empujes), *swells* en el violín sobre sus 3 capas, pedal en 37 cambios. **Nada de perfil de vals** (ni 1.º apoyado
  ni 2.º anticipado): el director es el mismo para todo.
- Sin `performance.legato` (no lo puse): cada nota del violín se reataca. Para un solo de cuerda su guía pide legato
  por fundido y `portamento_ms`.

### 3. De su JSON a nuestro LilyPond

- `extraer_notas.py` (nuestro, en la carpeta del vals) lee `song.json` → `notas.json` en el formato de
  `herramientas/notas_a_ly.py` (`[[midi, inicio, duración], …]` en negras por pentagrama).
- `python herramientas/notas_a_ly.py …/notas.json -o …/vals-desde-music-skill-2.ly` y `lilypond` compilan **sin
  errores ni avisos** (PDF y MIDI en la misma carpeta).
- La otra vía, `final_2/score.mid` (tiempo de notación, 960 ppq, velocidad 80 plana) con
  `notas_a_ly.py --parte violin=violin --parte piano-der=piano_der --parte piano-izq=piano_izq`, da **el mismo .ly
  compás a compás** (0 líneas distintas). `composition.mid` es la interpretada (no sirve: tiempos movidos).
- Dos defectos de la conversión, no de la skill:
  - `notas_a_ly.py` deletrea el Si♭ del Do7 (c. 22) como **la♯** en la menor (clase 10 en menor: debería ser si♭,
    el ♭2/napolitana o la 7.ª de V/IV, mucho más frecuente que la♯). Arreglo: tabla de nombres de la menor con si♭,
    o deletrear con el cifrado del compás (el `harmony` de `song.json` lo trae: «C7»).
  - `--dinamicas` (velocidad → dinámica por compás) da marcas ruidosas, porque los arcos de frase mueven la velocidad
    nota a nota: mejor sin dinámicas o con una por sección.

## Receta para producir una pieza de cuerda y piano y sacar sus notas cuantizadas

Desde `<repo>\tools\externos` (Git Bash; en PowerShell, las mismas órdenes):

1. **Entorno** (una vez): `python -m venv music-skill-venv` y
   `music-skill-venv/Scripts/python -m pip install -r music-skill/skills/music-production/requirements.txt`.
   Después `PY=music-skill-venv/Scripts/python; S=music-skill/skills/music-production/scripts` y ejecutar siempre
   con `$PY -E -s` (con `-I` no encuentra `musiclib`).
2. **Programas** (una vez, 50 s): `$PY -E -s $S/bootstrap.py --runtime <repo>/tools/externos/msrt
   --config <repo>/tools/externos/msrt-config/local-config.json --no-surge`.
3. **Bancos** (una vez, ~5 min, 0,7 GB): `$PY -E -s $S/fetch_soundbanks.py --config …/msrt-config/local-config.json
   --runtime …/msrt --output …/msrt-config/local-config.studio.json --only vcsl,iowa_strings,cello_bigcat
   --delete-sources` (añadir `vsco` para su violín solo). Luego
   `export MUSIC_SKILL_CONFIG=<repo>/tools/externos/msrt-config/local-config.studio.json` y
   `$PY -E -s $S/studio.py doctor`.
4. **Esqueleto**: `$PY -E -s $S/studio.py start <carpeta> --title "Vals…" --tempo 144 --meter 3/4 --section a:16
   --section b:16 --section a2:16 --part "violin melody iowa_strings 0:40" --part "piano_der harmony vcsl 0:0"
   --part "piano_izq bass vcsl 0:0" --style orchestral/romantic` (violonchelo: `cello_bigcat 0:42` o
   `iowa_strings 0:42`).
5. **Notas** en `compose.py`: `song.harmony(c, 1, "Am")` por compás; `part.note(c, t, "E5", negras, velocity=…)` y
   `part.chord(…)` con **duraciones de notación** (lo corto, con `gate=`); `song.project['plan']` con la cima;
   `expression.apply(song.project, seed=…, drift='time', keep=<song.json anterior>)`; `python compose.py`. Modelo
   completo: `tools/externos/music-skill-salida/vals-prueba/compose.py`.
6. **Revisión y render**: `studio.py review <carpeta>/song.json --output <carpeta>/review_a`; `studio.py round … --output
   r1`; `round … --output r2 --previous r1 --clip r1_r2.mp3`; contestar cada pregunta en `decisions.md` («id: razón»)
   o cambiando la partitura; `studio.py render … --output final`. Salen `final/preview.mp3`, `master.wav`, `master.flac`,
   `score.mid` (notación), `composition.mid` (interpretado), `midi/<parte>.mid`, `stems/`. Unos 20 s por render de
   un minuto; ~250 MB por carpeta de render (stems en float32): `studio.py clean … --keep final --keep r2 --remove`.
7. **Notas cuantizadas, sin humanización**: el formato intermedio es **JSON** (`song.json`): `tracks[].id`,
   `tracks[].notes[] = {id, on, duration, pitch}` (inicio y duración en negras desde el principio de la obra, altura
   MIDI); la humanización está aparte (`tracks[].performance.notes[id]` y `effective.json`) y basta no leerla.
   `python -I music-skill-salida/vals-prueba/extraer_notas.py <carpeta>/song.json -o notas.json --tonalidad "la menor"
   --mapa violin=violin --mapa piano_der=piano-der --mapa piano_izq=piano-izq`, y después, desde la raíz del repo,
   `python herramientas/notas_a_ly.py notas.json -o obra.ly`. Equivalente: `final/score.mid` con
   `notas_a_ly.py --parte …`.
8. **(Pendiente, fuera de `tools/externos`) Las mismas notas por nuestra cadena**: `python build.py
   tools/externos/music-skill-salida/vals-prueba/vals-desde-music-skill-2.ly` (escribe en `salida/`), y kit a ciegas
   (`evaluacion_ciegas.py`) de su MP3 frente al nuestro: es la comparación justa de sonido.

## Comparación con nuestro sistema

| Aspecto | music-skill | Nosotros | Quién va delante |
|---|---|---|---|
| Fuente de verdad | JSON escrito por un guion Python | LilyPond (`\fixed`, un compás por línea) | Nosotros para clásica: ortografía, ligaduras, articulaciones, dinámicas, PDF. Ellos para edición por programa |
| Partitura frente a interpretación | separadas (`notes` / `performance.notes` / `effective.json`) | separadas (LilyPond → `interpretar.py` → `.interpretado.mid`) | Igual |
| Plan | JSON breve; la revisión cuenta compromisos; **guarda el primer plan y marca si se reescribe** | `plan.toml` rico (cifrados, forma, cima, carácter), validado | Nosotros en contenido; ellos en la huella del plan original |
| Reglas | guías de manual, citadas; ningún canon | 119 reglas en `reglas.toml`, paquetes por carácter, examen fijo | Nosotros |
| Comprobaciones de partitura | ~21, genéricas y de pop; 14 con umbral «nuestro» | 40+ avisos calibrados con 75 lentos, 93 rápidos y 19 obras de corpus | Nosotros, claramente |
| Contestar avisos | `decisions.md` «id: razón» + **aviso si lo contestado se mueve** (`answered_moved`) | `[[licencias]]` por compás en el plan | Parecido; su huella de lugares es un detalle útil |
| Qué cambió entre versiones | `compare`: por compases, en cada stem, bus y máster, igualado en nivel | `evaluador --frente-a`, sin diferencia por compases | Ellos |
| Evaluación | ninguna (la escucha es del usuario) | crítico, J2, juez de audio, Bradley–Terry, examen, kits a ciegas | Nosotros |
| Piano | VCSL Steinway (42 notas, capas fabricadas) | Salamander | Nosotros |
| Cuerda | Iowa / VSCO / bigcat en SF2, con legato por fundido y morph de capas | SWAM, Sonatina SFZ | Nosotros |
| Sala | IR generadas + reflexiones tempranas por fuentes imagen + C80 | IR real por convolución | Nosotros en realismo; ellos en control explícito de la claridad |
| Interpretación | microtiempo por corrección de fase, deriva 1/f, director pequeño | jerarquía de fronteras, perfiles por sección (vals, stretta…), clímax | Nosotros en forma; ellos en el modelo de microtiempo |
| **Sincronía de FluidSynth** | **copia a un solo tempo antes de FluidSynth (`steady.py`)** | **MIDI interpretado con 640–930 eventos de tempo directo a FluidSynth** | **Ellos (defecto nuestro, medido)** |
| Medidas de audio | por sección: presencia de la melodía en 24 bandas y % enmascarado, cuánto bajar cada parte, pendiente espectral, C80 | LUFS, LRA, cresta, melodía − piano, brillo p/f, Audiobox | Complementarias |
| Ingeniería | hashes de todo, caché por contenido, contratos de salida, CI en 3 sistemas | herramientas propias, pruebas locales | Ellos |
| Diversidad entre obras | 12 palabras al azar → escena → decisiones abiertas | cuaderno de bocetos, ADN | Distinto objetivo |

## Propuestas, por prioridad

**P1. Aplanar el tempo del MIDI antes de FluidSynth (alta; coste bajo; riesgo bajo; MIT).**
- *Qué*: `musiclib/steady.py` reescribe el MIDI de cada parte con **un solo tempo** (500 000 µs y 24 000 ticks por
  negra: 1 tick = 1/48 000 s), cada suceso en el instante que le da el mapa de tempo original. Motivo, según su
  medida: FluidSynth cuenta su posición en ticks y milisegundos enteros y vuelve a empezar la cuenta en cada evento de
  tempo, y los redondeos se acumulan.
- *Lo he medido con nuestra instalación* (FluidSynth 2.6.4 de `tools/fluidsynth`, GeneralUser, 700 negras con un
  evento de tempo en cada una entre 97 y 158 bpm; guion `tools/externos/music-skill-salida/deriva-fluidsynth/deriva_fluidsynth.py`): desvío del inicio
  de nota **0,7 → −13 → −24 → −37 → −44 ms** en la nota 1, N/4, N/2, 3N/4 y N; **aplanado: ≤ 1,1 ms**.
  `sfizz_render` con el mismo MIDI: **0 ms** de deriva. Nuestros `.interpretado.mid` llevan **643–928 eventos de
  tempo** (Nocturno v1/v2, Rondó). Conclusión: en nuestras obras **el piano (FluidSynth) se adelanta cada vez más a
  la cuerda (sfizz)**, del orden de decenas de ms al final, y el «adelanto» que igualamos entre SWAM y sfizz es
  constante, no corrige una deriva.
- *Dónde*: en `herramientas/compilar.py` (o `soundfonts.py`), justo antes de llamar a FluidSynth: una función
  `aplanar_tempo(midi)` con el `MapaTempo` que ya tiene `interpretar.py`. Comprobar antes en una obra real (stem de
  piano del `.interpretado.mid` frente al aplanado, inicios de las últimas notas) y añadir una prueba en
  `herramientas/pruebas/`. Ver también si el render de SWAM (pedalboard) usa segundos o ticks.

**P2. Comprobación de octava y de notas mudas en cualquier instrumento renderizado (media; coste bajo).**
- *Qué*: `vst3 check` lee la altura de cada instrumento en sus teclas más grave, media y aguda con dos medidas (parte
  de la energía en los armónicos impares de la fundamental y suma de subarmónicos) y avisa de un sonido una octava
  arriba o abajo; también busca notas que no suenan.
- *Problema nuestro*: el violonchelo de SWAM sonó una octava baja hasta el commit 88c1794 (su programa traía
  Transpose −12) y lo encontramos tarde. Entraría en el control de calidad de `herramientas/cuerda_swam.py` (y de
  `sfz.py`): estimar la altura de unas notas del stem frente a la escrita.

**P3. Huella del plan original y de lo justificado (media; coste bajo).**
- *Qué*: `round` guarda `plan_first` y marca `plan_changed`; las decisiones guardan una huella de los lugares
  (`place_digest`) y la ronda avisa si lo contestado se movió o creció (`answered_moved`).
- *Problema nuestro*: el riesgo de reescribir el plan para que cuadre con la partitura en F8, y licencias que quedan
  viejas tras una revisión. Entraría en `validar_plan.py` (comparar con `plan-v1.toml`, que ya guardamos a mano en
  algunas obras) y en el tratamiento de `[[licencias]]` de `analizar.py`.

**P4. «Qué compases cambió esta versión» (media; coste bajo-medio).**
- *Qué*: `compare` dice, en compases, dónde difiere cada stem y el máster, y separa los cambios que solo siguen a
  un cambio de nivel.
- *Para nosotros* basta un diff por compás de las notas (eventos o MIDI cuantizado) entre dos `.ly`, para F8 y para
  `references/elegir-versiones.md`: confirmar que una revisión tocó solo los compases previstos y nada más. Nuevo
  modo de `partitura_texto.py` o `evaluador.py --frente-a`.

**P5. Microtiempo con corrección de fase y deriva 1/f (media-baja; coste bajo; validar a ciegas).**
- *Qué*: `musiclib/expression.py`: la distancia al pulso de cada intérprete se corrige un 40 % en cada tiempo (Repp
  2005; van der Steen y Keller 2013) más un retardo motor independiente (Wing y Kristofferson); la velocidad deriva
  con ruido 1/f (Räsänen et al. 2015); en los acordes del piano, la nota de arriba primero.
- *Para nosotros*: sustituir el «jitter pequeño con semilla» del punto 4 de `interpretar.py`. Medir con
  `medir_interpretacion.py` y decidir con un par a ciegas, no por la medida.

**P6. Medidas de mezcla por sección (baja; coste bajo).**
- *Qué*: de `analyze`, la parte de la melodía enmascarada (% de su energía en bandas donde el acompañamiento la supera
  en 3 dB, 24 bandas de 200 Hz a 8 kHz), «cuánto bajar» cada parte que se acerca a la melodía, y la C80 de la mezcla.
- *Para nosotros*: ampliar `medir_sonido.py`, que ya mide melodía − piano, con el % enmascarado por sección. La
  pendiente espectral frente a grabaciones pop no sirve (habría que calibrarla con grabaciones de cámara).

**P7. Higiene de descargas (baja).** Un `tools-lock.json` con tamaño y SHA-256 de lo que va en `tools/` (FluidSynth,
sfizz, SoundFonts, IR) y una orden `doctor` que lo compruebe, como su `runtime-lock.json`.

## Lo que no conviene adoptar

- **Sus bancos de piano y cuerda.** El Steinway de VCSL tiene 42 notas y capas fabricadas, sin pedal real; el violín
  de Iowa es anecoico, con 3 dinámicas y bucles, y su propio `analyze` lo dio demasiado brillante. Salamander, SWAM
  y Sonatina SFZ son mejores; ellos descartan Salamander solo por la cláusula de crédito, que nosotros ya cumplimos.
- **JSON y guion de Python como fuente de verdad.** Se pierden la ortografía (de ahí el la♯), las ligaduras de
  expresión, las articulaciones y las dinámicas escritas, y la partitura legible: nuestro LilyPond es mejor para lo que
  hacemos (y para el crítico y el analizador).
- **Su revisión de la partitura como juez de calidad.** Es de pop (bloques que se repiten, secciones parecidas,
  acordes en bloque) y de manual; nuestros avisos calibrados con corpus la superan de largo. Sus «preguntas» habrían
  dado por bueno el «oom-pah» que nosotros marcamos.
- **Su director de tempo.** Es más pequeño y menos atento a la forma que `interpretar.py` (no tiene perfil de vals,
  ni niveles de frontera, ni clímax).
- **Las 12 palabras al azar.** Buscan que dos piezas del mismo encargo no se parezcan; nuestro problema es otro (la
  banda entre el pastiche que lo varía todo y el compositor menor). Como mucho, como fuente de ideas en el cuaderno
  de bocetos, nunca para decidir forma o armonía.
- **Sala generada, buses con compresión, −14 LUFS, Surge XT, Airwindows, binaural, *plugins*, bucles de juego**: no
  sirven para música de cámara romántica o ya los resolvemos mejor (IR real).
- **El «carácter» por resíntesis SMS.** Ingenioso para dar otro instrumento a un sample, pero con SWAM no lo
  necesitamos, y su autor admite que nada medido dice que suene tan bien como la grabación.

## Ficheros de esta investigación

- Pieza propia: `tools/externos/music-skill-salida/prueba-propia/` (`compose.py`, `song.json`, `decisions.md`,
  `revisions.md`, `association.json`, `final/`, `r2/`).
- Vals: `tools/externos/music-skill-salida/vals-prueba/` (`compose.py`, `song.json`, `decisions.md`, `final_2/` con
  `preview.mp3`, `master.flac`, `score.mid`, `composition.mid`, `midi/`; `extraer_notas.py`, `notas.json`,
  `vals-desde-music-skill-2.ly` y su PDF y MIDI, `vals-desde-score-mid.ly`).
- Medida de la deriva de FluidSynth: `tools/externos/music-skill-salida/deriva-fluidsynth/deriva_fluidsynth.py`
  (argumentos: fluidsynth.exe, SoundFont, carpeta de salida, N) y `deriva_sfizz.py`; resultados, arriba (P1).
