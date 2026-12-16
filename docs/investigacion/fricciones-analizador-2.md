# Cinco fricciones del analizador, de las obras m29 (16-12-2026)

Los cuatro compositores de las obras m29 que no son lentas (`examen/obras/m29/{vals,rapido-brillante,danza-compuesta,
neoclasico}/notas.md`, apartado «Fricciones») encontraron fallos de las herramientas. Aquí están los cinco que eran
fallos claros, arreglados y con su prueba en `herramientas/pruebas/`. No se ha tocado ningún umbral calibrado. Las
obras m29 y sus planes tampoco se han tocado: el §6 dice qué avisos les cambian.

| Fricción | Dónde | Prueba |
|---|---|---|
| 1. La anacrusa (`\partial`) caía en el c. 1 | `analizar.normalizar_anacrusa` (la llama `leer_eventos`), `comprobar_longitudes`, `comprobar_comentarios_compas`; `analisis_musical` (`_segmentos`, `anacrusa_sin_acorde`, ritmo de la melodía); `analisis_oficio.incompletos`; `partitura_texto.py`; `degradar.py` y `montar_ancla2.py` | `anacrusa.ly` / `.toml`, `anacrusa-sola.ly` / `.toml`, `probar_anacrusa` |
| 2. La melodía la dice el plan | `analisis_global.cima_reservada`, `analisis_oficio.climax`, `analisis_piano.medir`, `partitura_texto.py`; comentario de `melodia` en `artefactos/plan.toml` y `plan-lento.toml` | `probar_cima_de_la_melodia_del_plan`, `probar_piano_socio` (parte nueva) |
| 3. Ficheros de obras distintas con el mismo nombre compartían carpeta en `salida/` | `compilar.carpeta_salida`, `evaluador._carpeta`, `superficie.py`, `montar_ancla2.carpeta_cache` | `probar_carpetas_de_salida` |
| 4. `[séptima]` en la cadencia torcida neoclásica | `analisis_musical.cadencia_torcida`, usada en las dos comprobaciones de la 7.ª (`_resoluciones` y `analisis_oficio.septimas_interiores`) | `cadencia-torcida.ly` y dos planes, `probar_cadencia_torcida` |
| 5. Nota ajena que es el motivo | `analisis_musical.figura` en `[armonía]` «notas ajenas en el 1.er tiempo»; calibrador nuevo `calibrar_figura.py` | `figura-sembrada.ly` / `.toml`, `probar_figura` |

Pruebas: `test_analizar`, `test_canon`, `test_validar_plan`, `test_repeticion` y `test_examen` pasan. También
`test_evaluador`, `test_superficie`, `test_interpretar` y `test_cuaderno`, porque leen los mismos eventos.

## 1. La anacrusa es el c. 0

**El fallo.** LilyPond no cambia `currentBarNumber` al terminar el compás incompleto de `\partial`. Por eso la anacrusa
sale con el número del primer compás entero (c. 1) y con `measurePosition` negativa (−½ en una anacrusa de blanca en
4/4). Se ha comprobado con la partitura de prueba: el TSV crudo da el c. 1 con posición −¼ y otra vez el c. 1 con
posición 0.

Además, los eventos del primer instante que se oyen antes de que `\partial` actúe (el `\tempo` de `marcas`) salen con
posición 0 y con el compás por defecto (4/4, aunque la obra esté en 6/8). Cada herramienta tomaba como inicio del
compás `t − pos` del primer evento que veía. Así, el c. 1 empezaba en el `\tempo` (t = 0) o en el primer compás
entero, según el orden de los eventos, y el c. 0 del plan no existía. El cifrado del c. 0 se perdía. El del c. 1 caía
sobre la anacrusa, y la rejilla de pulsos del c. 1 quedaba corrida.

Si además se fija `currentBarNumber = 0` (el primer intento del neoclásico), la anacrusa y el primer compás entero salen
los dos como c. 0. Entonces todo el plan sale corrido un compás: es lo que describe `neoclasico/notas.md`.

