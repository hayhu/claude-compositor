# Proyecto «musica»: Claude como compositor

Claude compone música clásica (cuerda frotada y piano) escribiendo LilyPond, dentro de un flujo
con planificación, reglas, comprobaciones automáticas y crítica. El diseño completo está en
[docs/diseno-skillflow-compositor.md](docs/diseno-skillflow-compositor.md).

## Estructura

| Ruta | Qué hay |
|---|---|
| `herramientas/compilar.py` | `.ly` → PDF, PNG, MIDI, eventos y MP3 en `salida/<obra>/` |
| `herramientas/analizar.py` | Comprobaciones automáticas → `salida/<obra>/informe-analisis.md` |
| `herramientas/eventos.ly` | Extractor de eventos que LilyPond inyecta (`-dinclude-settings`) |
| `herramientas/validar_plan.py` | Valida `plan.toml` (compuerta de F2–F6) |
| `herramientas/analisis_musical.py`, `cifrados.py`, `calibrar_paralelas.py` | Comprobaciones musicales de H5 (paralelas, también de pulso a pulso, armonía frente al plan, sensible, 7.ª, apoyaturas, tensión, ritmo), las licencias por comprobación (`aviso = "…"` en `[[licencias]]`) y el intérprete de cifrados del plan (`docs/investigacion/fricciones-analizador.md`) |
| `herramientas/analisis_oficio.py`, `calibrar_oficio.py` | Comprobaciones de oficio de H9 (bajo en rejilla, calco, duplicaciones, voces interiores, piano que tapa, melodía de arpegio, escalera, catálogo, clímax), calibradas con el corpus |
| `herramientas/analisis_global.py`, `analisis_piano.py`, `calibrar_global.py` | Avisos globales (cima reservada, fórmulas de catálogo, línea larga, cadencias repetidas, piano socio frente a «oom-pah»), calibrados con el corpus lento y rápido |
| `herramientas/analisis_bajo.py`, `calibrar_bajo.py` | Avisos de banda del bajo (inquieto, clavado, saltarín, plantilla, repetición rearmonizada), calibrados con el corpus corregido |
| `herramientas/analisis_forma.py`, `calibrar_forma.py` | Avisos de forma (forma de catálogo, un solo ritmo), con segmentación por novedad de material, calibrados con el corpus (`docs/investigacion/calibracion-forma.md`) |
| `herramientas/analisis_repeticion.py`, `calibrar_repeticion.py` | Tabla informativa (sin avisos) «Repetición frente a los maestros»: 2.ª frase, regreso del tema en 8 c., qué capa cambia en cada regreso, eco corto y patrón conservado, con el percentil frente a los maestros lentos o rápidos (`repertorio/perfiles/repeticion-maestros.json`; `docs/investigacion/calibracion-repeticion.md`) |
| `herramientas/evaluador.py`, `superficie.py` | Evaluador de banda (maestro frente a compositor menor y a pastiche de LLM) y discriminador de superficie: solo diagnóstico; no vota entre versiones que difieren en clímax, regresos o bajo (ahí se invierte) |
| `herramientas/idiolecto.py`, `idiolecto_calibracion.json` | Idiolecto (cuánto establece la obra sus propias normas, sin copias literales), en melodía y bajo, situado frente a maestros y menores del corpus pedagógico; con `--frente-a`, aviso si una versión lo baja. Solo diagnóstico de grupo y aviso al tocar material de un modelo; no juzga versiones ni es objetivo (`docs/investigacion/evaluador-calidad/oyente/`) |
| `herramientas/juicios.py`, `escala_bt.py`, `ruido_jueces.py`, `tablero.py` | Registro común de juicios (`evaluacion/juicios.jsonl`), escala Bradley–Terry con intervalos (`frente --estricto`: «mejor» solo si el IC 95 % excluye el 0), ruido de los jueces y tablero por obra (`docs/investigacion/escala-y-ruido.md`) |
| `herramientas/banco_flip_stay.py`, `juez_audio.py` | Banco de sensibilidad (cambios con respuesta conocida) que todo juez pasa antes de usarse; juez de audio con Antigravity, solo desempate de forma, regresos y clímax (`docs/investigacion/panel-jueces.md`) |
| `herramientas/examen.py`, `examen/` | Examen fijo de 6 encargos: prueba de regresión del método frente a obras reales que el compositor no estudia (`examen/README.md`) |
| `herramientas/analisis_voz_interior.py`, `calibrar_caracter.py` | `[piano sin voz interior]` y la calibración de los avisos por carácter (lento, lento-canto, rápido; `docs/investigacion/calibracion-caracter.md`) |
| `herramientas/partitura_texto.py` | Partitura compás a compás en texto, con alturas absolutas y el cifrado del plan, para el crítico |
| `herramientas/notas_a_ly.py` | De JSON o MIDI de otros sistemas a nuestro LilyPond, para juzgarlos en el examen (`docs/investigacion/repos-externos/comparacion.md`) |
| `herramientas/evaluacion_ciegas.py` | Kit de escucha a ciegas (H6): MP3 anónimos y normalizados, cuestionario y clave codificada en base64 (para no verla sin querer); `revelar` calcula los resultados |
| `herramientas/nueva_obra.py` | Crea `obras/<fecha>-<slug>/` con los artefactos de partida |
| `herramientas/lib/compositor.ly` | Utilidades para las partituras (`\include "compositor.ly"`) |
| `herramientas/instrumentos.py` | Registros y afinaciones de los instrumentos |
| `herramientas/soundfonts.py` | Lector de SF2 y pila de sonido: piano Salamander, violín y violonchelo Sonatina, GeneralUser de base; adapta el MIDI a cada preset (ver `docs/investigacion/interpretacion-y-sonido.md`, sección 6) |
| `herramientas/mezcla.py` | Sala y mezcla (por defecto): una pista por instrumento, escenario, ecualización, sala por convolución (Jack Lyons, OpenAIR), −18 LUFS y limitador; `preparar-ir` prepara la respuesta al impulso (sección 9 del mismo informe) |
| `herramientas/sfz.py`, `sfz_calibracion.json` | Violín y violonchelo con sfizz y Sonatina 4.0 en SFZ: *keyswitches* por articulación, vibrato CC21 y nivel calibrado tecla a tecla con el SF2 (`--calibrar`) |
| `herramientas/cuerda_swam.py`, `vst_render.py`, `medir_ataques.py` | Cuerda con SWAM (VST3 sin pantalla, `pedalboard` en `tools/vst/venv`, siempre con `-I`): se rinde a la vez que sfizz, se iguala a su pista (sonoridad, rango y adelanto) y pasa un control de calidad; si falla o falta, suena sfizz con un aviso. `--sin-swam` para comparar. Ganó 5 de 5 en la escucha a ciegas del usuario (`docs/investigacion/sonido-opciones-compra.md` §7) |
| `herramientas/medir_sonido.py` | Medidas del audio: LUFS, LRA, pico, cresta, melodía − piano y brillo del p frente al f |
| `herramientas/medir_audiobox.py` | Meta Audiobox Aesthetics (en su venv de `tools/audiobox/`): PQ, PC, CE y CU de cada audio. Alarma de defectos gruesos de sonido (`--frente-a` la misma obra: GeneralUser, ruido, baja tasa, recorte); no mide gusto entre cadenas buenas (prefiere el sonido seco), interpretación ni composición (`docs/investigacion/audiobox.md`) |
| `herramientas/interpretar.py`, `interpretar_anterior.py`, `medir_interpretacion.py` | Intérprete (forma y carácter: jerarquía de fronteras, perfiles por sección, vals, techo de stretta; §10 del informe de sonido), el anterior como recurso si falla, y sus medidas (alargamiento por nivel, CV, rango de dinámica) |
| `herramientas/pruebas/` | Partituras con errores sembrados y `test_analizar.py` |
| `.claude/skills/compositor/` | La skill: `SKILL.md` (orquestador F0–F11), `references/` (conocimiento), `plantillas/` (.ly de partida), `artefactos/` (documentos de cada fase y `plan.toml` modelo) |
| `.claude/agents/critico-musical.md` | El crítico independiente de F9, calibrado con el repertorio clásico (`references/rubrica.md`, `references/repertorio-referencia.md`) |
| `memoria/` | Perfil de gusto del usuario y errores frecuentes del compositor |
| `obras/` | Una carpeta por obra con todos sus artefactos; `catalogo.md` |
| `evaluacion/` | Juicios de todos los jueces (`juicios.jsonl`), manifiesto de kits, tablero, ruido y escala |
| `linea-base/` | Piezas H0 escritas sin skill, para comparar (no tocar) |
| `salida/`, `tools/` | Generados / binarios descargados: fuera de git |

