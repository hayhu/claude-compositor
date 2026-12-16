# Audiobox Aesthetics como juez de sonido: validación (15-12-2026)

**Pregunta.** ¿Puede Meta Audiobox Aesthetics medir el eje «no sonar a organillo» sin el oído del usuario?
Lo proponía `jueces-audio.md` (§6, punto 4) con una condición: que ordene las cadenas como el usuario
(sala + SFZ > sin SFZ > sin sala).

**Respuesta corta.** **No como juez de gusto; sí como alarma de defectos gruesos.**
- Invierte la preferencia del usuario entre cadenas buenas: puntúa más la cadena **sin** sala (+0,09…+0,11 de
  PQ) que la sala por convolución, y baja el PQ cuanta más sala se pone. Prefiere el sonido seco y cercano.
- No ve la interpretación (|ΔPQ| ≤ 0,03) ni la composición: las FLIP se mueven tanto como las STAY (≤ 0,04).
- Sí baja con lo que de verdad está mal: GeneralUser solo, ruido, MP3 de 32 kbps y recorte fuerte (−0,09 a −0,67).

Script: `docs/investigacion/audiobox/validar_audiobox.py`. Datos: `docs/investigacion/audiobox/resultados.json`.
Audio: `salida/audiobox/` (fuera de git). Herramienta: `herramientas/medir_audiobox.py`.

## 1. El modelo, la licencia y la instalación

- **Fuentes oficiales.** Código en PyPI `audiobox_aesthetics` 0.0.4 (repositorio `facebookresearch/audiobox-aesthetics`).
  Pesos en Hugging Face `facebook/audiobox-aesthetics`: `model.safetensors`, 415 MB, revisión `9b1dd8e`.
- **Licencia, comprobada en las dos fichas** (15-12-2026):
  - la ficha de HF dice «License: cc-by-4.0», sin acceso restringido;
  - el README dice que la mayor parte es CC BY 4.0 y que el código copiado de `microsoft/unilm` (WavLM) es MIT.
  - Es libre: pide atribución si se redistribuye. Aquí no se redistribuye nada, solo se usan sus puntuaciones.
- **Entorno aislado** en `tools/audiobox/venv` (Python 3.12):
  - el torch de PyPI para Windows ya es el de CPU (2.15.0+cpu, sin CUDA): 549 MB;
  - el venv entero ocupa 775 MB, y los pesos, 397 MB en `tools/audiobox/hf`;
  - es más de lo previsto (~400 MB), pero es el mínimo posible: torch de CPU es la mitad.
- **Un fallo del paquete.** El 0.0.4 no declara `requests` y falla al importar: se instaló aparte, también de PyPI.
- **Cómo se ejecuta.** `medir_audiobox.py` lanza el Python del venv con `-I`:
  - fija `HF_HOME` en `tools/audiobox/hf` y pone `HF_HUB_OFFLINE=1` en cuanto están los pesos;
  - fija también `CUDA_VISIBLE_DEVICES=""`;
  - nada se escribe en `%LOCALAPPDATA%`; la caché de pip se usó en `tools/audiobox/pip-cache` y se borró.
- **Cálculo:**
  - el audio pasa a 16 kHz mono y se parte en ventanas de 10 s, como `AesPredictor.forward`;
  - la media de las ventanas se pondera por su duración;
  - comprobado: da lo mismo que la API oficial (Rondó, PQ 8,113).
- **Coste y estabilidad.** En CPU, ~0,12 × tiempo real más ~10 s de carga: una obra de 3 min, ~22 s. Es
  determinista: dos pasadas completas dieron los mismos valores.

**Prueba mínima** (Rondó brillante, interpretado, cadena actual): **PQ 8,11 · PC 4,71 · CE 7,71 · CU 8,03.**

## 2. ¿Puntúa mejor lo que el usuario prefirió?

Las cadenas se renderizan con el mismo MIDI (`compilar._renderizar`):
- **actual:** sala por convolución + cuerda SFZ;
- **sin SFZ:** sala + Sonatina SF2;
- **sin sala:** FluidSynth con su reverberación, la cadena «antes» del A/B;
- **GeneralUser:** solo GeneralUser, sin sala.