**La propuesta del neoclásico, comprobada.** «`inicio = t − (largo + pos)` cuando `pos < 0`» es correcta para los
eventos con posición negativa. Pero no basta, por los eventos del primer instante con posición 0 (y con 4/4).

**El arreglo** está en un solo sitio: `analizar.normalizar_anacrusa`, que `leer_eventos` aplica por defecto. Todo lo que
suena antes del primer compás entero pasa al compás anterior (c. 0). Toma la longitud del compás de verdad (la de los
eventos con posición negativa) y la posición dentro de un compás completo. La anacrusa de blanca en 4/4 cae así en
los tiempos 3 y 4 de un c. 0 que empieza medio compás antes de la música. Lo usan todas las herramientas que leen
eventos con `leer_eventos`:
- `analizar.py` y los `analisis_*.py`;
- `partitura_texto.py`, `analisis_repeticion.py`, `cuaderno.py`, `esquemas.py` y las calibraciones;
- el evaluador de banda, por `discriminador-superficie/comun.py`.

`Analisis.__init__` lo vuelve a aplicar, sin efecto si ya se aplicó, por si alguien le pasa eventos crudos.

Con la anacrusa en su sitio:
- **Plan.** El cifrado del c. 0 se reparte en lo que suena y no pasa de la barra. En 6/8 con pulso de ♩., una anacrusa
  de negra dura menos que su pulso.
- **Anacrusa melódica.** Si en la anacrusa toca un solo pentagrama, no se le pide el acorde completo del plan (ni la
  3.ª, ni la 7.ª, ni la sensible): es `Analisis.anacrusa_sin_acorde`, como en casi todas las danzas. El plan también
  puede poner `-` en el c. 0.
- **Ritmo.** La anacrusa no cuenta en la variedad rítmica de la melodía: no es un compás entero.
- **Último compás.** El que compensa la anacrusa (lo que falta para el compás entero) no da «El último compás está
  incompleto».
- **Comentarios.** `% c. 0` es la convención. También se acepta `% c. 1` en la línea de la anacrusa, que es como la
  escribieron las partituras anteriores al arreglo (m24, la danza de m29).
- **`currentBarNumber`.** Si la anacrusa sale en un compás negativo (`currentBarNumber = 0` con `\partial`), el
  analizador avisa (`[longitud]`) de que no hace falta fijarlo.
- **Partitura en texto.** Empieza en el c. 0. La anacrusa no se rellena con silencios, y el tempo y las dinámicas
  salen en su tiempo (t. 3 en la anacrusa de negra en 6/8).

**Lo que conserva la numeración cruda** (`leer_eventos(tsv, anacrusa=False)`):
- `degradar.py`: reescribe partituras desde los eventos con la anacrusa dentro del c. 1, y las calibraciones del
  evaluador se hicieron así.
- `montar_ancla2.py`: `Reduccion` mide la anacrusa aparte, como «lo que suena antes del primer compás».

**Lo que queda.**
- `interpretar.py` y `alinear_audio.py` tienen su propio lector de eventos. Juntan la anacrusa con el c. 1, como antes.
  Para el intérprete solo cambia la anacrusa (los compases enteros tienen su número bien), así que no se ha tocado: es
  la interpretación, y su prueba pasa.
- `montar_ancla2.py` sigue rechazando los reales con la anacrusa fundida en el c. 1 (Mozart K. 421/III, `vals/notas.md`
  §5). Eso es de la transcripción, no de la numeración.

**Prueba.**
- `anacrusa.ly` (4/4, anacrusa de negra con acorde, plan con V en el c. 0 e I en el c. 1). Con la lectura de antes
  daba `[armonía]` «el bajo da Sol2 y el plan pide Do» en el c. 1. Ahora: 0 avisos de armonía, longitud y comentario;
  c. 0 en −¾; y la partitura en texto con «**c. 0** · plan: `V`».