## Comandos

```powershell
python -m herramientas.juicios anotar --kit <obra>/<kit> --juez J2 ... --respuesta <ruta>   # cada juicio, en cuanto se lee
python -m herramientas.escala_bt frente <id1> <id2> --nivel obra --estricto                # ¿gana una obra a otra?
python herramientas/examen.py estado | montar <version> | recoger | informe                 # examen fijo del método
python -m herramientas.pruebas.test_canon            # canon de reglas frente a las herramientas
python build.py obras/<fecha>-<slug>/<slug>.ly --png          # compilar (PDF, PNG, MIDI, MP3)
python herramientas/nueva_obra.py <slug> --plantilla violonchelo-piano --titulo "..."   # obra nueva
python herramientas/validar_plan.py obras/<fecha>-<slug>/plan.toml   # validar el plan
python herramientas/analizar.py obras/<fecha>-<slug>/<slug>.ly --plan obras/<fecha>-<slug>/plan.toml   # analizar
python herramientas/partitura_texto.py obras/<fecha>-<slug>/<slug>.ly --plan obras/<fecha>-<slug>/plan.toml   # partitura en texto (F9)
python herramientas/evaluador.py <ly> [--frente-a <ly>] [--salida salida/<obra>/evaluador.txt]   # banda del maestro; elegir entre versiones
python herramientas/idiolecto.py <ly> [--frente-a <ly>] [--salida salida/<obra>/idiolecto.md]   # idiolecto: diagnóstico de grupo y aviso de claudización
python -I repertorio/corpus/auditar.py   # repeticiones, da capo y tempo del corpus
python herramientas/evaluacion_ciegas.py montar <nombre> <partituras...>   # kit de escucha a ciegas (H6)
python herramientas/evaluacion_ciegas.py revelar <nombre>                   # resultados, tras rellenar el cuestionario
python -m herramientas.pruebas.test_analizar          # pruebas del analizador
python -m herramientas.pruebas.test_validar_plan      # pruebas del validador
python -m herramientas.pruebas.test_soundfonts        # pruebas de la pila de sonido
python herramientas/soundfonts.py --pila              # qué SoundFont suena en cada instrumento
python -m herramientas.pruebas.test_mezcla            # pruebas de la sala y la mezcla
python -m herramientas.pruebas.test_sfz               # pruebas de la cuerda en SFZ
python -m herramientas.pruebas.test_audiobox          # pruebas de Audiobox (se salta sin su venv)
python herramientas/medir_audiobox.py <mp3...> [--frente-a <mp3>]   # Audiobox: PQ y ΔPQ (defectos gruesos de sonido)
python -m herramientas.pruebas.test_interpretar       # pruebas del intérprete
python -m herramientas.pruebas.test_idiolecto         # pruebas del idiolecto
python herramientas/medir_interpretacion.py <ly> --midi <mid...> [--mp3 <mp3...>]   # medir la agógica
python herramientas/medir_sonido.py <ly> --mp3 <mp3...>            # medir audios (y --midi <mid> --cadena sala)
python build.py <ly> --sin-sala | --sin-sfz           # rutas anteriores, para comparar
```

