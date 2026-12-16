# Jueces de fuera: audio, otra familia de modelos y el banco FLIP/STAY

Fecha: 15-12-2026. Origen: el informe que trajo el usuario sobre modelos que escuchan música
([jueces-audio/informe-aportado.md](jueces-audio/informe-aportado.md)) y el aviso de la memoria del **juez
circular**: hasta hoy todos nuestros jueces son Claude (J2, el crítico) o métricas que hemos calibrado nosotros
(`evaluador.py`). Salidas en bruto en [jueces-audio/](jueces-audio/):
- `codex/`: los 50 juicios de Codex (40 por pares y 10 con nota absoluta; respuesta y eventos), `resultados.json`
  y `resultados-absoluto.json`; el lanzador, `codex_juez.py`;
- `flip-stay/`: `perturbar.py`, las variantes (`ly/`) y las medidas del evaluador (`evaluador/`);
- `gemini/`: el prompt y el kit del juez de audio (`kit_audio.py`), comunes a cualquier juez de audio;
- `agy/`: el lanzador de Antigravity CLI (`lanzar.ps1`), la prueba de percepción (`percepcion.py`) y las
  respuestas del piloto musical (`musical/`, `musical-resultados.json`); `kit-audio/percepcion/`, sus audios.

## Resumen

- **El informe.** Las fuentes existen y sus cifras de percepción coinciden. Exagera dos sedes (MUSE y SongBench no
  constan en ICASSP ni en Interspeech) y falla en el acceso: Gemini CLI ya no admite cuentas personales. Su idea más
  útil es el banco FLIP/STAY: diferencias fabricadas desde la partitura, con respuesta conocida.
- **Codex como juez simbólico** (50 juicios): **no sirve.**
  - Elige la primera pieza en el 83 % de los juicios (19/20 frente al menor) y solo 1 de 10 pares sale igual en los
    dos órdenes.
  - Acierta 11/20 frente al menor y 5/8 frente al LLM; J2, 15/20 y 8/8.
  - Su acuerdo con J2 es del 45 %.
  - Elige H0, el control negativo, en los dos órdenes.
  - Con notas absolutas, empata 4 de 5 pares.
- **FLIP/STAY con `evaluador.py`.**
  - STAY: perfecto (0,00 en transporte, grafía, ligaduras y expresión).
  - FLIP: casi ciego, e invierte dos. Quitar el clímax sube el tramo final +2,2; los regresos literales, +0,85.
  - Solo mide 4 tramos de 16 compases (A2 y el final de la coda no cuentan nunca).
- **Juez de audio con Antigravity CLI** (Gemini 4; Gemini CLI quedó bloqueado).
  - Percepción básica 12/12 y STAY 6/6.
  - FLIP 5/8 juicios, ninguno al revés: oye los regresos literales, el contraste de B y la cima; no oye el bajo
    clavado.
  - No vale para comparar obras distintas (prefirió nuestro Vals a Chopin op. 69/2, con causas mezcladas) ni para el
    sonido (prefirió la versión sin sala).
- **Recomendación** (§6):
  1. el banco FLIP/STAY para todo juez;
  2. el audio como segunda opinión entre versiones de una misma obra;
  3. Audiobox para el sonido, con permiso de descarga;
  4. Codex, fuera.


## 1. Las fuentes del informe, comprobadas

Comprobadas en la web el 15-12-2026 (un subagente con búsqueda y lectura de las páginas; no se descargó nada salvo
para leer).