- `anacrusa-sola.ly` (6/8, anacrusa de negra solo en el violín, sin la 3.ª del V del plan). Con la comprobación de
  antes, «falta la 3.ª» y «falta la sensible»; ahora, ninguno. El c. 0 es un 6/8 que empieza en −½, aunque el
  `\tempo` llegue con 4/4.

## 2. La melodía la dice el plan

**Lo que ya seguía el plan** (`secciones[].melodia`), comprobado en el código:
- `_lineas_melodia` (melodía, ritmo, escalera);
- `analisis_global.linea_melodia` (la cima reservada, la línea larga);
- `analisis_economia._melodia_por_compas`, de donde sale `[reexposición nueva]`;
- `analisis_gramatica`;
- `analisis_bajo` y `analisis_voz_interior`.

En el neoclásico, `[reexposición nueva]` ya medía el canto del piano en B2 (c. 21–24): el aviso es por material nuevo
de verdad (la musette y la cuña), no por la gaita del violín. Sigue licenciado y no cambia.

**Lo que no lo seguía, y ahora sí:**
- **La cima del clímax** (`cima_reservada`). La cima y su registro (`registro_del_climax`), la subida final y la zona
  se miden en la voz que el plan da a la melodía en el clímax.
  - Antes, el registro se comparaba con toda la línea, que mezclaba instrumentos. El canto del piano del neoclásico
    era lo más grave de una línea que también tenía el violín de otras secciones, así que salía «registro grave,
    Mi4».
  - Sin plan (el corpus de la calibración), la línea entera, como antes: la calibración no cambia.
- **El clímax como nota de paso** (`analisis_oficio.climax`). Mira la melodía del plan en los compases del clímax, no
  el primer pentagrama de cuerda. El aviso nombra ahora la parte («Mi5, Piano (m.d.)»).
- **`[piano socio]`** (`analisis_piano.medir`). Un compás en el que el plan da la melodía al piano cuenta como «tema en
  el piano (plan)», salvo que el piano doble a la cuerda. Ya no depende de que la voz superior del piano parezca una
  línea. Era la fricción 2 del vals: notas largas que cruzan la barra bajo la díada de la m.i. Sin plan (corpus), nada
  cambia.