## Reglas al escribir LilyPond

Las convenciones completas están en `.claude/skills/compositor/references/lilypond-convenciones.md`.
Lo esencial:
- partir siempre de una plantilla de `.claude/skills/compositor/plantillas/`;
- `\fixed`, nunca `\relative`; un compás por línea con `|` y `% c. N`;
- pentagramas con nombre canónico (`violin`, `cello`, `piano-der`…); sin `\repeat`;
- tras cada sección, `analizar.py` con **0 errores** antes de seguir.

## Entorno

- LilyPond 2.24.4 (winget), Python 3.12, ffmpeg (winget).
- `tools/` no se versiona. Para reconstruirlo:
  - FluidSynth 2.6.4: zip `fluidsynth-v2.6.4-win10-x64-cpp11.zip` de las releases de
    github.com/FluidSynth/fluidsynth, descomprimido en `tools/fluidsynth/`;
  - SoundFont `GeneralUser-GS.sf2` del repositorio github.com/mrbumpy409/GeneralUser-GS,
    en `tools/soundfonts/` (base y respaldo: es lo único imprescindible);
  - piano: `SalamanderGrandPiano.sf2` (1,27 GB, CC BY 3.0) de
    https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/SalamanderGrandPiano-SF2-V3+20200602.tar.xz;
    se descomprime y el `.sf2` se deja en `tools/soundfonts/SalamanderGrandPiano.sf2` (su README, como
    `SalamanderGrandPiano-LEEME.txt`);
  - violín y violonchelo: `SonatinaSymphonicOrchestra.sf2` (495 MB, CC Sampling Plus 1.0) de
    http://ftp.osuosl.org/pub/musescore/soundfont/Sonatina_Symphonic_Orchestra_SF2.zip; el `.sf2` del
    zip, en `tools/soundfonts/SonatinaSymphonicOrchestra.sf2` (su léame, como
    `SonatinaSymphonicOrchestra-LEEME.txt`).
  Si falta alguno de los dos, ese instrumento suena con GeneralUser, con un aviso.
  - sala (por defecto; si falta, el render de antes con un aviso): la respuesta al impulso
    `rir_jack_lyons_lp2_96k.wav` (B-format, 96 kHz, CC BY 4.0 según la ficha de OpenAIR) de
    https://webfiles.york.ac.uk/OPENAIR/IRs/ (Jack Lyons Concert Hall), en `tools/descargas/ir/` con su
    `Read Me.txt`; luego `python -I herramientas/mezcla.py preparar-ir` deja
    `tools/ir/jack_lyons_lp2_estereo_48k.wav` (y su `.json`);
  - cuerda en SFZ (si falta, FluidSynth y Sonatina SF2, con un aviso): sfizz 1.2.3, zip
    `sfizz-1.2.3-win64.zip` de las releases de github.com/sfztools/sfizz; `sfizz_render.exe` y
    `sfizz.dll`, en `tools/sfizz/`. Y Sonatina 4.0 en SFZ (CC Sampling Plus 1.0), solo la cuerda
    solista (~345 MB), con los dos `git` de `docs/investigacion/interpretacion-y-sonido.md`, 8.2
    (`git clone --depth 1 --branch v4.0 --filter=blob:none --sparse https://github.com/peastman/sso.git tools/sso`
    y su `sparse-checkout set`).
  - cuerda con SWAM (opcional; si falta, sfizz): SWAM Violin 3 y Cello 3 (Audio Modeling; prueba de 15 días desde el
    15-12-2026, 99 $ por instrumento: **comprarlo es decisión del usuario**), en
    `C:\Program Files\Common Files\VST3\SWAM\Strings`, y el venv `tools/vst/venv` con `pedalboard` 0.9.26. La licencia
    permite usar lo renderizado; los MP3 llevan su crédito. Con SWAM, una obra tarda ~1 min 45 s en compilarse: para
    las compilaciones intermedias, `build.py <ly> --sin-audio` (PNG y análisis) o `--sin-swam`.
  - jueces de sonido (opcional; si falta, `medir_sonido.py` no da los ejes de Audiobox): Meta Audiobox
    Aesthetics 0.0.4 (código CC BY 4.0, partes MIT; pesos CC BY 4.0, ~415 MB), en un entorno virtual propio
    con el torch de CPU de PyPI (~775 MB): `python -m venv tools/audiobox/venv`;
    `tools/audiobox/venv/Scripts/python.exe -m pip install audiobox_aesthetics requests` (al 0.0.4 le falta
    declarar `requests`); los pesos, de Hugging Face `facebook/audiobox-aesthetics`, en `tools/audiobox/hf`
    (se bajan solos en la primera medida con `HF_HOME=tools/audiobox/hf`; `medir_audiobox.py` lo fija).
  Es material descargado: el Python que lo lee, con `-I`; lo único que se ejecuta es `sfizz_render.exe` (y el
  Python de `tools/audiobox/venv`, siempre con `-I`).
  Una obra (crudo + interpretado) se compila en ~35 s: por audio, la cuerda (sfizz, ~2 s, ~140 MiB) y el
  piano (FluidSynth, ~7 s, ~1,25 GB) a la vez, y la mezcla, ~5 s. Las licencias piden atribución:
  `docs/creditos-sonido.md` (también va en cada MP3 y en `salida/<obra>/CREDITOS-SONIDO.txt`).