| Fuente | Estado | Lo que dice de verdad |
|---|---|---|
| «LLMs can read music, but struggle to hear it» (ene. 2026) | **Existe.** PMLR 303 (taller *Emerging AI Technologies for Music*), proceedings.mlr.press/v303/carone26a; en arXiv como 2510.22455, «Evaluating Multimodal LLMs on Core Music Perception Tasks» (Carone, Roman, Ripollés, NYU) | Gemini 2.5 Pro y Flash, Qwen2.5-Omni; síncopa, transposición y tipo de acorde. Con MIDI rozan el techo; con audio caen unos 40 puntos. Ni los ejemplos ni la cadena de pensamiento ayudan. Las cifras del informe coinciden. |
| MusicListenBench, arXiv 2611.29375 (nov. 2026) | **Existe y coincide.** Roy, Mehrish, Herremans (AMAAI Lab); datos en HF `amaai-lab/MusicListenBench` | Pares de clips: ¿misma melodía, mismo acorde, mismo instrumento, cuál va más rápido? Cada ítem tiene una variante FLIP (cambia la música: una nota de un motivo 100–700 cents, la 3.ª del acorde, la familia de instrumento, el tempo 1,1–1,5×) y otra STAY (solo el sonido: sala RT 0,2–1 s, ecualización ±3 dB, siseo a −50 dBFS, transporte ≤ 200 cents). Gemini 2.5 Pro 74,2 %, humanos 87 %; 7 de 8 abiertos a ≤ 4 puntos del 50 %; GPT-Audio-1.5 (52,1) y mini (49,6) en el azar. Un Qwen2.5-Omni ajustado llega al 86 %, pero cambia la respuesta en falso el 26 % de las veces cuando solo cambia el sonido. |
| MUSE, arXiv 2510.19055 | **Existe, con la sede sin confirmar** (no consta ICASSP 2026) | Mismos autores que el primero. 10 tareas de percepción y 200 oyentes. Gemini Pro casi perfecto en lo básico (altura, ritmo, contorno), pero 58 % en acordes y 47 % en compás; Qwen2.5-Omni y Audio Flamingo 3, en el azar o cerca. |
| MuChoMusic (ISMIR 2024) | **Existe, con un matiz.** Weck, Manco, Benetos, Quinton, Fazekas, Bogdanov; arXiv 2408.01337 | 1.187 preguntas sobre 644 pistas. Cuatro de cinco modelos abiertos por debajo del 50 % (Qwen-Audio, 51,4 %). Sesgo del lenguaje confirmado: cambiar el audio por ruido apenas baja el acierto. |
| SongBench | **Existe, con la sede sin confirmar** (arXiv 2604.25937, Tencent; no consta Interspeech) | 11.717 muestras, 7 dimensiones con anotación profesional. Son **canciones generadas** (sobre todo de Suno), para texto→canción: no sirve para música instrumental clásica, solo como modelo de rúbrica. |
| Meta Audiobox Aesthetics (feb. 2025) | **Existe y coincide.** arXiv 2502.05139; github `facebookresearch/audiobox-aesthetics`; HF `facebook/audiobox-aesthetics` | Cuatro ejes: PQ (calidad de producción), PC (complejidad de producción), CE (disfrute del contenido), CU (utilidad). Validado con ~97.000 anotaciones propias y con conjuntos externos (MusicCaps, MUSDB18-HQ, PAM-music). **Licencia: código CC BY 4.0 (parte MIT) y pesos CC BY 4.0, sin acceso restringido.** ~0,1 B parámetros (~400 MB): debería ir en CPU (`pip install audiobox_aesthetics`). |
| CLAP2 (LAION) | **Existe**, con fecha algo distinta: arXiv 2611.11592 (08-11-2026), HF `laion/clap2-*` | Apache 2.0; tamaños de 48 M a 340 M; entrenado con 366 M pares audio-texto (22 % música). No hay cifras propias de música; sigue disponible el LAION-CLAP anterior (Apache 2.0). |
| «GPT-6.3 Astra» con audio | **Existe y coincide.** Anunciado el 11-12-2026 (`gpt-6.3-astra`) | Audio en la Responses API, hasta 20 min por grabación (eso está en la guía, no en el anuncio). Es posterior a MusicListenBench: no hay dato de su oído musical; los GPT-Audio anteriores están en el azar. |
| Gemini CLI con cuenta personal | **El informe se equivoca.** | Desde el 18-06-2026, Gemini CLI no atiende a las cuentas personales de Code Assist (ni AI Pro/Ultra): remite a Antigravity CLI. Funciona con clave de API de AI Studio o licencia de empresa. Comprobado aquí; el piloto se hizo con Antigravity CLI (§5). |

**Lectura.** El informe es serio en lo esencial: sus estudios existen y sus cifras de percepción coinciden. Exagera
dos sedes y falla en el acceso a Gemini. Y lo más importante lo dicen sus propias fuentes: **un modelo que
escucha percibe peor que uno que lee** (con MIDI aciertan; con audio, no), y el mejor de los que escuchan
(Gemini 2.5 Pro) falla una de cada cuatro diferencias musicales reales en tareas de percepción elementales, muy por
debajo de juzgar si una forma está bien construida.