El intérprete es el actual. Los valores son ΔPQ frente a la cadena actual (interpretado; el crudo da lo mismo, ±0,03).

| | PQ actual | sin SFZ | sin sala | GeneralUser |
|---|---|---|---|---|
| Rondó brillante | 8,10 | +0,06 | **+0,11** | −0,29 |
| Tarantela en mi | 8,12 | +0,01 | **+0,09** | −0,13 |
| Vals del último baile v4 | 8,05 | +0,06 | **+0,09** | −0,09 |

**Los MP3 exactos que escuchó el usuario en el A/B** (`salida/…/«A antes» y «B despues»`; él prefirió B en las dos):

| | A antes | B después | ¿Coincide con el usuario? |
|---|---|---|---|
| Tarantela | **8,24** | 8,11 | **no** (−0,13) |
| Humoresque | 7,93 | **7,97** | sí, pero dentro del ruido (+0,04) |

- El orden de Audiobox es **sin sala > sin SFZ ≥ actual > GeneralUser**. El del usuario es actual > sin sala.
  Es la misma inversión que tuvo Gemini (`jueces-audio.md`, §5).
- CE y PC también prefieren la cadena sin sala: CE +0,1…+0,3 y PC +0,4…+1,0. La reverberación de FluidSynth, que
  es más brillante y lleva coro, le parece «más producida».
- Solo el GeneralUser queda por debajo en las tres obras. Es el único «organillo» que reconoce.

**Cuánta sala** (cadena actual, envío a la sala de −60 dB, es decir seca, a +6 dB):

| | seca | −12 dB | −6 dB | 0 (la de siempre) | +6 dB |
|---|---|---|---|---|---|
| Rondó | 8,11 | 8,12 | 8,11 | 8,10 | 8,05 |
| Tarantela | 8,21 | 8,22 | 8,19 | 8,12 | 8,02 |

El PQ baja con la sala. La Tarantela seca saca lo mismo que la cadena sin sala (8,21). Para el modelo, la
«calidad de producción» es el sonido cercano de estudio, no el de una sala de conciertos: es justo lo contrario
del criterio del usuario y del de `interpretacion-y-sonido.md` §9.

## 3. Interpretación: antes y después, cruda e interpretada

| | antes | después | Δ |
|---|---|---|---|
| Rondó (`interpretacion-antes/despues`) | 8,11 | 8,10 | −0,01 |
| Tarantela | 8,11 | 8,12 | +0,01 |
| Vals v4 (`interpretacion-antes` / `interpretado`) | 8,07 | 8,05 | −0,02 |

- Entre crudo e interpretado, con cualquier cadena, |ΔPQ| ≤ 0,05 (casi siempre ≤ 0,03).
- CE tampoco ve el intérprete: −0,07…+0,01.
- **No ve la interpretación.** Ni la de antes ni la de después: todo cae en el ruido.

## 4. Degradaciones controladas

Sobre el MP3 actual interpretado. Valores en ΔPQ.

| | Rondó | Tarantela | Vals v4 |
|---|---|---|---|
| recorte duro +12 dB (≈ 1,4 % de muestras recortadas) | 0,00 | +0,01 | +0,01 |
| recorte duro +24 dB | **−0,36** | **−0,16** | **−0,36** |
| ruido rosa a ~30 dB bajo la música | **−0,14** | **−0,15** | **−0,13** |
| ruido rosa a ~20 dB | **−0,37** | **−0,32** | **−0,29** |
| MP3 64 kbps | −0,03 | −0,01 | −0,01 |
| MP3 32 kbps | **−0,67** | **−0,29** | **−0,43** |
| (GeneralUser solo, del §2) | **−0,29** | **−0,13** | **−0,09** |

- Baja con todo lo grueso: el ruido, la tasa muy baja, el recorte fuerte y el banco GM.
- No ve un recorte leve en los picos ni el MP3 de 64 kbps.

## 5. ¿Distingue la composición? (FLIP/STAY del Vals)

Usa las partituras de `jueces-audio/flip-stay/ly`:
- los MP3 ya hechos están en `salida/vals3-*`;
- F5 y S2–S4 se compilaron en `salida/audiobox/flip/`, sin plan, como los demás.

