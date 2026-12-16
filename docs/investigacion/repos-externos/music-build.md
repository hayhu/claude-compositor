# music.build: servidor MCP en Java para componer con agentes (análisis y prueba)

## Ficha

| | |
|---|---|
| Repositorio | https://github.com/deer/music.build |
| Commit analizado | `5a783210c0e93684cb0907464ff0b97553320296` (20-06-2026, «uptake base 0.28.0 codemodel 0.24.0 serve 0.7.0»); 35 commits desde el 17-04-2026 |
| Fecha del análisis | 15-12-2026 |
| Licencia | GitHub la etiqueta «Other», pero `LICENSE` es el texto íntegro de la **Apache 2.0** (y así lo dicen la insignia y el README). Sus dependencias del mismo autor (`base.build`, `codemodel.build`, `serve.build`, en Maven Central) declaran también Apache 2.0 en sus POM |
| Qué permite la licencia | Usar, modificar y redistribuir (también en obras derivadas y con fines comerciales), con concesión de patentes. Si se copia código: incluir la licencia, conservar los avisos de autoría y marcar los ficheros cambiados. No da derecho a usar el nombre. Tomar **ideas** no obliga a nada |
| Tamaño | ~14 000 líneas de Java en 17 módulos JPMS, 315 pruebas JUnit, un sitio de documentación (Deno) y un *plugin* de Claude Code con su skill |
| Requisitos | Java 25, Maven (lo trae su *wrapper*), LilyPond opcional (para el PDF) |
| Copia local | `tools/externos/music.build/` (no versionado); JDK en `tools/externos/jdk25/`, Maven y dependencias en `tools/externos/m2/` |
| Cliente y salida | `tools/externos/music.build-cliente/` (scripts nuestros) y `tools/externos/music.build-salida/vals-prueba/` |

**En una frase:** es una caja de herramientas tipada para que un agente escriba notas por llamadas MCP y las exporte a
MIDI, LilyPond, MusicXML y JSON. **No sabe música más allá de lo elemental**: la armonía es un acorde por compás en
estado fundamental, las «reglas» son tres comprobaciones triviales (y la de quintas paralelas ni siquiera está
conectada) y los generadores de acompañamiento producen justo los defectos que nuestro analizador marca. Funciona y
está bien construido como software; como sistema de composición está muy por debajo del nuestro.

## Qué ofrece

- Un **modelo de datos musical exacto e inmutable**: alturas con ortografía (`SpelledPitch`: nombre + alteración +
  octava), intervalos con calidad (`SpelledInterval`: `P5`, `m3`, `A4`…), duraciones como fracciones exactas
  (`Fraction`, nunca `double`), una jerarquía sellada de sucesos (`NoteEvent` = `Note | Rest | Chord | ControlChange |
  ProgramChange`). `C4` = MIDI 60. La transposición respeta la ortografía (do5 − 3.ª M = la♭4, no sol♯4).
- Un **lenguaje de notas compacto** para el agente: `E5/h A5/q <A4 C5 E5>/q r/q G4/q~tie G4/e~stac {G4}A4/q~trill
  cc:expr:90 pc:45`. Duraciones `w h q e s dh dq de h3 q3 e3 s3`; ligaduras `~tie`; articulaciones, adornos,
  velocidad por nota (`~vel:100`), mensajes de control y cambios de programa en línea.
- **56 herramientas MCP** (el README dice 47; la lista real tiene 56) sobre un único estado mutable
  (`CompositionContext`, un solo usuario).