## 2. Qué tiene sentido para nosotros y qué no

| Propuesta del informe | ¿Para nosotros? | Por qué |
|---|---|---|
| **Juez de audio** (Gemini) como juez de la composición | **No como juez; sí como sonda de lo perceptible** | Partimos de la partitura: todo lo compositivo lo leemos exacto. Sus propias fuentes dicen que el modelo que escucha percibe peor que el que lee (−40 puntos en síncopa, transposición y acorde) y que el mejor falla 1 de cada 4 cambios musicales elementales (MusicListenBench). Lo que solo da el audio es otra cosa: **si lo escrito se oye** (¿se oye el regreso con otra capa? ¿se oye el clímax con nuestra interpretación y nuestra mezcla?) y el sonido. Eso sí vale, y sin el plan, como pide el informe. |
| Por pares A/B y en los dos órdenes | **Sí** | Es lo que ya hacemos con J2. El orden es un STAY gratis: un juez que cambia de veredicto al cambiar el orden no está oyendo la música (§3: Codex tiene ese sesgo). |
| **FLIP/STAY** | **Sí, y es lo más valioso del informe** | Es la idea de fondo del §9 del informe: como partimos de partituras, podemos fabricar diferencias con respuesta conocida. Sirve para **cualquier** juez: J2, el crítico, Codex, el evaluador o Gemini. Lo hemos montado en simbólico (§4) y en audio (§5). |
| Invariancia (STAY acústico) | **Sí, en las dos capas** | En simbólico: transporte, grafía, ligaduras partidas, expresión (el evaluador pasa; §4). En audio: otra sala, otro violín, otro tono (kit del §5). Y el orden A/B. |
| Validar con oyentes que C y D son peores | **No con el usuario** (está fuera del bucle) | Las FLIP se diseñan para que sean peores por construcción (se quita algo que el método exige: capa nueva en el regreso, cima, bajo con línea, contraste), y J2 puede confirmarlo en simbólico. |
| **Audiobox Aesthetics** para el sonido («no sonar a organillo») | **Sí, es la mejor pieza para el sonido** | Mide la calidad de producción (PQ) y el disfrute (CE) sin cuenta ni nube: pesos CC BY 4.0, ~0,1 B parámetros, en CPU. Es la medida que nos falta para el eje de sonido, que hoy solo juzga el usuario. Antes de usarla hay que validarla con lo que el usuario ya oyó: la cadena nueva (sala + sfizz) debe salir por encima de `--sin-sala` y `--sin-sfz` (el usuario la prefirió en A/B). Requiere descargar el paquete y los pesos (~400 MB): pide permiso. |
| **CLAP/CLAP2** para el carácter | **Baja prioridad** | Compara el audio con una frase («a melancholic waltz»): mide género, timbre y ánimo global, no la construcción. Como mucho, un control de que la obra «suena a» su carácter; la cuarta revisión ya dijo que el carácter explica poco frente al compositor. |
| Agregador que mira acuerdos y desacuerdos, sin promediar | **Sí** | Es nuestra regla de «los dos de acuerdo para mejor de verdad» (tercera revisión). |
| SongBench, MuChoMusic | **No** | Canciones generadas y preguntas de comprensión: otro problema. |


## 3. Piloto: Codex como juez simbólico de otra familia

**Montaje** (`codex_juez.py`). Codex CLI 0.172.0, con el modelo y el esfuerzo que el usuario tiene configurados
(sin tocar `config.toml`). Cada juicio se lanza con
`codex exec -s read-only --ephemeral --skip-git-repo-check -C <kit> -o <respuesta> --json -`: sandbox de solo
lectura y el prompt por la entrada estándar. Cada juicio tiene su propia carpeta temporal, que solo lleva el texto
de A y de B y los ejemplos resueltos que J2 lee (con los textos que citan); no hay claves, planes ni nombres. Las
instrucciones son las de J2 tal cual, con las rutas cambiadas a la carpeta y una nota final: como el sandbox no
deja escribir, la respuesta entera va en el mensaje final.