- **La partitura en texto.** Cada sección dice quién lleva la melodía según el plan («## Sección B1 · melodía: piano»).

**Lo que queda.**
- `analisis_escritura.melodia_y_resto` (los errores de G1: choque de manos, grave cerrado, disonancia suelta…) y
  `analisis_repeticion` («Repetición frente a los maestros», solo información) siguen tomando la cuerda como
  melodía en toda la obra. Seguir el plan ahí obliga a separar melodía y acompañamiento por compás, y en el piano a
  elegir la voz. Se deja para cuando moleste un caso concreto.
- **Si el clímax lo lleva otra voz que la de su sección**, el plan tiene que decirlo partiendo la sección. Es el caso
  del neoclásico (B2: canta el piano y el violín sube en cuña a Mi6 en el c. 23) y del lento con violín (B: canta el
  piano, y el clímax del c. 21 es la cima Do6 del violín, según `[climax].descripcion`). Siguiendo el plan, el
  analizador mide ahora el piano y avisa de que su cima es de paso (§6). El comentario de `melodia` en el plan modelo
  lo dice.

## 3. Carpetas de `salida/` por obra

**El fallo.** `salida/<nombre del .ly>/` era la carpeta de todo fichero que no fuera la partitura de `obras/<obra>/`.
Con `examen/obras/` ya se distinguía la versión y el encargo (`salida/examen-m29-vals-…`, desde f58285f), pero quedaban
cuatro choques:
- los ficheros de las subcarpetas de una obra (`obras/<obra>/candidatos/tema-b.ly` → `salida/tema-b/`);
- la caché del evaluador (`salida/<nombre>/evaluador`, en `evaluador.py`), que se escribió hoy mismo para un
  `tema-b.ly` de m29 en la carpeta de un `tema-b.ly` de m24;
- `superficie.py`, igual que el evaluador;
- `montar_ancla2.py` (`salida/_ancla-tema/<nombre>`).

El `salida/particella-a/` que leyó el neoclásico era de `examen/obras/m24/vals/particella-a.ly`, compilado antes de
f58285f.

**El arreglo.**
- `carpeta_salida`:
  - `obras/<obra>/<sub>/…/<x>.ly` → `salida/<obra>__<sub>-…-<x>/`;
  - `obras/<obra>/<x>.ly` sigue en `salida/<obra>/`, la partitura principal y sus bocetos juntos;
  - el examen, sin cambios;
  - los demás (el corpus de `repertorio/`, las pruebas) siguen en `salida/<nombre>/`, porque las calibraciones y los
    scripts de investigación los leen por su nombre.
- El evaluador y `superficie.py` guardan su caché en `carpeta_salida(ly)/evaluador` (y `/superficie`).
- `montar_ancla2.py`: `salida/_ancla-tema/<nombre de carpeta_salida>`, que incluye la obra.

**Lo que queda.**
- Los `.ly` fuera del repositorio (temporales) siguen en `salida/<nombre>/`. Con un hash por ruta, cada prueba con un
  directorio temporal dejaría una carpeta nueva en `salida/`.
- `docs/investigacion/ancla-tema/montar_ancla.py`, la versión 1 histórica, tiene escritas a mano rutas como
  `salida/vals-tema-a/…` de candidatos de `obras/…/candidatos/`. Si se recompilan, ahora van a
  `salida/2026-12-15-vals-del-ultimo-baile__candidatos-vals-tema-a/`.

## 4. La cadencia torcida neoclásica y `[séptima]`

`cad.neo-torcida` (`references/reglas.toml`) es la cadencia que cierra sección con ♭II7 en lugar de V7. Su 7.ª sube
por semitono a la tónica: en re, el Re♭ = Do♯ sube a Re. Es idiomática del estilo (Satie, *Tyrolienne turque*, c. 19–20
y 60–61).

Ahora `analisis_musical.cadencia_torcida` exime de `[séptima]` (en las voces externas y en las interiores) cuando se
cumplen cuatro condiciones:
- el plan dice `estilo = "neoclasico"`;
- el cifrado es `bII7` (con o sin marca de cadencia);
- la 7.ª sube exactamente un semitono;
- llega a la fundamental del acorde de tónica.

Cualquier otra 7.ª sigue avisando, y en otro estilo la misma cadencia avisa (la prueba lo comprueba con un plan
romántico). `references/estilos/neoclasico.md` lo dice. No se cambian cifras del canon.

## 5. La nota ajena que es el motivo: figura, no error

**La fricción.** `[armonía]` «en el 1.er tiempo suenan notas ajenas al acorde» contaba todas las notas que suenan en el
primer pulso del acorde, también las notas de paso y las bordaduras cortas, acentuadas o no. Hubo que licenciar:
- el giro cromático de la tarantela (Mi♭–Re–Do♯–Re: 10 compases);
- las semicorcheas de paso del estribillo rápido (10 de sus 11 licencias);
- en el lento con violonchelo, 5 compases.

**La calibración, antes de cambiar nada** (`python -I herramientas/calibrar_figura.py --rehacer`).
- **Cómo se mide.** En los maestros del corpus con melodía acompañada (como `calibrar_caracter.py`), una nota de la
  melodía es **figura** si cumple tres condiciones:
  - es corta (≤ ½ pulso de la ficha);
  - no es del acorde, que sin plan se estima con lo que suena en las demás partes (al menos dos clases de altura);
  - va por grado (1–2 semitonos) a la nota siguiente de su voz, sin silencio entre medias y no más tarde que el ataque
    del pulso siguiente, y esa nota es del acorde.
- **Acentuada** si cae en el ataque del pulso.
- **Es una cota baja.** Estimar el acorde por el acompañamiento deja fuera, por ejemplo, las figuras sobre un bajo
  solo.

| Medida | Carácter | n | P10 | P50 | P90 | máx. | maestros con alguna acentuada |
|---|---|---:|---:|---:|---:|---:|---:|
| figuras acentuadas por 10 compases | rápido | 94 | 0,0 | 0,3 | 1,7 | 2,5 | 66 de 94 |
| figuras acentuadas por 10 compases | lento | 74 | 0,0 | 0,0 | 1,1 | 2,5 | 35 de 74 |
| % de compases con alguna acentuada | rápido | 94 | 0,0 | 2,4 | 12,5 | 20,3 | |
| % de compases con alguna acentuada | lento | 74 | 0,0 | 0,0 | 10,5 | 18,5 | |
| figuras de cualquier clase por 10 compases | rápido | 94 | 0,0 | 1,6 | 5,9 | 21,6 | |
| figuras de cualquier clase por 10 compases | lento | 74 | 0,0 | 1,8 | 10,9 | 42,1 | |
| de las ajenas cortas en el ataque del pulso, % que son figura | rápido | 83 | 0 | 15 | 50 | 100 | |
| de las ajenas cortas en el ataque del pulso, % que son figura | lento | 53 | 0 | 12 | 31 | 100 | |

En total:
- rápidos: 1033 figuras acentuadas en 18 341 compases;
- lentos: 281 en 6764.

Los que más las usan: Haydn op. 76/3-I (2,5 por 10 compases), Chopin op. 28/16, Mozart K. 387-I, Schumann op. 68/16,
Chopin op. 64/1 y Mozart K. 525-I.

Las obras m29, con la misma medida:

| Obra | Acentuadas por 10 c. | % de compases | Todas por 10 c. |
|---|---:|---:|---:|
| tarantela (danza) | 0,68 | 6,8 | 2,5 |
| rápido brillante | 0,42 | 4,2 | 6,7 |
| vals | 0,41 | 4,1 | 1,0 |
| neoclásico | 0,29 | 2,9 | 1,7 |
| lento con violonchelo | 0,45 | 4,5 | 4,1 |
| lento con violín | 1,18 | 11,8 | 2,7 |

Todas caen dentro de la banda de los maestros: por debajo del P90, salvo «todas» del rápido brillante, que roza el
P90 (5,9).

**La conclusión.** Siete de cada diez maestros rápidos y la mitad de los lentos escriben figuras acentuadas, y casi
todos escriben figuras sin acento. Es el idioma, no un error. `[armonía]` las contaba como notas ajenas.

**El cambio** (`Analisis.figura`, usada solo en «notas ajenas en el 1.er tiempo»). No cuenta como ajena una nota del
primer pulso que cumpla tres condiciones:
- es corta (≤ ½ pulso del plan) y está sola en su pentagrama en su ataque (en una línea, no en un acorde);
- la nota siguiente de su pentagrama llega sin silencio y no más tarde que el ataque del pulso siguiente;
- esa nota está a 1–2 semitonos y es del acorde del plan en ese instante.

El umbral (dos notas ajenas o más) no cambia. Las demás comprobaciones de armonía (el bajo, la 3.ª, la sensible, la
apoyatura) tampoco. La tabla «Armonía frente al plan» dice cuántas notas se han tomado por figura.

La apoyatura larga (un pulso o más), la nota corta que salta y la que va a otra nota ajena siguen contando. En el
lento con violín, c. 9, el Re4 de paso de la m.d. es figura, pero el La♭4 del violín, que va a Si♭4 (ajena al vi),
sigue contando.

**Prueba.** `figura-sembrada.ly`:
- c. 1: Re5 y Si4 en corcheas que van por grado a Do5 en su pulso. Figura: sin aviso.
- c. 2: las mismas notas de un pulso entero. Aviso.
- c. 3: corcheas que saltan. Aviso.

## 6. Las seis obras m29 con `--plan`, antes y después

Analizadas una a una (`analizar.py <obra>.ly --plan plan.toml`). En paralelo, dos compilaciones de la misma partitura
escriben el mismo TSV: el extractor abre en modo «añadir».

**Vals** (sigue con 0 avisos). Piano socio del 17 al 33 %: B1 y la coda, con la melodía en el piano según el plan,
cuentan como «tema en el piano (plan)» (9 compases).

**Rápido brillante** (sigue con 0 avisos).
- Las 10 licencias `[armonía]` (c. 4, 5, 12, 13, 36, 37, 38, 41, 42, 43) ya no tapan nada: 42 notas de paso y
  bordaduras son figura, y la armonía coincide en 62 de 62 acordes (antes, 52).
- Solo queda cubierto `[cadencias]` c. 5–16.
- Piano socio, del 19 al 32 % (C, c. 23–28).

**Tarantela (danza compuesta)**: de 0 a 2 avisos. La anacrusa ya es el c. 0 y deja de ensuciar el c. 1.
- Las 10 licencias `[armonía]` del giro ya no hacen falta: 42 figuras, y 62 de 62 acordes coinciden. El V del c. 0 se
  lee ahora, y por ser una anacrusa solo del violín no se le pide el acorde.
- Nuevo `[paralelas]` c. 1→2: 8.as Re5/Re4 → Do5/Do4 entre el violín y la voz superior del piano, de pulso a pulso.
  Con la rejilla de pulsos del c. 1 corrida no se veían.
- Nuevo `[ritmo]`: los tres ritmos más frecuentes cubren el 67 % de los compases de la melodía (umbral 65 %). El c. 1,
  bien leído, tiene ya el ritmo del tema; antes, junto con la anacrusa, era un ritmo único. Es un caso límite y es
  real.
- Piano socio, del 19 al 36 % (B, c. 9–16, con el piano en el tema según el plan).

**Neoclásico**: de 0 a 1 aviso.
- Las licencias `[séptima]` de c. 15–16 y 32–33 (`cad.neo-torcida`) ya no tapan nada: la cadencia torcida no avisa.
  Siguen cubiertos `[sensible]` c. 6–7 y 14–15 y `[reexposición nueva]` c. 22–25, que no cambia.
- Cima del clímax: «registro grave, Mi4» pasa a «registro grave, La4», ahora la del canto del piano.
- Nuevo `[clímax]`: «la nota más aguda del clímax (Mi5, Piano (m.d.), c. 22) dura menos de un pulso». Es la
  consecuencia de seguir el plan: B2 (c. 21–24) da la melodía al piano, pero el clímax del c. 23 es la cuña del violín
  a Mi6. Para medirlo, el plan tendría que partir B2 en el c. 23 o decir que la melodía del clímax es del violín (§2).
- Piano socio, del 26 al 31 %.

**Lento con violonchelo** (sigue con 1 aviso, el mismo).
- Las 5 licencias `[armonía]` (c. 6, 7, 14, 34, 35) ya no tapan nada: 31 figuras, y 71 de 71 acordes coinciden.
- Piano socio, del 0 al 18 % (A′, c. 21–27, con el canto en el piano según el plan). En lo lento no tiene mínimo.

**Lento con violín** (sigue con 4 avisos).
- Desaparece `[armonía]` c. 9: el Re4 de la m.d. es una nota de paso; el La♭4 del violín sigue contando, pero es una
  sola nota ajena.
- Aparece `[clímax]`: «Mi♭5, Piano (m.d.), c. 21, dura menos de un pulso». Es el mismo caso que el neoclásico: B (c.
  17–24) da la melodía al piano, y el clímax es la cima Do6 del violín según `[climax].descripcion`. La tabla global ya
  medía la cima en el piano («Cima del clímax (c. 21): Mi♭5»); ahora lo hace también el aviso.
- Piano socio, del 3 al 24 %.

Las licencias que ya no tapan nada siguen en los planes, que no se tocan: el informe las lista igual, pero no cubren
ningún aviso.
