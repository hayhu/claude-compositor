# La sencillez justa: qué tiene el maestro llano que no tenga el pedagogo

*14-12-2026. Carpeta de trabajo: `docs/investigacion/sencillez-justa/` (fichas, contrafácticos, datos y scripts).*

## La pregunta

En `bueno-frente-a-simple.md`, todos los evaluadores fallan en los mismos pares: maestros **deliberadamente
llanos** (el tema de K. 379, la «Schlummerlied» op. 124/16, el «Schnitterliedchen» op. 68/18, el minueto de la
Suite francesa n.º 6) frente a menores con más «sucesos». ¿Qué tiene la sencillez del maestro que no tenga la del
pedagogo? Y la pregunta es doble: es lo que debe aprender el compositor y el punto ciego que hay que dar al evaluador.

## Respuesta corta

1. **El maestro llano tiene la superficie quieta y la estructura activa; el menor, al revés.**
   - Lo dicen once fichas de tres lectores (dos subagentes y esta lectura) que no se pusieron de acuerdo antes.
   - En el maestro, el ritmo es sencillo, el ámbito corto y no hay sucesos. A la vez, el bajo es una línea, la
     armonía cambia por pulso y la voz interior se mueve.
   - En el menor, la superficie se agita (figuración continua, adornos, cromatismo de bordadura, modulación)
     sobre un acorde por compás y un bajo clavado.
2. **El rasgo que resiste como causa es el bajo como línea.** Es la única prueba que sale en los dos sentidos.
   - Menorizar el bajo de Mozart (décimas por grados → fundamentales I–V) baja al maestro: 2 de 2 juicios,
     confianza 4.
   - Darle al coral de Blumenthal un bajo que baja por grados bajo su si4 repetido lo sube: 2 de 2, confianza 2.
3. **La cima ganada resiste a medias.**
   - Reservar la cima de Burgmüller y ganarla al final lo sube: 2 de 2, confianza 4.
   - Invertir la subida de Schumann op. 68/1 divide a los jueces: 1 de 2.
4. **El cromatismo de línea no resiste.**
   - Quitárselo a Schumann op. 124/16 lo baja (2/2), pero el juez premia ahí lo de siempre: los sucesos.
   - Ponerle al minueto de Petzold un do♯ de paso no lo sube: 0/2. Lo que importa es *qué* nota cromática, no que
     sea de paso.
5. **Las cadencias graduadas, sin decidir.**
   - Fortalecer la primera cadencia de op. 68/3 lo baja (2/2), y los jueces nombran la jerarquía de cadencias.
   - Mi versión «maestrizada» de Blumenthal tenía un error de conducción (sensible doblada, octavas): 0/2. La prueba
     no vale en ese sentido.
6. **Medida.** `estructura` (cambios del bajo y del acorde por pulso) separa los tres grupos en banda.
   - Maestro > menor en 21/29 pares (p = 0,02, primeros 8 c.). Maestro < pastiche LLM en 21/29 (p = 0,02).
   - El maestro está en medio: el menor no mueve la estructura y el LLM la mueve de más.
   - `imperfectas` (3.ª y 6.ª entre canto y bajo por pulso) separa maestro y menor: 23/31, p = 0,01. Contra el
     pastiche no se puede medir: comparte la melodía.
7. **Ni la superficie (A) ni el juez ven esto solos.**
   - A no oye el bajo: da lo mismo en 4 de 8 contrafácticos. Donde cambia, prefiere la versión sin el rasgo en 3 de 4.
   - El juez sí lo ve cuando compara dos versiones que solo difieren en eso: elige la versión con el rasgo en 11 de 14
     juicios (sin E4-mae, mal escrita). Entre dos piezas distintas lo tapan los sucesos.
8. **Una parte del fallo era del corpus.**
   - Los textos de Burgmüller que vieron los jueces están corruptos desde la primera repetición: el `\repeat` solo
     está en la m. d. y la m. i. se adelanta.
   - En P15, el mérito que el juez dio a Burgmüller («repite para cambiar la armonía debajo») lo fabricó ese error.
     La «Pastorale» real repite el mismo acorde de sol durante siete compases.

## Método

### 1. Lectura (11 pares; fichas en `sencillez-justa/fichas/`)