- **Exportación** a MIDI (tipo 1, 480 PPQ, pistas con nombre, armadura, marcadores de sección, curvas CC 11,
  *rit.*/*accel.*), LilyPond (+ PDF si `lilypond` está en el PATH), MusicXML 4.0 y una instantánea JSON del estado.
- **Importación** de MIDI y de ABC.
- Un **registro de sesión** (`session.jsonl`: una línea JSON por llamada con herramienta, argumentos, duración y
  «ok») que se guarda con `export.all` y que, según su documentación, «permite rejugar» la composición.
- Una **consola web** (htmx + SSE) en `http://localhost:3000/` con el estado, el registro y un reproductor MIDI.
- Un *plugin* de Claude Code (`plugins/compose/`) con la skill `music-composition` (sintaxis, flujo, patrones) y una
  referencia de 21 géneros **populares** (jazz, bossa, house, reggae, klezmer, irlandés…; nada de clásico).

## Arquitectura

```
music-pitch, music-time            alturas e intervalos con ortografía; Fraction, compases, tempo, curvas
music-core                         Note, Rest, Chord, ChordSymbol, Velocity, articulaciones, adornos
music-harmony                      Key, Scale (15 tipos), RomanNumeral, ChordProgression,
                                   Harmonizer (harmonize, walkingBass, comp, suggestHarmony),
                                   HarmonicAnalyzer (Krumhansl–Schmuckler global), DiatonicTranspose
music-score, music-voice           Voice, Part, Score, StructuredVoice (voltas); concat, slice, pad, repeat
music-transform                    Transpose, Invert (cromática), Retrograde, Augment
music-instrument                   23 instrumentos: tesitura escrita y «cómoda», programa GM, clave
music-rules                        MeterRule, RangeRule, VoiceLeadingRule, ParallelMotionRule (sin usar)
music-form                         Section, FormalPlan, FormBuilder (secciones, repeticiones, voltas)
music-midi, music-lilypond,        render y lectura MIDI; generador de LilyPond y llamada a lilypond;
music-musicxml, music-abc          MusicXML 4.0; lector ABC
music-mcp                          las 56 herramientas, CompositionContext, instantáneas
music-server                       servidor HTTP (serve.build), MCP en /mcp, consola web, registro de sesión
```

Todos los tipos se construyen con fábricas `Foo.of(...)` sobre un `codemodel` (sistema de rasgos del autor,
`codemodel.build`), con un `ScopedValue` que cada herramienta liga. Es una arquitectura cuidada, con pruebas en
todos los módulos, pero pesada para lo que hace: el núcleo musical cabría en unos cientos de líneas de Python.

## Catálogo de herramientas MCP (56)

Obtenido con `tools/list` del servidor en marcha (esquema completo en
`tools/externos/music.build-cliente/herramientas.json`). `?` = opcional.

| Grupo | Herramientas (parámetros) | Qué hacen |
|---|---|---|
| Partitura | `score.set_metadata(title?, tempo?, time_signature?)`, `score.assign_instrument(voice, instrument)`, `score.set_swing(ratio)`, `score.set_tempo_change(start_bar, end_bar, to_bpm, curve?)`, `score.describe()`, `score.clear()` | Título, tempo, compás; instrumento GM y canal por voz; *swing*; *rit./accel.* lineal o «exponencial» (en realidad cuadrático); resumen; borrar todo |
| Voces | `voice.create(name, notes)`, `voice.append(name, notes)`, `voice.delete(name)`, `voice.list()`, `voice.measure_count(voice)`, `voice.from_motif(voice_name, motif_name, transform?, interval?, direction?, axis?, factor?)` | Crear y ampliar voces con el lenguaje de notas |
| Edición | `voice.set_bar(voice, bar, notes)`, `voice.replace_range(voice, from_bar, to_bar, notes)`, `voice.replace_note(voice, bar, old, new)`, `voice.trim(voice, bars)` | Cambiar un compás, un tramo o una nota en sitio |
| Operaciones | `voice.concat(voice_names, target_voice)`, `voice.repeat(voice, times, target_voice?)`, `voice.slice(voice, start_measure, end_measure, target_voice?)`, `voice.pad_to_measure(voice, start_measure, target_voice?)` | Unir, repetir, recortar, desplazar (canon) |
| Expresión | `voice.set_dynamics(voice, dynamics)`, `voice.set_articulation(voice, articulation, from_bar?, to_bar?)`, `voice.add_expression_curve(voice, start_bar, end_bar, from_value, to_value, curve)` | Velocidad fija por voz, articulación por tramo, curva CC 11 (un valor por compás) |
| Consulta | `query.voice(voice)`, `query.motif(motif)` | La voz en el lenguaje de notas, con `|` entre compases |
| Transformaciones | `transform.transpose(voice, interval, direction?, target_voice?)`, `transform.invert(voice, axis, target_voice?)`, `transform.retrograde(voice, target_voice?)`, `transform.augment(voice, factor, target_voice?)`, `motif.save(voice, motif_name, start_note?, end_note?)` | Siempre crean voz nueva. Inversión **cromática** (espejo en semitonos), no tonal |
| Armonía | `harmony.set_key(key)`, `harmony.chord_progression(progression)`, `harmony.set_bars(bars)`, `harmony.harmonize(voice, target_voice?, octave?)`, `harmony.suggest_harmony(voice)`, `harmony.detect_key(voice)`, `harmony.walking_bass(target_voice?, octave?, bars?, velocity?, approach?)`, `harmony.comp(target_voice?, octave?, style?, bars?, velocity?)`, `harmony.diatonic_transpose(voice, steps, target_voice?)` | Tonalidad; números romanos o cifrado americano por compás; fundamentales; bajo «walking»; acompañamiento en bloques; transporte diatónico |
| Forma | `form.create_section(name, measures?, voice_names?)`, `form.repeat_section(section, new_label?)`, `form.set_ending(section, pass, ending_section)`, `form.build()`, `form.describe()` | Instantánea de las voces como sección, repeticiones, 1.ª y 2.ª vez, ensamblado (destructivo) |
| Comprobación | `rules.check()`, `rules.check_range(voice, instrument)`, `instrument.info(instrument)` | Ver «Conocimiento musical» |
| Batería | `drums.preset(preset, bars)` | 8 patrones (house, rock, swing, vals, bossa…) en el canal 10 |
| Persistencia | `score.save(filename)`, `score.load(filename)`, `score.load_midi(path)`, `score.load_abc(abc)` | Instantánea JSON; importar MIDI (todo sostenido) o ABC |
| Exportación | `export.all(folder?)`, `export.midi(filename?)`, `export.lilypond(filename?)`, `export.musicxml(filename?)` | `export.all` crea `generated_tracks/N_<carpeta>/` con MIDI, LilyPond/PDF, JSON y `session.jsonl`, y devuelve MIDI y .ly en base64 |

## Conocimiento musical codificado (con ejemplos)

Leído en el código y comprobado con el servidor (`tools/externos/music.build-cliente/pruebas_sueltas.txt`).

**Armonía** (`music-harmony`):
- `RomanNumeral.parse`: mayúscula = mayor, minúscula = menor, sufijos `7`, `maj7`, `aug`, `o`/`dim`, `o7`, `m7b5`, y
  `b` delante. **Sin inversiones** (ni `6`, ni `64`, ni bajo distinto: `Am/C` da error), **sin secundarias** (`V/V`),
  **sin napolitana ni sextas aumentadas** (`N6` → «Cannot parse Roman numeral»). El grado se toma de la escala
  **menor natural**: en la menor, `viio7` sale **sol disminuido 7** (debería ser sol♯) y `suggest_harmony` propone
  `v` (mi menor) como dominante.
- `harmonize`: una nota por compás, la fundamental, con la duración del compás.
- `walkingBass` en 3/4: fundamental, 5.ª, 5.ª en todos los compases; en 4/4: fundamental, 5.ª, 3.ª, nota de
  aproximación.
- `comp`: el mismo acorde en estado fundamental en todos los pulsos o en 2 y 3 («quarter_stabs»), sin conducción de
  voces entre acordes.
- `suggestHarmony`: por compás, la tríada diatónica que más duración de la melodía cubre.
- `detectKey`: Krumhansl–Schmuckler **global** sobre toda la voz (ortografía siempre con sostenidos) y **sobrescribe
  la tonalidad** de la partitura como efecto secundario.
- `DiatonicTranspose`: lanza error ante cualquier nota cromática; con la escala menor natural, **la sensible sol♯ de
  la menor ya es «cromática»** («Pitch G#4 is not in scale A natural_minor»).

**Reglas** (`music-rules`; consultivas, nunca bloquean):
- `VoiceLeadingRule`: salto > 12 semitonos (sugerencia) o > 19 (aviso), salto de tritono (sugerencia), misma nota
  más de 4 veces seguidas. No distingue 2.ª aumentada de 3.ª menor (lo reconoce en un comentario).
- `MeterRule`: compás desbordado (error) o último compás incompleto (aviso).
- `RangeRule`: fuera de la tesitura escrita (error) o en los extremos (aviso); solo notas sueltas, no acordes.
- `ParallelMotionRule`: 5.as y 8.as paralelas, **solo si las dos voces tienen exactamente el mismo ritmo** y confunde
  unísono con octava. **`rules.check` no la usa** (solo `VoiceLeadingRule` y `MeterRule`): una voz y su copia una 5.ª
  justa abajo dan «✓ No violations found».

**Forma**: secciones como instantáneas de voces, repetición literal, 1.ª/2.ª vez. No hay noción de frase, cadencia,
periodo, tensión, clímax ni contraste.

**Instrumentos**: violín sol3–mi7 (cómodo hasta la6), violonchelo do2–do6 (cómodo hasta mi5) **con clave sugerida de
sol** (error), programa GM, articulaciones posibles. No hay dobles cuerdas, posiciones ni tocabilidad del piano.

**Interpretación** (MIDI): velocidad fija por voz (`set_dynamics`, que **no se aplica a los acordes**: la mano derecha
del vals salió a 80 aunque se pidió *p* = 49), todas las notas al 90 % de su duración, curva CC 11 de un valor por
compás, *rit.* por interpolación de tempo por compás.

**Generación de LilyPond** (`LilyPondRenderer`): **notación absoluta** (`e''2 a''4`, sin `\relative` ni `\fixed`),
`\version "2.24.0"`, un `\new Staff` por voz con `instrumentName` = nombre de la voz, todos los compases en **una sola
línea** separados por `|` (comprobaciones de compás), clave elegida por la altura media (≥ do4 → sol), pentagramas
ordenados sol antes que fa. Sin `PianoStaff` (las dos manos son pentagramas sueltos sin llave), sin dinámicas, sin
ligaduras de expresión, sin cambios de armadura entre secciones. `\tempo 4 = N` siempre a la negra. Las duraciones
que no reconoce se redondean en silencio.

## Prueba realizada

**Instalación.** JDK Temurin 25.0.5.1+2 portátil (zip de 141 MB, SHA-256 comprobado con la API de Adoptium) en
`tools/externos/jdk25/`. Compilación con su `mvnw` (Maven 3.9.16, que se descarga solo), con `MAVEN_USER_HOME` y el
repositorio local en `tools/externos/m2/` para no tocar `~/.m2`: **BUILD SUCCESS en 3 min** la primera vez (descarga
incluida; 90 MB de dependencias). **Pruebas: 315, 0 fallos, 40 s.** Espacio total: JDK 291 MB, Maven 90 MB, repo 22 MB.

**Servidor.** `exec:java -pl music-server` dejaría la salida dentro del repo clonado, así que se arranca con `java
--module-path … -m build.music.server/build.music.server.MusicMcpServer` desde `tools/externos/music.build-salida/`
(script `arrancar_servidor.sh`). Arranca en ~2 s; responde en `/health` y en `/mcp` (JSON-RPC, MCP *streamable HTTP*).
Cliente propio sin dependencias: `mcp_cliente.py` (`initialize`, `tools/list`, `tools/call`, rejugar un registro).

**Encargo compuesto con sus herramientas** (`componer_vals.py`): «Vals para violín y piano, la menor, 3/4, ♩ = 144,
A–B (do mayor)–A′», 24 compases. Yo escribí las líneas del violín (es lo que hace el agente en este sistema); el
piano lo generaron sus herramientas: `harmony.harmonize` (bajo: una fundamental por compás) y `harmony.comp`
(«quarter_stabs»: acordes en 2 y 3). A′ se hizo con `motif.save` + `voice.from_motif` + `voice.replace_range`
(nueva cadencia con la cima en fa6). Después: secciones y `form.build`, instrumentos, dinámicas, curva CC 11 y *rit.*
final. **50 llamadas en 2,3 s**; `export.all`, 1,4 s (con el PDF de LilyPond). Resultado en
`tools/externos/music.build-salida/vals-prueba/` (`vals_prueba.ly`, `.mid`, `.pdf`, `.musicxml`, `.json`,
`session.jsonl`; registro legible en `music.build-cliente/llamadas-vals.txt`).

**Qué funcionó:** todas las herramientas usadas; la ortografía (sol♯ en la menor, la♭ al transponer); el ensamblado
de la forma; el .ly compila con LilyPond 2.24.4 y las notas son correctas.

**Errores y defectos encontrados** (todos reproducibles):

| # | Defecto | Efecto | Dónde |
|---|---|---|---|
| 1 | `export.all` **borra el .ly** tras grabar el PDF (aunque el mensaje dice dónde está) | Solo se recupera de la respuesta en base64 (nuestro `exportar.py`) o con `export.lilypond`, que lo devuelve como texto | `LilyPondEngraver.engravePdf` (`Files.deleteIfExists`) |
| 2 | El **MIDI de `export.all` en disco es el de LilyPond**, no el suyo: el `\midi {}` del .ly escribe `<nombre>.mid` en la misma carpeta y lo pisa | Ese .mid no lleva programas, nombres ni curvas, y **la línea de cifrados suena como una pista más** (65 notas). El MIDI bueno solo viene en la respuesta base64 | `ExportTools.exportAll` + `LilyPondRenderer` (`\midi {}`) |
| 3 | La línea `ChordNames` usa `1` (redonda) en cada compás y escribe la duración tras el cifrado (`e:71`) | En 3/4: **32 fallos de comprobación de compás** y cifrados absurdos («E⁹ ¹³» en vez de E7, «A» en vez de Am); se ve en `vals_prueba_compilado.png` | `renderChordNames`, `chordToChordMode` |
| 4 | `rules.check` no comprueba paralelas | Quintas paralelas literales: «No violations» | `RulesTools.check` |
| 5 | `voice.set_dynamics` no afecta a los acordes | Mano derecha a *mf* aunque se pidió *p* | `CompositionContext.applyVoiceDefaults` (solo `Note`) |
| 6 | El registro de sesión escribe **dos líneas por llamada** (fase de inicio y de fin), marca `ok: true` aunque la herramienta devuelva error, **no se vacía con `score.clear`** y no incluye las 3 últimas fases (las de después de escribirse) | Rejugarlo tal cual ejecuta todo dos veces y arrastra composiciones anteriores | `MusicMcpServer` (no filtra `ToolCallEvent.Phase`) |
| 7 | Rejugar (deduplicando) da **las mismas notas**, pero no el mismo fichero: el orden de los pentagramas cambia (y con él dónde caen las marcas de tempo) | Reproducible en contenido, no byte a byte | `FormTools.createSection` usa un `HashMap` para las voces |
| 8 | La skill de ellos muestra `|` en los ejemplos del lenguaje de notas, pero el analizador lo rechaza | «Invalid note token '\|'» | `plugins/compose/.../SKILL.md` frente a `CreateNoteTools` |
| 9 | `viio7` en menor sale sobre el 7.º grado natural; `diatonic_transpose` falla con la sensible; `detect_key` y `suggest_harmony` sobrescriben el estado | Inservible para el menor armónico romántico | `RomanNumeral`, `DiatonicTranspose`, `HarmonyTools` |
| 10 | `instrument.info cello` sugiere clave de sol | Menor | `Instruments.CELLO` |

**La pieza, medida con nuestras herramientas.** Convertida a nuestro formato (receta, pasos 6–7) y pasada por
`analizar.py --compases 24`: **0 errores y 10 avisos** (informe en `vals-prueba/analisis/informe-analisis.md`):
bajo en rejilla (100 % de compases con el mismo ritmo) y clavado (repite la nota del pulso en el 71 %), piano sin
voz interior (0 %) y sin papel de socio (0 %), m.d. del piano por encima o al unísono del violín en el 17 % de los
pulsos, melodía de arpegio (46 % de terceras), la misma cadencia 3 de 5 veces, calco del bajo, diatonismo plano y
poca variedad rítmica. `evaluador.py`: **z = −3,16, los dos tramos en la clase «llm»** (superficie −2,12 y bajo −1,79,
hacia el pastiche). Lo que su `rules.check` dio por limpio, nuestro analizador lo desmonta en diez puntos.
Parte de esos defectos son míos (la melodía, escrita deprisa para probar), pero el bajo, el piano y la cadencia
repetida son **los que generan sus herramientas por diseño**.

## Receta: una pieza de cuerda y piano con su servidor y paso a nuestro formato

Todo en Git Bash desde la raíz del repo. Los scripts están en `tools/externos/music.build-cliente/`.

1. **JDK 25 portátil** (una vez): bajar `OpenJDK25U-jdk_x64_windows_hotspot_*.zip` de
   `https://api.adoptium.net/v3/binary/latest/25/ga/windows/x64/jdk/hotspot/normal/eclipse` (~141 MB), comprobar el
   SHA-256 con `https://api.adoptium.net/v3/assets/latest/25/hotspot?architecture=x64&image_type=jdk&os=windows&vendor=eclipse`
   y descomprimir en `tools/externos/jdk25/` (queda `jdk-25.0.5.1+2/`).
2. **Clonar y compilar** (una vez, ~3 min):
   `git clone https://github.com/deer/music.build tools/externos/music.build` y
   `bash tools/externos/music.build-cliente/compilar_music_build.sh` (Maven y dependencias en `tools/externos/m2/`;
   deja el classpath del servidor en `cp.txt`).
3. **Arrancar el servidor** (en segundo plano): `bash tools/externos/music.build-cliente/arrancar_servidor.sh`.
   Escucha en `http://localhost:3000/mcp` (otro puerto: `PORT=4000`); trabaja en `tools/externos/music.build-salida/`.
   Comprobar con `curl -s localhost:3000/health` y `python -I tools/externos/music.build-cliente/mcp_cliente.py lista`.
4. **Componer por llamadas** (modelo: `componer_vals.py`): `score.clear`; `score.set_metadata` (título, tempo,
   compás); por sección: `harmony.set_key`, `harmony.set_bars` (cifrado por compás, local a la sección), la cuerda
   con `voice.create name=violin` (o `cello`) en el lenguaje de notas **sin `|`**, el piano en dos voces `piano_der`
   y `piano_izq` (escritas a mano: los generadores `harmonize`/`comp`/`walking_bass` dan bajo en rejilla y acordes
   en bloque), `form.create_section`, y `voice.delete` de las voces que cambian; al final `form.build`,
   `score.assign_instrument` (violin/cello/piano) y, si se quiere, `rules.check_range`.
   Nombres de voz sin guion (`piano_der`): el guion se traduce en el paso 6.
5. **Exportar** sin fiarse de los ficheros en disco: `python -I tools/externos/music.build-cliente/exportar.py
   <carpeta> <nombre>` guarda el .ly y el MIDI propio de music.build desde la respuesta base64 (los de
   `generated_tracks/` están mal: defectos 1 y 2).
6. **Notas cuantizadas exactas** (mejor que el MIDI, que acorta cada nota al 90 % y pierde la ortografía):
   `python -I tools/externos/music.build-cliente/musicbuild_a_notas.py <carpeta>/notas.json --plantilla violin-piano
   --tonalidad "la menor" --compas 3/4 --tempo 144 --titulo "..." --voz violin=violin --voz piano-der=piano_der
   --voz piano-izq=piano_izq` (lee cada voz con `query.voice`; ligaduras fundidas, adornos y CC descartados).
7. **A nuestro LilyPond**: `python herramientas/notas_a_ly.py <carpeta>/notas.json -o <carpeta>/obra.ly` (`\fixed`,
   un compás por línea con `% c. N`, pentagramas `violin`/`cello`/`piano-der`/`piano-izq`). Alternativa por MIDI:
   `notas_a_ly.py <mid> --parte violin=violin --parte piano-der=piano_der --parte piano-izq=piano_izq` con el MIDI del
   paso 5 (no el de `generated_tracks/`).
8. **Medir y parar**: `python herramientas/analizar.py <carpeta>/obra.ly --compases N` (escribe en
   `salida/<nombre>/`) y `python herramientas/evaluador.py <carpeta>/obra.ly --tonalidad "..."`; detener el servidor
   (PowerShell: `Stop-Process -Id (Get-NetTCPConnection -LocalPort 3000 -State Listen).OwningProcess`).

Para **reproducir** una sesión: `python -I mcp_cliente.py rejugar <session.jsonl>` (funde los pares de líneas, empieza
en el último `score.clear` y salta las exportaciones). Da las mismas notas; el orden de los pentagramas puede variar.

## Comparación con nuestro sistema

| Aspecto | music.build | Nuestro sistema | Quién gana |
|---|---|---|---|
| Medio de composición | Llamadas MCP con un lenguaje de notas; el agente escribe cada nota | El compositor escribe LilyPond con `\fixed`, plantillas y un plan por fases | Empate en expresividad; el nuestro da notación lista para leer y comentar |
| Modelo de alturas | Ortografía exacta y aritmética de intervalos con calidad | LilyPond (ortografía en el texto; `\transpose` nativo); `notas_a_ly.py` deduce la ortografía de la tonalidad | Ellos, en lo que sirve para importar de fuentes con ortografía |
| Armonía | Un acorde por compás, fundamental, menor natural; sin inversiones, secundarias ni acordes cromáticos | `cifrados.py`: inversiones, `V7/IV`, `N6`, `It6`/`Fr6`/`Al6`, `Cad64`, sensible elevada en menor; armonía real frente al plan | **Nosotros**, con mucha diferencia |
| Tonalidad | Krumhansl–Schmuckler global; sobrescribe el estado | Krumhansl–Kessler por compás con Viterbi (`analisis_gramatica.py`) | **Nosotros** |
| Conducción de voces | Saltos, tritono, notas repetidas; paralelas no conectadas | Paralelas entre voces reales con ritmos distintos, sensible, 7.ª, apoyaturas, duplicaciones, voces interiores, piano que tapa (`analisis_musical.py`, `analisis_oficio.py`) | **Nosotros** |
| Forma | Secciones como instantáneas; repetición literal | Plan, matriz de contraste, segmentación por novedad, avisos de forma y de regresos calibrados con el corpus | **Nosotros** |
| Acompañamiento | Generadores mecánicos (fundamental, «walking», bloques) | Reglas y avisos de bajo como línea, piano socio, voz interior | **Nosotros**; sus generadores producen nuestros avisos |
| Evaluación | `rules.check` consultivo | Analizador calibrado, evaluador de banda, J2, Bradley–Terry, examen fijo | **Nosotros** (su vals: 10 avisos y clase «llm») |
| Interpretación y sonido | Velocidad fija, 90 % de duración, CC 11 por compás, *rit.* | `interpretar.py`, SWAM/sfizz, sala por convolución | **Nosotros** |
| LilyPond generado | Absoluto, una línea, sin llave de piano ni dinámicas; cifrados rotos en 3/4 | Convenciones propias, un compás por línea, plantillas | **Nosotros** |
| Exportaciones | MIDI, LilyPond, MusicXML, JSON | LilyPond → PDF, PNG, MIDI, eventos, MP3 | Ellos solo en MusicXML (no lo necesitamos) |
| Registro de la sesión | `session.jsonl` de llamadas (con los defectos del n.º 6) | Git, artefactos por fase, `evaluacion/juicios.jsonl` (juicios, no llamadas) | Idea aprovechable; su implementación, no |
| Edición quirúrgica por compás | `voice.set_bar`, `replace_range`, `replace_note` | Un compás por línea con `% c. N` + la herramienta de edición | Empate |
| Ingeniería | Tipos inmutables, fracciones exactas, 315 pruebas, JPMS | Python, pruebas por herramienta | Ellos en rigor de tipos; irrelevante para la calidad musical |

## Propuestas (por prioridad)

1. **Bitácora de llamadas por obra** (la idea de `session.jsonl`, bien hecha). *Qué:* que `compilar.py`,
   `analizar.py`, `evaluador.py`, `partitura_texto.py` y `validar_plan.py` añadan una línea JSON a
   `obras/<obra>/bitacora.jsonl` (hora, herramienta, argumentos, versión del .ly por hash, resultado: errores, avisos,
   z, duración). *Dónde en su repo:* `music-server/.../MusicMcpServer.java` (suscriptor de `toolCallEvents`) y
   `ExportTools.exportAll`. *Problema nuestro:* hoy no podemos auditar si el compositor siguió el método (¿pasó
   `analizar.py` con 0 errores tras cada sección?, ¿cuántas vueltas dio?) ni comparar procesos entre versiones del
   método en el examen fijo; solo vemos el resultado y los documentos de fase. *Fichero:* un `herramientas/bitacora.py`
   de ~40 líneas llamado desde los `main()`; lectura en `examen.py informe`. *Coste:* 1–2 h. *Riesgo:* bajo (si falla,
   no escribir; nunca bloquear). Evitar sus fallos: una línea por llamada, `ok` real, sin datos de otras obras.
   *Licencia:* es una idea; no hace falta copiar código.
2. **Ortografía opcional en el JSON de `notas_a_ly.py`.** *Qué:* aceptar `[midi, inicio, duración, "gis"]` (o el
   nombre en inglés `G#4`) y usarlo en lugar de deducirlo de la tonalidad. *Dónde en su repo:* `SpelledPitch`,
   `SpelledInterval` (`music-pitch`). *Problema nuestro:* al importar obras de sistemas externos o de fuentes con
   ortografía (music.build, MusicXML, ABC), el paso por números MIDI pierde la escritura de las notas cromáticas
   (la♭ frente a sol♯), lo que ensucia `partitura_texto.py` y el cifrado que lee el crítico. *Fichero:*
   `herramientas/notas_a_ly.py` (función `nombre`) y `musicbuild_a_notas.py`. *Coste:* 1 h. *Riesgo:* bajo.
3. **music.build como generador de controles «LLM con herramientas»** para la calibración (no para componer).
   *Qué:* producir con su servidor y sus generadores (`harmonize`, `comp`, `walking_bass`) piezas de control del lado
   del pastiche, como otra clase de comparación para el evaluador y el banco FLIP/STAY. *Problema nuestro:* el
   evaluador separa al maestro del LLM, pero los ejemplos del lado LLM son de un solo origen; un segundo origen con
   acompañamiento mecánico comprobaría que las bandas no están ajustadas a un único estilo de pastiche. *Fichero:*
   la receta de arriba + entrada en el corpus de control de `calibrar_*.py`. *Coste:* medio día para 6–10 piezas.
   *Riesgo:* bajo, pero valor incierto: `degradar.py` ya siembra defectos parecidos. Hacerlo solo si falta variedad
   en el lado LLM.

## Lo que NO conviene adoptar

- **Sus generadores de acompañamiento** (`harmony.harmonize`, `comp`, `walking_bass`, `suggest_harmony`): fabrican
  exactamente el «oom-pah», el bajo en rejilla y el piano sin voz interior que nuestras reglas prohíben.
- **Su análisis armónico, sus reglas y su transporte diatónico**: muy por debajo de `cifrados.py`,
  `analisis_musical.py`, `analisis_oficio.py` y `analisis_gramatica.py` (sin inversiones, sin secundarias, menor
  natural, paralelas desconectadas).
- **Su generador de LilyPond**: absoluto, sin llave de piano ni dinámicas, cifrados rotos fuera de 4/4; nuestras
  plantillas y convenciones son mejores.
- **Componer a través de su MCP**: el agente sigue escribiendo cada nota; las herramientas añaden mecánica, no oficio,
  y cuestan una pila Java 25 (~400 MB) y un servidor en marcha. No mejora nada de lo que limita nuestras obras (bajo
  como línea, forma, enganche).
- **Sus transformaciones** (transposición, inversión cromática, retrogradación, aumentación) como motor de
  desarrollo: LilyPond ya tiene `\transpose`, `\retrograde` e `\inversion`, y la inversión tonal y las variaciones
  que nos interesan no están en su biblioteca.
- **Su skill y su referencia de géneros**: orientadas al pop y al jazz; nada que nuestra skill no cubra mejor para el
  repertorio romántico.
- **Su interpretación MIDI** (velocidad fija, 90 % de duración, CC 11 por compás): `interpretar.py` va muy por
  delante.

## Ficheros de esta investigación

- `tools/externos/music.build-cliente/`: `mcp_cliente.py` (cliente MCP y `rejugar`), `componer_vals.py`,
  `exportar.py`, `musicbuild_a_notas.py`, `pruebas_sueltas.py` (+ `.txt`), `arrancar_servidor.sh`,
  `compilar_music_build.sh`, `herramientas.json` (esquemas de las 56 herramientas), `llamadas-vals.txt`, `cp.txt`.
- `tools/externos/music.build-salida/vals-prueba/`: lo exportado por music.build (`vals_prueba.*`, `session.jsonl`),
  su compilación con LilyPond 2.24.4 (`vals_prueba_compilado.*`), la conversión a nuestro formato
  (`vals_notas.json`, `vals_nuestro.ly`), el análisis y el evaluador (`analisis/`) y la sesión rejugada (`rejugado/`).
- Registros de compilación: `tools/externos/build-install.log`, `build-test.log`, `servidor.log`.
