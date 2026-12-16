# Corpus ampliado: 157 obras y movimientos de Mutopia (14-12-2026)

El corpus de H7–H9 tenía 29 piezas, casi todas lentas y casi todas de cuerda y piano. Para medir
contra obras reales de todos los caracteres (crítico, avisos globales, perfiles de estilo) hacía falta
mucho más: se han añadido **157 obras o movimientos completos** del Mutopia Project, con las
repeticiones desplegadas. El corpus pasa de 29 a **186 piezas**. El usuario autorizó la descarga de
partituras de dominio público o con licencia libre.

## Lo que entró

### Por plantilla

| Plantilla | Obras | Grupo de `corpus.toml` |
|---|---:|---|
| Piano solo | 95 | `ampliado-piano` |
| Violín y piano | 16 | `ampliado-cuerda-piano` |
| Violonchelo y piano | 3 | `ampliado-cuerda-piano` |
| Cuarteto con piano (vn, va, vc, pf) | 3 | `ampliado-cuerda-piano` |
| Cuarteto de cuerda | 23 | `ampliado-cuarteto` |
| Violín solo | 10 | `ampliado-cuerda-sola` |
| Violonchelo solo | 7 | `ampliado-cuerda-sola` |

### Por carácter

Rápido: 63. Moderado: 48. Lento: 46. Cada obra va también en el grupo `ampliado-<carácter>`.

En las 186 piezas del corpus entero, calibrar_global cuenta 72 rápidas, 49 moderadas y 65 lentas.

Los tipos más frecuentes:

| Tipo | Obras |
|---|---:|
| Movimientos de sonata (y de cuarteto) | 42 |
| Piezas de carácter | 20 |
| Minuetos y scherzos | 13 |
| Preludios | 9 |
| Impromptus | 8 |
| Variaciones | 6 |
| Rondós | 6 |
| Gigas | 5 |
| Nocturnos | 5 |

Hay además canciones sin palabras, marchas, piezas líricas, sicilianas, barcarolas, mazurcas,
valses, fugas, danzas de suite (alemanda, corrente, zarabanda, gavota, loure, chacona), una dumka,
un estudio y una fantasía.

### Por compositor

| Compositor | n | Qué |
|---|---:|---|
| Beethoven | 25 | **Violín y piano:** op. 47 I y op. 30/2 I. **Violonchelo y piano:** op. 69 I y III; variaciones op. 66. **Piano:** «Para Elisa» (WoO 59); op. 2/1 I, III y IV; op. 10/2 I; «Patética» II; op. 49/1 I y II; op. 49/2 II; «Appassionata» III; op. 79 I y II; op. 90 II; op. 31/2 II; Rondó a capriccio op. 129. **Cuarteto:** op. 18/4 entero y op. 59/3 II. |
| Mozart | 23 | **Violín y piano:** K. 379 (Adagio, Allegro, Tema con variaciones). **Cuarteto con piano:** K. 478 entero. **Piano:** K. 331 (tema y menuetto); K. 545 entera; K. 457 I y III; Fantasía K. 397. **Cuarteto:** K. 387 y K. 421 enteros. **Cuerda:** «Pequeña serenata» K. 525 I. |
| J. S. Bach | 21 | **Violonchelo:** Suite BWV 1007 entera (7 danzas). **Violín solo:** de la Partita BWV 1004, alemanda, zarabanda, giga y chacona; de la Partita BWV 1006, preludio, loure, gavota y giga; de la Sonata BWV 1001, siciliana y presto. **Violín y clave:** Sonata BWV 1017 entera. |
| Schumann | 20 | Kinderszenen op. 15, n.º 1–7. Álbum para la juventud op. 68: n.º 1, 2, 3, 6, 7, 8, 10, 11, 12, 16, 18 y 26. Romanza op. 28/2. |
| Chopin | 18 | **Mazurcas:** op. 6/1 y op. 33/1. **Nocturnos:** op. 9/1, op. 9/2, op. 27/2 y op. 72/1. **Preludios op. 28:** n.º 3, 4, 6, 7, 15, 16, 20 y 24. **Valses:** op. 64/1 y op. 69/2. **Otras:** Fantasía-impromptu op. 66 y Estudio op. 10/12. |
| Haydn | 11 | **Cuartetos op. 76:** n.º 2 («Quintas») y n.º 3 («Emperador»), enteros. **Piano:** Sonata Hob. XVI:27 entera. |
| Schubert | 10 | **Impromptus:** D 899 y D 935 enteros. **Momento musical:** D 780/3. **Cuarteto:** Quartettsatz D 703. |
| Händel | 7 | Sonatas para violín HWV 361 (I, II y IV) y HWV 370 (entera). |
| Chaikovski | 7 | **Las estaciones op. 37:** enero, febrero y agosto. **Álbum para la juventud op. 39:** n.º 1, 5 y 16. **Dumka op. 59.** |
| Mendelssohn | 6 | **Canciones sin palabras:** op. 19/5, op. 19/6, op. 30/6, op. 53/5, op. 85/1 y op. 102/3. |
| Grieg | 6 | **Piezas líricas:** op. 12/7, op. 54/3, op. 65/6 y op. 73/7. **Peer Gynt** (versión de piano): op. 46/2 y op. 46/4. |
| Brahms | 2 | Vals op. 39/15 e Intermezzo op. 118/2. |
| Field | 1 | Nocturno H. 37. |

