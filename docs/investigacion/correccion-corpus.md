# Corrección del corpus: repeticiones, *da capo*, tempo y compases (15-12-2026)

La repetición literal es ahora el rasgo central de todos los evaluadores. Si una repetición de la
fuente no se despliega, o un *da capo* no se toca, esa medida sale falseada. Este informe revisa las
269 piezas de los dos manifiestos: los 186 maestros de `repertorio/corpus.toml` y las 83 piezas de
`repertorio/corpus-pedagogico.toml`. Las incidencias se corrigen en la tubería, no a mano. Después se
recalibra y se mide si cambia alguna conclusión.

Ficheros de este estudio, en `docs/investigacion/correccion-corpus/`:

- `auditoria-antes.md` y `.json`, `auditoria-despues.md` y `.json`: el detector, pieza a pieza;
- `antes-*` y `despues-*`: las calibraciones global, de economía y de oficio;
- `superficie-antes-despues.json`: la medida aparte sobre los estudios de superficie;
- `medir_cambios.py`: el script que produce esa medida.

## Respuesta corta

- **Las incidencias eran muchas más que las conocidas.** De 269 piezas:
  - 200 tenían el MIDI a negra = 60;
  - 42 tenían repeticiones escritas con barras, sin `\repeat`;
  - 33 llevaban repeticiones en un solo pentagrama, así que una mano se desalineaba;
  - 4 tenían `\repeat volta 1`;
  - unas 27 tenían un *da capo* o *dal segno* sin tocar;
  - además salieron casos sueltos: repeticiones en la voz de espaciadores, numeración que retrocede y
    una errata de barra.
- **Han cambiado 189 envoltorios:**
  - 83 cambian la forma: se despliegan por tramos, y 27 de ellos con *da capo*;
  - 171 reciben `\tempo`;
  - en 39 maestros y 27 piezas pedagógicas cambia el número de compases tocados. Por ejemplo, D 935/2
    pasa de 148 a 238, op. 15/1 de 22 a 44, K. 331 Menuetto de 200 a 248, op. 69/2 de 145 a 176 y
    los minuetos con *da capo* ganan entre 40 y 90 compases.
- **Se mueven dos umbrales.** Hay dos cambios en el analizador:
  - `[regreso]` literal (`analisis_oficio.UMBRAL_LITERAL`) pasa de 25 a 50 %. Con las repeticiones
    desplegadas, el 41 % de los maestros pasaba de 25 (antes, el 30 %). Su P90 es ahora 47 %.
  - `[cadencias]` en lo rápido (`analisis_global`, `cadencia_misma`) pasa de 30 a 40 %. El P90 del
    corpus rápido es ahora 36 %.
  - El resto de umbrales no se mueve. La economía (`[regreso literal]`, `[ideas]`, `[reexposición]`)
    sale reforzada: sobre los maestros avisa menos (el regreso literal, de 21 a 16 piezas).
- **Ninguna conclusión se invierte, y dos salen más fuertes:**
  - Los maestros corregidos repiten más: `motivo_literal` +0,06 y posición de superficie +0,07. Ninguno
    queda ya por debajo de 0,5, cuando antes había 3. «Repetir es de maestro» frente al LLM se refuerza.
  - Los menores pedagógicos repiten todavía más (+0,07; posición +0,11), y los maestros del corpus
    pedagógico no se mueven. La conclusión de `bueno-frente-a-simple.md` («el menor repite todavía
    más») se refuerza.
  - Sus juicios deben rehacerse en 25 de los 32 pares (lista al final).

## Las incidencias

### Comprobadas una a una (las del encargo y las de la gramática)