| Par | Maestro llano | Menor | Lector |
|---|---|---|---|
| P05 | Mozart, K. 379, tema | Laub, Romanze op. 7 | este informe |
| P07 | Schumann, op. 124/16 | Kuhlau, op. 20/1, II | este informe |
| P15 | Schumann, op. 68/18 | Burgmüller, op. 100/3 (desde la fuente) | este informe |
| P22 | Bach, BWV 817, Menuet | Petzold, BWV Anh. 114 | este informe |
| P01 | Schumann, op. 68/1 | Burgmüller, op. 100/1 | subagente 1 |
| P09 | Schumann, op. 68/9 | Burgmüller, op. 100/16 | subagente 1 |
| P18 | Mozart, K. 2 | Burgmüller, op. 100/5 | subagente 1 |
| P08 | Mozart, K. 545, II | Clementi, op. 36/1, II | subagente 1 |
| N1 | Schumann, op. 68/3 (*Álbum de la juventud*) | Blumenthal, «Les deux anges» | subagente 2 |
| N2 | Mozart, K. 331, tema | Czerny, op. 840/2 | subagente 2 |
| N3 | Bach, BWV 817, Polonaise | Petzold, BWV Anh. 115 (*Cuaderno de Anna Magdalena*) | subagente 2 |

- Los textos son los fragmentos plegados de `bfs.fragmento`, en la tonalidad original (`textos.py`).
- Los pares nuevos salen del corpus que ya había. Chaikovski op. 39, los minuetos del *Cuaderno de Anna Magdalena*
  que no son de Petzold y los *Ländler* de Schubert no están en el corpus. Traerlos pide descargarlos, y no lo he
  hecho. El op. 39/16 tiene ficha y se excluye.

### 2. Lo que dicen las fichas juntas

| Rasgo | Dónde | Qué hace el menor en su lugar |
|---|---|---|
| **El bajo es una voz**: por grados, en décimas o en contrario con el canto; a menudo un *bajo compuesto* (línea + pedal intercalado en medio, como sol4 en op. 68/1 y 68/3, mi4 en K. 331) | P01, P05, P07, P09, P18, N1, N2 | acorde de redonda, fundamental por compás, bajo de Alberti reducido a su nota, octavas que bombean |
| **Un solo desvío, dentro del tema y de una línea**: VI por I (op. 68/9, c. 3), la séptima de nota común (K. 545, c. 3), mi♮/la♮ (op. 124/16), re♮ (BWV 817) | P07, P08, P09, P22, N3 | el color va fuera del tema (en B o en la coda) o es de bordadura |
| **Cima reservada y ganada**: tarde, por terceras o por secuencia | P01, P05, P22, N1, N2 | la cima en el c. 2 y repetida; o en un adorno |
| **La repetición cambia una nota hacia la meta**, en el compás 2 del consecuente o en el bajo bajo la misma melodía | P05, P07, N1, N2, N3 | repetición literal de 4–6 c. o compás duplicado |
| **Cadencias graduadas**: la primera débil (V invertido, en la 3.ª, semicadencia), solo la última fuerte | N1, N2, N3, P05 | la misma llegada dos o tres veces |
| **La textura cambia por bloques, cada uno con una sola manera de acompañar**: bordón, escala, unísono | P15, P22, P09 | la misma figura toda la pieza (Laub: 24 c. de tresillo) |

**Lo que no es.** No es menos repetición ni más vocabulario armónico. Op. 68/18 repite literal y su armonía es de
tres acordes. Lo que no hay nunca en el maestro llano es **una capa de relleno**: una capa que se mueve sin ir a
ningún sitio, o que está quieta sin que la quietud sea un color (bordón, pedal con voz interior).

**Pares en que el menor es igual o mejor.**
- P22 y P18: Petzold es mejor tonada que el minueto de Bach, y en el fragmento, K. 2 (un niño de seis años) tiene
  peor voz interior que Burgmüller.
- P15: la «Pastorale» tiene mejor melodía que el «Schnitterliedchen».
- N3: la polonesa gana en parte por sucesos.

Estos pares no deberían usarse como verdad de fondo en ninguna dirección.

### 3. Contrafácticos (`sencillez-justa/contrafacticos/`)

- **Cada prueba es un fragmento real (O) y la misma pieza con un rasgo cambiado (X).** «Menorizar» quita el rasgo
  al maestro; «maestrizar» se lo pone al menor.
- **El cambio se aplica en todas las apariciones del pasaje y no crea ni rompe una repetición literal de la
  melodía.** Así se aplica la lección de `melodias-nota-a-nota.md` §7. Donde no se pudo, se dice en la tabla.