Cada obra tiene en `repertorio/corpus.toml` sus datos:
- título, tonalidad, pulso, melodía y bajo;
- `caracter`, `tipo` e `instrumentacion`;
- `tempo` y `tempo_negra`;
- `fuente`: la URL de piece-info, la edición y el tipógrafo;
- `licencia`.

## Cómo se hizo: la tubería

Todo está automatizado y se puede rehacer. Las fuentes no van a git.

| Pieza | Qué hace |
|---|---|
| `repertorio/corpus/mutopia.py` | **`catalogo`** baja las tablas de Mutopia por compositor o instrumento (`repertorio/fuentes/_catalogo-mutopia.json`). **`buscar`** filtra el catálogo. **`descargar <id> <carpeta>`** baja el `.ly` o `-lys.zip` y su `.rdf` a una carpeta nueva; solo admite `https://www.mutopiaproject.org/` y rechaza las licencias NC y ND. **`revisar`** busca Scheme peligroso. |
| `repertorio/corpus/ampliado.toml` | La lista de partida: una `[[obra]]` por movimiento, con el número de Mutopia, la carpeta, la plantilla, el carácter, el tipo y el tempo de referencia. También lleva los arreglos a mano (`fichero`, `partitura`, `musica`, `nombres`, `tonalidad`) y los descartes (`descartar = "motivo"`). |
| `repertorio/corpus/preparar_fuentes.py` | `convertir_carpeta` hace convert-ly a 2.24 en `repertorio/corpus/fuentes-convertidas/`, con varios arreglos para fuentes antiguas (ver abajo). |
| `repertorio/corpus/corpus.ily` | Funciones nuevas: **`capturarPartituras`**, **`soltarPartituras`** y **`partituraCapturada n`**; **`nombrarPentagramas`**; **`sondearPartituras`**; **`sinSaltos`**. |
| `repertorio/corpus/tuberia.py` | Los pasos `bajar`, `sondear`, `envolver`, `reparar` (desde la corrección del corpus: repeticiones por tramos, *da capo* y `\tempo`; lo lanza `envolver`), `comprobar` y `toml` (o `todo`); el estado se guarda en `repertorio/fuentes/_estado-ampliado.json`. |
| `repertorio/corpus/auditar.py` | El detector de repeticiones, *da capo*, tempo y compases que no suman, para los dos manifiestos: `docs/investigacion/correccion-corpus.md`. |

**Arreglos de `convertir_carpeta` para fuentes antiguas:**
- la versión heredada para los ficheros incluidos sin `\version`;
- `quitar_auto_beam`, que quita la expresión entera;
- `#(set-octavation n)` pasa a `\ottava #n`;
- se comentan las cabeceras que concatenan cadenas.