- Claude no oye. El usuario no está en el bucle de revisión: cada paso se valida con evaluadores independientes (`evaluador.py`, juez a ciegas, analizador); su escucha de la obra terminada es el veredicto de gusto.

## Estado (15-12-2026)

H0 (línea base), H1 (infraestructura, plantillas, analizador con comprobaciones duras) y H2
(base de conocimiento en `.claude/skills/compositor/references/`) hechos.
H3 (orquestador `SKILL.md`, artefactos, validador del plan, memoria) hecho y probado con la
primera obra, «Primera luz» (`obras/2026-12-13-intermezzo-primera-luz/`): F0–F10 en modo
colaborativo, 2 rondas de crítica (3,4 → 3,5). Pendiente: la escucha del usuario (F11).
H4 (crítico `critico-musical` calibrado con el repertorio clásico, rúbrica anclada y
partitura en texto) hecho: a ciegas, distingue la línea base (2,0) de «Primera luz» (3,5);
ver `docs/calibracion-h4/`.
H5 (comprobaciones musicales en `analizar.py`, como avisos) hecho y validado con dos piezas
frente a su análisis manual: `docs/validacion-h5.md`.
H6 (evaluación a ciegas) en marcha: dos obras nuevas en modo autónomo («El camino alto», «En vela»)
y un kit de 5 piezas sin nombre (`evaluacion_ciegas.py`, `docs/evaluacion-h6/`). Lo que la crítica
encontró ya es regla (bajo que se mueve en el pulso) o memoria. Pendiente: la escucha del usuario y
`revelar h6`; ver `docs/evaluacion-h6.md`.
H7 (transcripciones y kit a ciegas con modelos) y H8 (componer desde modelos reales) en marcha, en la
rama `h7`; ver `docs/h8-componer-desde-modelos.md`. Hay tres obras «a la manera de»: Arioso en re
(Bach), Largo en do (Vivaldi) y Romanza en sol (Dvořák). Versiones actuales: Largo v6 y Romanza v10.
Falsificador: Arioso y Romanza v7 en el 60 %, en el límite; Largo v6 en el 75 %, con solo 4 pares válidos.
Crítica 3,1 en las dos (ronda 3). Herramientas nuevas: `perfil_estilo.py`, `no_copia.py`, `falsificador.py`,
`esqueleto.py`, `alinear_audio.py`; biblioteca de ADN en `references/adn/`.
Kit a ciegas de imitaciones frente a sus modelos (`evaluacion_ciegas.py montar h8 --autenticidad`):
escuchado: el Arioso en re pasa por auténtico; la Romanza y el Largo, no. Ver `docs/evaluacion-h8.md`.
Tras rehacerlas con «la línea primero» (regla de la skill, modo modelo), kit `h8b`: Largo y Romanza
frente a dos modelos que el usuario no ha oído (Vivaldi RV 310, Dvořák op. 75 n.º 4). Escuchado: el
usuario no distingue imitaciones de modelos (2 de 4); las imitaciones sacan 3,0 y los modelos 2,5. Guía de la biblioteca de ADN: `docs/guia-adn-compositores.md`; lecciones del
falsificador en `references/autenticidad.md`.
H9 (mejorar el sistema) en marcha, en la rama `h9`. Inventario de los defectos recurrentes de todas
las críticas, rondas y escuchas (`docs/investigacion/inventario-defectos.md`). Los más frecuentes y
medibles ya son avisos del analizador (`analisis_oficio.py`), con umbrales calibrados con las 19 obras
reales del corpus (`docs/investigacion/calibracion-h9.md`), en dos tandas: la segunda cubre las voces
interiores, la escalera, el catálogo de colores, las frases cuadradas y el bajo demasiado grave.
Lo investigado se guarda en `docs/investigacion/`.
Palancas de `docs/hoja-de-ruta-maestria.md`:
- **Oído interno** (`expectativa.py`): diagnostica que nuestras melodías se reaprovechan poco, pero no
  predice el enganche (célebres frente a control, `memorabilidad.py`).