- **Las dos versiones pasan por la misma tubería**: `contrafacticos.py` → `.ly` en `\fixed` → `build.py` → texto a
  ciegas.
- **El kit**: transportado a otra tónica, con dos órdenes y un subagente nuevo por juicio. Cada juez solo ve las dos
  partituras y la pregunta «¿cuál es mejor música y por qué?» (`instrucciones-juez.md`). La clave está en
  `clave.b64`.

| Prueba | Rasgo | Cambio | Juez: elige la versión con el rasgo | Superficie A (O/X) | Capas (O/X) |
|---|---|---|---|---|---|
| E1-men | bajo como línea | K. 379, c. 1–6: bajo en décimas → fundamentales I–V–ii | **2/2** (conf. 4, 4) | 1,98 / **2,21** (al revés) | `mov_directo` 0,60/0,40; `imperfectas` 0,56/0,12; `estructura` 1,22/0,97 |
| E1-mae | bajo como línea | Blumenthal, c. 1–2: bajo que bombea → baja por grados bajo el si4 repetido | **2/2** (conf. 2, 2) | igual (3,62) | `estructura` 0,25/0,34; `bajo_por_grados` 0/0,14; `imperfectas` 0,45/0,32 (al revés) |
| E2-men | cima ganada | op. 68/1, c. 5–7: arranques re5 → fa5 → la5 invertidos | 1/2 (conf. 4 a favor, 3 en contra) | **4,37** / 3,23 | `cima_pos` 0,50/0,33 |
| E2-mae | cima ganada | Burgmüller op. 100/1: do6 de c. 2 bajado; subida sol5 → la5 → do6 en c. 5–7 | **2/2** (conf. 4, 4) | 2,13 / 0,49 (al revés) | `cima_pos` 0,12/0,75 |
| E3-men | cromatismo de línea | op. 124/16: mi♮, re♭ y la♮ → diatónicos (el bajo sigue por grados) | 2/2 (conf. 4, 3) | 0,39 / **0,63** (al revés) | `crom_por_pulso` 0,34/0,06 |
| E3-mae | cromatismo de línea | Petzold, c. 6: do♯ de paso en el bajo (sol–do♯–re) | **0/2** (conf. 3, 2; uno lo reconoce) | igual | — |
| E4-men | cadencias graduadas | op. 68/3, c. 8: V7 en 1.ª inversión → en estado fundamental | 2/2 (conf. 3, 2) | igual | — |
| E4-mae | cadencias graduadas | Blumenthal, c. 8: V → V6/5 (la final sigue fuerte) | 0/2 (conf. 3, 3) | igual | — |

**Lectura de cada prueba**
- **Bajo como línea: es causa.**
  - Los cuatro juicios lo explican con el bajo: «una línea con dirección, en décimas con el violín», «bajo de rejilla»,
    «seis de ocho compases sobre la misma pedal».
  - Con Blumenthal la confianza es baja, porque la receta crea octavas entre las voces extremas (c. 2) que los dos
    jueces señalan.
  - En las dos direcciones, el bajo que se mueve gana.
- **Cima ganada: causa probable, con una reserva.**
  - En Burgmüller gana la versión que reserva el do6, en los dos órdenes y con confianza 4.
  - En Schumann, un juez prefiere la secuencia que baja desde la cima («cada compás empieza donde acabó el anterior»).
    Esa versión también es una línea coherente: invertir una secuencia no la destruye.
  - El rasgo funciona como «no gastes la cima al principio», no como «sube siempre».
- **Cromatismo de línea: no es causa.**
  - Que el juez prefiera el Schumann cromático es su sesgo de siempre (más sucesos).
  - Que rechace el do♯ añadido a Petzold muestra que no premia «cromatismo de paso» en abstracto. Lo juzga por su
    efecto: «anticipa la llegada a la dominante», «no lleva a ninguna parte».
  - Lo que hace bueno el mi♮ de Schumann es el sitio, no la clase de nota.
- **Cadencias graduadas: probable, no probado.**
  - La dirección «menorizar» acierta aunque crea una rima nueva entre c. 8 y c. 24, que el sesgo de repetición
    favorecería. Los dos jueces nombran la jerarquía: «el c. 8 cadencia con más fuerza que el c. 24».
  - La dirección «maestrizar» quedó mal escrita: los dos jueces la rechazan por la conducción de voces, no por la
    cadencia. Hay que repetirla con un V6/5 bien conducido.