**Las funciones de `corpus.ily`:**
- **`capturarPartituras`**, **`soltarPartituras`** y **`partituraCapturada n`** recogen los `\score`, `\book` y `\bookpart` de la fuente sin imprimirlos. Descartan los que solo tienen `\midi`.
- **`nombrarPentagramas`** da nombres canónicos a los pentagramas:
  - cuenta solo los pentagramas reales (`\new Staff` o `\context Staff = "x"`);
  - traduce los `\change Staff`;
  - vacía los ossias y los RhythmicStaff de pedal.
- **`sondearPartituras`** imprime las partituras y pentagramas de una fuente.
- **`sinSaltos`** quita los saltos de línea y de página de la fuente, que en 2.24 hacían fallar el
  reparto de páginas.

**Los pasos de `tuberia.py`:**
1. **`bajar`:** descarga y revisa. Si la revisión encuentra algo peligroso, descarta la obra.
2. **`sondear`:** ejecuta LilyPond sin imprimir y lee las partituras y los pentagramas de cada fuente.
3. **`envolver`:** escribe `repertorio/corpus/<id>.ly`. Asigna `violin`, `cello`, `piano-der`…
   por el nombre del pentagrama, su instrumento MIDI o su grupo. Las manos del piano se reparten de
   agudo a grave.
4. **`comprobar`:** compila cada envoltorio con `herramientas/compilar.py` (solo eventos) y exige:
   - que compile;
   - 8 compases o más;
   - todos los pentagramas de la plantilla, con notas;
   - ningún pentagrama sin instrumento;
   - la mano derecha por encima de la izquierda;
   - las repeticiones desplegadas.
5. **`toml`:** reescribe la sección generada de `repertorio/corpus.toml`, entre las marcas
   `# >>> corpus ampliado` y `# <<< fin del corpus ampliado`.

Sale el **compás**, la **tonalidad**, el **pulso** y el **tempo** de cada obra:
- **Compás:** cada obra se medía en compases y notas por parte. Los 157 envoltorios compilan y pasan
  la comprobación.
- **Tonalidad:** se deduce de la tónica y la armadura de la fuente. Once se corrigieron a mano: la
  fuente escribe la armadura del relativo, o el movimiento empieza en otra tonalidad. Por ejemplo,
  el «Kreutzer» I va en la menor, el Quartettsatz en do menor y el Presto de BWV 1001 en sol menor.
- **Pulso:** sale del compás.
- **Tempo:** `tempo_negra` es el metrónomo de la fuente cuando lo trae y no se aparta más de 1,4 veces
  del de referencia; si no, el de referencia, y el campo `tempo` lo explica. Por ejemplo, la fuente
  de op. 68/6 dice negra = 36, cuando se toca a negra ≈ 76. Se tomaron 31 metrónomos de la fuente y se
  rechazaron 12.

Para rehacerlo todo:

```powershell
python -I repertorio/corpus/tuberia.py todo        # bajar, sondear, envolver, comprobar, toml
```

`bajar` se salta las carpetas que ya existen, así que la descarga se hace una sola vez. Las fuentes ocupan 73 MB y las copias
convertidas, 6 MB.

## Seguridad

- **Origen:** todo se bajó de `https://www.mutopiaproject.org/`, por HTTPS y con curl
  (`--proto =https`). No se bajó nada de otros sitios, ni paquetes ni programas.
- **Dónde se guarda:** cada obra va en su propia carpeta de `repertorio/fuentes/`, que no va a git, y
  todo el Python que la lee se ejecuta con `-I`.
- **Scheme peligroso:** `mutopia.py revisar` buscó en cada `.ly`, `.ily` y `.lyi` los patrones
  `system`, `ly:system`, `open-file`, `open-output`, `delete-file`, `getenv`, `load`,
  `primitive-load` y `eval-string`, y los `\include` de rutas absolutas o que salen de la carpeta.
  **No apareció ninguno** en las 129 carpetas.
- **Falso positivo:** los cuartetos op. 76 de Haydn incluyen `../defs.ily`. Lo marcó la primera
  versión de la regla, pero la ruta queda dentro de la carpeta de la obra (el zip trae los seis
  cuartetos), así que se admitió y la regla ahora resuelve la ruta.