- **Detector de esquemas** (`esquemas.py`): no discrimina; sirve para comprobar el plan.
- **Cuaderno de bocetos** (`cuaderno.py`), piloto escuchado: se quedó el tema que más repite su célula,
  y el usuario los oye «aún simplones».
- **Ejes de riqueza** (armonía, frase y textura): el experimento se quedó en ensayos sueltos, sin kit de escucha.
- **Obras completas con carácter.** Tarantela en mi menor (3,5), Humoresque en fa (3,6) y Rondó brillante (3,6).
  El rondó es la primera obra compuesta de arriba abajo: idea germinal, promesa, particella y matriz de contraste
  (`references/composicion-global.md`). El usuario lo oye mejor que la Tarantela, y la Tarantela ya le
  gustaba más que la Humoresque.
- **Sonido:** la sala es real, por convolución (Jack Lyons, OpenAIR); la mezcla va por pistas; la cuerda suena con sfizz y Sonatina 4.0
  en SFZ. En la escucha A/B, el usuario prefirió esta cadena a la anterior.
- **Evaluador sin el oído del usuario** (14–15-12-2026; ver `docs/investigacion/vision-de-conjunto.md`, tres revisiones): el maestro está en una **banda** entre el pastiche de LLM (lo varía todo) y el compositor menor (repite y deja el bajo clavado): superficie quieta y estructura activa. `evaluador.py` acierta 20/20 frente al LLM; frente al menor decide el juez con ejemplos de los dos lados (71 %). La capa decisiva es el **bajo como línea**. Corpus corregido (repeticiones, *da capo*, tempo; `auditar.py`) y 51 piezas pedagógicas (`corpus-pedagogico.toml`).
- **Método 2** en la skill (`version_metodo = 2`): dúo melodía–bajo primero (`references/dos-voces.md`), repetición en bloque con un cambio colocado, la melodía del maestro, y elegir entre versiones (`references/elegir-versiones.md`). Pendiente: la primera obra con el método 2.
- **Método 2.2 y panel de jueces** (15-12-2026):
  - ancla del tema frente a temas reales;
  - escala de cada regla;
  - avisos de gramática y de forma («materiales, no secciones»);
  - el panel: J2 decide, el juez de audio (Antigravity, `juez_audio.py`) desempata, y todo juez pasa antes el banco FLIP/STAY (`banco_flip_stay.py`);
  - interpretación que sigue la forma.

  **El Vals del último baile v4 es la primera obra que gana al Rondó (J2, 2–0) y a un vals real**; el crítico le da 3,6. Ver `docs/investigacion/vision-de-conjunto.md` (quinta revisión).