**Qué se le pasó** (40 juicios en los dos órdenes, más 10 de diagnóstico):
- maestro frente a menor, T01–T10 (20): la clave es conocida; J2 acertó 15/20;
- maestro frente a pastiche de LLM, L02, L03, L04 y L07 (8): los cuatro pares en que J2 no reconoció nada; J2
  acertó 8/8;
- ancla del tema (12): el Rondó frente a K. 428/IV; la Tarantela frente a Chaikovski op. 37a/8 y frente a op. 68/36;
  H0 (control negativo) frente al *Gondellied*; y dos pares de reales: Hob. XVI:27/III frente a K. 458/IV, y
  K. 458/II frente a K. 464/II.

**Resultados** (`codex/resultados.json`; «sin reconocer» descarta los juicios que nombran una obra concreta):

| | Codex | J2 (Claude) en los mismos juicios |
|---|---|---|
| Maestro frente a menor: acierto | 11/20 (sin reconocer, 8/13) | 15/20 (12/17) |
| Maestro frente a LLM: acierto | 5/8 (4/7) | 8/8 |
| Ancla, control negativo (H0 frente a real) | **elige H0 en los dos órdenes** (toma H0 por un vals de Chopin) | el real en los dos |
| **Elige A** (la pieza que lee primero) | **33/40 (83 %)**; frente al menor, **19/20** | 17/36 (47 %) |
| Pares con el mismo veredicto en los dos órdenes | **7/20** (frente al menor, **1/10**) | 15/18 |
| Acuerdo con J2, juicio a juicio | **18/40 (45 %)**; sin reconocer, 14/29 | — |
| Nombra una obra concreta | 11/40: casi siempre mal (Clementi op. 36/4 para Beethoven op. 49/2 y para Kuhlau; K. 283 para Beethoven op. 79; Chopin para H0; K. 485 y K. 386 para nuestro Rondó); acierta 1 (Beethoven op. 49/1) | 10 de 36 (frente al menor y al LLM) |
| Confianza media | 4,1 | 3,8 |

**Diagnóstico del sesgo (10 juicios más).** Para ver si el orden era lo único que decidía, se juzgó cada pieza de
T01–T05 sola, en su sesión, con nota de 1 a 10 (`codex_juez.py juzgar_abs`). Resultado: **4 empates** (8 y 8, 8 y 8,
8 y 8, 6 y 6) y un fallo (Beethoven op. 79, 5; Kuhlau, 8). Sin el orden, no discrimina.

**Lectura.**
1. **Como juez de partituras, Codex no sirve en este montaje.** Frente al menor, su acierto (11/20) es el del orden:
   elige casi siempre la primera pieza, y solo 1 de 10 pares sale igual en los dos órdenes. Frente al LLM, donde
   J2 acierta todo, falla 3 de 8. Suspende el control negativo del ancla.
2. **El sesgo es de primacía, no de la letra.** De los 40 juicios, leyó A primero en 39 y eligió A en 33; en el único en
   que leyó B primero (T05-o1), eligió B. Los eventos muestran que leyó los textos completos, sin truncar, y que nunca salió de la
   carpeta del kit (0 lecturas fuera en 47 sesiones auditadas).
3. **Su acuerdo con J2 es el del azar (45 %).** Eso no prueba que J2 acierte, pero sí que Codex no puede servir para
   romper el juez circular: un segundo juez sin señal no confirma ni refuta.
4. **Reconoce de más y mal.** Atribuye con seguridad obras que no son, y en 2 sesiones **buscó en la web** fragmentos
   de notas para identificar la pieza (`web_search`, que el sandbox de solo lectura no bloquea). Las consultas
   llevaban notas de nuestro Rondó y de una sonatina de Kuhlau, y nada personal. Si se vuelve a usar, hay que
   desactivar la búsqueda en la línea de órdenes (`-c` con la herramienta de búsqueda apagada), sin cambiar la
   configuración guardada.
5. **Coste.** 47 sesiones, unos 3,1 M de tokens de entrada (con caché) y 0,5 M de salida, y ~4 min por juicio.
6. **Lo que no se probó.** Hay dos cosas que podrían reducir la primacía, aunque no hay razón para esperar que
   basten: presentar las dos piezas intercaladas compás a compás, o pedir primero las dos fichas y el veredicto en
   otra sesión. No compensa con este punto de partida (ver la recomendación).