- **`#(define`:** salieron en 17 carpetas y se revisaron a mano. Todas son funciones tipográficas o
  de MIDI:
  - `define-music-function` para ligaduras, digitaciones y formas;
  - tablas de volumen de dinámicas (`my-absolute-volume-alist`);
  - `afterGraceFraction`, márgenes y `DynamikLinie`;
  - el `istop` de K. 525.

  Ninguna toca ficheros, procesos ni el entorno.

## Licencias

Ninguna es NC ni ND. `mutopia.py` las rechaza al descargar y no hizo falta descartar ninguna.

| Licencia | Obras |
|---|---:|
| Dominio público | 109 |
| CC BY-SA 2.5 | 18 |
| CC BY-SA 3.0 | 17 |
| CC BY-SA 4.0 | 6 |
| CC BY 3.0 | 7 |

**Las que piden atribución:**
- **Händel:** HWV 361 y 370.
- **Schumann:** Kinderszenen (n.º 2, 3, 4 y 6) y casi todo el op. 68.
- **Chopin:** mazurcas, nocturnos y tres preludios.
- **Mendelssohn:** op. 19/6.
- **Grieg:** op. 12/7.
- **Mozart:** K. 545.
- **Field:** el nocturno.
- **Bach:** BWV 1004, 1006 y 1001.

El campo `licencia` de cada entrada lleva la atribución (el tipógrafo y «Mutopia Project»), y `fuente`
la URL. Si alguna vez se distribuye algo derivado de estas partituras (no los avisos ni las medidas,
sino la propia música), BY-SA obliga a compartirlo con la misma licencia.

## Lo que se descartó

| Obra | Motivo |
|---|---|
| Chopin, Estudio op. 10 n.º 5 | Sintaxis anterior a 2.10 (`\context Voice = "x"` sin música, seguido de `\override`) que convert-ly no traduce. Dos intentos. |
| Beethoven, Sonata op. 2 n.º 1, II (Adagio) | La fuente define su propia función `\shapeII`, escrita para otra versión de LilyPond, que falla en 2.24 (error de tipos). Dos intentos. |
| Händel, HWV 361, III (Adagio) | Son 5 compases de transición hacia el final, no un movimiento autónomo. |

En los primeros intentos fallaron otras catorce obras, pero se arreglaron con cambios generales de la
tubería, no a mano:
- `unfold-repeats` antiguo de un argumento (Chopin op. 64/1, Beethoven op. 129);
- `\iftop` (K. 525);
- un pentagrama implícito (Field);
- RhythmicStaff de pedal (Grieg op. 46/2);
- cabeceras con `+` (K. 478);
- `set-octavation` (Chopin op. 6/1 y op. 9/2, Schubert D 899/2 y /4);
- el reparto de páginas (HWV 370).

## Las herramientas de medida con el corpus ampliado

### `python -m herramientas.calibrar_global`

Funciona sin cambios: mide las 186 piezas en 56 s, sin errores.
- **[piano socio]** se mide solo en las 32 obras de dúo. El cuarteto con piano y el piano solo no
  cuentan como dúo, que es lo que se quiere.
- **Instrumentaciones nuevas:** en las obras para instrumento solo, melodía y bajo son el mismo
  pentagrama; en el piano solo, `piano-der` y `piano-izq`; en el cuarteto, `violin1` y `cello`.
- **Medianas (y P90) del corpus ampliado:**

| Carácter | n | cima_antes | f_100c | cac_pct | cad_rep |
|---|---:|---|---|---|---|
| Lento | 65 | 0 (2) | 8,0 (19,5) | 0 (53) | 0 (40) |
| Rápido | 72 | 0 (2,9) | 6,6 (13,5) | 14 (66) | 0 (31) |
| Moderado | 49 | 0 (2,2) | 6,8 (13,7) | 17 (77) | 0 (40) |

  Las columnas son:
  - **cima_antes:** veces que la cima de la melodía suena antes del clímax;
  - **f_100c:** fórmulas de catálogo por cada 100 compases;
  - **cac_pct:** porcentaje de frases compás a compás;
  - **cad_rep:** porcentaje de cadencias repetidas.
