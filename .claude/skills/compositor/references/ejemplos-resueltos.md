# Ejemplos resueltos de los dos lados (para el crítico y el compositor)

Cuándo leerlo: el crítico de F9, **antes** de leer la obra; el compositor, en F5, F6 y F7, al escoger candidatos
y particellas. N3 es un par nuestro del lado del menor por exceso de repetición.

Por qué: con la pregunta «¿cuál es mejor música?», el juez LLM premia al pastiche (0 de 24 en «sin alma»). Lo
que funciona es la pregunta de **autenticidad** («¿esto lo escribió un maestro?») con **ejemplos resueltos**:
6 de 8 juicios aciertan, frente a 4 de 7 sin ellos (`docs/calibracion-discriminacion/resultados.md` §8–§10). Los
ejemplos tienen que cubrir **los dos lados**. Si solo enseñan a desconfiar del que varía todo, el juez acaba
premiando al que repite de más.

**Son pistas, no reglas.** Cada rasgo vale en su par. Lo que se repite entre pares va en la tabla del final.

## Obras excluidas (no se citan aquí ni se usan como ejemplo)

`herramientas/evaluador.py` y J2 se validan con una **prueba apartada**
(`docs/investigacion/evaluador-banda/datos/particion.json`): 49 maestros, 20 piezas LLM y 14 menores. Para que el
crítico no conozca la prueba, ningún ejemplo de este fichero sale de ella.
- **Compositores enteros**: E. Grieg, F. Behr, F. Kuhlau, F. Laub, I. Pleyel, J. Brahms, J. L. Dussek,
  L. van Beethoven, O. Rieding.
- **Obras sueltas**:
  - Burgmüller op. 100 n.º 1;
  - Mozart K. 379 (tema);
  - Schubert D 899 n.º 1;
  - Schumann op. 124 n.º 16 y op. 68 n.º 1.
- **Pastiches de la prueba**:
  - AC07, AC14, AC17, AC20, AC23, AC24 y AC25;
  - PI01, PI04, PS06, PS10, PS11, PS12, PS15, PS19, PS21 y PS25;
  - PV02, PV04 y PV06.
- Por eso **no se usa** `docs/investigacion/sencillez-justa/ejemplos-resueltos-v2.md` (SJ1–SJ4) como ejemplo del
  crítico: sus pares están en la prueba. J2 sí lo usa, porque no se mide sobre nuestros candidatos.

Si se añade un ejemplo, compruébalo antes contra `particion.json`.

**Apartadas por ser ejemplo.** El **Scherzo del reloj** (v1, v2, v3 y las particellas a, b y c de
`docs/investigacion/metodo-2-1/particellas/`) es el par N3 de este fichero. Ya no sirve para ninguna prueba futura
del evaluador, de J2 ni del crítico: el crítico lo conoce por este ejemplo. Si alguna vez hay que volver a juzgarlo,
con un crítico que no lea este fichero.

## I. El maestro frente al compositor menor (el maestro es más llano en la superficie)

### N1 · Schumann, «Trällerliedchen» op. 68 n.º 3, frente a Blumenthal, «Les deux anges»

`docs/investigacion/sencillez-justa/fichas/N1-schumann-op68-3.md`.

- **El bajo es una línea, aunque parezca quieto.** Schumann: do4 si3 la3 si3 | do4 re4 mi4, en 10.as con el canto,
  y dentro un sol4 que se queda (un bajo compuesto). Blumenthal bombea sol2–sol3 en octavas en 12 de 16 compases.
- **Cadencias graduadas.** En el c. 8, Schumann pone el V7 en primera inversión. Solo el c. 24 lo pone en estado
  fundamental: la llegada fuerte se guarda.
- **Contraste sin catálogo.** B lleva el tema una 4.ª abajo y cambia de mano. El último consecuente sube un grado
  la cima (mi5 en el c. 14, la5 en el c. 22): una sola nota cambiada en el sitio conocido.
- **El menor copia.** Blumenthal copia los c. 5–8 en los c. 13–16.
- **La trampa.** La voz de contralto de Blumenthal, fa–mi–mi♭–re, es buena. Una línea buena no salva un bajo que
  no va a ningún sitio.

### N2 · Mozart, Sonata K. 331, I, tema, frente a Czerny, op. 840 n.º 2

`docs/investigacion/sencillez-justa/fichas/N2-mozart-k331-tema.md`.

- **Bajo en 10.as, al ritmo del canto**, con un mi4 pedal por dentro. Czerny pone un Alberti en estado
  fundamental.
- **Un cambio colocado.** En el c. 7, una escala la4–re5 con *sf* sobre ii6 sustituye a la repetición del c. 3. Es
  el único sitio en que la repetición cambia. Czerny duplica un compás (el c. 6 es el c. 5).