| Pieza | Qué pasaba | Ahora |
|---|---|---|
| Haydn Hob. XVI:27 I, II y III | `\repeat` solo en la mano derecha: la izquierda se adelantaba desde la primera repetición. El II acaba en el Trío | Tramos en las dos manos; el II con el Menuetto *da capo* (`da_capo_bloques = 2`), de 132 a 174 c. |
| Hob. XVI:28 I, II y III (pedagógico) | Igual que XVI:27 | Igual; el II con *da capo*, de 94 a 125 c. |
| BWV 1017 I y IV | Repeticiones solo en el violín (y con barras): el clave iba 15 compases por detrás. En IV, además, los `\set Score.currentBarNumber` de la fuente hacían que la numeración volviera atrás en cada tramo | Tramos para las tres pistas, y fuera los `currentBarNumber`. I: 72 c. IV: 236 c. (antes figuraba con 378 por la numeración de la fuente) |
| D 935/2 | Repetición con barras, sin desplegar | 238 c. (antes 148) |
| op. 69/2 (Chopin) | El `\repeat volta` solo está en la voz de espaciadores (`global`); las notas escriben la segunda parte una vez, con las dos casillas seguidas | `tramos_compases = [[0, 64], [33, 63], [65, 145]]` en `ampliado.toml`: 176 c. |
| Kinderszenen 1 y 7 (op. 15/1, 15/7) | `\repeat volta 1`: las barras de una fuente antigua | Se tocan dos veces: 44 y 32 c. (y op. 15/3 y 15/6, por barras: 32 y 32) |
| BWV 1007/4 (y /2, /3, /6, /7) | Repeticiones con barras | Desplegadas: el doble de compases |
| HWV 370/4 (y /2, /3) | Barras de repetición distintas en el violín y el piano | Mandan el violín y la izquierda, que coinciden: 104, 88 y 44 c. |
| Cinco minuetos: Hob. XVI:27/2, op. 76/3-3, K. 421/3, op. 2/1-3 y K. 331 Menuetto | Acababan en el Trío | Con el Menuetto *da capo* «senza replica». En op. 2/1 y K. 331 sale del texto «Men. D.C.» hasta la etiqueta «Trio». En los demás, la fuente no escribe nada y va en el manifiesto. También K. 387/2 (con «M.D.C. senza replica») y op. 76/2-3 |
| op. 49/2-2 y K. 331 | MIDI a ♩ = 60 | ♩ = 120 y 126, el tempo de referencia |
| K. 379, tema | La última barra del violín es `:|.` y la del piano `|.`, con el calderón de final: una errata de la fuente que la primera reparación tomó por una repetición de la coda. Además, un `\change Staff` dentro de un `\tuplet` hacía que la mano derecha se pasara al pentagrama de abajo | `repeticiones_barras = false` y `corpus-cambios-dentro`: 241 c., las tres pistas alineadas |
| Burgmüller op. 100 (todas las que repiten, también la Pastorale) | `\repeat` solo en la mano derecha (28 piezas pedagógicas así, también Kuhlau op. 20/1 I y II, Pleyel y A. E. Müller) | Tramos para las dos manos; las que piden *D.C. al Fine*, con *da capo* |
| op. 129, Haydn op. 76/2-2 | `\set Score.currentBarNumber` de la fuente: al desplegar, la numeración volvía atrás y dos compases distintos compartían número | `\desplegar` los quita: los compases se cuentan desde 1 |

### Lo que encontró el detector, en números (antes → después)

| Aviso | Antes | Después |
|---|---:|---:|
| Sin `\tempo` de metrónomo (MIDI a ♩ = 60) | 200 | 29 (piezas sin tempo de referencia ni `\midi` en la fuente, sobre todo pedagógicas, y las de H8 escritas a mano) |
| Repeticiones con barras, sin `\repeat` | 42 | 0 sin resolver (4 que se dejan a propósito: barras de comienzo o de error) |
| Repeticiones solo en algunas pistas | 33 | 0 sin resolver |
| Un pentagrama acaba mucho antes que otro | 30 | 1 (`dvorak-sinf9-largo`: las trompetas callan al final) |
| *D.C.*, *Fine*, *D.S.* sin tocar | 29 piezas con textos de forma | 4 que no piden nada: «Coda» y «sempre stretto» |
| Pistas con forma distinta | 14 | 9 (la fuente es así; manda la pista con más bloques y se aplica a todas) |
| `\repeat volta 1` | 4 | 0 sin resolver |

Los compases que «no suman» del texto del juez **no son de la fuente**:

- Por voz, solo el 2,1 % de los compases pasa de su `measureLength`: notas que cruzan la barra cuentan
  en el compás donde empiezan. En el texto del juez, en cambio, el 8 % suma de más.
- La causa es `partitura_texto`. Junta las voces de un pentagrama por ataque, y cuando otra voz ataca en
  el mismo momento se pierde el silencio. Por ejemplo, op. 15/1 sale con el 100 % de compases «largos»
  en el texto y con todas las voces bien.
- Es un defecto del extractor de texto, que no está en el alcance de este encargo y queda pendiente.

## El detector: `repertorio/corpus/auditar.py`

```powershell
python -I repertorio/corpus/auditar.py [--md salida.md] [--json salida.json] [--hilos 6] [--tramos] [id ...]
```

Para cada pieza compila una sonda (`_sonda-<id>.ly`, en `salida/_auditoria/<id>/`) con
`\plegarRepeticiones` de `corpus.ily`. La sonda anota en el registro de LilyPond:

- cada pista (pentagrama o voz) con su duración plegada (como se imprime) y desplegada;
- cada `\repeat` con sus vueltas y casillas;
- cada barra de repetición (`:|.`, `.|:`, `:..:` y las de `whichBar`) y cada `repeatCommands`;
- cada texto o marca (*D.C.*, *Fine*, *segno*, *coda*, «Trio»…) y cada `\tempo`.

Con eso calcula:

- **La forma de cada pista.** Los bloques de repetición salen de los `\repeat` y de las barras. Una
  barra en el borde de un `\repeat` es la misma repetición escrita dos veces. La misma repetición en
  cada voz de un pentagrama cuenta una sola vez. Si dos voces abren una en el mismo sitio, manda la
  más larga.
- **El desajuste.** Ocurre cuando las pistas plegadas duran lo mismo pero desplegadas no, es decir,
  cuando las repeticiones están solo en algunas.
- **El *da capo* automático.** Un texto *D.C.* o *D.S.* en el último tercio se toca hasta el primer
  *Fine* anterior (en el límite de bloque o de barra siguiente) o hasta la etiqueta «Trio». Sin esos
  textos, lo dice el manifiesto.
- **Los compases que suman** por voz y como los junta `partitura_texto`, el tempo de los eventos y el
  del bloque `\midi` de la fuente, y la duración frente al tempo de referencia.

Con `--tramos` propone la línea `\desplegarTramos` para los envoltorios escritos a mano. Los avisos de
la fuente que el envoltorio ya resuelve salen marcados «[resuelto]».

## La corrección, en la tubería

`repertorio/corpus/tuberia.py` tiene un paso nuevo, `reparar`, que lanza `envolver` (y `todo`). Rehace
solo la línea `fuente = …` del envoltorio, con un comentario `%%` que explica cada cambio.

- **`\desplegarTramos tramos`** (en `corpus.ily`):
  - pliega todas las repeticiones de todas las pistas (cuerpo y casillas, como se imprimen);
  - toca, en todas, los mismos tramos de esa línea de tiempo plegada: la forma completa de la pista
    que manda y, si toca, el *da capo*;
  - cada tramo se recorta con una copia de `rc:recortar` (`recortar.ly`) que tiene cuatro arreglos:
    - quita los ajustes posteriores al tramo;
    - deja el `\partial` solo en el tramo que empieza en 0;
    - acorta la hoja que empieza en el tramo y acaba después (un `s1*40` de la voz de marcas alargaba
      cada tramo en Dvořák op. 75/1);
    - conserva los `\change Staff` que hay dentro de una hoja recortada.
  - quita los `\set Score.currentBarNumber`, como hace ahora también `\desplegar`.
- **El *da capo*** se toca «senza replica»: la última vuelta de cada bloque. Va hasta el *Fine* del
  texto o hasta el bloque que diga el manifiesto.
- **`\ponerTempo #'(log puntillo cuenta)`.** Si la música no trae `\tempo` de metrónomo, pone uno
  igual que `\tempo 4 = 72`: el evento y la propiedad `tempoWholesPerMinute`, en paralelo y detrás de la
  música de la primera pista. El tempo sale, por este orden, de `tempo_midi` del manifiesto, del
  `tempo_negra` de referencia (el mismo que ya usaban las medidas, así que ningún `tempo_negra`
  cambia) o del `\midi` de la fuente si no hay referencia. En este último caso no se convierte en
  `tempo_negra`.
  - Dos errores de la primera versión, ya corregidos. El evento solo no cambiaba el tempo del MIDI:
    se comprobó leyendo el MIDI, que seguía a 60. Y puesto delante del `\time`, el extractor veía el
    compás 1 de 4/4 en piezas de 2/4 o 3/4.

Campos nuevos del manifiesto (`ampliado.toml`, `pedagogico.toml`):

| Campo | Para qué | Dónde se usa |
|---|---|---|
| `da_capo_bloques = n` | *Da capo* hasta el final del n.º bloque de repetición, cuando la fuente no escribe *Fine* ni «Trio» | Hob. XVI:27/2, XVI:28/2, K. 387/2, K. 421/3, op. 76/2-3, op. 76/3-3 |
| `da_capo = c` y `da_capo_repeticiones = true` | *Da capo* hasta el compás c (plegado), con repeticiones | — |
| `tramos_compases = [[a, b], …]` | Tramos a mano, en compases plegados (c. 0 = la anacrusa) | Chopin op. 69/2 |
| `repeticiones_barras = false` | No tomar las barras de repetición (erratas) | K. 379, tema |
| `tempo_midi = "4 = 72"` y `tempo_midi_origen` | Tempo del MIDI distinto de la referencia | — |