- **Método 2.3 y 2.4** (15-12-2026):
  - **Por carácter (2.3):** avisos calibrados con 75 maestros lentos y 93 rápidos, la voz interior del piano en lo lento y el contraste de B por textura. Es la prueba de generalidad: el **Nocturno de las dos orillas** v2 (violonchelo y piano) supera a la v1, pero no llega a Schumann op. 28/2 (P = 0,18). El usuario oye que «cada vez mejora».
  - **Canon (2.4):** las reglas, una sola vez en `references/reglas.toml` (119), con paquetes de lectura por carácter (`references/paquetes/`).
- **Revisión experta** (`docs/investigacion/revision-experta-sistema.md`). La meta ya no es «crítico ≥ 4»: es la **escala Bradley–Terry frente a obras reales del mismo carácter**, también para jueces que no sean Claude. El crítico sirve para encontrar defectos. Decisiones del usuario: sin músicos externos, sin gasto en sonido y sí al neoclásico. Ninguna regla aprendida de una sola obra entra sin pasar el **examen fijo** (`examen/`).
Infografía sencilla del sistema: `docs/infografia-compositor.html`. Resumen visual en `docs/resumen-visual.html`.
Para componer, usar la skill `compositor`.

Trabajo por hito en una rama y PR a `main`.