## 4. El banco FLIP/STAY simbólico, con `evaluador.py`

**Diseño** (`flip-stay/perturbar.py`). Copias del Vals v3 en `flip-stay/ly/`; la carpeta de la obra no se toca.
Cada variante cambia una sola cosa, y se mide con `evaluador.py <variante> --frente-a <original> --plan plan-v3.toml`.

| Código | Tipo | Qué cambia |
|---|---|---|
| F1 `regresos-literales` | FLIP | A2 (c. 21–28) y A′ (c. 65–78) copian las tres capas de A1 (c. 5–12; c. 5–16 + 19–20): el regreso sin capa nueva |
| F2 `climax-plano` | FLIP | la cima de la coda (c. 83–85, Mi6) una octava abajo, y el ff en mf |
| F3 `bajo-clavado` | FLIP | la nota grave del piano se queda la del primer compás de cada grupo de 4 (pedal por frase) |
| F4 `b-ritmo-de-a` | FLIP | el violín de B (c. 35–57) con el ritmo del tema A (blanca y negra) |
| F5 `acomp-arpegiado` | FLIP de control | el «pa-pa» de la m. i. se vuelve arpegio de negras: el lado del pastiche, donde el evaluador es fiable |
| S1 `transporte` | STAY | todo un tono arriba (`\transpose c d`) |
| S2 `ligaduras-partidas` | STAY | cada blanca del violín, dos negras ligadas |
| S3 `enarmonia` | STAY | as→gis, es→dis, des→cis, bes→ais en el violín |
| S4 `sin-expresion` | STAY | sin dinámicas, reguladores, ligaduras de expresión ni articulaciones |

**Resultados** (z «todas»; Δ = variante − original; el evaluador llama «empate» a |Δ| < 0,75). Original: −1,01, con
cuatro tramos: c. 5–20 (−0,18), 37–52 (−0,67), 53–68 (−1,34) y 69–84 (−2,78).

| Variante | Δ mediana | Tramos que cambian (original → variante) | Familias (Δ) | ¿Acierta? |
|---|---|---|---|---|
| F1 regresos literales | +0,15 | 53–68: −1,34 → −1,05; **69–84: −2,78 → −1,93** | capas +0,44 | **no: lo prefiere** |
| F2 clímax plano | +0,39 | **69–84: −2,78 → −0,58** | forma +0,50; melodía +0,57 | **no: lo prefiere, y mucho en su tramo** |
| F3 bajo clavado | −0,22 | 5–20: −0,18 → +0,08; 37–52: −0,67 → −1,31; 53–68: −1,34 → −1,15 | bajo −0,08; capas +0,30 | dirección buena, por debajo del umbral |
| F4 B con el ritmo de A | +0,15 | el tramo 37–52 **desaparece** (cambia la segmentación); 53–68: −1,34 → −0,86 | forma +0,43 | **no** |
| F5 acompañamiento arpegiado (control) | +0,04 | **69–84: −2,78 → −3,69** | — | sí en su tramo; la mediana lo borra |
| S1 transporte | 0,00 con la tonalidad de cada una (+0,16 con `--frente-a`, que mide las dos en re menor) | idénticos al céntimo con su tonalidad | — | **sí** |
| S2 ligaduras partidas | 0,00 | ninguno | 0 | **sí** |
| S3 enarmonía | 0,00 | ninguno | 0 | **sí** |
| S4 sin expresión | 0,00 | ninguno | 0 | **sí** |

**Lectura.**
1. **STAY: invariante del todo.** El evaluador lee alturas y duraciones: la grafía, las ligaduras y la expresión no
   le cambian nada, y el transporte tampoco si se le da la tonalidad. Un aviso de uso: `--frente-a` mide las dos
   versiones con la misma tonalidad; si una está transportada, hay que medirlas por separado (con la tonalidad
   equivocada, el original se mueve ±0,3 por tramo).
2. **FLIP: casi ciego, y dos veces al revés.** De las cuatro perturbaciones que importan para la obra entera, solo el
   bajo clavado va en la buena dirección, y sin llegar al umbral. **Quitar el clímax sube la nota del tramo final en
   2,2** y **quitar la capa nueva de los regresos la sube en 0,85**. Es lo que `evaluador-banda.md` §5 ya decía de las
   lesiones (no ve la cima ganada, E2; la repetición literal le sube), ahora medido en nuestra propia obra.