- **El registro se guarda.** El tema vive dentro de una 5.ª (la4–mi5) y el la5 solo llega en el c. 10. Czerny
  gasta su cima, la6, en el c. 7.
- **Un solo cromatismo, con función**: el re♯4 del c. 12, que lleva a V. Los de Czerny son bordaduras
  decorativas.
- **Cadencias graduadas.** El c. 16 es débil y lo sigue una extensión en *f*.

### P08 · Mozart, Sonata K. 545, II, frente a Clementi, Sonatina op. 36 n.º 1, II (par ambiguo)

`docs/investigacion/sencillez-justa/fichas/P08-mozart-k545-2.md`.

- Mozart pone un pedal de sol3 con la armonía cambiando por pulso, y una vii°7 por nota común (c. 3).
- En la variación (c. 9–14), **el bajo es idéntico** al de los c. 1–6 mientras la melodía se adorna.
- El bajo sube si2–do3–re3 contra una melodía que baja: el contrario está en el sitio de la llegada, no en todo el
  período.
- **Aviso**: Clementi es bueno. Este par enseña a no dar por malo lo sencillo y bien hecho. Si la confianza no
  pasa de 3, di «no sé».
- **Cómo casa con N3**: en la variación de Mozart, la capa que cambia es la superficie de la melodía, sobre el
  mismo bajo. Mantener el bajo no es el defecto; el defecto es volver con todas las capas iguales una y otra vez.

### N3 · Scherzo del reloj v2 frente a su particella c (nuestros: repetición anidada frente a un mapa con capas que cambian)

`obras/2026-12-15-scherzo-del-reloj/scherzo-del-reloj.ly` (la v2) y
`docs/investigacion/metodo-2-1/particellas/particella-c.ly`; estudio en `docs/investigacion/metodo-2-1.md` §1–§6.
Las dos usan **el mismo material**: el tema, el episodio, el trío y la coda. Lo único que cambia es el mapa: qué
vuelve, cuánto mide cada bloque y qué capa cambia en cada vuelta. La c sigue el mapa del andamio de la obra (no se
detalla aquí: su compositor está en la prueba apartada). J2 eligió la c en los dos órdenes (confianza 3 y 4), sin
reconocimiento, y el evaluador también (familia «forma»: −1,02, del lado del menor, frente a +0,69, en banda).

- **La v2 repite a la vez y sin mover nada debajo.** El tema de 16 compases suena cuatro veces (c. 1, 17, 57 y
  113) en el violonchelo, con el mismo bajo de una nota por compás y la misma textura desnuda. Solo cambia la
  cadencia de los c. 30–31. El consecuente ya repite el antecedente durante 5 compases, y la sección entera se
  repite enseguida: la misma unidad de 4 compases, idéntica en todas las capas, suena **4 veces en 32 compases**
  (techo de los maestros, 2). Los seis jueces dijeron lo mismo: «cuatro arranques idénticos sobre el mismo bajo».
- **La c reconoce el tema y cambia una capa en cada vuelta.** El consecuente lo canta el piano una 8.ª arriba
  mientras el violonchelo hace una línea de tenor (c. 9). La repetición inmediata de la sección se sustituye por una
  continuación de 10 compases que modula a la dominante. En A3 canta el piano. En A′, un bajo nuevo baja por grados
  en contrario bajo la misma melodía (Sol–Fa♯–Mi–Re–Do–Si–La–Re, c. 101), y la armonía cambia con él. Regresos con
  alguna capa cambiada: 1,00 en la c, 0,33 en la v2. Densidad: 1 en la c.
- **Bloques que no miden 8.** En la v2, las once unidades son múltiplos de 8 (16, 16, 8, 8, 8, 16…), y el crítico
  contó «19 frases de 8 compases». La c alarga B2 a 11 compases («el reloj atascado»), acorta la retransición a 6,
  comprime la reexposición a 8 + 5 y da 22 a la coda.
- **La trampa, por los dos lados.**
  - La v2 no es «repetición de maestro» por repetir el bloque. El maestro repite el bloque dentro del tema y una
    vez seguida, no cuatro, y en cada regreso cambia algo debajo.
  - La c no es el pastiche por cambiar capas. La melodía vuelve igual; la armonía de A′ cambia una vez, porque
    cambia el bajo, no en cada vuelta.
  - **La c sigue siendo del menor en la superficie**: todo en negras, un solo ritmo en el bajo, un acorde por
    compás (2,88 ritmos de bajo por 16 compases y 0,74 de compases con cambio de armonía; los suelos son 3,5 y 0,80).
    Un buen mapa no da un buen vocabulario. La v3, hecha sobre la c, sacó 3,0 del crítico por eso.

## II. El maestro frente al pastiche de LLM (el pastiche se mueve en todas las capas)

### Cinco pares de melodía (`docs/calibracion-discriminacion/exp3/ejemplos-resueltos.md`)

