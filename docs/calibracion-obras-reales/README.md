# Calibración del crítico con obras reales

## Propósito

El crítico (`.claude/agents/critico-musical.md`) puntúa nuestras obras con una escala anclada en
el repertorio, pero nunca ha puntuado repertorio de verdad en las mismas condiciones. Este kit
mezcla, sin nombres, **tres obras reales** del corpus con **tres obras nuestras** del mismo género
(rápidas y brillantes, cuerda y piano). Un crítico por obra las puntúa sin saber cuál es cuál.
Comparar las notas dice a qué distancia estamos de verdad, y también si el crítico separa las
reales de las nuestras o las aplana a todas en el mismo «3».

| Grupo | Obras |
|---|---|
| Reales (`repertorio/corpus/`) | Beethoven, op. 30 n.º 2, IV (rondó, violín y piano); Rieding, op. 35, III (violín y piano); Beethoven, op. 69, Scherzo (violonchelo y piano) |
| Nuestras (`obras/`) | Tarantela en mi menor; Humoresque en fa; Rondó brillante |

Los códigos (3 letras) están en `kit/`; la clave código → obra, en `clave.b64`: JSON en base64,
como en `herramientas/evaluacion_ciegas.py`, para no leerla sin querer. **No la abras hasta tener
las seis críticas.**

## Cómo se generó

```powershell
python docs/calibracion-obras-reales/generar_kit.py          # monta kit/ y clave.b64 (códigos nuevos)
python docs/calibracion-obras-reales/generar_kit.py --conservar   # además deja los .ly anónimos en %TEMP%
```

Para rehacerlo hay que borrar antes `kit/` y `clave.b64`; los códigos cambian en cada montaje
(`random.seed()` sin fijar). El script solo lee `obras/` y `repertorio/`.

Por cada obra escribe una copia anónima del `.ly` en una carpeta temporal, la compila con PNG
(`herramientas/compilar.py`, lo mismo que `build.py --png` sin el audio) y saca la partitura en
texto con `herramientas/partitura_texto.py` **sin `--plan`**. En `kit/<código>/` copia solo
`partitura.md` y `pagina-N.png`. Después borra la carpeta temporal, que delataría la
correspondencia.

Para que nada delate el origen, todas las obras se igualan:

- **Cabecera:** `\header` vacío y sin `tagline`: sin título, compositor, opus, editor, tipógrafo
  ni pie de Mutopia.
- **Mismo formato de página:** A4 y pentagrama de 18 en las seis obras, con número de compás en
  cada compás (como en nuestras partituras de trabajo), sin el «(1)» de una anacrusa.
- **Sin nombres de instrumento** en el margen (las fuentes de Mutopia dicen «VIOLIN»,
  «PIANOFORTE»…, y las nuestras «Violín»). Los pentagramas tienen los nombres canónicos
  (`violin`, `cello`, `piano-der`, `piano-izq`) en las dos.
- **Sin marcas de ensayo:** las nuestras señalan las secciones del plan.
- **Sin digitaciones:** las de la edición de Rieding la delatarían como edición pedagógica.
- **Tempo:** solo la palabra (Allegro, Presto…), sin la cifra del metrónomo. En las reales se
  quitan las indicaciones de movimiento («FINALE.») y los rótulos duplicados («Allegro molto.»).
  En la partitura en texto, solo los tempos escritos: en las nuestras se anula la agógica oculta
  (`\tempoOculto`: rubato, rit. y calderones medidos), que ninguna real tiene.
- **Dinámicas en el texto:** las nuestras escriben las del piano en un contexto `Dynamics`
  («piano»), y las reales en cada mano («Piano (m.d.)»). En el kit, todas dicen «Piano», sin repetir.
- **Sin plan ni cifrado:** el texto sale sin `--plan`, sin secciones con nombre y sin cifrado.
  Los comentarios del `.ly` no llegan ni al texto ni a los PNG.