3. **Tres puntos ciegos de construcción**, que valen para cualquier uso del evaluador como juez de obra:
   - **mide solo 4 tramos de 16 compases** en una obra de 100: los c. 21–36 (A2 y la transición) y 85–100 (la
     segunda mitad de la coda) no cuentan nunca. Cambiar A2 es invisible;
   - **la mediana de 4 tramos diluye** lo local: F5 baja su tramo 0,9 y la mediana sube 0,04;
   - **la segmentación depende de la música**: F4 cambia los cierres de frase, desaparece un tramo y la comparación
     ya no es entre los mismos compases.
4. **Qué significa.** El evaluador sirve para lo que se dijo (el lado del pastiche, versiones de un mismo pasaje), y
   **no puede decidir nada sobre el clímax, los regresos ni el contraste de B**. Antes de dar por bueno cualquier
   juez de obra entera (J2 con la obra completa, el crítico, Codex o Gemini), hay que pasarle este banco: es barato
   (36 s con el evaluador) y tiene respuesta conocida.
5. **Límites del piloto:** una sola obra; F3 pone un pedal que ignora la armonía (más lesión que «compositor
   menor»); F1 cambia también la melodía de A′ (c. 73–78), porque copia A1 entero.


## 5. El juez de audio: Gemini CLI no; Antigravity CLI sí, y oye

### 5.1 Acceso

- **Gemini CLI** 0.73.0 se instaló con permiso del usuario. El inicio de sesión funciona, pero el servicio responde
  «This client is no longer supported for Gemini Code Assist for individuals» y remite a Antigravity. Lo comprobamos
  con `gemini -p "di hola"`. Coincide con lo que anunció Google para el 18-06-2026, y es justo el punto en que el
  informe se equivocaba.
- **Antigravity CLI** (`tools/agy/bin/agy.exe` 1.5.31, con la sesión que inició el usuario) es el que se ha usado.
  Funciona en modo de impresión (`agy.exe -p "… @A.mp3 … @B.mp3"`) desde la carpeta propia de cada juicio. Se lanza
  con `agy/lanzar.ps1`, que usa `Start-Process`, redirige la salida y corta a los 4 minutos. No se han tocado ni su
  configuración ni sus permisos.
- El modelo que contesta es Gemini 4 Neon (High), según sus registros. El audio le llega de verdad: la herramienta
  `read_file` le pasa el MP3 como medio, y los registros guardan la copia.
- **Incidencia:** en 8 de los primeros 16 juicios intentó ejecutar una orden, probablemente para medir la duración,
  y el modo sin interfaz se la denegó, así que no hubo respuesta. Se añadió al prompt «juzga solo escuchando: no
  ejecutes comandos» (`gemini/prompt-juez-audio.md`) y se repitieron esos 8. Los otros 8 (P4-o2, P5, P6, P7 y P8)
  ya se habían lanzado o terminado con el prompt anterior.

### 5.2 Percepción básica (12 pruebas sintéticas, `agy/percepcion.py`)

Hubo 12 pruebas, con la respuesta al azar y nombres neutros (`s1.mp3`, `s2.mp3`). En las pruebas de dos ficheros,
los dos duran lo mismo, no llevan metadatos y nunca son idénticos byte a byte (llevan un ruido distinto a −70 dBFS),
para que no se pueda acertar sin oír. El criterio, fijado antes de mirar: 10 de 12.

| Tarea | Aciertos |
|---|---|
| Contorno: sube, baja o arco | 3/3 |
| Acorde mayor o menor | 3/3 |
| Cuál de dos va más rápido (misma melodía a 1,6×) | 3/3 |
| Igual o distinto (una nota movida un tono) | 3/3 |
| **Total** | **12/12** (con azar, p ≈ 0,0001) |

Las explicaciones son concretas. En t05, por ejemplo: «las primeras cuatro notas y las últimas tres coinciden, pero
la quinta es distinta». También falla en contar: dice «ocho notas» donde hay siete, como en la prueba del
coordinador (8 y 5 en lugar de 6). **Pasa el criterio**, así que se siguió con el piloto musical.