Cada imitación tiene la misma forma y armonía que el original. Son Q94, Q85, Q70, Q12 y Q60, de Schumann op. 68
n.º 6, K. 331 (Menuetto), Mendelssohn op. 85 n.º 1, Händel HWV 370 y Chaikovski op. 37a n.º 1.

Lo que enseñan:
- **El pastiche salta a la nota expresiva** (una 6.ª arriba, en el tiempo, a nota larga) y la rellena bajando por
  grados. Hace un arco pequeño por compás.
- **El maestro sube por grados o por cromatismo** hasta la cima. Sus saltos van hacia abajo o son de 8.ª.
- **El maestro se atreve a repetir** un compás tal cual (Q70, c. 6 = c. 7 sobre el pedal). El pastiche cambia de
  figura en cada compás.
- **El maestro deja a veces el clímax a la armonía** (Q60: la célula de dos notas sigue en el registro medio
  mientras la armonía se va lejos). El pastiche lo corona con la nota más aguda.

### Capas (`docs/investigacion/discriminador-armonia-capas.md` §5)

- **Schubert D 899 n.º 3 (frente a AC29).** El c. 5 repite el c. 1 con el mismo bajo, fa♯2. El pastiche, con la
  misma melodía, rearmoniza.
- **Haydn op. 76 n.º 3, II (frente a AC27).** Los c. 5–8 son los c. 1–4. La repetición del bloque entero es el
  tema; el pastiche varía el acompañamiento en la vuelta.
- **Mozart K. 545, II (frente a AC03).** El c. 4 repite el c. 2 con el mismo Alberti, y un pedal de sol bajo
  do/sol. El pastiche pone un bajo nuevo a cada acorde.
- **Schumann op. 68 n.º 16 (frente a AC21).** Textura compacta: el acompañamiento, a menos de una 10.ª del bajo.
  El pastiche separa un bajo profundo de un relleno agudo.
- **Chaikovski op. 59 (frente a AC26).** Un pedal de sol. El pastiche camina por las inversiones.

### Melodía (`docs/investigacion/teoria-melodia.md` §3.3)

- **Schubert D 935 n.º 2 (frente a PS13).** La línea va por grados, la♭4–si♭4–do5. El salto do5→mi♭4→do5
  vuelve al centro.
- **Mozart K. 421, II (frente a PS03).** Una caída de 8.ª (la4→la3) y do5 repetido tres veces: la nota repetida
  es estructura, no relleno.

## III. Lo que se repite en los dos lados

| | Compositor menor | Maestro | Pastiche de LLM |
|---|---|---|---|
| Bajo | clavado: I–IV–V en fundamental, octavas que bombean | una línea con meta; repite cuando la melodía repite; pedales con medida | camina: un bajo nuevo a cada acorde, inversiones, saltos |
| Repetición | copia un bloque entero sin cambio, o repite por relleno; repetición anidada (la misma unidad 3–4 veces en 32 compases); el regreso con el mismo bajo y la misma textura | dentro del tema, repite el bloque y cambia **una** cosa en el sitio conocido; en cada regreso, la melodía se reconoce y cambia debajo al menos una capa, el bajo primero | varía cada compás; rearmoniza cada vuelta; la melodía ya no se reconoce |
| Forma | bloques cuadrados, todos múltiplos de 8 | unidades de 5, 6, 11 o 13 compases en las costuras y los regresos; atascos, compresiones | un recurso nuevo por bloque (catálogo) |
| Superficie | un ritmo en el bajo, un acorde por compás, nada más rápido que el pulso | la célula vuelve, con un vocabulario rico dentro de su banda (en lo rápido, los suelos de `sup.suelos-rapido`) | una figura nueva cada compás |
| Cima | la gasta pronto | la guarda o la toca de paso; la gana por grados o la deja a la armonía | la corona con todo a la vez: aguda, larga, en el tiempo, *ff* |
| Salto | pocos, de relleno | amplio (5.ª–8.ª), a contratiempo, a nota corta, de vuelta al centro | de 3.ª o 4.ª en el tiempo a nota larga, hacia fuera, rellenado |
| Cromatismo | decorativo, bordaduras | uno, que lleva a algo (a V, a la cima) | catálogo: un color nuevo por frase |
| Textura | Alberti o bombeo en fundamental | compacta; una capa se mueve cuando otra se queda | separada; todas las capas se mueven a la vez |

**Las tres preguntas que deciden.**
1. ¿Lo que vuelve **insiste** (vuelve igual, con un cambio colocado) o **rellena** (la misma figura de estudio, o
   una variación en cada compás)?
2. Cuando el bajo se queda, ¿qué capa se mueve? Si ninguna, es el menor. Si se mueven todas, es el pastiche.
3. Cuando el bloque vuelve, ¿qué cambia debajo de la melodía? Si nada, vuelta tras vuelta, es el menor (N3). Si
   cambia todo, también la melodía, es el pastiche.