Hay tres envoltorios escritos a mano, de H8, con repeticiones que no cuadraban: `bach-air` (las
repeticiones, solo en el primer violín), `dvorak-op75-1` (la mano izquierda no repite la segunda parte)
y `schubert-ungarische` (una barra `:|.`). Ahora usan `\desplegarTramos` con los tramos de
`auditar.py --tramos`. El tempo de los envoltorios de H8 escritos a mano (Vivaldi, Dvořák, el Arioso…)
no se ha tocado: siguen con el MIDI a 60, como en H8.

Se rehízo todo con `python -I repertorio/corpus/tuberia.py todo` y `python -I
docs/investigacion/bueno-frente-a-simple/corpus.py todo`, y después `comprobar` y `toml`. Las 269 piezas
compilan. En todas, los pentagramas acaban a la vez, salvo 12 en que una voz calla de verdad al final.
Ninguna numeración vuelve atrás. Ningún `tempo_negra` ha cambiado; cambian el texto de `tempo` y el
`fragmento` (ahora dice «con las repeticiones y el *da capo* desplegados» o «sin repeticiones en la
fuente»).

Seguridad:

- no se descargó nada nuevo;
- la sonda y los envoltorios solo añaden Scheme propio (`corpus.ily`);
- cada fuente se compila desde su carpeta;
- todo el Python que lee el corpus va con `-I`.

## Recalibración

Se rehicieron los perfiles (`perfil_estilo.py corpus`), los global, de economía (con
`--md docs/investigacion/calibracion-economia-tablas.md`) y de oficio, y la medida de superficie. Pasan
todas las pruebas: `test_analizar`, `test_validar_plan`, `test_soundfonts`, `test_mezcla` y `test_sfz`.

### Global (`calibrar_global`)

Casi no se mueve: P90 de fórmulas por minuto y por cada 100 negras iguales; cima antes del clímax igual.
Se mueven las cadencias del corpus rápido:

| Medida | Antes | Después |
|---|---|---|
| `cad_rep` (rápido): mediana / P90 / máx. | 0 / 31 / 58 % | 0 / 36 / 58 % |
| `cad_arm` (rápido): mediana / P90 / máx. | 25 / 35 / 50 % | 25 / 38 / 60 % |

Las cadencias que vuelven con la repetición desplegada son cadencias repetidas de verdad. Por eso
**`cadencia_misma` (rápido) sube de 30 a 40 %**: los maestros que la pasaban eran 3 de 27 y serían 5 de
29. `cadencia_armonia` (40 %) se queda: su P90 es 38 %.

### Economía (`calibrar_economia`)

Cambia más:

| Medida | Antes | Después |
|---|---|---|
| Literal (`lit`), P10 / mediana / P90, rápido | 7 / 47 / 63 % | 22 / 51 / 63 % |
| Literal (`lit`), P10 / mediana / P90, moderado | 15 / 48 / 64 % | 27 / 51 / 71 % |
| Literal (`lit`), P10 / mediana / P90, lento | 11 / 33 / 52 % | 12 / 35 / 54 % |
| `tirada` (rápido), P10 / mediana | 0 / 24 | 5 / 31 |
| `ret4` (rápido), mediana | 34 | 45 |
| `ret4` (moderado), mediana | 41 | 45 |

Maestros con aviso:

| Aviso | Antes | Después |
|---|---|---|
| `[regreso literal]` | 21 | 16 (rápido 8 → 4, moderado 5 → 4) |
| `[ideas]` | 1 | 0 |
| `[reexposición]` | 57 | 52 |

Los umbrales (`tirada_literal` 8, `tema_pct` 20 %, `ideas_min` 2…) no se cambian. Son mínimos para
nuestras obras, y la corrección solo los aleja más de los maestros. La columna `marcas` cuenta ahora
1 en las piezas a las que la tubería puso `\tempo`: no afecta al aviso (máximo 6).

### Oficio (`calibrar_oficio`, 186 maestros)

| Medida | Antes | Después |
|---|---|---|
| `regreso_igual` (literal, melodía y bajo): mediana / P75 / P90 | 12 / 32 / 42 % | 20 / 39 / 47 % |
| Maestros por encima de 25 % | 56 (30 %) | 77 (41 %) |

Por eso **`UMBRAL_LITERAL` sube de 25 a 50 %**: con 50, avisa en 6 de 186.

El calco del bajo (`regreso_bajo − regreso_igual`: mediana 0, P90 12, 24 piezas por encima de 10) no
cambia, ni la figura, el bajo en rejilla, las terceras, las células ni la mano derecha que tapa.

## ¿Cambia alguna conclusión de los estudios de superficie?