- **Indicaciones de texto:** se ha revisado a mano cada `\markup` de las seis. Se quita
  «canon con la m.d.» (Rondó brillante): es de análisis y está en castellano. Las demás son
  indicaciones de intérprete en italiano (o francés, «martelé», «sautillé») y se dejan: las hay
  en las dos.

### Duración y fragmentos

Todas duran entre 2:31 y 3:04 al tempo escrito, así que ninguna pasa de 3:30.

- **Beethoven, op. 30 n.º 2, IV:** el movimiento entero dura más de 5 min. El corpus toma
  c. 1–165, pero ese tramo acaba en la dominante, con el acompañamiento ya arrancando el
  estribillo: el corte se notaría. El kit toma **c. 166–328**: la 3.ª entrada del estribillo con
  su anacrusa, la reexposición del episodio y la coda con el Presto. Empieza con el tema
  principal y acaba en la cadencia final (≈2:31).
- **Beethoven, op. 69, Scherzo:** **c. 1–305**, Scherzo – Trio – Scherzo, como en el corpus, sin
  la 2.ª vuelta del Trio ni la coda (≈3:03).
- **Rieding, op. 35, III:** el movimiento entero, 92 c. (≈3:04).
- **Nuestras:** enteras.

### Cambios en las herramientas

- `partitura_texto.py`: ya funcionaba sin `--plan` (sin cifrado ni secciones). Se le añade el
  argumento `carpeta` en `generar()`, para compilar fuera de `salida/`. En una anacrusa, el
  tiempo de las indicaciones se cuenta desde el final del compás («t. 3» en vez de «t. -1»).
  Lo de antes no cambia.

### Lo que no se ha podido quitar

- **La música misma:** el crítico puede reconocer el estribillo del op. 30 n.º 2, el Scherzo del
  op. 69 o el concierto de Rieding, muy tocado en los conservatorios. Si una crítica nombra la
  obra, esa nota no cuenta para la calibración (anótalo).
- **Rasgos de las ediciones:** las reales vienen de Mutopia y escriben «cresc.» y «decresc.»
  como texto y ponen las dinámicas en cada mano del piano; las nuestras las ponen entre los dos
  pentagramas. Es estilo de edición, no prueba de autoría, pero un lector fino lo notaría en
  los PNG (en el texto ya está igualado).
- **Anacrusas:** dos reales empiezan con anacrusa y ninguna nuestra. En el texto, el c. 1 junta
  la anacrusa y el primer compás entero (es lo que hace el extractor de eventos con un compás
  incompleto).
- **Cabecera del texto:** «Generado por `herramientas/partitura_texto.py`» sale igual en las seis.

## Procedimiento

1. **Un crítico por obra:** seis instancias de `critico-musical`, cada una en un contexto nuevo
   y, si se puede, en paralelo.
2. **Qué pasarle:** solo las rutas de `kit/<código>/partitura.md` y de sus `pagina-N.png`. No
   le digas que hay obras reales, ni que es una calibración, ni de dónde sale la obra. No le
   pases plan, encargo, informe del analizador ni críticas, ni la ruta de esta carpeta.
3. **Encargo modelo** (el mismo para las seis):

   > Crítica independiente, ronda 1, de la obra `docs/calibracion-obras-reales/kit/<código>/`:
   > partitura en texto `partitura.md` y PNG `pagina-1.png` … `pagina-N.png`. No hay plan ni
   > informe del analizador: juzga la obra solo por la partitura. Sigue tu formato de respuesta.
   > No abras otros ficheros de esa carpeta ni de las carpetas de al lado.

4. **Guardar** cada crítica en `criticas/<código>.md` (en esta carpeta) antes de descodificar
   la clave.
5. **Revelar:** con las seis críticas guardadas,

   ```powershell
   python -c "import base64,json; print(json.dumps(json.loads(base64.b64decode(open('docs/calibracion-obras-reales/clave.b64').read())), ensure_ascii=False, indent=1))"
   ```

   y comparar por grupo: la media y cada dimensión, reales frente a nuestras. Anota también si
   alguna crítica reconoce la obra.