**Lo que dicen las medidas automáticas**
- **La superficie A no oye el bajo.** Da lo mismo en 4 contrafácticos. Donde cambia, va con el juez en uno (E2-men) y
  contra él en tres. En E2-mae prefiere el Burgmüller original porque la versión corregida rompe una secuencia
  transportada (`compas_transportado` 0,25 → 0): premia la repetición.
- **Las medidas de capas sí siguen al rasgo.** `mov_directo`, `bajo_por_grados`, `estructura` y `cima_pos` se mueven
  en la dirección del juez en las pruebas de bajo y de cima.
- `imperfectas` falla en E1-mae. Mi bajo descendente hace octavas con el canto: es el mismo defecto que vieron los jueces.

### 4. Medida en los tres grupos (`medir_grupos.py` → `datos/grupos.json`)

**Grupos**
- Maestro y menor: los 32 pares de `bueno-frente-a-simple`, con su fragmento y también solo sus 8 primeros compases.
  Así se esquiva la corrupción de Burgmüller, que empieza en la primera repetición.
- Maestro y pastiche LLM de acompañamiento: los 30 pares de `discriminador-armonia-capas`. La melodía es la del
  maestro, nota a nota.

**Pruebas de signos**

| Medida | Maestro > menor (fragmento) | (8 primeros c.) | Maestro > pastiche | ¿Banda? |
|---|---|---|---|---|
| `estructura`: cambios del bajo y del acorde por pulso | 21/32, p = 0,11 (0,80 · 0,62) | **21/29, p = 0,02** (0,72 · 0,51) | **8/29, p = 0,02** (0,90 · 1,16) | **sí**: menor < maestro < LLM |
| `superficie`: ataques por pulso | 20/32, p = 0,22 | 17/32, p = 0,86 | 12/30, p = 0,36 | no |
| `reparto`: estructura / superficie | 21/32, p = 0,11 | 19/31, p = 0,28 | 12/30, p = 0,36 | no |
| `imperfectas`: 3.ª y 6.ª canto–bajo por pulso | **22/31, p = 0,03** | **23/31, p = 0,01** | 14/27, p = 1,0 | maestro > menor |
| `cima_pos` | 15/32, p = 0,86 | 14/31 | (misma melodía) | no |
| `cima_compases` (veces que vuelve la cima) | 18/27, p = 0,12 | 8/15 | (misma melodía) | no |
| `crom_por_pulso` | 19/32, p = 0,38 | 17/26, p = 0,17 | **19/26, p = 0,03** | no: el maestro tiene más cromatismo que el LLM |
| `crom_paso` / `crom_bordadura` | 11/26 / 9/22 | 5/9 / 2/9 | 8/18 / 5/16 | no (pocos casos) |

**Lectura**
- **`estructura` es la primera medida que separa los tres grupos en banda**, con la misma escala para los dos
  negativos: la mediana del maestro cae entre la del menor y la del LLM.
  - Es casi la suma de dos rasgos ya conocidos: `mov_directo` y el vocabulario armónico contra el menor, y H1 de
    armonía y capas contra el LLM.
  - Lo nuevo es que es **una sola dimensión con dos lados**, como pedía la segunda revisión de la visión de conjunto.
  - Hay que validarla con obras que no se vieron y como distancia a la banda, no como «más es mejor».
- **`reparto` no separa.** La superficie del maestro no es más lenta que la del menor en promedio: la diferencia está
  en la estructura, no en su cociente. Las fichas lo decían en palabras más fuertes de lo que los datos sostienen.
- **`imperfectas` es el bajo en décimas, medido.** Separa al maestro del menor, pero se engaña con un bajo que va en
  octavas (E1-mae). Se puede componer contra ella.
- **La cima no se puede medir así.** En los pares reales, el maestro no pone la cima más tarde (15/32). La prueba E2
  muestra que importa cuando la cima se gasta *y se repite*; `cima_compases` va en esa dirección (0,67 frente a 0,79
  por cada 8 c.), pero no es significativa.

## Consecuencias

**Para el compositor**
- **Componer el bajo como segunda melodía, en el plan.** Es la conclusión con más datos detrás: la segunda revisión
  ya la sacaba, y aquí resiste el contrafáctico en los dos sentidos.
  - Por grados, en décimas o en contrario con el canto.
  - Con pedal *intercalado en medio* (el bajo compuesto: sol4 entre las notas del bajo), no pedal abajo y quieto.