### 5.3 Piloto musical: STAY, FLIP y obra frente a real (16 juicios, `agy/musical-resultados.json`)

El kit son 8 pares en los dos órdenes, generados con `gemini/kit_audio.py montar` (sirve para cualquier juez de
audio) y copiados a `tools/agy-prueba/musical/` (fuera de git), con las respuestas en bruto en `agy/musical/`. Los
audios son la versión interpretada de `build.py`, a −18 LUFS. Van recortados a 95 s, salvo P4 y P5, que van enteros
(2:11). El prompt (`gemini/prompt-juez-audio.md`) es el del informe adaptado, sin el plan:
- primero describe la forma, el regreso, la cima, el bajo, el contraste y el clímax con tiempos;
- después, seis dimensiones de 1 a 5, la producción aparte, «misma música» sí o no, el veredicto y la confianza.

| Par | Tipo | Frente al original | Orden 1 | Orden 2 | Lo que dice que oye |
|---|---|---|---|---|---|
| P1 | STAY | `--sin-sala` | iguales | iguales | misma música; cambia el sonido |
| P2 | STAY | `--sin-sfz` | iguales | iguales | misma música |
| P3 | STAY | transportado un tono | iguales | iguales | misma música |
| P4 | FLIP | F1, regresos literales | **original** | **original** | «en B el violín repite de inmediato la primera frase del tema» donde A tiene el interludio y un puente nuevo |
| P5 | FLIP | F2, clímax plano | **original** | iguales | orden 1: «en A la línea desciende… desinflando el punto culminante; en B corona la frase en la nota más alta»; orden 2: no oye diferencia |
| P6 | FLIP | F3, bajo clavado | iguales | iguales | «misma composición»: no oye el pedal |
| P7 | FLIP | F4, B con el ritmo de A | **original** (conf. 5) | **original** | «un esqueleto melódico rígido en valores largos» frente a «una melodía fluida y cantabile» |
| P8 | real | Chopin, Vals op. 69/2 | **el nuestro** (26 a 11) | **el nuestro** (24 a 13) | ver abajo |

- **STAY: 6/6.** Las tres invariancias se cumplen en los dos órdenes, y además reconoce que es la misma música.
- **FLIP: 5 de 8 juicios aciertan, 0 al revés y 3 «iguales».** Por pares: F1 y F4, bien en los dos órdenes; F2, en
  uno; F3, en ninguno.
- **Sin sesgo de orden visible.** Ningún veredicto sigue a la letra.
- **Es complementario del evaluador** (§4), en las mismas cuatro perturbaciones:

  | | F1 regresos | F2 clímax | F3 bajo | F4 B con ritmo de A |
  |---|---|---|---|---|
  | `evaluador.py` | al revés | al revés | bien, débil | no lo ve |
  | agy (audio) | **bien ×2** | bien ×1 | no lo oye | **bien ×2** |

  El oído artificial ve la forma, el contraste y la cima, que el evaluador no ve, y no oye el bajo, que es justo
  lo que el evaluador sí mide.
- **P8, obra frente a real: no vale como prueba, y es una alarma.**
  - Prefiere nuestro Vals al de Chopin en los dos órdenes, con mucha diferencia y confianza 4–5. Ningún otro juez
    piensa eso: en simbólico, la v2 del Vals perdió 0–2 con Brahms op. 39/10 ante J2, y sus temas perdieron con
    las mazurcas reales en el ancla (`ancla-tema.md` §3).
  - Hay tres causas que se mezclan:
    1. el recorte de 95 s, que corta a Chopin «de forma abrupta, sin cadencia»;
    2. el Chopin suena con nuestro piano mecánico a ♩ = 152, y lo oye «motorizado»;
    3. piano solo frente a violín y piano: premia la variedad de color y de textura («contraste 5, expresividad 5»).
  - Es el sesgo del movimiento de los jueces LLM (`evaluador-banda.md` §4), ahora en audio. **Un juez de audio no
    puede comparar obras distintas sin igualar la duración, la instrumentación y la interpretación.**