- **Valor extremo:** K. 525 I tiene `cima_antes` = 38. La nota más aguda del violín primero vuelve muchas
  veces, y más con la repetición de la exposición desplegada. Es un rasgo real del Allegro, no un error.
  Conviene tenerlo en cuenta si se recalibra con máximos.
- **Umbrales sin tocar:** los de `analisis_global.py`, `analisis_oficio.py` y `analisis_piano.py` se
  calibraron con el corpus anterior. **No se han tocado:** recalibrarlos con el corpus ampliado es
  trabajo aparte. El piano solo y el cuarteto pesan ahora mucho más que la cuerda y piano, y conviene
  separarlos por plantilla (los grupos `ampliado-*` ya lo permiten).

### `python herramientas/perfil_estilo.py corpus repertorio/corpus.toml`

Funciona sin cambios: mide las 186 piezas en unos 3 minutos y escribe siete perfiles nuevos en
`repertorio/perfiles/`: `ampliado-piano` (95 obras), `ampliado-cuerda-piano` (22), `ampliado-cuarteto`
(23), `ampliado-cuerda-sola` (17), `ampliado-lento` (46), `ampliado-moderado` (48) y `ampliado-rapido`
(63). Escribe también `rapido-brillante` y `rapido-cuerda-piano`, que no se habían generado nunca.
- **Perfiles anteriores:** `barroco-cantabile`, `vivaldi-lento` y `dvorak-lirico` salen idénticos
  (comparados como JSON; git solo ve el cambio de fin de línea).
- **`obras.json`:** gana las 157 obras.
- **Cuerda sola:** las medidas de textura salen a 0 (no hay acompañamiento) y «% pulsos con ataque del
  bajo» ronda el 97 % (el bajo es la propia línea). No es un fallo, pero esas filas no significan nada
  en ese grupo.
- **Piano solo y cuarteto:** el acompañamiento es la mano izquierda, o la viola y el violonchelo, y las
  medidas se leen como en los dúos.
- **Tablas anchas:** el perfil de piano tiene una columna por obra (95) y se lee mejor en el `.json`.

## Lo que falta y dónde podría estar

Mutopia es fuerte en piano y en el Barroco, pero apenas tiene **cuerda y piano románticos**:
- **Música de cámara:**
  - nada de violín o violonchelo y piano de Schumann, Mendelssohn, Brahms, Grieg, Fauré, Elgar,
    Saint-Saëns, Kreisler o Popper;
  - de Dvořák, solo el op. 75, que ya estaba;
  - de Corelli, apenas sonatas.
- **Piano y Barroco:**
  - del Álbum op. 39 de Chaikovski, solo hay tres piezas;
  - de Vivaldi, apenas tiempos rápidos para solista.
- **Cuartetos:** no hay románticos (Mendelssohn, Schumann, Brahms, Dvořák «Americano»).

Lo más prometedor es **OpenScore** (musescore.com/openscore y github.com/OpenScore; no se ha
consultado en este encargo, es lo que se sabe de antes):
- **Lieder:** miles de canciones con piano, en dominio público o CC0.
- **String Quartets:** cuartetos de Haydn a Dvořák.
- **Piano:** colecciones como las Canciones sin palabras completas, las Estaciones y las Piezas líricas.

Están en MuseScore (`.mscz`) y MusicXML. **Para usarlos haría falta un conversor:**
- LilyPond 2.24.4 ya trae `musicxml2ly.py` en su carpeta `bin/`: no hay que instalar nada para el
  MusicXML, solo comprobar su calidad (voces, ligaduras, repeticiones).
- Los `.mscz` que no tengan MusicXML exportado necesitarían MuseScore, que **no se ha instalado**.

Otra vía es **KernScores**, de Humdrum (formato `**kern`). Por lo que se sabe de antes, sin
comprobarlo ahora, tiene muchos cuartetos de Haydn, Mozart y Beethoven. Haría falta un conversor de
`**kern`, que no se ha instalado.

**No se ha bajado nada de estas fuentes:** según las reglas del encargo, necesitan permiso del director.