Los valores son ΔPQ frente al original, con el mismo sonido.

| | crudo | interpretado |
|---|---|---|
| F1 regresos literales | +0,01 | 0,00 |
| F2 clímax plano | +0,01 | 0,00 |
| F3 bajo clavado | −0,01 | 0,00 |
| F4 B con el ritmo de A | 0,00 | 0,00 |
| F5 acompañamiento arpegiado | +0,01 | −0,02 |
| S1 transporte | 0,00 | −0,04 |
| S2 ligaduras partidas | −0,02 | −0,02 |
| S3 enarmonía | −0,02 | −0,02 |
| S4 sin expresión | −0,01 | +0,02 |
| S5 sin sala | −0,02 | +0,02 |
| S6 sin SFZ | −0,04 | −0,04 |

- **Lo esperado se cumple: no distingue la composición.** Las FLIP (≤ 0,02) se mueven menos que las STAY
  (≤ 0,04). CE (el «disfrute») tampoco: −0,03…+0,04.
- El ruido de medida entre versiones de una misma obra es, por tanto, **±0,04**.
- En el Vals v3, S5 y S6 (sin sala, sin SFZ) también caen en ese ruido: la diferencia entre cadenas buenas,
  +0,1 en el mejor caso, depende de la obra.

## 6. Qué hacer con él: herramienta y umbrales

**No pasa la validación principal**: no ordena las cadenas como el usuario. **No debe usarse** para elegir sala,
mezcla, banco de cuerda o intérprete, ni para puntuar obras. El eje «no sonar a organillo» que de verdad importa
(sala, legato, vibrato, equilibrio) sigue sin juez automático. Para eso valen las medidas físicas de
`medir_sonido.py` y la escucha del usuario.

**Sí vale como alarma de defectos gruesos**, y para eso queda `herramientas/medir_audiobox.py`:
- `python herramientas/medir_audiobox.py nuevo.mp3 --frente-a bueno.mp3` (la misma obra) da ΔPQ:
  - **ΔPQ ≤ −0,08: defecto grueso.** Atrapa los 15 casos de la tabla del §4 que se oyen (GeneralUser, ruido,
    32 kbps, recorte de +24 dB). El −0,08 es 2 × el ruido de medida;
  - **|ΔPQ| < 0,05: igual.** Ahí caen todas las STAY, las FLIP y la interpretación;
  - **ΔPQ positivo: no es «mejor».** Puede ser solo más seco.
- Sin referencia, un absoluto, menos fiable porque el PQ depende de la plantilla (la Humoresque de violonchelo
  da 7,93–7,97 con cadenas buenas):
  - **PQ ≥ 7,9: sin defectos gruesos.** Lo cumplen todas las cadenas buenas de las cuatro obras y todas las FLIP;
  - **PQ < 7,8: defecto grueso seguro.** Ahí caen GeneralUser en el Rondó, el ruido a 20 dB, 32 kbps y el recorte de +24 dB;
  - entre los dos umbrales, **dudoso**.
- `medir_sonido.py` añade los cuatro ejes a sus medidas cuando existe el venv.

**Umbral de «sonido profesional» frente a una grabación real.** No hay en el repositorio ninguna grabación real
con licencia libre: los MP3 de `jueces-audio/kit-audio` son nuestros renders. Por eso el umbral se ancla en
nuestras cadenas. Si se quiere un ancla real, hay que pedir permiso para descargar grabaciones de dominio público o
CC (Musopen, por ejemplo) de cuerda y piano. Aun así, por el §2, una grabación de estudio cercana sacaría más
PQ que una de sala sin ser «mejor» para este oyente.

## 7. Lectura

- Las fuentes del informe aportado acertaban en lo técnico: el modelo existe, es libre, cabe en CPU y es estable.
- Lo que no podían saber es que su «calidad de producción» es la de la música grabada de hoy, que es seca, cercana y
  brillante. Una sala de conciertos le parece peor producción.
- Es la segunda vez que un juez de audio general invierte el criterio del usuario en el sonido (Gemini fue la
  primera). La conclusión de `jueces-audio.md` se refuerza: **para lo fino del sonido no hay juez externo; el
  usuario es la única referencia**, y entre sus escuchas, las medidas físicas propias.