Se mide aparte, sin tocar `herramientas/superficie*.py`, `repertorio/perfiles/superficie-*` ni las
carpetas de los estudios. Se usa el modelo congelado (`superficie.evaluar`) sobre los eventos de antes
(guardados) y los de ahora, en las 190 piezas cuyo envoltorio cambió. Script:
`correccion-corpus/medir_cambios.py`.

| Grupo (solo piezas con cambio de forma) | n | Δ posición | Δ `motivo_literal` | Δ `compas_transportado` | Δ `lz_complejidad` |
|---|---:|---:|---:|---:|---:|
| Maestros (corpus) | 39 | +0,07 | +0,061 | +0,067 | −0,12 |
| Maestros del corpus pedagógico | 5 | −0,01 | −0,012 | −0,019 | +0,03 |
| Menores pedagógicos | 40 | +0,11 | +0,070 | +0,074 | −0,11 |

En las piezas que solo ganan `\tempo` no cambia nada: el modelo mide notas, no segundos. Hay dos
diferencias de milésimas.

**«Los maestros repiten más que el pastiche»** (`discriminador-superficie.md`, `superficie-maestro`)
se mantiene y sale reforzado:

- los maestros corregidos repiten más (`motivo_literal` 0,46 → 0,48 en los 122 maestros cambiados);
- su posición media sube de 1,02 a 1,09, en una escala donde 0 es la mediana de los pastiches y 1 la
  de los maestros;
- ninguno queda ya por debajo de 0,5, cuando antes había 3 (BWV 1007/4, de 0,39 a 1,17, y HWV 370/3,
  de 0,49 a 0,83).

El modelo no se reentrena. Los 170 maestros con que se entrenó tenían las repeticiones a medio
desplegar, y reentrenarlo ahora separaría algo más.

**«El menor repite todavía más»** (`bueno-frente-a-simple.md`, punto 2) también se refuerza:

- los menores corregidos (Burgmüller, Czerny, Dussek, Pleyel, Streabbog…) ganan más repetición que los
  maestros;
- la distancia de posición entre menores y maestros del corpus pedagógico pasa de +0,13 a +0,22 a
  favor del menor;
- la pata A del evaluador seguirá saliendo al revés, o más.

Pero los números de ese estudio están medidos sobre envoltorios con una mano desalineada, en 25 de sus
32 pares:

- **Pares con cambio de forma** (hay que rehacer el texto del juez, A y B): P01, P02, P03, P06\*, P07,
  P09, P10, P11, P12, P14, P15, P16, P17, P18, P19, P20, P21, P24, P25, P26, P28, P29, P30, P31 y P32.
  - En P06 el fragmento va a mano en numeración plegada (`compases_b`): hay que comprobarlo.
  - En casi todos es la pieza menor, porque Burgmüller y Kuhlau llevaban la izquierda desalineada.
  - En P11, P20, P21, P25, P26, P28 y P31 es también, o solo, el maestro: op. 15/3, Hob. XVI:28 y
    XVI:27, WoO 82 y op. 49/2-1.
- **Pares solo con `\tempo`** (el texto y las notas no cambian, solo el metrónomo del MIDI): P04, P05,
  P08, P13, P22, P23 y P27.

## Pendiente

- **`partitura_texto`.** Al juntar voces por ataque pierde silencios: es el 8 % de compases «largos»
  en el texto del juez. Hay que corregirlo antes de rehacer los juicios de los pares.
- **Tempo de los envoltorios de H8 escritos a mano.** Vivaldi, Dvořák op. 75, el Arioso, el Largo de
  la 9.ª y el Brandeburgo siguen con el MIDI a 60, sin `\tempo`. Las medidas usan `tempo_negra`, pero el
  MIDI y el MP3 no.
- **Sin tempo de referencia.** 15 piezas pedagógicas no tienen `tempo_negra` (Czerny op. 840,
  Blumenthal, BWV 924, BWV 816…). Si su fuente no trae `\midi`, el MIDI sigue a 60.
- **Las fichas de lectura** citan compases de antes. Donde la obra ganó repeticiones o *da capo*, la
  numeración desplegada ha cambiado (nota en `gramatica-tanda2.md`).
- **Desplazamientos al desplegar casillas** (de `gramatica-tanda2.md`) sin revisar: op. 68/11 lleva
  una corchea de más desde c. 25, y op. 68/8 y K. 379 Adagio tienen las dinámicas corridas. op. 2/1-3 va
  ahora por tramos y habría que comprobar si se le fue el tiempo de más.
- **Volver a entrenar** el modelo de superficie con el corpus corregido. No se ha hecho, porque está
  congelado por diseño.