- **Si la superficie es llana, la estructura se mueve; si la estructura está quieta (bordón, pedal), la textura lo
  justifica como color** y dura un bloque, no la pieza.
- **Un solo color, dentro del tema y en una línea.** Que sea de paso no basta: debe empujar hacia la meta de la frase.
- **No gastar la cima al principio ni repetirla.** Graduar las cadencias: la primera, débil.

**Para el evaluador v2**
- Añadir `estructura` como rasgo de banda: la distancia a la mediana del maestro, por los dos lados.
- Añadir `imperfectas` como rasgo contra el menor.
- Quitarle a A el papel de juez de la textura: no la ve.
- **El juez LLM ve el bajo cuando se le hace mirar.** Ante dos versiones que solo difieren en el bajo, lo juzga bien.
  Ante dos piezas distintas, los sucesos lo tapan. De ahí dos propuestas:
  - **una pregunta de capas obligatoria** antes del veredicto: el bajo como melodía, qué capa se mueve cuando la otra
    se sostiene, y de qué línea forma parte cada suceso;
  - los **ejemplos resueltos de los dos lados**, en `sencillez-justa/ejemplos-resueltos-v2.md`: Schubert D 899/1 frente
    al pastiche AC07; op. 124/16 frente a Kuhlau; op. 68/1 frente a «La candeur»; K. 379 frente a Laub.
- **Apartadas como prueba** por usarse en los ejemplos:
  - Schubert D 899/1 y AC07;
  - Schumann op. 124/16 y Kuhlau op. 20/1, II (P07);
  - Schumann op. 68/1 y Burgmüller op. 100/1 (P01);
  - Mozart K. 379, tema, y Laub op. 7 (P05).

**Para el corpus**
- Rehacer los fragmentos de Burgmüller y repetir lo que dependa de ellos: P15, y en parte P01, P09 y P18.
  - En las 18 fuentes del op. 100, el `\repeat` está solo en la voz de la m. d.
  - El subagente 1 marca más fuentes que revisar: Haydn Hob. XVI:27 y 28, `kuhlau-op20-1-1`, `mendelssohn-op19-5`,
    `muller-siciliano`, Chopin op. 28/9 y 24, `grieg-op46-4-pf` y `bach-bwv1017`.
- El envoltorio de K. 379, tema, se reparó durante este estudio (23:35) y ahora da compases de 4 negras en un 2/4. El
  contrafáctico E1-men se hizo con las notas de antes, fijadas en `contrafacticos.py` (`K379_C1_8`).

## Límites

- 8 contrafácticos y 16 juicios, uno por subagente: cada celda tiene 2 juicios. Lo que sostiene la conclusión es que el
  bajo gane en los dos sentidos y en los dos órdenes (4/4), no la significación.
- Los contrafácticos los escribí yo, con un objetivo, y dos salieron con defectos de conducción (E1-mae, E4-mae).
  Haría falta que un tercero escribiera las versiones.
- El juez reconoce a Petzold (E3-mae, uno de dos). Los demás dicen no reconocer nada.
- Las medidas de grupo usan 32 + 30 pares y no se corrigen por comparaciones múltiples. Si se corrige por las
  9 medidas, `estructura` e `imperfectas` quedan en el límite (Holm, p ≈ 0,1–0,2).
- El grupo pastiche de armonía y capas solo cambia el acompañamiento: la cima y la melodía no se pueden comparar con él.

## Reproducir

```powershell
python -I docs/investigacion/sencillez-justa/textos.py <id> ...                  # textos de lectura
python -I docs/investigacion/sencillez-justa/contrafacticos.py generar           # .ly O y X
python build.py docs/investigacion/sencillez-justa/contrafacticos/<E>/<E>-O.ly   # (y -X), uno a uno
python -I docs/investigacion/sencillez-justa/contrafacticos.py kit               # kits a ciegas
#   un subagente por juicio: contrafacticos/instrucciones-juez.md → contrafacticos/respuestas/
python -I docs/investigacion/sencillez-justa/contrafacticos.py revelar           # → datos/contrafacticos-juez.json
python -I docs/investigacion/sencillez-justa/contrafacticos.py medir             # superficie y capas
python -I docs/investigacion/sencillez-justa/medir_grupos.py                     # → datos/grupos.json
```