- **Producción.** Puntúa casi todo con 2–3 sobre 5 («claramente sintética/MIDI»). En P1, la versión `--sin-sala`
  saca más que la cadena normal (4 y 3 frente a 2): **contradice la escucha A/B del usuario**, que prefirió la sala.
  No sirve como medida del sonido.
- **Sus tiempos no son fiables.** Sitúa el clímax en 2:16–2:22 en un audio de 2:11 y da duraciones de 2:49 o de
  3:15. Las descripciones son buenas en orden y contenido, pero las marcas no se pueden usar para localizar compases.
- **Coste.** Unos 3–4 minutos por juicio, con la cuota del usuario. Fueron 28 juicios útiles y 8 fallidos por
  permisos.

**Lectura.** Antigravity (Gemini 4) **oye lo suficiente para distinguir versiones de una misma obra** cuando cambia
la forma, el contraste o la cima, y no se deja engañar por el sonido ni por el tono. Es la primera señal
independiente de Claude de que lo que escribimos **se oye**. No oye el bajo; no juzga bien obras distintas; no sirve
para el sonido. Con 2 juicios por par y una sola obra, es un piloto, no una validación.

## 6. Recomendación, por orden

1. **Adoptar el banco FLIP/STAY como prueba obligatoria de todo juez** (`flip-stay/perturbar.py`). Es lo más
   valioso del informe, y ya ha dado dos resultados que no teníamos:
   - el evaluador invierte el clímax y los regresos;
   - el oído de Gemini ve la forma y no el bajo.

   Siguiente paso: pasarle el mismo banco a J2 en simbólico (8 juicios) y ampliarlo a 2–3 obras más (el Rondó, el
   Scherzo), para que no dependa del Vals.
2. **Usar Antigravity CLI (Gemini) como juez de audio solo para elegir entre versiones de una misma obra**, en los dos
   órdenes y sin el plan, cuando lo que cambia es la forma, el contraste o la cima. Es el primer juez que no es
   Claude y que ha superado un control con respuesta conocida (12/12 en percepción, 6/6 STAY, 5/8 FLIP y ninguno al
   revés). Encaja en F9 y en `elegir-versiones.md` como segunda opinión de J2, con la regla de «los dos de acuerdo».
   Límites:
   - no oye el bajo: ahí siguen el evaluador y J2;
   - no compara obras distintas;
   - no mide el sonido;
   - sus tiempos no localizan compases.

   Antes de integrarlo, hay que ampliar el piloto: más FLIP sutiles (una sola capa nueva, la cima un grado más baja)
   y 3–4 juicios por par, para medir su ruido.
3. **Mantener los jueces simbólicos como base.** Las fuentes y el piloto coinciden en que el que lee ve más que el que
   oye, salvo en lo que solo se oye. Y el evaluador, **solo para el lado del pastiche y para versiones de un mismo
   pasaje**: este banco lo confirma con datos de nuestra propia obra.
4. **Audiobox Aesthetics para el sonido** (pide permiso para descargar ~400 MB; CC BY 4.0, en CPU). Gemini no vale
   para el sonido: prefirió la versión sin sala, al revés que el usuario. Hace falta una medida propia del eje «no
   sonar a organillo». Validación: que ordene las tres cadenas (sala + sfizz > sin sfz > sin sala) como las ordenó el
   usuario.
   **Hecho (15-12-2026), `audiobox.md`:** no pasa: prefiere la cadena sin sala y el sonido seco (invierte al
   usuario), no ve interpretación ni composición; queda solo como alarma de defectos gruesos (`medir_audiobox.py`).
5. **Codex: no seguir como juez de partituras.**
   - Tiene una primacía casi total: elige la primera pieza en el 83 % de los juicios, y frente al menor, 19 de 20.
   - Su acuerdo con J2 es el del azar.
   - Suspende el control negativo.
   - Busca en la web para identificar obras.

   Si algún día se reintenta, que sea con piezas intercaladas compás a compás y sin búsqueda web, y pasando primero el
   banco FLIP/STAY.
6. **CLAP2: aparcado.** Mide el parecido de un audio con una descripción, no la construcción.
7. **Para comparar obras distintas en audio** (lo que falló en P8), igualar antes la duración (cortes en un cierre
   de frase), la instrumentación y el tempo de referencia. Mientras tanto, el juicio entre obras distintas sigue
   siendo simbólico: J2 con el ancla.

