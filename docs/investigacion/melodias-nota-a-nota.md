# Melodías, nota a nota: por qué cada nota está donde está

Encargo del 14-12-2026. Hasta ahora la melodía se ha medido con estadísticas
(`memorabilidad-temas.md`, `discriminador-superficie.md`) o en el nivel de la forma (`lecturas/gramatica.md`).
Aquí se hace una **lectura atenta**, nota a nota, como se lee un poema verso a verso. Se leen
28 melodías célebres de dominio público, de Bach a Satie, y después, con el mismo método, los
temas de 5 obras nuestras. La pregunta es qué separa una melodía real de la melodía «de manual» que
escribe y premia un LLM: un arco por compás, saltar a la nota expresiva y rellenar, cambiar de figura
cada compás y coronar con la nota más aguda.

## Resumen

1. **Lo expresivo es la duración, no la altura.** La nota que importa es la que se queda mientras la
   armonía cambia debajo. Ocurre en 9 de las 16 lentas:
   - el fa♯5 de 5½ tiempos del Air;
   - el si4 de «Cara sposa»;
   - el si♭4 ×5 del Impromptu en sol♭;
   - el fa5 de «Träumerei»;
   - el fa♯4 de 12 tiempos de Satie.

   En lo rápido, la misma idea se hace con la nota repetida: el re5 ×9 del «Hallelujah», el re5 del
   *Brindisi* y el la4 del Toreador. El manual pone la expresión en el salto a la nota aguda.
2. **La primera frase gira alrededor de una nota, en un ámbito estrecho.** El ámbito se abre después,
   entre frases. Ejemplos:
   - K. 331: 7 semitonos en 8 compases;
   - la Oda: una 5.ª en 15 de sus 16 compases;
   - el Impromptu: una 6.ª en 8 compases;
   - el «Hallelujah»: 9 semitonos.

   El manual hace un arco por compás y usa todo el registro desde el principio.
3. **Se repite casi todo, y una nota cambiada en el sitio conocido decide el destino.** El patrón
   «repetir y cambiar una nota en el sitio conocido» aparece en 24 de las 28. Ejemplos:
   - el Largo de Dvořák tiene 7 compases distintos de 12, y en el c. 11 invierte fa–mi♭–re♭ en
     re♭–mi♭–fa;
   - la Oda, 12 de 16 compases sobre el primer grupo;
   - el *Danubio*, fa♯5/sol5/sol5/fa♯5 en la misma nota de cada unidad.
4. **La cima no corona.** En al menos 19 de las 28 la nota más aguda se toca de paso o en un tiempo débil, se
   repite o se guarda para otra sección. Las excepciones son el himno de Haydn y, en parte,
   Schubert y Grieg.
5. **El salto es escaso y tiene una función.** Hay uno por frase. Es un cambio de voz en una melodía
   compuesta, va a la nota larga o cae al grave al final de la unidad. El relleno se aplaza, va en
   la otra voz o no llega (Verdi).
6. **El arpegio no es pecado en sí; lo es arpegiar en cada compás el acorde que ya suena.** En las
   melodías célebres el arpegio aparece una vez, con un oficio:
   - es el nombre del tema («Träumerei», la *Sicilienne*, el *Danubio*);
   - baja para rellenar un salto o deletrear una disonancia (Händel, la 7.ª disminuida hasta re♯4);
   - va en la cadencia (Vivaldi, K. 545);
   - va escondido en la reducción, una nota por compás (Alla turca).

   Esto matiza el estudio de superficie.
7. **Lo vivo se sostiene con pocas alturas.** Cinco de los siete temas rápidos usan 6–10 alturas, y
   sus nuevas alturas están racionadas. Se apoyan en una célula rítmica fija y en la nota repetida
   como pulso.
8. **El esqueleto «de manual» no es el problema.** La reducción es de libro en muchas: el 3̂–2̂ ∥
   3̂–2̂–1̂ de Schubert y de Dvořák, el círculo de quintas de Chopin, la escala de 5̂ a 1̂ de «Cara sposa»
   y de Mendelssohn. Lo célebre son **3 o 4 notas colocadas por frase**, y cuánto se repite lo demás.
9. **Nuestros temas tienen nombre en la célula y relleno entre células.** La célula se aplica a cada
   acorde, y los compases de en medio, escalas o arpegios, nunca vuelven igual. «En vela» es la
   excepción: tiene dos de las notas decisivas típicas, la nota que se queda y cambia de función, y
   la nota cambiada en el sitio que la repetición ha preparado. Es la que el usuario valoró con un 4.
10. **Validación (§7): las «3 o 4 notas colocadas» no superan la prueba; la repetición, sí.** Con tres
    jueces independientes y a ciegas (D+E, superficie y memoria), cambiar la nota decisiva por la
    «correcta» se nota menos que cambiar una nota de control (16/24 frente a 21/24). La memoria,
    además, la corrige hacia la de manual. Lo que los jueces defienden es la red de repeticiones del
    tema.

## Método

- **Reparto.** 28 melodías en cuatro tandas, cada una de un subagente analista:
  - A: lentas y vocales;
  - B: clasicismo;
  - C: romanticismo lírico;
  - D: rápidas, danzas y ópera.

  Una quinta tanda (E) lee nuestros temas. Las partes se comprobaron en disco y se montaron aquí. La
  síntesis (§1, §3, §4 y §5) es del coordinador.
- **Melodía.** Los `.ly` de `repertorio/temas/`, solo la melodía y sin adornos, con su ficha en
  `temas.toml`. Si no hay, la voz principal del corpus.
- **Armonía.** La textura del corpus, con `herramientas/partitura_texto.py`, cuando existe.
  - Si no existe, se toma de memoria y va marcada «(armonía de memoria)» o «(?)»: Schubert, *Ave
    Maria*; Brahms, *Wiegenlied*; la Oda; Bizet; Strauss; Verdi; el «Hallelujah»; la *Marcha
    militar*, y algún pasaje de Satie y de Schubert, D 899/3.
  - Gounod usa el Preludio I de Bach, que es su acompañamiento literal.
- **Alturas.** En español con octava, do4 = do central.
  - Algunas melodías de `temas/` están transportadas de octava, y en la tanda D se citan como están en
    el `.ly`: Vivaldi y Schubert, una 8.ª abajo; Verdi, una arriba; Grieg, dos arriba.
  - Se citan solo las notas analizadas.
- **Por melodía**, seis apartados:
  1. tabla nota a nota: función, posición métrica, qué espera el oído y si cumple, aplaza o
     sorprende;
  2. contrafácticos y notas decisivas;
  3. línea interior;
  4. ritmo;
  5. repetición;
  6. «nombre».

**Una advertencia sobre el método.** Los contrafácticos se imaginan, no se oyen. Conocemos estas
melodías, así que es fácil encontrar razones para la nota que ya está escrita: es el sesgo del
análisis a posteriori. Las «notas decisivas» son hipótesis. §7 las pone a prueba con tres jueces
independientes a ciegas, y **no se sostienen tal como están**: los jueces ven la coherencia de las
repeticiones, no la nota suelta.

## Índice

- §1. Las 28 melodías célebres: tandas A, B, C y D, cada una con sus patrones
- §2. Contraste: nuestros temas, nota a nota (tanda E)
- §3. Patrones transversales
- §4. Las notas decisivas: una tipología
- §5. Ejercicio: tres temas nuestros reescritos como lo haría un maestro
- §6. Preguntas abiertas
- §7. Validación: contrafácticos de una sola nota, con evaluadores independientes

| Tanda | Melodías |
|---|---|
| A, lentas y vocales | Bach, Air · Händel, «Cara sposa» · Schubert, *Ave Maria* · Gounod, *Ave Maria* · Haydn, «Gott erhalte» · Brahms, *Wiegenlied* · Dvořák, Largo de la 9.ª |
| B, clasicismo | Mozart, K. 331 (Tema), K. 525, K. 545 y *Alla turca* · Beethoven, Oda, *Para Elisa* y Patética (Adagio) |
| C, romanticismo lírico | Schumann, «Träumerei» · Chopin, op. 9/2 · Mendelssohn, op. 19/6 · Schubert, D 899/3 · Brahms, op. 39/15 · Fauré, *Sicilienne* · Satie, *Gymnopédie* 1 |
| D, rápidas, danzas y ópera | Vivaldi, *Primavera* I · Bizet, Toreador · Strauss, *Danubio azul* · Verdi, *Brindisi* · Händel, «Hallelujah» · Grieg, «Rey de la montaña» · Schubert, *Marcha militar* |
| E, nuestras | Rondó brillante · Tarantela · Humoresque · Csárdás (e7684ac) · «En vela» |

Faltan por no estar en el repertorio: el Largo de Händel, el *Ständchen* de Schubert, *Le Cygne*,
la *Humoresque* de Dvořák y la «Mañana» de Grieg. En su lugar se leen piezas del mismo carácter:
«Cara sposa», el Impromptu D 899/3, la *Sicilienne* y la Gondellied.

---

# §1. Las 28 melodías célebres

## Tanda A: lentas y vocales

Siete melodías leídas nota a nota. Alturas con octava (do4 = do central). Duraciones: r = redonda,
b = blanca, n = negra, c = corchea, s = semicorchea, f = fusa; «·» = puntillo, «··» = doble puntillo,
«~» = ligadura. «t.» = tiempo del compás, contado en negras (t. 2½ = la segunda corchea del t. 2).
Los compases son los del `.ly` de `repertorio/temas/` salvo que se diga otra cosa.

Fuentes de la armonía: Bach, Händel, Haydn y Dvořák, de la textura del corpus
(`partitura_texto.py` sobre `repertorio/corpus/`); Gounod, del Preludio I de Bach (seguro: es el
acompañamiento literal); Schubert y Brahms, **de memoria**, marcada así y con su duda.

«Qué espera el oído» combina dos cosas: la implicación del intervalo anterior (tras un paso, otro en
la misma dirección; tras un salto, vuelta y paso más corto) y la armonía (la 7.ª baja, la sensible
sube, la disonancia del tiempo fuerte resuelve por grado). «Hace»: **cumple**, **aplaza** (lo
esperado llega, pero tarde o por un rodeo) o **sorprende**.

### A1. Bach, Air BWV 1068

Re mayor, 4/4. c. 1–4 (y la cadencia de c. 5–6), violín 1. La armonía, del corpus: el continuo baja
por grados en corcheas con saltos de octava (re–do♯–si–la | sol–sol♯–la–sol | fa♯–mi–re♯–si | mi–re–do♯–la).

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | fa♯5 | 1–1 | r~c (5 t. y ½) | I → I/do♯ → vi → vi⁷/la → IVmaj7 (c. 2) | del acorde; el bajo la vuelve 7.ª mayor sobre sol | que la melodía se mueva al t. 2 o 3 | **aplaza**: cinco tiempos quieta; la tensión la pone el bajo |
| 2 | si5 | 2–1½ | s | IV (sol) | del acorde; salto de 4.ª ↑; **la cima de la parte** | que la 7.ª fa♯ baje a mi | **sorprende**: salta hacia arriba |
| 3 | sol5 | 2–1¾ | s | IV | del acorde (arpegio ↓) | vuelta tras el salto | cumple (por 3.ª) |
| 4 | mi5 | 2–2 | s | V⁷/V (mi⁷/sol♯) | del acorde | | cumple: es la resolución del fa♯, un tiempo tarde |
| 5 | re5 | 2–2¼ | s | V⁷/V | 7.ª del acorde | | cumple |
| 6 | do♯5 | 2–2½ | s | V⁷/V | bordadura inferior | | cumple |
| 7 | re5 | 2–2¾ | s | V⁷/V | 7.ª, vuelta | que baje a do♯ | cumple (en la nota siguiente) |
| 8 | do♯5 | 2–3 | n (trino) | V (la) | 3.ª; resuelve la 7.ª | | cumple |
| 9 | la4 | 2–4 | n | V⁴₂ (la⁷/sol) | fundamental; salto de 3.ª M ↓ | que siga a re5 o fa♯5 (I⁶) | cumple |
| 10 | la5 | 3–1 | b~s (2 t. y ¼) | esperado I⁶; llega fa♯ø⁷ (la viola retiene mi y baja a re♯) | del acorde; salto de 8.ª | re5 o do♯5, por grado | **sorprende** por el registro; la nota cabría en I⁶: la torsión la pone la viola |
| 11 | fa♯5 | 3–3¼ | s | V⁷ de mi (si⁷/re♯) | 5.ª | tras la nota larga, caída | cumple |
| 12 | do5 | 3–3½ | s | si⁷/re♯ | 9.ª menor, de paso cromático; tritono ↓ | do♯ o re♯ (arpegio) | **sorprende**: el semitono do–si es el suspiro del compás |
| 13 | si4 | 3–3¾ | s | si⁷ | fundamental | | cumple |
| 14 | mi5 | 3–4 | s | si⁷ (bajo si) | apoyatura de re♯; 4.ª ↑ | vuelta hacia arriba | cumple |
| 15 | re♯5 | 3–4¼ | s | si⁷ | 3.ª (sensible de mi) | | cumple |
| 16 | la5 | 3–4½ | s | si⁷ | 7.ª; tritono ↑ | continuar por grado | **sorprende**, pero reconstruye: vuelve a la nota larga del t. 1 |
| 17 | sol5 | 3–4¾ | s | si⁷ → i | anticipación de i (mi menor) | que la 7.ª la baje a sol | cumple, antes de tiempo |
| 18 | sol5 | 4–1 | b~ | i (mi menor) | 3.ª; en esta fuente se reataca, en otras ediciones va ligada | | cumple |

El c. 4 es el c. 3 un grado abajo (sol5 tenida, mi–si–la, re–do♯, sol–fa♯ sobre mi menor–la⁷–re).
La secuencia es tonal: el tritono fa♯→do de c. 3 pasa a ser una 4.ª justa, mi→si, en c. 4. Los
c. 5–6 cadencian en la mayor (aparece el sol♯ en la semicorchea de c. 5, t. 2½) con dos notas
repetidas seguidas: re5 re5 y mi5 mi5 en c. 5; si4 si4 en c. 6.

**Contrafáctico.**
- *c. 1.* Lo correcto: empezar a cantar ya (fa♯5 negra, sol, la, si…, una nota por tiempo). Se
  perdería lo esencial: una nota que no se mueve y se vuelve disonante sola, porque el bajo baja
  debajo de ella. La melodía no «hace» la tensión: la recibe.
- *c. 2, t. 1½.* Lo correcto: resolver la 7.ª fa♯5 en mi5 enseguida. Bach intercala si5–sol5 y
  resuelve un tiempo tarde. La nota más aguda de la parte es una semicorchea de paso, no una corona.
- *c. 2→3.* Lo correcto: la4 → re5 (I⁶, por grado). Bach salta a la5. Cada compás empieza arriba,
  con una nota larga, y cae.
- *c. 3, t. 3½.* Lo correcto: arpegiar si⁷ (la–fa♯–re♯–si). Bach escribe do♮: la 9.ª menor, que
  convierte el arpegio en un suspiro de semitono.
- *c. 4.* Lo correcto: un compás nuevo. Bach repite el c. 3 un grado abajo.

**Notas decisivas.**
- **fa♯5 de c. 1**: sin sus cinco tiempos no hay Air; es la identidad tímbrica y temporal del tema.
- **si5 de c. 2**: el salto que sale de la quietud; con mi5 directo, el tema sería un coral.
- **la5 de c. 3**: la octava que convierte la secuencia en una escalera que baja desde arriba,
  compás a compás.

**La línea interior.** Las notas largas de cada compás forman la línea de fondo: fa♯5 (c. 1) –
la5 (c. 3) – sol5 (c. 4) – fa♯5 (c. 5) – y, en la mayor, mi5–re5–do♯5–si4–la4 (c. 5–6).
En c. 3–4 la semicorchea es una **melodía compuesta de tres voces**, que bajan en paralelo por grado:
- arriba, la5 → (la5–sol5) | sol5 → (sol5–fa♯5);
- en medio, mi5–re♯5 | re5–do♯5;
- abajo, do5–si4 | si4–la4.

El bajo también baja por grados: la melodía es un racimo de líneas descendentes sobre un bajo que camina.

**El ritmo como gesto.** Larga en el tiempo fuerte (2 a 5 tiempos), y luego un remolino de
semicorcheas que cae hasta la siguiente larga. La relación es de 8 a 1: quietud y vuelo, nunca un
valor intermedio que dure. No respira con silencios (el violín 1 no tiene ninguno en la 1.ª parte):
respira con las notas largas, y cada una es un comienzo.

**La repetición.** c. 4 = c. 3 un grado abajo, nota por nota. La 1.ª parte entera (6 compases) se
repite con la barra de repetición; los c. 6 y 7 de la fuente son la 1.ª y 2.ª casilla, idénticas en
el violín 1. Las notas repetidas se concentran en la cadencia (c. 5–6).

**El «nombre».** Una nota tenida que dura más de un compás y se derrumba en semicorcheas hacia un
la grave, para volver a empezar una octava arriba. Basta con fa♯5 tenida y la caída si–sol–mi–re.

### A2. Händel, «Cara sposa» (Rinaldo)

Mi menor, 3/4, Largo. Compases de `repertorio/corpus/handel-cara-sposa.ly`; la voz entra en c. 12, t. 2.
Hasta c. 23 **no hay bajo**: los «Bassi» callan y la viola hace de *bassetto*. El primer bajo real
llega en c. 24, en la semicadencia. Armonía de las cuerdas (corpus).

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | si4 | 12–2 | b~b~c (4 t. y ½) | V → i → ii°⁶ → i⁶₄ → V (las cuerdas cadencian debajo) | nota común (5.ª de i, fundamental de V) | que «Ca-» se mueva en c. 13 | **aplaza**: la voz sostiene una cadencia entera |
| 2 | la4 | 13–3½ | c | V⁷ | 7.ª de paso | bajar | cumple |
| 3 | sol4 | 14–1 | c | i | 3.ª | | cumple |
| 4 | fa♯4 | 14–1½ | c | i | de paso | | cumple |
| 5 | mi4 | 14–2 | b | i → VI (la viola baja mi–re–do–si) | fundamental | reposo | cumple: 5̂-4̂-3̂-2̂-1̂ en escala, «de manual» en las alturas |
| 6 | do5 | 15–1 | n | iv (la menor) | 3.ª; **salto de 6.ª menor ↑** | reposo o salto moderado | **sorprende**: el intervalo del lamento |
| 7 | la4 | 15–2 | n | ii ø⁶₅ (fa♯–la–do sobre la) | del acorde; 3.ª ↓ | vuelta por grado (si4) | cumple a medias: vuelve, pero por salto |
| 8 | fa♯4 | 15–3 | n | ii ø⁶₅ | del acorde; 3.ª ↓ | ahora sí, un grado | **aplaza**: sigue arpegiando |
| 9 | re♯4 | 16–1 | b | V⁴₂ (si⁷/la) | sensible; cierra el arpegio do–la–fa♯–re♯ = **7.ª disminuida** | | **sorprende**: la cuarta nota del arpegio, larga y grave |
| 10 | mi4 | 16–3 | n | i⁶ | fundamental | que la sensible suba | cumple |
| — | (silencio) | 17–1 | n | | respiración | | |
| 11 | la4 | 17–2 | n· | V⁷ (si⁷/re♯) | 7.ª; 4.ª ↑ sobre el silencio | | cumple |
| 12 | la4 | 17–3½ | c | V⁷ | 7.ª repetida | que la 7.ª baje | **aplaza** |
| 13 | la4 | 18–1 | n | i (bajo mi) | **retardo 4–3**, preparado por la 7.ª | | aplaza: tercera vez la misma nota |
| 14 | sol4 | 18–2 | c | i | resolución del retardo | | cumple |
| 15 | fa♯4 | 18–2½ | c | i | bordadura inferior | | cumple |
| 16 | sol4 | 18–3 | n | i / VI | 3.ª | | cumple |
| — | (silencio) | 19–1 | n | | respiración | | |
| 17 | do5 | 19–2 | n· | V⁷/III (re⁷) | 7.ª; 4.ª ↑, como en c. 17 | la secuencia: do5 repetida | cumple |
| 18 | mi5 | 19–3½ | c | re⁷ | 9.ª, nota escapada; **cima de la frase** | do5 otra vez (c. 17 repetía) | **sorprende**: rompe la secuencia en la 2.ª nota |
| 19 | do5 | 20–1 | b | III (sol) | **retardo 4–3** | | cumple |
| 20 | si4 | 20–3 | n | III | resolución: cadencia en sol, el relativo | | cumple |

Sigue (c. 21–24): «deh! ritorna» si4·–si4 | **mi5–mi4** (8.ª ↓, c. 22) | do5–la4–fa♯4 (= c. 15) |
**re♯4 b – re♯4 n** (c. 24). El c. 24 es el c. 16 con una nota cambiada: la sensible no sube a mi,
se repite. La semicadencia queda abierta, y ahí entra por primera vez el bajo (si2).

**Contrafáctico.**
- *c. 12–13.* Lo correcto: «Ca-ra» en dos negras (si4–la4) y seguir. Se perdería la voz suspendida
  sobre i–ii°–i⁶₄–V: el lamento empieza por una nota sostenida, no por una frase.
- *c. 15.* Lo correcto, tras llegar a mi4: subir por grado (fa♯4–sol4) o saltar a si4. Händel salta
  una 6.ª menor a do5 y desde ahí baja por un **arpegio de 7.ª disminuida** hasta re♯4.
- *c. 17–18.* Lo correcto: la4–si4–do5 | si4–la4–sol4. Händel dice «dove sei?» en una sola nota,
  tres veces, y la tercera es un retardo.
- *c. 19.* Lo correcto: copiar la secuencia (do5 do5 | do5 si4). Händel cambia solo la 2.ª nota, a
  mi5, y ahí pone la cima.
- *c. 24.* Lo correcto: resolver re♯4 → mi4, como en c. 16. Händel la repite y deja la pregunta abierta.

**Notas decisivas.**
- **si4 tenida (c. 12–13)**: es el grito del nombre «Cara».
- **do5 → re♯4 (c. 15–16)**: la 6.ª menor y la caída disminuida; con una escala, el aria sería
  una cantinela.
- **la4 ×3 → sol4 (c. 17–18)**: la recitación con retardo que hace de «dove sei?» una pregunta y
  no una figura.

**La línea interior.** La 1.ª frase es literalmente 5̂–4̂–3̂–2̂–1̂ (si–la–sol–fa♯–mi). Por encima de
ella, el fondo de todo el pasaje es una **bordadura si4–do5–si4 (5̂–♭6̂–5̂)**, el giro del llanto:
- si4, en c. 12–13;
- do5, en c. 15, 19 y 20;
- si4, en c. 20–21.

c. 15–16 son una melodía compuesta: arriba se queda do5; abajo, fa♯4–re♯4–mi4 hace la cadencia.
Las dos preguntas son 4̂–3̂ en dos tonos: la→sol en mi menor y do→si en sol mayor.

**El ritmo como gesto.** Es una zarabanda: el peso cae en el 2.º tiempo. La voz entra en t. 2
(c. 12), y cada pregunta empieza en t. 2 con una negra con puntillo (c. 17, 19, 21). El 1.er tiempo
de cada dos compases es un silencio: **respira cada dos compases, en el tiempo fuerte**, que se deja a
la orquesta. Las notas largas (si4 de 4½ t., mi4 y re♯4 blancas) llevan el sentido; las corcheas
solo unen.

**La repetición.** c. 19–20 = c. 17–18 una 3.ª arriba, con la 2.ª nota cambiada. c. 23 = c. 15
literal («a pianti miei» = «amante cara»), y c. 24 cambia el destino con una nota.

**El «nombre».** Una nota larga que entra en el 2.º tiempo y baja por grados a la tónica, y la
caída do–la–fa♯–re♯. Ritmo de zarabanda más 5̂ tenida.

### A3. Schubert, Ave Maria D 839

Si♭ mayor, 4/4. Compases del tema (c. 1 = c. 3 del original), la voz. **Armonía de memoria**: no hay
textura del piano en el repositorio. Lo seguro es lo que la melodía deletrea. Lo dudoso se marca con (?).

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | si♭4 | 1–1 | n· | I | fundamental | comienzo en la tónica | cumple |
| 2 | la4 | 1–2½ | s | I | bordadura inferior (sensible) | | cumple |
| 3 | si♭4 | 1–2¾ | s | I | fundamental | seguir por grado a do5 | |
| 4 | re5 | 1–3 | n·· | I | 3.ª; salto de 3.ª | do5 | **aplaza** el do: salta y se queda (1¾ t.) |
| 5 | do5 | 1–4¾ | s | I (o V, ?) | de paso | rellenar el salto | cumple |
| 6 | si♭4 | 2–1 | n | I | fundamental; vuelve a la nota inicial | | cumple: el arco es un círculo |
| — | (silencio) | 2–2 | n | | respiración tras 5 tiempos | | |
| 7 | do5 | 2–3 | n | V⁷ (?) | 5.ª; recomienza en 2̂ | | cumple |
| 8 | si♭4 | 2–4 | s | V⁷ (?) | 7.ª | | cumple |
| 9 | la4 | 2–4¼ | s | V⁷ | 3.ª (sensible) | que suba a si♭ | **aplaza**: sigue bajando |
| 10 | sol4 | 2–4½ | s | V⁷ | de paso (9.ª); la nota más grave | | aplaza |
| 11 | la4 | 2–4¾ | s | V⁷ | sensible, vuelta | | |
| 12 | si♭4 | 3–1 | n | I | fundamental | | cumple: tercera llegada a si♭4 en 9 tiempos |
| — | (silencio) | 3–2 | c | | | | |
| 13 | re5 | 3–2½ | c | I | 3.ª | | |
| 14 | re5 | 3–3 | c· | I (o ii, ?) | **nota repetida** | | sorprende (para el manual) |
| 15–18 | do5 si♭4 la4 sol4 | 3–3¾ a 4½ | f f s s | (?) | escala ↓ de paso | | cumple |
| 19 | re5 | 3–4½ | s | (?) | salto de 5.ª ↑ | | |
| 20 | **mi♮5** | 3–4¾ | s | vii°⁷/ii (do♯–mi–sol–si♭) (?) | bordadura superior **cromática** | mi♭ (diatónica) | **sorprende** |
| 21 | re5 | 4–1 | n | vii°⁷/ii (?) | apoyatura de do♯ | | cumple |
| 22 | **do♯5** | 4–2 | c· | vii°⁷/ii | del acorde; cromática | | **sorprende**: segunda alteración seguida |
| 23 | la4 | 4–2¾ | s | vii°⁷/ii | escapada ↓ | | |
| 24 | do5 | 4–3 | c· | ii⁷ (do menor, ?) | fundamental | | cumple |
| 25 | si♭4 | 4–3¾ | s | ii⁷ | 7.ª | | cumple |
| 26 | la–do–re / **mi♭5**–do–la | 4–4 | tresillos de s | V⁷ (fa⁷) | arpegio de adorno; mi♭ = 7.ª | | cumple: lleva a si♭4 en c. 5 |

En c. 5 la escena se repite con sol⁷ (tresillos sol–si♮–re–**fa5**: la nota más aguda de los c. 1–6
es un tresillo de arpegio). c. 6 cae a fa4 (la dominante, ¿en fa?). Los c. 7–8 recitan sobre do5:
do5 do5 do5 –si♮4– do5 –re5– do5…, dos veces casi iguales.

**Contrafáctico.**
- *c. 1.* Lo correcto: anacrusa desde fa4 y un arco que suba a re5–fa5. Schubert empieza en la
  tónica y se queda: si♭–la–si♭, re tenida, do–si♭. En 5 tiempos la voz cubre una 4.ª (la4–re5) y
  vuelve al punto de partida.
- *c. 2, t. 2.* Lo correcto: no cortar («Ave Maria, Jungfrau mild» de un aliento). Schubert pone un
  silencio de negra a los 5 tiempos.
- *c. 3, t. 3.* Lo correcto: re5 → do5. Schubert repite re5 antes de bajar.
- *c. 3–4.* Lo correcto: mi♭5 y do5 (diatónicas). Schubert pone mi♮ y do♯, que torcen la armonía
  hacia do menor (ii).

**Notas decisivas.**
- **re5 de doble puntillo (c. 1)**: la 3.ª tenida es el «A-ve». Con negras iguales, el tema se
  vuelve un ejercicio.
- **el silencio de c. 2, t. 2**: no es una nota, pero decide la frase. Hace de «Ave Maria» una
  invocación y no una línea.
- **mi♮5–do♯5 (c. 3–4)**: el único color cromático del comienzo, y el que da la línea interior.

**La línea interior.**
- c. 1–3: no hay línea, hay un centro. si♭4 se prolonga con dos bordaduras (la4 abajo, do5–re5
  arriba) y vuelve tres veces (c. 1, 2 y 3).
- c. 3–5: una línea cromática descendente escondida bajo los adornos, re5 (c. 3) – re5 (c. 4, t. 1)
  – do♯5 – do5 – si♭4 (c. 4, t. 3¾). Es un tetracordo cromático, el bajo de lamento, puesto
  arriba y en pequeño. El mi♭5 del tresillo (7.ª de fa⁷) queda colgando y resuelve en re5 (c. 5, t. 2½).

**El ritmo como gesto.** Dos valores largos (la negra con puntillo y la de doble puntillo) y, entre
ellos, adornos rapidísimos: semicorcheas, fusas, tresillos y seisillos. Es canto con melisma: el
peso está en las notas largas de los tiempos 1 y 3. Lo rápido es ornamento y cae siempre en la parte
débil, hacia la siguiente larga. Respira pronto (c. 2, a los 5 tiempos) y otra vez en c. 3 (corchea).

**La repetición.**
- La nota si♭4 se repite como llegada (c. 1, 2, 3, 5).
- c. 5 repite el gesto de c. 4 (adorno en tresillos hacia la siguiente nota larga) con otra
  dominante (sol⁷).
- c. 7–8 son casi idénticos: la recitación sobre do5 con bordadura si♮; solo cambia el final del melisma.

**El «nombre».** si♭ larga – la–si♭ – re larga – do – si♭: la invocación en un ámbito de 4.ª, con
la 3.ª tenida.

### A4. Gounod, Ave Maria (sobre el Preludio I de Bach)

Do mayor, 4/4. Compases del tema (c. 1 = c. 5 de la fuente: el piano ya ha tocado 4 compases).
La armonía es la del Preludio de Bach, compás a compás (c. 1–8 = c. 1–8 de Bach): un acorde por
compás y la nota más aguda del arpegio en mi5 (c. 1), fa5 (c. 2–3), mi5 (c. 4). Lo seguro es el
acompañamiento; la alineación la deduzco de la melodía, porque cada nota encaja en su acorde.

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | mi5 | 1–1 | r | I (do) | 3.ª; **en unísono con la nota de arriba del arpegio** | | cumple |
| 2 | fa5 | 2–1 | r | ii⁴₂ (re m⁷/do) | 3.ª de re menor; unísono con el arpegio | seguir por grado | cumple |
| 3 | sol5 | 3–1 | b· | V⁶₅ (sol⁷/si) | fundamental; **deja el arpegio**, que se queda en fa5 | que siga el proceso por grados | cumple como línea; sorprende frente a Bach |
| 4 | re5 | 3–4 | n | V⁶₅ | 5.ª; 4.ª ↓ | vuelta tras tres pasos ↑ | cumple |
| 5 | mi5 | 4–1 | b· | I | 3.ª; 2̂ → **3̂** (no 1̂) | do5 (cadencia en la tónica) | **aplaza**: vuelve a la nota de partida |
| — | (silencio) | 4–4 | n | | respiración | | |
| 6 | la5 | 5–1 | b~c | vi⁶ (la m/do) | fundamental; 4.ª ↑; **nueva cima** | | **sorprende**: sube más que sol5 |
| 7 | la4 | 5–3½ | c | vi⁶ | **salto de 8.ª ↓** | vuelta por grado (sol5) | **sorprende** |
| 8 | si4 | 5–4 | c | vi⁶ | de paso | rellenar la octava hacia arriba | cumple |
| 9 | do5 | 5–4½ | c | vi⁶ | 3.ª (y el bajo) | | cumple |
| 10 | re5 | 6–1 | n·· | V⁴₂/V (re⁷/do) | fundamental | | cumple |
| 11 | mi5 | 6–2¾ | s | re⁷/do | bordadura superior (9.ª) | seguir subiendo hacia la5 (cerrar la 8.ª) | **aplaza**: se da la vuelta |
| 12 | re5 | 6–3 | n | re⁷/do | fundamental | | cumple |
| — | (silencio) | 6–4 | n | | | | |
| 13 | sol5 | 7–1 | b~c | V⁶ (sol/si) | fundamental; 4.ª ↑ | la secuencia | cumple |
| 14 | sol4 | 7–3½ | c | V⁶ | 8.ª ↓ | | cumple (ya se sabe) |
| 15 | la4 | 7–4 | c | V⁶ | de paso | | cumple |
| 16 | si4 | 7–4½ | c | V⁶ | 3.ª (y el bajo) | | cumple |
| 17 | do5 | 8–1 | n·· | I⁴₂ (do/si: 7.ª mayor en el bajo) | fundamental; la disonancia está en el bajo | | cumple |
| 18 | re5 | 8–2¾ | s | do/si | bordadura superior | | cumple |
| 19 | do5 | 8–3 | n | do/si | fundamental | | cumple |

**Contrafáctico.**
- *c. 1–2.* Lo correcto: una melodía «de verdad», con 3 o 4 notas por compás, porque una redonda
  por acorde parece poco. Gounod pone una redonda por compás: la melodía es más lenta que el
  acompañamiento y le deja todo el movimiento al arpegio.
- *c. 3.* Lo correcto, o lo de Bach: fa5 (la 7.ª, la nota de arriba del arpegio). Gounod sube a
  sol5. Esa nota hace que la melodía sea suya y no un doblaje.
- *c. 4.* Lo correcto: re5 → do5 (2̂–1̂), cadencia. Gounod resuelve re→mi (2̂–3̂): la frase vuelve a
  donde empezó y no cierra.
- *c. 5.* Lo correcto: desde la5, bajar por grados (sol–fa–mi). Gounod cae una octava y vuelve a
  subir por grados sin llegar arriba: la4–si4–do5–re5–mi5–re5. El hueco se rellena solo hasta la 5.ª.

**Notas decisivas.**
- **sol5 (c. 3)**: el punto donde la melodía se separa del arpegio de Bach. Sin él, todo el tema es
  la voz superior del Preludio.
- **la5 → la4 (c. 5)**: la octava que abre la 2.ª frase y le da registro.
- **re5··–mi5–re5 (c. 6)**: el suspiro de doble puntillo, que se repite (c. 8) y es el gesto vocal
  de «Maria».

**La línea interior.** Arriba, las notas largas suben por grado a razón de una por compás: mi5 – fa5
– sol5 (c. 1–3) – [mi5] – la5 (c. 5). Luego bajan con la secuencia: la5 (c. 5) → sol5 (c. 7).
Debajo, desde c. 5, otra voz sube por escalas: la4–si4–do5–re5 y sol4–la4–si4–do5. Es una **melodía
compuesta**: la voz alta (notas largas, una por cada dos compases) baja por grado, como el bajo de
Bach (do–do–si–si), y la voz baja la contesta subiendo.

**El ritmo como gesto.** La densidad crece dentro de cada bloque de 4 compases:
- en c. 1–4, 1, 1, 2 y 1 notas por compás;
- en c. 5–8, 4, 3, 4 y 3.

La nota larga va siempre en el tiempo 1. Lo rápido (corcheas, el doble puntillo) va al final del
compás y lleva a la siguiente larga. Respira cada dos compases, con un silencio de negra en el t. 4
(c. 4, 6 y 8).

**La repetición.** c. 7–8 = c. 5–6 un grado abajo, nota por nota (secuencia diatónica exacta,
sobre la misma secuencia de Bach). No hay variación: la repetición la sostiene el acompañamiento,
que es distinto en cada compás.

**El «nombre».** mi–fa–sol en redondas sobre el arpegio de Bach, y el doble puntillo re–mi–re.

### A5. Haydn, himno «Gott erhalte» (op. 76/3, II)

Sol mayor, 2/2 (los tiempos se cuentan aquí en negras, 4 por compás). Anacrusa y c. 1–4, violín 1;
el corpus (`haydn-op76-3-2.ly`) tiene la misma numeración, con la anacrusa dentro de su c. 1.
Armonía del cuarteto (corpus). En c. 1, t. 1–2, y c. 2, t. 3–4, **solo tocan los dos violines**:
viola y violonchelo callan.

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | sol4 | 0–3 | n· | I | fundamental | | cumple |
| 2 | la4 | 0–4½ | c | I | de paso | seguir subiendo | cumple |
| 3 | si4 | 1–1 | n | I (solo violines: si/sol) | 3.ª | do5 (proceso ↑) | |
| 4 | la4 | 1–2 | n | V (la/fa♯, sin bajo) | vuelta ↓ | do5 | **aplaza**: da la vuelta |
| 5 | do5 | 1–3 | n | V⁶₅ (re⁷/fa♯) | 7.ª; 3.ª ↑ | | sorprende un poco: salta por encima del si |
| 6 | si4 | 1–4 | n | I | 3.ª; resuelve la 7.ª | | cumple |
| 7 | la4 | 2–1 | c | V⁷ | 5.ª | | cumple |
| 8 | fa♯4 | 2–1½ | c | V⁷ | sensible; 3.ª ↓ | que suba a sol | |
| 9 | sol4 | 2–2 | n | I | fundamental: **cadencia perfecta a los 6 tiempos** | | cumple |
| 10 | mi5 | 2–3 | n | IV implícito (mi/do, solo violines) | **salto de 6.ª mayor ↑** | tras la cadencia, un paso o un salto moderado | **sorprende**: el salto más grande del tema |
| 11 | re5 | 2–4 | n | I (re/si) | 5.ª | vuelta por grado | cumple |
| 12 | do5 | 3–1 | n | V⁷ | 7.ª | seguir bajando | cumple |
| 13 | si4 | 3–2 | n | I | 3.ª | | cumple |
| 14 | la4 | 3–3 | n | ii⁶ (la m/do) | fundamental | sol4 (llegar a 1̂) o la4 largo (2̂) | |
| 15 | si4 | 3–4 | c | vii ø⁷/V (do♯ø⁷) | 7.ª; vuelta ↑ | | **aplaza** |
| 16 | sol4 | 3–4½ | c | do♯ø⁷ | 5.ª (tritono con el bajo) | | |
| 17 | re5 | 4–1 | b | V | fundamental: semicadencia; 4.ª ↑ | la4 (2̂) | **sorprende**: la llegada salta a 5̂, arriba |

Siguen c. 5–8 = c. 1–4 **nota por nota, con la misma semicadencia en re** (c. 8 solo cambia la
anacrusa: la4–si4 en lugar de sol4–la4). c. 9–10: la4–fa♯4–**re4** (arpegio ↓). El re4 suena **solo**:
las otras tres voces callan un tiempo. Luego do5–si4, y el mismo compás con re5–do5. c. 11:
si4·–si4–do♯5–do♯5–re5, con dos notas repetidas camino de la cadencia en re. c. 12: re5 y, fz,
**sol5**, la cima, guardada hasta aquí. Vuelve en c. 16, en el mismo sitio.

**Contrafáctico.**
- *c. 1.* Lo correcto: seguir la escala de la anacrusa (sol–la–si–do–re). Haydn da la vuelta,
  si–la–do–si: el himno gira sobre la 3.ª antes de avanzar. Es lo que lo hace coral y no escala.
- *c. 2, t. 3.* Lo correcto: después de cerrar en sol4, seguir en registro medio (la4 o si4). Haydn
  salta una 6.ª mayor a mi5 y baja por grados toda la 6.ª (mi–re–do–si–la). El salto se rellena
  justo al revés.
- *c. 3–4.* Lo correcto: la4 larga (2̂), semicadencia por grado. Haydn baja a sol4 y salta a re5.
- *c. 5–8.* Lo correcto: variar la 2.ª vez y cerrar en la tónica (antecedente–consecuente). Haydn
  repite los cuatro compases enteros, semicadencia incluida (el texto cambia: es un himno estrófico).
- *c. 12.* «De manual», y bien hecho: la cima (sol5) llega una sola vez por frase, con fz, en el
  75 % del tema.

**Notas decisivas.**
- **la4 de c. 1, t. 2** (la vuelta si–la–do–si): es la «cara» del himno. Con si–do–re no se reconoce.
- **mi5 de c. 2**: el salto de 6.ª tras la primera cadencia; sin él no hay segunda mitad de frase.
- **re5 de c. 4**: la semicadencia por arriba, que conecta con el re5 de c. 2.

**La línea interior.** Es una melodía compuesta de dos voces.
- La **voz alta** sale de mi5–re5 (c. 2) y vuelve a re5 en c. 4: el salto sol4→re5 no es nuevo,
  retoma la voz que había quedado arriba.
- La **voz baja** hace si4–la4–sol4 (3̂–2̂–1̂) en c. 1–2. En c. 3 desciende otra vez (do–si–la),
  sin llegar a cerrar.
- El fondo: 3̂ (si4) prolongado con su bordadura do5 (c. 1), 1̂ en c. 2 y, en c. 2–4, 6̂–5̂ (mi5–re5)
  que se queda en 5̂.

**El ritmo como gesto.** Casi todo negras: un pulso de himno. Las corcheas son solo tres pares, y
caen en los sitios de giro: la anacrusa con puntillo (sol·–la), la llegada a la cadencia (la–fa♯) y
el giro antes de la semicadencia (si–sol). La blanca de c. 4 es la única nota larga y marca el final
de la frase. La respiración está en la textura: el bajo calla en c. 1, t. 1–2, y en c. 2, t. 3–4.
En c. 9 la melodía se queda sola un tiempo.

**La repetición.**
- c. 5–8 = c. 1–4, literal.
- c. 9 = c. 10 salvo las dos últimas notas (do5–si4 / re5–do5).
- En c. 11, si4–si4 y do♯5–do♯5 repiten la nota para empujar a la cadencia.
- Lo que cambia, cambia en el final: la anacrusa de c. 8 y la nota que sigue al re4 solo de c. 9–10.

**El «nombre».** sol·–la | si–la–do–si | la–fa♯–sol: la vuelta sobre la 3.ª con la cadencia
inmediata, en negras de coral.

### A6. Brahms, Wiegenlied op. 49/4

Mi♭ mayor, 3/4. Anacrusa y c. 1–4, más c. 8–10 (compases del tema; la voz). **Armonía de memoria**:
no hay textura en el repositorio. Las funciones de la frase 2 (V⁷ en c. 4–7) son seguras porque la
melodía deletrea si♭⁷ (fa, la♭, re). Las de c. 3–4 son dudosas (?).

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | sol4 | 0–3 | c | I | 3.ª | | |
| 2 | sol4 | 0–3½ | c | I | **nota repetida** (impulso) | | cumple el pulso, no se mueve |
| 3 | si♭4 | 1–1 | n· | I | 5.ª; 3.ª ↑ | | cumple |
| 4 | sol4 | 1–2½ | c | I | 3.ª; vuelta | | cumple |
| 5 | sol4 | 1–3 | n | I | **repetida**: la anacrusa otra vez, con otro ritmo | seguir, o volver a si♭ | cumple: reconoce la célula |
| 6 | si♭4 | 2–1 | n | I | 5.ª | | cumple |
| — | (silencio) | 2–2 | n | | respiración | | |
| 7 | sol4 | 2–3 | c | I | 3.ª | sol4 repetida (la célula) | **sorprende**: no repite |
| 8 | si♭4 | 2–3½ | c | I | 5.ª | | |
| 9 | mi♭5 | 3–1 | n | I | 8.ª; 4.ª ↑. **cima**: la célula «corta–corta–larga» crece (sol–sol–si♭ → sol–si♭–mi♭) | si♭ (como antes) | **sorprende** |
| 10 | re5 | 3–2 | n· | I (o V, ?) | de paso | vuelta tras el salto | cumple |
| 11 | do5 | 3–3½ | c | IV⁶₄ (?) | 6.ª, de paso o bordadura | | cumple |
| 12 | do5 | 4–1 | n | IV⁶₄ → I (?) | **repetida a través de la barra**; apoyatura de si♭ | si♭ en el tiempo | **aplaza** |
| 13 | si♭4 | 4–2 | n | I | 5.ª | | cumple: la frase acaba en 5̂ |
| … | | | | | | | |
| 14 | mi♭4 mi♭4 | 8–3 y 3½ | c c | I | **nota repetida** (anacrusa de la 3.ª frase) | | |
| 15 | mi♭5 | 9–1 | b | IV (la♭) (?) | 5.ª del acorde; **salto de 8.ª ↑** | | **sorprende**: el único salto grande |
| 16 | do5 | 9–3 | c | IV | 3.ª; arpegio ↓ | rellenar la 8.ª | cumple |
| 17 | la♭4 | 9–3½ | c | IV | fundamental; arpegio ↓ | | cumple |
| 18 | si♭4 | 10–1 | b | I | 5.ª; vuelta ↑ (grado) | | cumple |
| 19 | sol4 | 10–3 | c | I | 3.ª; arpegio ↓ | | |
| 20 | mi♭4 | 10–3½ | c | I | fundamental; cierra la 8.ª que abrió c. 8–9 | | cumple |

Frase 2 (c. 4, t. 3–c. 8): fa4–sol4 | la♭4 – fa4 – fa4–sol4 | la♭4 – – fa4–la♭4 | re5–do5–si♭4–re5 |
mi♭5. Es la frase 1 sobre V⁷. La célula de nota repetida (sol–sol–si♭) pasa a ser fa–sol–la♭, por
grado, y luego fa–fa–sol–la♭. La llegada fuerte es la♭4, la 7.ª de la dominante, sobre el tiempo.
El salto de 4.ª de c. 2–3 (si♭–mi♭) es ahora un tritono (la♭4→re5), y la frase sube a la misma cima, mi♭5.

**Contrafáctico.**
- *Anacrusa.* Lo correcto: fa4–sol4 o mi♭4–fa4 hacia si♭4 (anacrusa por grado). Brahms: sol4–sol4.
  El balanceo es la nota repetida.
- *c. 1, t. 2½–3.* Lo correcto: sol4–la♭4 o sol4–fa4. Brahms: sol4–sol4 otra vez, y la célula se
  oye dos veces en 6 tiempos.
- *c. 3.* Lo correcto: subir por grado desde si♭4 (si♭–do–re). Brahms convierte la célula en arpegio
  y salta a mi♭5.
- *c. 8–9.* Lo correcto: anacrusa sol4–si♭4 (arpegio ↑) hacia mi♭5. Brahms: mi♭4–mi♭4 y salto de 8.ª.
  Luego, sí, arpegia, pero **hacia abajo**, en blancas: es el relleno del salto, no un dibujo del acorde.

**Notas decisivas.**
- **sol4–sol4 (anacrusa) y el sol4–sol4 de c. 1**: la nota repetida en parte débil es el balanceo
  de la cuna.
- **mi♭5 de c. 3**: la célula crecida; es la cima y la reconoce cualquiera («Gu-ten A-bend, gut'
  Nacht, mit **Ro**-sen…»).
- **mi♭4–mi♭5 (c. 8–9)**: la octava que abre la 2.ª mitad. Sin ella, c. 9–16 sería otra canción.

**La línea interior.** Dos voces implícitas:
- abajo, sol4 (c. 1–2: 3̂) → la♭4 (c. 5–6: 4̂, la 7.ª de V⁷) → [sol4];
- arriba, si♭4 (5̂) → mi♭5 (8̂) → re–do–si♭ (c. 3–4) | re5 → mi♭5 (c. 7–8).

La línea de fondo no baja a 1̂ hasta el último compás (c. 15–16: la♭–sol–fa–mi♭). Las frases acaban
en 5̂ (c. 4), en 8̂ (c. 8) y en 5̂ (c. 12). La cima mi♭5 suena **cuatro veces** (c. 3, 8, 9 y 13): no
se reserva.

**El ritmo como gesto.**
- Frases 1–2: la célula corta–corta–LARGA (dos corcheas de anacrusa y negra o negra con puntillo en el
  1). Silencio en el 2.º tiempo cada dos compases (c. 2, 6 y 8): respira a mitad de compás.
- Frases 3–4 (c. 9–16): ya no hay silencios; la respiración pasa a las blancas de cada compás impar
  (mi♭5, si♭4, si♭4…).

El ritmo se ensancha justo cuando llega el salto de 8.ª.

**La repetición.**
- La célula de nota repetida se oye tres veces seguidas al principio (0–1, 1–2, 2–3), y la tercera crece.
- c. 13–14 = c. 9–10 literal.
- c. 15 cambia solo el final: la♭–sol–fa en lugar de la♭–si♭–do, y la línea cae a la tónica.
- c. 5–8 es c. 1–4 sobre la dominante.

**El «nombre».** sol sol | si♭· sol sol | si♭: dos notas a una 3.ª menor, balanceadas con
anacrusas repetidas.

### A7. Dvořák, Largo de la 9.ª (corno inglés)

Re♭ mayor, 4/4. Compases del tema (c. 1 = c. 7 del corpus `dvorak-sinf9-largo.ly`). Armonía del corpus:
- c. 1–4: pedal de re♭ en violonchelos. c. 2 es la⁷ sobre la pedal; c. 3, t. 3, I aumentado (la♮ en
  los segundos); c. 4, IV–V⁷–I.
- c. 5–8: pedal de sol♭ (IV). Los clarinetes doblan la melodía una 8.ª abajo.
- c. 11: el bajo baja re♭–do–si♭–la♭.

| # | nota | c.–t. | dur. | acorde | función | espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | fa4 | 1–1 | c· | I (pedal) | 3.ª | | |
| 2 | la♭4 | 1–1¾ | s | I | 5.ª; 3.ª ↑ | | cumple |
| 3 | la♭4 | 1–2 | n | I | **nota repetida**: la semicorchea anticipa la negra | si♭ (proceso ↑) | **sorprende** (para el manual): se queda |
| 4 | fa4 | 1–3 | c· | I | 3.ª; 3.ª ↓ | | cumple |
| 5 | mi♭4 | 1–3¾ | s | I | de paso | | cumple |
| 6 | re♭4 | 1–4 | n | I | fundamental: **3̂-5̂-5̂ | 3̂-2̂-1̂, cerrado en un compás** | | cumple |
| 7 | mi♭4 | 2–1 | c· | V⁷ sobre pedal de tónica | 5.ª | | cumple |
| 8 | fa4 | 2–1¾ | s | V⁷ | de paso (6.ª del la♭) | | |
| 9 | la♭4 | 2–2 | c· | V⁷ | fundamental | | cumple |
| 10 | fa4 | 2–2¾ | s | V⁷ | bordadura inferior | | |
| 11 | mi♭4 | 2–3 | b | V⁷ | 5.ª: **semicadencia en 2̂** | | cumple |
| — | c. 3 = c. 1 | | | (I → I⁺) | | | repetición literal |
| 12 | mi♭4 | 4–1 | c | IV (sol♭) | 6.ª añadida | | |
| 13 | fa4 | 4–1½ | c | IV | de paso | | |
| 14 | mi♭4 | 4–2 | c· | V⁷ | 5.ª | | |
| 15 | re♭4 | 4–2¾ | s | V⁷ | **anticipación** de la tónica | | cumple |
| 16 | re♭4 | 4–3 | b | I | fundamental: cadencia 2̂–1̂ **sin sensible** | do4 → re♭4 | cumple la cadencia; evita la sensible |
| … | c. 5–8 | | | IV (pedal de sol♭) | si♭4·–re♭5–re♭5 \| do5–la♭4–si♭4 | | |
| 17 | fa4 | 11–1 | c· | I (bajo re♭3) | 3.ª | el gesto de c. 1 | cumple |
| 18 | la♭4 | 11–1¾ | s | V⁶ (la♭/do) | | | cumple |
| 19 | la♭4 | 11–2 | n | V⁶ | fundamental; repetida | fa4–mi♭4–re♭4 (como en c. 1, 3 y 9) | cumple |
| 20 | **re♭5** | 11–3 | c· | vi (si♭ m) | 3.ª; **4.ª ↑** | fa4 | **sorprende**: el 3̂-2̂-1̂ se invierte en 1̂-2̂-3̂, una 8.ª arriba |
| 21 | mi♭5 | 11–3¾ | s | vi | de paso | | |
| 22 | **fa5** | 11–4 | n | I⁶₄ (re♭/la♭) | 3.ª; **cima del tema**, en tiempo débil, con crescendo | | **sorprende** |
| 23 | mi♭5 | 12–1 | c· | IV sobre bajo de V (sol♭/la♭), **f** | 5.ª del la♭ | | cumple |
| 24 | re♭5 | 12–1¾ | s | sol♭/la♭ | bordadura inferior | | |
| 25 | mi♭5 | 12–2 | c | sol♭/la♭ | | | |
| 26 | si♭4 | 12–2½ | c | sol♭/la♭ | 9.ª del la♭; 4.ª ↓ | do5 (sensible) | **sorprende** |
| 27 | **re♭5** | 12–3 | b | I (p desde t. 4½) | fundamental, **llega desde 6̂ (si♭) y no desde la sensible** | do5 → re♭5 | **sorprende**: cadencia pentatónica |

El fragmento usa solo re♭–mi♭–fa–la♭–si♭ (pentatónica) salvo el **do5 de c. 5–8**. Ese do va sobre
IV (es la 4.ª aumentada, color lidio) y nunca actúa de sensible: siempre baja (do5→la♭4). c. 9 repite
c. 1 con una diferencia mínima: el fa–mi♭ del t. 3 pasa de c·–s a dos corcheas iguales, y pp.

**Contrafáctico.**
- *c. 1, t. 2.* Lo correcto: la♭4 → si♭4 (seguir subiendo). Dvořák repite la♭4. Sin esa nota
  repetida, el «Goin' home» se vuelve una escala.
- *c. 4.* Lo correcto: mi♭4–re♭4–do4–re♭4 (con sensible). Dvořák: mi♭–fa–mi♭–re♭, y anticipa la
  tónica en semicorchea.
- *c. 5–8.* Lo correcto: una frase nueva que suba hacia la cima. Dvořák pone una sola bordadura
  (si♭–re♭ | do–la♭–si♭), cuatro veces, sobre la misma pedal; solo cambia el ritmo entre c. 5 y 6.
- *c. 11.* Lo correcto: repetir c. 3 o subir por grados a la cima. Dvořák conserva el ritmo y el
  arranque (fa–la♭–la♭) y da la vuelta al final: re♭–mi♭–fa arriba, donde siempre había fa–mi♭–re♭ abajo.
- *c. 12.* Lo correcto: mi♭5–re♭5–do5–re♭5. Dvořák: mi♭–re♭–mi♭–**si♭**–re♭.

**Notas decisivas.**
- **la♭4 repetida (c. 1, t. 1¾–2)**: es el nombre del tema.
- **re♭5–mi♭5–fa5 (c. 11)**: la inversión del cierre conocido. Es la única novedad de los
  12 compases, y produce la cima.
- **si♭4 → re♭5 (c. 12)**: la cadencia sin sensible, que da el color «de canción popular».

**La línea interior.**
- c. 1–4: 3̂ – 2̂ ‖ 3̂ – 2̂ – 1̂, una interrupción de manual (antecedente en 2̂, consecuente en 1̂),
  pero en dos compases cada mitad.
- c. 5–8: la voz se queda en si♭4 (6̂, 3.ª de IV), con re♭5 y do5–la♭4 como bordaduras dobles.
- c. 9–12: repite 3̂–2̂ y en c. 11 **transfiere el 3̂ a la octava alta** (fa4 → fa5). Desde ahí baja
  2̂–1̂ (mi♭5–re♭5), en la octava de arriba.

El tema acaba una 8.ª por encima de donde empezó su línea.

**El ritmo como gesto.** La célula corchea con puntillo–semicorchea–negra (larga–corta–LARGA) en
cada medio compás, y una blanca cada dos compases (c. 2, 4, 6, 8, 10 y 12): **respira cada dos
compases** con una nota larga. La semicorchea siempre va hacia arriba o repite: es el impulso, y la
negra o la blanca es la llegada. Las corcheas iguales solo aparecen en c. 4, 6, 8 y 12, compases
que acaban en blanca: el ritmo se alisa al llegar.

**La repetición.** De 12 compases, solo 7 son distintos (8 si se cuenta el ritmo alisado de c. 9):
- c. 3 = c. 1, c. 7 = c. 5, c. 8 = c. 6 y c. 10 = c. 2, literales;
- c. 9 = c. 1 con un ritmo alisado.

Lo único nuevo está en c. 11–12, el final. Es la «gramática» 3 en pequeño: repite hasta donde
cerraba, y ahí se desvía.

**El «nombre».** fa·–la♭ la♭ | fa·–mi♭ re♭: 3̂-5̂-5̂-3̂-2̂-1̂ pentatónico, con puntillo.

### Patrones de la tanda A

1. **La nota que se queda y deja que el bajo la vuelva disonante.**
   - Lo correcto: la melodía lleva el movimiento, una nota por tiempo, y crea la tensión saltando a
     la nota expresiva.
   - El maestro: sostiene una nota, y el acompañamiento la convierte en otra cosa.
   - Ejemplos:
     - Bach, c. 1: fa♯5, 5 t. y ½, sobre re–do♯–si–la–sol; acaba en 7.ª mayor;
     - Händel, c. 12–13: si4, 4 t. y ½, sobre i–ii°–i⁶₄–V;
     - Gounod, c. 1–2: mi5 y fa5 en redondas, más lentas que el arpegio.
   - La expresión está en la duración, no en la altura.
2. **La primera frase es un círculo, no un arco.**
   - Lo correcto: subir a una cima y bajar a otra nota.
   - El maestro: gira alrededor de una nota y vuelve a ella.
   - Ejemplos:
     - Schubert, c. 1–3: si♭4 tres veces en 9 tiempos, ámbito de 4.ª;
     - Gounod, c. 1–4: mi–fa–sol–re–**mi**, que resuelve 2̂→3̂ y no 2̂→1̂;
     - Haydn, c. 1: si–la–do–si;
     - Dvořák, c. 1: 3̂-5̂-5̂-3̂-2̂-1̂, cerrado en un compás;
     - Brahms, c. 1–2: sol–si♭ balanceado.
3. **La nota repetida, como impulso o como recitación.**
   - Lo correcto: cada nota se mueve.
   - Ejemplos:
     - Brahms: sol4–sol4 (anacrusa y c. 1) y mi♭4–mi♭4 (c. 8);
     - Dvořák: la♭4–la♭4 en c. 1, 3, 9 y 11;
     - Händel, c. 17–18: la4 ×3, la tercera como retardo;
     - Schubert: re5–re5 (c. 3) y la recitación sobre do5 (c. 7–8);
     - Bach, c. 5: re5–re5 y mi5–mi5, en la cadencia;
     - Haydn, c. 11: si4–si4 y do♯5–do♯5 hacia la cadencia.
   - La repetida va en parte débil, hacia una llegada, o en la pregunta del texto.
4. **Repetir literal o en secuencia, y cambiar solo al final.**
   - Lo correcto: variar cada vuelta.
   - Ejemplos:
     - Haydn, c. 5–8 = c. 1–4, semicadencia incluida;
     - Dvořák, 12 compases con solo 7 distintos;
     - Gounod, c. 7–8 = c. 5–6 un grado abajo;
     - Bach, c. 4 = c. 3 un grado abajo;
     - Händel, c. 19–20 = c. 17–18 una 3.ª arriba, y c. 23 = c. 15;
     - Brahms, c. 13–14 = c. 9–10.
5. **Una nota cambiada en el sitio conocido decide el destino.**
   - Lo correcto: escribir un final nuevo.
   - El maestro: conserva el ritmo y el arranque y cambia una nota o el sentido.
   - Ejemplos:
     - Dvořák, c. 11: re♭5–mi♭5–fa5 donde siempre había fa4–mi♭4–re♭4. Es la inversión, y produce
       la cima;
     - Händel, c. 24: re♯4 repetido donde c. 16 subía a mi4; semicadencia, y entra el bajo;
     - Händel, c. 19: mi5 donde la 1.ª pregunta repetía la nota;
     - Brahms, c. 15: la♭–sol–fa donde era la♭–si♭–do.
6. **Pocos saltos, pero grandes, y siempre rellenados al revés.**
   - Lo correcto: muchos saltos de 3.ª y 4.ª.
   - El maestro: casi todo por grado, y un salto de 6.ª u 8.ª por frase, en un comienzo, rellenado
     por grado en dirección contraria.
   - Ejemplos:
     - Haydn, c. 2: sol4→mi5 (6.ª M), y luego mi–re–do–si–la;
     - Händel, c. 15: mi4→do5 (6.ª m);
     - Gounod, c. 5: la5→la4 (8.ª), luego si–do–re–mi;
     - Bach, c. 2–3: la4→la5;
     - Brahms, c. 8–9: mi♭4→mi♭5.
7. **La cima no corona.**
   - Lo correcto: la nota más aguda, una vez, en tiempo fuerte, hacia el 70 %.
   - Ejemplos en contra:
     - Bach: si5, una semicorchea débil en el 2.º compás;
     - Schubert: fa5, un tresillo de adorno;
     - Dvořák: fa5 en el 4.º tiempo, y la cadencia baja enseguida;
     - Brahms: mi♭5, cuatro veces (c. 3, 8, 9 y 13).
   - Solo Haydn la guarda (sol5, fz, c. 12), y la repite en c. 16.
   - Lo expresivo es la nota **larga**, no la aguda.
8. **El arpegio, cuando aparece, baja: rellena un salto o deletrea una disonancia.**
   - Lo correcto (LLM): arpegio ascendente hacia el tiempo fuerte para «construir».
   - El maestro arpegia hacia abajo:
     - Händel, c. 15–16: do5–la4–fa♯4–re♯4, la 7.ª disminuida;
     - Brahms, c. 9–10: mi♭5–do5–la♭4 | si♭4–sol4–mi♭4, en blancas, tras la 8.ª;
     - Bach, c. 2: si5–sol5–mi5, tras la nota tenida;
     - Haydn, c. 9: la4–fa♯4–re4, que acaba en un re4 solo.
   - El único arpegio ascendente es el de Brahms c. 2–3 (sol–si♭–mi♭). No se escribe como arpegio:
     es la célula de la nota repetida, que crece.
9. **Respirar: el silencio en tiempo fuerte o a mitad de compás, cada dos compases.**
   - Lo correcto: una línea continua.
   - Ejemplos:
     - Händel: silencio en el t. 1 de c. 17, 19 y 21;
     - Gounod: t. 4 de c. 4, 6 y 8;
     - Brahms: t. 2 de c. 2, 6 y 8;
     - Schubert: c. 2, t. 2, a los 5 tiempos;
     - Haydn: la textura respira, porque el bajo calla en c. 1 y c. 2, y la melodía queda sola en c. 9.
   - Bach no tiene silencios: respira con notas largas.
10. **Cadencias que evitan la fórmula.**
    - Lo correcto: 2̂–7̂–1̂ con sensible, o 2̂–1̂ en la tónica.
    - Ejemplos:
      - Dvořák, c. 12: si♭4→re♭5 (6̂→8̂), y el do nunca es sensible;
      - Gounod, c. 4: re→mi (2̂→3̂);
      - Haydn, c. 4: semicadencia por salto a 5̂ arriba;
      - Händel, c. 24: la sensible repetida, sin resolver.
    - La cadencia «de manual» existe (Haydn, c. 2; Händel, c. 16; Brahms, c. 15–16), pero sola, y no
      en todos los finales de frase.

### Lo que contradice el «manual»

- **Quedarse quieta.** Tres de las siete (Air, «Cara sposa», Gounod)
  empiezan con una nota de más de un compás. Un LLM lo evitaría por «poco melódico». Es lo contrario:
  la quietud es la melodía.
- **Repetir.** Nota repetida en seis de las siete (Gounod no la tiene en c. 1–8). Compás repetido literal en cinco: Bach (la repetición de la
  parte), Haydn, Dvořák, Brahms y Gounod (en secuencia). La variación, cuando la hay, cae en el último
  compás de la unidad.
- **No coronar.** En cuatro de siete, la nota más aguda es débil, breve o repetida. La cumbre
  emocional es otra: la nota larga, el salto de 6.ª, el retardo.
- **Arpegiar, pero hacia abajo y en su sitio.** Aquí la tanda matiza el estudio de superficie
  (§3.4): sí hay arpegios en Händel, Brahms, Bach y Haydn, pero son descendentes y siguen a un salto o
  a una nota tenida. Ninguno «dibuja el acorde» en notas iguales como acompañamiento.
- **Salto y relleno: esto sí es de manual.** Haydn c. 2, Gounod c. 5, Händel c. 15: el salto grande
  seguido de pasos en dirección contraria es el principio de Meyer, el «gap-fill». Lo que no es de
  manual es su escasez: uno por frase.
- **Lo que sí es «de manual».**
  - El himno de Haydn está muy cerca: por grados, frases de 4, cima reservada con fz en c. 12,
    cadencia en c. 2. Se salva por la vuelta si–la–do–si y por la repetición literal de 4 compases,
    que un LLM no se atrevería a escribir.
  - La 1.ª frase de «Cara sposa» es una escala 5̂-4̂-3̂-2̂-1̂ de libro, pero con la 5̂ de 4 tiempos y
    medio.
  - La 3.ª frase de Brahms es un arpegio descendente que el analizador marcaría como «melodía de
    arpegio».

  En los tres casos el «manual» está en las alturas, y lo que lo salva es el ritmo: la duración de
  la nota larga y el sitio del silencio.


---

## Tanda B: clasicismo

Fuentes: los `.ly` de `repertorio/temas/` (melodía) y la textura del corpus pasada por
`herramientas/partitura_texto.py` (`salida/<obra>/<obra>.texto.md`), con las fuentes de Mutopia de
`repertorio/corpus/fuentes-convertidas/` para separar voces y adornos. Alturas absolutas, do4 = do
central. «(armonía de memoria)» marca lo que no sale de una textura del corpus.

Cifras de superficie de cada fragmento (línea más aguda, recuento propio de los intervalos), para
compararlas con §3.4 de `discriminador-superficie.md` (maestro / pastiche: nota repetida 0,12 / 0,02;
saltos ≥ 3 st 0,38 / 0,50; saltos ≥ 5 st 0,20 / 0,14):

| Fragmento | notas | repetida | por grado | ≥ 3 st | ≥ 5 st | ámbito (st) | salto mayor |
|---|---:|---:|---:|---:|---:|---:|---:|
| K. 331, Tema, c. 1–8 | 36 | 0,17 | 0,57 | 0,26 | 0,11 | 7 | 5 |
| K. 525, c. 1–10 | 57 | 0,16 | 0,38 | 0,46 | 0,18 | 12 | 7 |
| K. 545, c. 1–4 | 15 | 0,00 | 0,57 | 0,43 | 0,29 | 13 | 9 |
| Alla turca, c. 0–8 | 38 | 0,00 | 0,84 | 0,16 | 0,03 | 16 | 7 |
| Oda, c. 1–16 | 62 | 0,23 | 0,70 | 0,07 | 0,03 | 12 | 9 |
| Para Elisa, c. 0–8 | 35 | 0,00 | 0,44 | 0,56 | 0,32 | 16 | 12 |
| Patética II, c. 1–8 | 23 | 0,00 | 0,64 | 0,36 | 0,23 | 15 | 7 |

Lo que ya dice la tabla: la nota repetida no es universal (cuatro de siete no tienen ninguna), pero
donde está, está mucho (0,16–0,23); y hay dos perfiles opuestos de salto: los temas casi por grado
(Alla turca, Oda: un salto grande en todo el tema) y los temas de dos registros (Para Elisa, K. 545,
Patética), donde el salto grande no es un adorno: es el cambio de voz.

---

### B1. Mozart, Sonata K. 331, I, Tema (Andante grazioso)

La mayor, 6/8 (t. = negra con puntillo), *p*. Frase de 8 compases (4 + 4), antecedente con semicadencia en c. 4 y consecuente
con cadencia perfecta en c. 8; se repite. Textura (corpus, c. 1–4): la m.i. lleva una voz de tenor en
décimas paralelas con la melodía (la3 si3 la3 do♯4 | sol♯3 la3 sol♯3 si3…) bajo un mi4 tenido de
pedal interior.

**Tabla nota a nota (c. 1–4, antecedente)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | do♯5 | 1–1 | ♪. | I | del acorde (3.ª) | arranque: nada | — |
| 2 | re5 | 1–1½ | 𝅘𝅥𝅯 | I (bajo si3, décima) | bordadura superior | volver a do♯ | cumple |
| 3 | do♯5 | 1–1⅔ | ♪ | I | del acorde | movimiento por grado | cumple |
| 4 | mi5 | 1–2 | ♩ | I6 (do♯4 abajo) | del acorde (5.ª) | seguir por grado (re5) | sorprende poco: salto de 3.ª |
| 5 | mi5 | 1–2⅔ | ♪ | I6 | **nota repetida** | relleno del salto (bajar a re5) | **aplaza**: se queda |
| 6 | si4 | 2–1 | ♪. | V6 (sol♯3) | del acorde | re5 (relleno por grado) | sorprende: 4.ª abajo, reinicia |
| 7 | do♯5 | 2–1½ | 𝅘𝅥𝅯 | V6 | bordadura superior | — (ya es figura conocida) | cumple: secuencia |
| 8 | si4 | 2–1⅔ | ♪ | V6 | del acorde | la secuencia | cumple |
| 9 | re5 | 2–2 | ♩ | V4/3 (si3 abajo) | 7.ª del V | la secuencia | cumple |
| 10 | re5 | 2–2⅔ | ♪ | V4/3 | nota repetida | la secuencia | cumple |
| 11 | la4 | 3–1 | ♩ | vi (fa♯3; mi4 pedal) | del acorde | 3.er peldaño: la4 si4 la4 do♯5 | cumple el arranque… |
| 12 | la4 | 3–1⅔ | ♪ | vi | nota repetida | la bordadura si4 | …**sorprende**: sin bordadura |
| 13 | si4 | 3–2 | ♩ | V6 (sol♯3) | del acorde | seguir subiendo | cumple |
| 14 | si4 | 3–2⅔ | ♪ | V6 | nota repetida | — | cumple (ya es patrón) |
| 15 | do♯5 | 4–1 | ♩ | I | del acorde | do♯5 (continúa la4–si4) | cumple |
| 16 | mi5 · re5 | 4–1⅔ | 𝅘𝅥𝅯 𝅘𝅥𝅯 | IV/ii6 (re3) | mi5 adorno; re5 del acorde | si4 (bajar a la cadencia) | sorprende: vuelve al techo |
| 17 | do♯5 | 4–2 | ♩ | I6/4 (mi3) | apoyatura cadencial | si4 | aplaza |
| 18 | si4 | 4–2⅔ | ♪ | V | del acorde | — | cumple: semicadencia |

**Contrafácticos**

- **c. 1, n.º 5 (mi5 repetido).** Lo correcto: mi5 → re5, rellenar el salto por grado. Se perdería el
  «columpio» del 6/8: la nota repetida, larga-corta en la misma altura, es la que hace oír el pie de
  siciliana; y se perdería el techo, porque mi5 dejaría de ser un sitio y pasaría a ser un paso.
- **c. 2 entero (secuencia un grado abajo).** Lo correcto: un compás «nuevo» para variar. Mozart copia
  c. 1 una 2.ª abajo. Sin la secuencia no hay modelo; con ella, el oído aprende la figura en dos
  compases y puede seguirla en todo el tema.
- **c. 3 (la4 la4 si4 si4).** Lo correcto: un tercer peldaño (la4 si4 la4 do♯5 do♯5), o subir a una cima.
  Mozart conserva solo el ritmo largo-corto y quita la bordadura: es una liquidación. La secuencia no
  se gasta y la cadencia llega antes de que el patrón canse.
- **c. 4, la cima.** Lo correcto (y lo que hace un LLM) sería estrenar una cima en la semicadencia
  (fa♯5 o la5). Mozart vuelve al mismo mi5 de c. 1. En los 8 compases el ámbito es una 5.ª (la4–mi5,
  7 semitonos) y mi5 se toca tres veces. El la5 se guarda para c. 18, en la segunda parte.
- **c. 7 frente a c. 3.** Lo correcto: repetir c. 3, o variarlo «por variar». Mozart cambia lo justo:
  la4 la4 si4 si4 pasa a la4 si4 do♯5 re5 (*sf*, sobre ii6). Necesita llegar a re5 (4̂) para bajar
  4̂–3̂–2̂–1̂ en c. 8. Con c. 3 literal, la línea se quedaría en si4 y la cadencia no tendría de dónde bajar.

**Notas decisivas**
1. **El mi5 repetido de c. 1** (n.º 5). Si se mueve, el tema deja de ser siciliana.
2. **El si4 de c. 2–1.** Es el que convierte c. 1 en modelo de secuencia. Con otra nota, c. 1–2 son
   dos ideas y no una.
3. **El re5 *sf* de c. 7.** Es la única nota del consecuente que no está en el antecedente; sin ella
   el tema no cierra.

**La línea interior.** Es una melodía compuesta: dos voces en terceras que se turnan.
- Voz baja (la del puntillo): do♯5 (c. 1) – si4 (c. 2) – la4 (c. 3) – si4 – do♯5 (c. 4) – si4,
  es decir 3̂–2̂–1̂–2̂–3̂–2̂.
- Voz alta (la de la negra): mi5 (c. 1) – re5 (c. 2), callada en c. 3, y vuelve en c. 4 (mi5 re5 →
  do♯5); es decir 5̂–4̂ … 5̂–4̂–3̂.
- Reducción: 5̂ (mi5) – 4̂ (re5) – 3̂ (do♯5, c. 4) – 2̂ (si4) ‖ y en el consecuente 5̂–4̂ – (re5 *sf*
  recuperado por grado en c. 7) – 3̂–2̂–1̂ (c. 8). Es una interrupción de manual, pero de superficie muy
  poco «de manual».
- Bajo y melodía van en décimas paralelas casi todo c. 1–3: el contrapunto es una línea doblada, no
  un acorde por nota.

**El ritmo como gesto.**
- Una sola célula: ♪. 𝅘𝅥𝅯 ♪ | ♩ ♪. Mueve la primera mitad del compás y se queda quieta en la segunda,
  con la nota repetida.
- c. 3 la simplifica (♩ ♪ ♩ ♪) y c. 4 la comprime.
- El peso está en las negras de la segunda mitad: mi5, re5, si4.
- Respira dentro de cada compás (la negra larga y repetida es una respiración sin silencio), en la
  semicadencia de c. 4 y con el silencio de c. 8.

**La repetición.**
- c. 5–6 = c. 1–2, nota por nota; c. 2 = c. 1 una 2.ª abajo; c. 7 es c. 3 con una sola idea cambiada.
- Toda la frase se repite (barra de repetición).
- En 8 compases solo hay tres materiales: c. 1, c. 3 y la cadencia.
- El arpegio aparece donde hay contraste, en la segunda parte (c. 19–20: mi5 do♯5 la4 | mi5 re5 si4,
  con *sf*): es el arpegio colocado de §4.3 del estudio.

**El «nombre».** El balanceo do♯–re–do♯ con puntillo, que se posa en un mi5 dicho dos veces, y el
mismo gesto un grado más bajo. Dos compases: modelo y copia.

---

### B2. Mozart, Pequeña serenata nocturna K. 525, I (Allegro)

Sol mayor, 4/4, *f*. Primer tema de 10 compases (4 + 4 + 2): c. 1–4 en unísono de todo el cuarteto
(«cohete»: sin más armonía que la implícita), c. 5–8 cantabile sobre un pedal de sol3 en el
violonchelo, c. 9–10 extensión que sube. Alturas del violín 1 según la fuente (Mutopia, `\relative g''`):
empieza en sol5 con un acorde de cuatro cuerdas.

**Tabla nota a nota (c. 1–2 y c. 4–7; t. = negra)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | sol5 | 1–1 | ♩ (acorde) | I | del acorde | — | — |
| 2 | re5 | 1–2½ | ♪ tras 𝄾 | I | del acorde (4.ª abajo) | lo que sea: llamada | cumple |
| 3 | sol5 | 1–3 | ♩ | I | del acorde | invertir el salto | cumple |
| 4 | re5 | 1–4½ | ♪ tras 𝄾 | I | **repetición literal** | variar | cumple el patrón |
| 5–7 | sol5 re5 sol5 | 2–1/1½/2 | ♪♪♪ | I | ídem, sin silencios | la tercera vez, o se rompe o se acelera | se acelera |
| 8 | si5 | 2–2½ | ♪ | I | del acorde (**la primera 3.ª**) | re5 otra vez | **sorprende**: rompe la oscilación |
| 9 | re6 | 2–3 | ♩ + 𝄽 | I | del acorde, cima | seguir o rellenar bajando | **aplaza** (silencio) |
| 10 | do6 | 3–1 | ♩ | V7 | 7.ª del acorde | relleno por grado desde re6 | cumple: baja un grado |
| 11 | la5 | 3–2½ | ♪ tras 𝄾 | V7 | del acorde (3.ª abajo) | la 4.ª de c. 1 | cumple con el intervalo cambiado |
| 12 | do6 · la5 · fa♯5 · la5 | 4–1…2½ | ♪ | V7 | arpegio que baja | espejo de c. 2: subir a otra cima | **sorprende**: baja |
| 13 | re5 | 4–3 | ♩ + 𝄽 | V7 | fundamental | — | cumple: la 8.ª baja de re6 |
| 14 | sol5 | 5–1 | ♪ (acorde) + 𝄾 | I | resolución del V7 | movimiento en corcheas | cumple y calla |
| 15 | sol5 | 5–2 | ♩. | I | **nota repetida, larga en t. 2** | que se mueva | **aplaza** (síncopa: tapa el t. 3) |
| 16 | si5 la5 sol5 | 5–3½…4½ | ♪♪♪ | I | arrastre hacia c. 6 | — | cumple |
| 17 | (la5 sol5 la5 sol5) fa♯5 | 6–1 | trino escrito → ♪ | V7 sobre pedal | sol5: disonancia en el tiempo (4.ª sobre re) | fa♯5 en el tiempo | **aplaza** una corchea |
| 18 | fa♯5 | 6–2 | ♩. | V7 | nota repetida | — | cumple el patrón de c. 5 |
| 19 | la5 do6 fa♯5 | 6–3½…4½ | ♪♪♪ | V7 | do6 → fa♯5: 5.ª disminuida abajo | grado | **sorprende**: el salto grande |
| 20 | la5 | 7–1 | ♪ | I | apoyatura (2.ª sobre sol) | sol5 (la sensible resuelve) | **aplaza**: sol5 llega una corchea tarde |

**Contrafácticos**

- **c. 1, sol–re tres veces.** Lo correcto: no repetir, subir ya (sol re sol si re). Se perdería la
  carga: dos llamadas idénticas, con silencio, y la tercera que se acelera y explota en c. 2. El cohete
  vale porque antes ha habido tres golpes en el mismo sitio.
- **c. 3 como transporte de c. 1.** Lo correcto: transportar la figura al V (la–re, 4.ªs). Mozart deja
  la figura y cambia el intervalo: oscila entre do6 y la5, la 7.ª y la 5.ª del V7. El pilar de la
  pregunta es la disonancia, no la fundamental.
- **c. 4.** Lo correcto (y lo que haría un LLM) sería imitar c. 2 subiendo a una cima nueva. Mozart
  invierte el gesto y cae a re5. El re6 de c. 2 no se supera: se recupera en c. 10, y el tema acaba en
  la misma cima.
- **c. 5.** Lo correcto: seguir en corcheas tras la fanfarria. Mozart pone silencio y un sol5 repetido y
  largo. El cantabile empieza por no moverse.
- **c. 6 y c. 7, el primer tiempo.** Lo correcto: fa♯5 y sol5 en el tiempo, consonantes. Mozart pone la
  disonancia en el tiempo (sol5 con trino sobre el V7, la5 sobre el I) y la resolución en la corchea
  débil. Es la «apoyatura en el tiempo» de §4.7 del estudio, en cada compás.

**Notas decisivas**
1. **El si5 de c. 2.** Hasta ahí todo son 4.ªs, un sonido vacío; es la primera 3.ª, la que define el
   acorde y lanza el cohete. Con re5, no hay tema.
2. **El do6 de c. 3.** Que el pilar de la respuesta sea la 7.ª es lo que la hace pregunta. Con re6, sería
   una fanfarria sin tensión.
3. **El re5 de c. 4** y sus **silencios de corchea**. La caída de una 8.ª respecto de c. 2 y los
   silencios dan la forma pregunta-respuesta. Sin silencios es un arpegio de ejercicio.

**La línea interior.**
- c. 1–4: lo que cuenta es la voz alta, re6 (c. 2) – do6 (c. 3), un 5̂–4̂ escondido en la fanfarria.
  La resolución a si5 (3̂) llega en c. 5, en el arrastre si5 la5 sol5.
- c. 5–8: dos voces. La baja, en notas largas: sol5 – fa♯5 – sol5 – fa♯5 (1̂–7̂–1̂–7̂), la misma
  oscilación de c. 1, ahora a distancia de semitono. La alta, en los arrastres: si5–la5 y la5–do6.
- c. 9–10: los pilares de cada tiempo suben por grado, sol5 fa♯5 sol5 la5 | si5 do6 re6, en décimas
  con el bajo en c. 10. Recuperan el 5̂ (re6) de c. 2.
- **Lectura** (posible, no segura): todo el tema es una oscilación a tres escalas. 4.ª en c. 1,
  semitono en c. 5–8 y nota repetida en c. 9.

**El ritmo como gesto.**
- c. 1–4: ♩ 𝄾 ♪, la llamada con silencio. Los silencios (c. 1 dos veces, c. 2, c. 4, c. 5) dan una
  respiración cada compás.
- c. 5–8: ♪ 𝄾 ♩. ♪♪♪. La nota larga empieza en el t. 2 y tapa el t. 3, una síncopa de duración en
  cada compás. Es la «nota repetida larga» que pesa.
- c. 9–10: corcheas *staccato* repetidas (sol5 sol5, si5 si5) con apoyaturas de semicorchea. Es la
  única aceleración, y lleva al re6.

**La repetición.**
- c. 1: la figura, dos veces literal.
- c. 3 = c. 1, con el intervalo ajustado al acorde; c. 4 = c. 2 invertido.
- c. 7 = c. 5 con un cambio: el silencio de c. 5 (donde caía el acorde del *tutti*) se llena con la
  apoyatura la5.
- c. 8 = c. 6, nota por nota.
- En 10 compases solo hay tres ideas.

**El «nombre».** Sol–re–sol–re y el cohete a re6: los tres golpes y la subida. Es un arpegio, pero
oscila antes de subir y calla entre los golpes.

---

### B3. Mozart, Sonata K. 545, I (Allegro)

Do mayor, 4/4, *mp*. Tema de 4 compases (2 + 2) sobre bajo de Alberti: I – V4/3 – I | IV6/4 – I –
V6 – I. El bajo bordea do: do–re–do | do–do–si–do. Siguen c. 5–8, escalas en secuencia; c. 9–10, la
escala de re menor con do♯; c. 11–12, arpegio y semicadencia.

**Tabla nota a nota (c. 1–4, y el do♯ de c. 9)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | do5 | 1–1 | 𝅗𝅥 | I | del acorde | — | — |
| 2 | mi5 | 1–3 | ♩ | I | del acorde | grado o 3.ª | cumple |
| 3 | sol5 | 1–4 | ♩ | I | del acorde (arpegio completo) | seguir o invertir | cumple |
| 4 | si4 | 2–1 | ♩. | V4/3 (re4) | sensible, del acorde | **fa5: rellenar por grado desde sol5** | **sorprende**: 6.ª menor abajo |
| 5 | do5 · re5 | 2–2½, 2¾ | 𝅘𝅥𝅯𝅘𝅥𝅯 | V4/3 | grupeto: paso y bordadura | do5 | aplaza un tiempo |
| 6 | do5 | 2–3 | ♩ + 𝄽 | I | resolución de la sensible | — | cumple y respira |
| 7 | la5 | 3–1 | 𝅗𝅥 | IV6/4 (fa/do) | 6.ª de bordadura sobre do | otro do5 (repetir c. 1) | **sorprende**: 6.ª arriba, otro registro |
| 8 | sol5 | 3–3 | ♩ | I | resuelve la bordadura | sol5 | cumple |
| 9 | do6 | 3–4 | ♩ | I | del acorde, cima en t. débil | bajar (fa5) | **sorprende**: 4.ª arriba |
| 10 | sol5 | 4–1 | ♩ | V6 (si3) | del acorde | si5 (rellenar el do6) | aplaza: vuelve abajo |
| 11 | fa5 (tr.) | 4–2 | ♪ | V6/5 | 7.ª, con trino | mi5 | cumple, adornado |
| 12 | mi5 · fa5 | 4–2½, 2¾ | 𝅘𝅥𝅯𝅘𝅥𝅯 | V | terminación del trino | mi5 | cumple |
| 13 | mi5 | 4–3 | ♩ + 𝄽 | I | 3̂, cierre imperfecto | — | cumple y respira |
| — | do♯5 | 9–2¾, 4 | 𝅘𝅥𝅯 | ii (fa3 la3) | sensible de re menor | do♮ (lleva 4 compases de do mayor) | **sorprende**: el único cromatismo en 12 c. |

**Contrafácticos**

- **c. 2, si4.** Lo correcto, y el reflejo del LLM, es rellenar el salto bajando por grado desde sol5
  (fa5 mi5 re5 do5). Mozart salta una 6.ª abajo, a la sensible debajo de la nota de partida. El relleno
  llega dos compases después (c. 4: sol5 fa5 mi5). Sin el salto se perdería la segunda voz y el tema
  sería un arco de libro.
- **c. 3, la5.** Lo correcto: secuencia de c. 1 sobre otro grado (re5 fa5 la5) o repetir c. 1. Mozart
  repite el ritmo de c. 1 exacto (𝅗𝅥 ♩ ♩) y cambia el registro con una 6.ª ascendente. Repite el ritmo
  y cambia las notas: es lo contrario del calco, y es la única variación de verdad del tema.
- **c. 3, do6.** Lo correcto es poner la cima en el tiempo fuerte de c. 4 y bajar desde ella. Mozart la
  pone en el t. 4, una negra, y la abandona con un salto: es una cima de paso.
- **c. 5–8.** Lo correcto: una escala distinta en cada compás. Mozart escribe la misma figura cuatro
  veces, cada una un grado más abajo (la4, sol4, fa4, mi4), y cambia solo en c. 9: el do♯ y la escala
  que ya no vuelve, sino que sigue subiendo hasta el do6 de c. 10.
- **c. 11.** Aquí sí arpegia (si4 sol5 mi5 do5 | re5 sol5 mi5 do5), *f* y a la semicadencia: el
  arpegio en un sitio, como §4.3 del estudio.

**Notas decisivas**
1. **El si4 de c. 2.** El salto de 6.ª a la sensible abre la segunda voz. Con fa5, la frase es un
   ejercicio de arpegio y relleno.
2. **El la5 de c. 3.** La 6.ª arriba sobre el IV6/4 es la nota larga que «canta». Con re5, el tema se
   queda en el registro de la mano izquierda.
3. **El do♯5 de c. 9.** Es la única sorpresa armónica de la superficie, y está colocada donde la
   secuencia empezaba a cansar.

**La línea interior.**
- Dos voces en dos registros.
- Baja: do5 – si4 – do5 (1̂–7̂–1̂), una bordadura inferior.
- Alta: mi5 sol5 | la5 sol5 | (sol5) fa5 mi5, o 3̂–5̂ | 6̂–5̂ | 4̂–3̂: una bordadura superior y una
  bajada.
- El do6 es el 1̂ de la voz baja, una 8.ª arriba (acoplamiento), no el clímax de la voz alta.
- El bajo de Alberti hace la misma bordadura que la voz baja (do–re–do, do–si–do). Las cuatro capas
  bordean, y casi nada avanza: es un tema estático que se abre por registro, no por armonía.

**El ritmo como gesto.**
- 𝅗𝅥 ♩ ♩ | ♩. 𝅘𝅥𝅯𝅘𝅥𝅯 ♩ 𝄽: larga, luego cortas, y una nota con adorno antes del silencio.
- El peso está en las blancas (do5, la5). Respira cada 2 compases.
- Luego, el contraste de densidad: de 3–4 notas por compás a 16 semicorcheas sin pausa (c. 5–10). El
  tema y la transición se distinguen por la densidad antes que por la melodía.

**La repetición.** El ritmo de c. 1–2 vuelve exacto en c. 3–4. La figura de c. 5 se repite tres veces
transportada. El tema completo vuelve en la reexposición, en fa mayor (la reexposición «en la
subdominante»; de memoria). Es la repetición más original del movimiento, y no está en estos compases.

**El «nombre».** Do5 largo – mi5 sol5, la caída a si4 y el grupeto do–re–do. Para un oído, el
arpegio inicial es el *motto*. El tema no es el arpegio, sino el arpegio con su caída.

**¿De manual?** Es el tema más «de manual» de la tanda: arpegio de tónica, escalas, bajo de Alberti
(se llama *Sonata facile*). Lo que lo salva son tres decisiones concretas, todas de registro: las dos
6.ªs (c. 2 y c. 3) y la cima de paso. Un LLM escribiría el mismo arpegio, pero lo rellenaría al momento.

---

### B4. Mozart, Sonata K. 331, III, Rondo alla turca (Allegretto)

La menor, 2/4, *p*. Frase de 8 compases con anacrusa: c. 1–4 sobre i (la3 [do4 mi4], un «oom-pah»
sin cambiar de acorde) y c. 5–8 en **mi menor** (sol♮). La m.i. pasa a mi3 [si3 mi4], luego a si2 y
mi3: cadencia en la dominante menor. Se repite (c. 9–16). En c. 5–7, la m.d. va en terceras (fa♯5/la5,
mi5/sol5) y cada si5 lleva antes un mordente sol5–la5 (en la fuente: `\grace`).

**Tabla nota a nota (anacrusa – c. 4, y c. 5–8 por grupos; t. = negra)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | si4 | 0–2 | 𝅘𝅥𝅯 | (i) | bordadura superior | — | — |
| 2 | la4 | 0–2¼ | 𝅘𝅥𝅯 | i | **pilar** | — | — |
| 3 | sol♯4 | 0–2½ | 𝅘𝅥𝅯 | i | bordadura inferior **a semitono** | volver a la4 | cumple |
| 4 | la4 | 0–2¾ | 𝅘𝅥𝅯 | i | pilar | — | cumple: el círculo |
| 5 | do5 | 1–1 | ♪ + 𝄾 | i | del acorde (3.ª arriba) | seguir en semicorcheas | **sorprende**: se para |
| 6–9 | re5 do5 si4 do5 | 1–2…2¾ | 𝅘𝅥𝅯 ×4 | i | el círculo en torno a do5 (si4, semitono) | el círculo | cumple |
| 10 | mi5 | 2–1 | ♪ + 𝄾 | i | del acorde | otra vez el círculo | cumple: el pilar sube por el arpegio |
| 11–14 | fa5 mi5 **re♯5** mi5 | 2–2…2¾ | 𝅘𝅥𝅯 ×4 | i | círculo; re♯ cromático | re♮5 (diatónico) | **sorprende**, pero por regla: semitono debajo de cada pilar |
| 15 | si5 | 3–1 | 𝅘𝅥𝅯 | i | bordadura superior de la5 | sol5 o la5 (siguiente nota del arpegio) | **sorprende**: 5.ª arriba (mi5 → si5), el único salto grande |
| 16–22 | la5 sol♯5 la5 si5 la5 sol♯5 la5 | 3 | 𝅘𝅥𝅯 ×7 | i | el círculo, dos veces y sin silencio | el silencio de c. 1–2 | **aplaza** el silencio: aprieta |
| 23 | do6 | 4–1 | ♩ (acento) | i | del acorde, cima | bajar | cumple: la nota más larga hasta aquí |
| 24 | la5 | 4–2 | ♪ | i | del acorde | seguir bajando (sol♯5…) | aplaza |
| 25 | do6 | 4–2½ | ♪ | i | **cima repetida** | bajar | **aplaza**: vuelve arriba |
| 26–29 | (sol5 la5) si5 la5 **sol♮5** la5 | 5 | ♪ ×4 | mi menor | el círculo de la anacrusa, en corcheas y una 8.ª arriba | sol♯5 | **sorprende**: sol♮, otra tonalidad |
| 30–33 | si5 la5 sol5 la5 | 6 | ♪ ×4 | mi menor | = c. 5 | variar | cumple el patrón |
| 34–37 | si5 la5 sol5 **fa♯5** | 7 | ♪ ×4 | iv/i → V de mi | la tercera vez se desvía | la5 | **sorprende**: sigue bajando |
| 38 | mi5 | 8–1 | ♩ | i de mi menor | final | — | cumple |

**Contrafácticos**

- **c. 1–2, los silencios de corchea.** Lo correcto, en un *allegretto* en semicorcheas: no parar (moto
  perpetuo). Se perdería el pisotón de la marcha: cada pilar dura una corchea y calla. El silencio es lo
  que hace oír «do5» y «mi5» como notas de llegada, y así el arpegio la–do–mi–la se percibe sin que
  nadie lo toque seguido.
- **c. 2, re♯5.** Lo correcto, diatónicamente: re♮5. Mozart mantiene la regla de la figura: la
  bordadura inferior va siempre a semitono (sol♯–la, si–do, re♯–mi, sol♯–la). El cromatismo no es
  color: es fidelidad a la figura.
- **c. 3.** Lo correcto: una figura nueva, o una escala que suba a la cima. Mozart repite el círculo
  dos veces sin silencio. La subida de tensión viene de quitar los silencios, no de añadir notas.
- **c. 4, do6–la5–do6.** Lo correcto: después de la cima, bajar por grado (do6 si5 la5 sol♯5).
  Mozart oscila y vuelve a la cima. El relleno empieza en c. 5, con el paso do6 → si5.
- **c. 7, fa♯5.** Lo correcto: c. 7 = c. 5–6 (tres veces igual) o variarlo entero. Mozart cambia solo la
  última corchea (la5 → fa♯5): dos veces igual, y la tercera se desvía.

**Notas decisivas**
1. **El sol♯4 de la anacrusa.** Fija la figura del círculo con su semitono; todo el tema son copias de
   esas cuatro semicorcheas.
2. **El si5 de c. 3.** El salto de 5.ª lleva el círculo a la 8.ª alta y convierte los pilares en un
   arpegio que sube (la4 – do5 – mi5 – la5).
3. **El sol♮5 de c. 5.** La figura de la anacrusa vuelve aumentada (de semicorcheas a corcheas), una 8.ª
   arriba y con un semitono menos. La misma figura lleva a otra tonalidad.

**La línea interior.**
- Los pilares de cada grupo son la4 (anacrusa) – do5 (c. 1) – mi5 (c. 2) – la5 (c. 3) – do6 (c. 4).
  Es el arpegio de la menor, una nota por compás, y la superficie va casi siempre por grado (84 % de
  los intervalos).
- Es el caso que contradice «el arpegio es del pastiche»: el maestro sí arpegia, pero en la
  reducción, con un compás por nota, y lo esconde con bordaduras.
- c. 5–8 baja por grado desde la cima: si5 – la5 – sol5 – fa♯5 – mi5. Es una escala de 5.ª, y responde
  al arpegio que subía.

**El ritmo como gesto.**
- c. 1–2: ♪ 𝄾 𝅘𝅥𝅯𝅘𝅥𝅯𝅘𝅥𝅯𝅘𝅥𝅯, llegada y círculo. c. 3: semicorcheas seguidas. c. 4: ♩ ♪ ♪, la primera negra.
  c. 5–7: corcheas acentuadas y en terceras. c. 8: ♩.
- Cada compás tiene otra densidad: el ritmo dibuja el arco (aprieta hacia c. 3, se ensancha en c. 4,
  marcha en c. 5–7).
- Respira en c. 1, en c. 2 (silencios) y en c. 8 (negra final).

**La repetición.**
- La figura del círculo aparece siete veces en 8 compases: cinco en semicorcheas y dos aumentadas.
- c. 6 = c. 5, literal; c. 7 = c. 5 con la última nota cambiada; c. 9–16 = c. 1–8.
- La figura cambia de tamaño y de tonalidad, nunca de forma.

**El «nombre».** El círculo si–la–sol♯–la, que se para en un do5 corto, y el mismo círculo un peldaño
de arpegio más arriba. Se reconoce por el círculo y el pisotón, no por las alturas.

---

### B5. Beethoven, Sinfonía n.º 9, IV, «Oda a la alegría» (tema)

Re mayor, 4/4. Tema de 16 compases, en forma a a′ b a′ (4 + 4 + 4 + 4). Melodía según
`repertorio/temas/` (una 8.ª arriba de la fuente, como la tocan los violines). No hay textura en el
corpus: **(armonía de memoria)**, la cifra básica de las armonizaciones de Beethoven, que cambia entre
las variaciones. 62 notas, todas negras salvo cuatro sitios.

**Tabla nota a nota (c. 1–4, y los puntos de c. 8–12)**

| # | nota | c.–t. | dur. | acorde (mem.) | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | fa♯5 | 1–1 | ♩ | I | del acorde (3̂, no 1̂) | — | — |
| 2 | fa♯5 | 1–2 | ♩ | I | **nota repetida** | movimiento | **aplaza** |
| 3 | sol5 | 1–3 | ♩ | I (o IV) | de paso | sol5 | cumple |
| 4 | la5 | 1–4 | ♩ | I | del acorde, techo | si5 (seguir subiendo) | cumple a medias: para |
| 5 | la5 | 2–1 | ♩ | I | **repetida, en la barra** | si5 o bajar | **aplaza**: se queda en el techo |
| 6 | sol5 | 2–2 | ♩ | V7 / I | de paso | bajar | cumple |
| 7 | fa♯5 | 2–3 | ♩ | I | del acorde | bajar | cumple |
| 8 | mi5 | 2–4 | ♩ | V | del acorde | re5 | aplaza un compás |
| 9 | re5 | 3–1 | ♩ | I | del acorde (1̂) | parar en la tónica | cumple… |
| 10 | re5 | 3–2 | ♩ | I | **repetida** | — | …y se queda: el suelo |
| 11 | mi5 | 3–3 | ♩ | V | de paso | subir | cumple |
| 12 | fa♯5 | 3–4 | ♩ | I | del acorde | — | cumple |
| 13 | fa♯5 | 4–1 | ♩. | I (o I6/4) | repetida, y **la primera duración distinta** | negra | **sorprende** (ritmo) |
| 14 | mi5 | 4–2½ | ♪ | V | anticipación | mi5 en el t. 3 | **anticipa** |
| 15 | mi5 | 4–3 | 𝅗𝅥 | V | 2̂, semicadencia | — | cumple |
| c. 8 | mi5. re5 re5 | 8–1…3 | ♩. ♪ 𝅗𝅥 | V – I | las dos notas cambiadas | = c. 4 | **sorprende** donde debe: cierra en 1̂ |
| c. 9 | mi5 mi5 fa♯5 re5 | 9 | ♩ ×4 | V – I | repetida; **primer salto** (3.ª fa♯5 → re5), tras más de 30 intervalos de grado o nota repetida | más grados | sorprende poco |
| c. 10 | mi5 fa♯5 sol5 fa♯5 re5 | 10 | ♩ ♪♪ ♩ ♩ | V – I | **primeras corcheas** | negras | sorprende (ritmo) |
| c. 11 | mi5 fa♯5 sol5 fa♯5 mi5 | 11 | ídem | V – I – V | = c. 10 con la última nota cambiada | re5 | cumple el patrón, se desvía al final |
| c. 12 | re5 mi5 **la4** **fa♯5**~ | 12–1…4 | ♩ ×4, ligadura | I – V | la4: el bajo en la melodía (5.ª abajo); fa♯5 entra un tiempo antes | mi5 o re5 | **sorprende dos veces**: los dos saltos grandes y la única síncopa |
| c. 13 | (fa♯5) fa♯5 sol5 la5 | 13 | ♩ ×4 | I | = c. 1 sin su primer ataque | — | cumple: el regreso |

**Contrafácticos**

- **c. 1, fa♯5 fa♯5.** Lo correcto: arrancar en la tónica, o no repetir. Beethoven empieza en 3̂ y
  repite. El tema suena silábico, de himno que cualquiera canta, y el paso arriba suena a ponerse en
  marcha.
- **c. 2, la5 en la barra.** Lo correcto, para un LLM que sube: seguir a si5 o re6 (la «cima expresiva»).
  Beethoven se queda en la5 dos tiempos y baja. En 16 compases el techo es la5 y nunca se pasa. Se toca
  en seis compases (c. 1–2, 5–6, 13–14): es la cima reservada al límite, porque no hay cima nueva.
- **c. 8 frente a c. 4.** Lo correcto: un consecuente con material propio. Beethoven repite tres
  compases y medio y cambia dos notas (fa♯5. mi5 mi5 → mi5. re5 re5). Es el antecedente-consecuente
  mínimo.
- **c. 12.** Lo correcto, en el compás antes del regreso: subir a la cima (si5 o re6) y volver. Beethoven
  baja a la4, la nota más grave del tema, y salta una 6.ª a fa♯5 un tiempo antes de tiempo. La sorpresa
  del tema es un descenso y una síncopa, no un clímax.
- **c. 9.** Lo correcto, en la sección b: otro registro o un salto llamativo. Beethoven: mi5 mi5,
  todavía más quieto. El contraste de b es armónico (V – I alternando) y rítmico (corcheas en c. 10–11),
  no melódico.

**Notas decisivas**
1. **El mi5 en corchea de c. 4.** Es la primera vez que el ritmo cambia, el puntillo que «cojea» hacia
   la semicadencia. En negras iguales (fa♯5 mi5 mi5 𝅗𝅥) el tema se vuelve una escala de solfeo.
2. **El la4 de c. 12.** Es el único sitio donde la melodía sale de su quinta (re5–la5), y lo hace hacia
   abajo, al bajo. Sin él, el regreso no se prepara.
3. **El fa♯5 ligado de c. 12.** La síncopa adelanta el regreso. Es la única síncopa de 16 compases y la
   única «sorpresa» de ritmo, colocada justo antes de la repetición literal.

**La línea interior.**
- c. 1–4: 3̂ (fa♯5) – [bordadura superior por arpegio de paso: 4̂ 5̂ 5̂ 4̂] – 3̂ – 2̂ – 1̂ – 2̂ – 3̂ – 2̂.
- Reducción: 3̂–2̂ ‖ 3̂–2̂–1̂, la interrupción en su forma más pura. No es melodía compuesta: es una
  sola voz, que se mueve como una voz interior coral.
- En b (c. 9–12), la línea alterna 2̂ y 3̂ (mi5–fa♯5) sobre V – I. La4 (5̂ grave) hace de «bajo» de la
  dominante antes del regreso.

**El ritmo como gesto.**
- Negras isócronas en 13 de 16 compases. El peso lo llevan las tres cadencias (c. 4, 8 y 16: ♩. ♪ 𝅗𝅥),
  las únicas notas largas, que son a la vez las respiraciones, cada 4 compases.
- Las corcheas de c. 10–11 son la única aceleración, y preceden a la síncopa.
- Todo lo que pasa en ritmo (puntillo, corcheas, síncopa) está en la cola de cada frase, nunca en la
  cabeza.

**La repetición.**
- c. 5–7 = c. 1–3; c. 13–16 = c. 5–8; c. 11 = c. 10 con la última nota cambiada.
- 12 de los 16 compases son el primer grupo de 4, con dos notas cambiadas en la cadencia.
- Hay cuatro notas repetidas en 4 compases (fa♯ fa♯, la la, re re, mi mi): cada cambio de dirección
  pasa por una nota repetida. La repetición hace de bisagra.

**El «nombre».** Fa♯–fa♯–sol–la | la–sol–fa♯–mi: la escala que se para en sus extremos con una nota
repetida, y el puntillo de la cadencia.

**¿De manual?** Por contorno sí: es por grado, con un arco por frase y sin saltos. Es el tema que un LLM
cree escribir. Pero rompe tres reglas del manual del LLM: repite (12/16), repite notas (0,23) y no
corona. Su único acontecimiento (c. 12) es un descenso. La diferencia con un tema de LLM no está en el
contorno, sino en la cantidad de repetición y en el sitio de la única sorpresa.

---

### B6. Beethoven, Para Elisa WoO 59 (tema)

La menor, 3/8, *pp*, *poco moto*. Frase de 8 compases con anacrusa (4 + 4), que se repite. c. 1 y
c. 5 van sin acompañamiento. En c. 2–4 y c. 6–8, la m.i. abre un arpegio (la2 mi3 la3; mi2 mi3 sol♯3) y
la m.d. lo continúa (do4 mi4 la4; mi4 sol♯4 si4). Es un solo arpegio de dos octavas repartido entre
las manos.

**Tabla nota a nota (anacrusa – c. 4, y c. 7–8; t. = corchea)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | mi5 | 0–3 | 𝅘𝅥𝅯 | (sin acomp.) | 5̂ | — | — |
| 2 | re♯5 | 0–3½ | 𝅘𝅥𝅯 | — | bordadura inferior **cromática** | ¿mi mayor? (re♯ = su sensible) | ambiguo |
| 3 | mi5 | 1–1 | 𝅘𝅥𝅯 | (V implícito) | vuelta | salir de la bordadura | cumple |
| 4 | re♯5 | 1–1½ | 𝅘𝅥𝅯 | — | **la misma bordadura otra vez** | salir | **aplaza**: insiste |
| 5 | mi5 | 1–2 | 𝅘𝅥𝅯 | — | vuelta | una tercera vez, o salir | sale |
| 6 | si4 | 1–2½ | 𝅘𝅥𝅯 | V (mi–si) | del acorde (4.ª abajo) | grado | **sorprende**: salto que define el V |
| 7 | re♮5 | 1–3 | 𝅘𝅥𝅯 | **V7** | 7.ª del V: anula el re♯ | re♯ (el oído lo tiene en la cabeza) | **sorprende**: la menor, no mi mayor |
| 8 | do5 | 1–3½ | 𝅘𝅥𝅯 | (→ i) | de paso / 3̂ | si4 o la4 | cumple |
| 9 | la4 | 2–1 | ♪ | i | 1̂, llegada en el tiempo | — | cumple y **respira** (𝄿) |
| 10–12 | do4 mi4 la4 | 2–2½…3½ | 𝅘𝅥𝅯 ×3 | i | arpegio (continúa la m.i.) | — | cumple: es acompañamiento |
| 13 | si4 | 3–1 | ♪ | V | 2̂ | seguir el arpegio a do5 | da un paso (la4 → si4 entre compases) |
| 14–16 | mi4 sol♯4 si4 | 3–2½…3½ | 𝅘𝅥𝅯 ×3 | V | arpegio | — | cumple |
| 17 | do5 | 4–1 | ♪ | i | 3̂ | do5 | cumple: la4 – si4 – do5 sube |
| 18 | mi4 | 4–2½ | 𝅘𝅥𝅯 | i | arranca el arpegio | la4 (como en c. 2) | cumple… |
| 19 | **mi5** | 4–3 | 𝅘𝅥𝅯 | i | **salto de 8.ª**: vuelve el motivo | la4 | **sorprende**: rompe el arpegio y reengancha la cabeza |
| 20 | re♯5 | 4–3½ | 𝅘𝅥𝅯 | — | = n.º 2 | — | cumple: el regreso |
| c. 7 | si4 · mi4 **do5** si4 | 7 | ♪ 𝄿 𝅘𝅥𝅯 ×3 | V | do5: 6.ª menor sobre mi, apoyatura de si4 | sol♯4 (como c. 3) | **sorprende**: una nota cambiada |
| c. 8 | la4 | 8–1 | ♩ | i | 1̂, cierre | — | cumple |

**Contrafácticos**

- **Anacrusa–c. 1, la bordadura dos veces.** Lo correcto: una sola bordadura y bajar por grado (mi5 re♯5
  mi5 re5 do5 si4 la4). Se perdería la duda de tonalidad: dos re♯ seguidos casi afirman mi mayor, y
  el re♮ de c. 1 lo desmiente. La segunda bordadura crea la expectativa que el re♮ rompe.
- **c. 1, si4 antes de re5.** Lo correcto: bajar por grado (mi5 re5 do5 si4). Beethoven salta a si4
  y sube a re5. Dibuja el V7 (mi–si–re) en tres notas, antes de resolver en do5–la4. Es un arpegio,
  pero de una armonía que no suena: la melodía *es* la armonía.
- **c. 2–3, el silencio.** Lo correcto, en un tema lírico: legato continuo. Beethoven corta cada
  compás tras la nota de llegada (♪ 𝄿). La melodía de verdad son tres notas largas (la4 si4 do5), una
  por compás, entre arpegios.
- **c. 4, mi5.** Lo correcto, por patrón: mi4 la4 do5 (como c. 2). Beethoven sube una 8.ª: el arpegio
  se rompe en la nota exacta que vuelve a abrir el motivo. La costura entre la cola y la cabeza es un
  salto, no un paso.
- **c. 7, do5.** Lo correcto: repetir c. 3 (mi4 sol♯4 si4). Beethoven cambia una nota: sol♯4 → do5. Es
  una apoyatura de 6.ª menor sobre el V que cae a si4 y cierra en la4. Una nota cambiada en un sitio
  conocido decide el destino (gramática §2): en c. 3 el arpegio seguía, en c. 7 cierra.

**Notas decisivas**
1. **El re♯5** (anacrusa y c. 1). El semitono cromático es el nombre del tema. Con re♮, la oscilación
   sería un trino cualquiera, sin la duda de tonalidad.
2. **El re♮5 de c. 1.** Corrige el re♯ y convierte la figura en V7 de la menor. Es la sorpresa que
   da sentido a la insistencia anterior.
3. **El mi5 de c. 4.** Es el salto de 8.ª que reengancha el motivo. Sin él, la frase acaba en c. 4 y
   no hay forma circular.

**La línea interior.**
- Melodía compuesta, con dos voces en dos registros.
- La alta, fija: mi5 (5̂), con su bordadura cromática, y la bajada mi5–re5–do5 en c. 1.
- La baja, en las notas de llegada de cada compás: la4 (c. 2) – si4 (c. 3) – do5 (c. 4), o 1̂–2̂–3̂.
  Sube hacia la voz alta y la alcanza con el salto de 8.ª.
- Segunda vuelta: la4 – si4 (c. 7, con el do5 de apoyatura delante) – la4 (c. 8), o 1̂–2̂–1̂: cierra.
- Los arpegios son relleno de la textura, aunque estén en la m.d. Reducida, la melodía tiene siete
  notas por frase.

**El ritmo como gesto.**
- c. 1: seis semicorcheas sin pausa, la «pregunta» suspendida sin acompañamiento.
- c. 2–4: ♪ 𝄿 𝅘𝅥𝅯𝅘𝅥𝅯𝅘𝅥𝅯. La llegada en el tiempo y una respiración de semicorchea, cada compás. Es la
  frecuencia máxima de respiración (1 por compás; la media del maestro en §3.4 es 0,34).
- La única negra es la de c. 8, el cierre.
- El peso está en las corcheas de tiempo fuerte (la4, si4, do5): pocas notas, y todas en el sitio.

**La repetición.**
- c. 5–8 = c. 1–4 salvo dos sitios, la nota cambiada de c. 7 y la cadencia de c. 8. Luego, todo
  c. 1–8 otra vez.
- La sección A vuelve entera dos veces más en la pieza (rondó).
- Dentro de c. 1, la bordadura mi–re♯ se toca dos veces y media.

**El «nombre».** Mi–re♯–mi–re♯–mi, si–re–do, la. La oscilación cromática insistente y la caída que la
explica. Se reconoce en las dos primeras notas, por el semitono.

---

### B7. Beethoven, Sonata op. 13 «Patética», II. Adagio cantabile

La♭ mayor, 2/4, *p*, ♩ = 36. Frase de 8 compases (4 + 4) en el registro de tenor (do4), con la voz
media en semicorcheas y el bajo en negras. c. 9–16 repiten la frase una 8.ª arriba, con el bajo también
en semicorcheas. Armonía según la textura del corpus (voces separadas con la fuente de Mutopia).

**Tabla nota a nota (c. 1–8; t. = negra)**

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | do4 | 1–1 | ♩ | I | 3̂ | — | — |
| 2 | si♭3 | 1–2 | ♩ | V4/2 (re♭3) | 2̂, del acorde | la♭3 (cerrar) | aplaza |
| 3 | **mi♭4** | 2–1 | ♩. | I6 (do3) | 5̂, salto de 4.ª arriba | la♭3 | **sorprende**: abre en vez de cerrar |
| 4 | re♭4 | 2–2½ | ♪ | V6/5 (sol2) | 7.ª del V, en la melodía | do4 | cumple (y obliga a do4) |
| 5 | do4 | 3–1 | ♪ | I | resuelve la 7.ª | — | cumple |
| 6 | mi♭4 | 3–1½ | ♪ | V6 (sol2) | del acorde | — | cumple |
| 7 | la♭4 | 3–2 | ♪ | vi (fa2) | del acorde | seguir subiendo | cumple |
| 8 | si♭4 | 3–2½ | ♪ | V4/3 de V (fa3, re♮4) | del acorde, **cima** | do5 (coronar) | **sorprende**: no llega |
| 9 | mi♭4 | 4–1 | ♩. | V (mi♭2) | 5̂, salto de 5.ª abajo | la♭4 sol4… (rellenar) | **sorprende**: cae a la nota de c. 2 |
| 10 | **mi♮4** | 4–2½ | ♪ | V (pedal) | de paso cromática | re♭4 (como c. 2) | **sorprende**: una nota cambiada |
| 11 | fa4 | 5–1 | ♩ | viiø4/2 (re♭2) | 6̂, bordadura superior de mi♭ | — | cumple el cromatismo |
| 12 | si♭3 | 5–2 | ♪. | V4/2 | del acorde: 5.ª abajo | mi♭4 (resolver el fa4) | **aplaza**: salta |
| 13 | do4 · re♭4 | 5–2¾, 2⅞ | 𝅘𝅥𝅰𝅘𝅥𝅰 | V4/2 | de paso | mi♭4 | cumple: sube hacia él |
| 14 | mi♭4 | 6–1 | ♩ | I6 (do3) | 5̂ en tiempo fuerte (3.ª vez: c. 2, 4, 6) | — | cumple |
| 15 | **la♮3** | 6–2 | ♩ | V7/ii (fa2) | 3.ª del V7/ii: tritono abajo desde mi♭4 | re♭4 o la♭3 | **sorprende**: cromática y salto disonante |
| 16 | re♭4 | 7–1 | ♩ | ii (si♭1) | 4.ª disminuida arriba; la sensible resuelve en el bajo | si♭3 | cumple de lado |
| 17–20 | do4 si♭3 la♭3 sol3 | 7–2…2¾ | 𝅘𝅥𝅯 ×4, *staccato* | V7 (mi♭2) | escala de paso | — | cumple: la bajada 4̂…7̂ |
| 21 | si♭3 (con sol3) | 8–1 | ♩ | V7 sobre pedal de la♭1 | 2̂: apoyatura 9–8 sobre el bajo | la♭3 en el tiempo | **aplaza** la tónica un tiempo |
| 22 | la♭3 | 8–2 | ♪ | I | 1̂ | — | cumple: cadencia perfecta |

**Contrafácticos**

- **c. 2, mi♭4.** Lo correcto, tras do4 si♭3 sobre I – V4/2: cerrar en la♭3 (3̂–2̂–1̂, una frase de
  dos compases). Beethoven sube una 4.ª a 5̂ con puntillo. Es la nota larga que canta, y abre la frase
  en vez de cerrarla.
- **c. 3–4, si♭4 → mi♭4.** Lo correcto, tras subir do–mi♭–la♭–si♭ (un arpegio reharmonizado nota a
  nota): coronar en do5 o bajar por grado (la♭4 sol4 fa4 mi♭4). Beethoven cae una 5.ª, a la misma
  nota y ritmo de c. 2. La cima, si♭4, dura una corchea, en parte débil, y no se resuelve: queda como
  voz superior suspendida. El relleno es largo: mi♭–mi♮–fa y luego, desde c. 6, la bajada.
- **c. 4, mi♮4.** Lo correcto, el calco de c. 2 (mi♭4. re♭4). Beethoven cambia la corchea: en c. 2
  bajaba (re♭4, 7.ª que resuelve), en c. 4 sube cromáticamente (mi♮4 → fa4). La misma célula y el
  mismo sitio, con el destino contrario: es el patrón 2 de la gramática.
- **c. 6, la♮3.** Lo correcto: mi♭4 re♭4 (bajar por grado) o la♭3 (la 5.ª diatónica). Beethoven pone
  un tritono descendente (mi♭4 → la♮3), la 7.ª y la 3.ª de un V7/ii, dentro de la melodía. Y lo
  resuelve con una 4.ª disminuida arriba (re♭4). La sensible la♮ resuelve en el bajo (si♭1), no en la
  melodía. Es la única «nota fea» del tema.
- **c. 8, si♭3 sobre la♭1.** Lo correcto: la♭3 en el tiempo fuerte, con V7 – I limpios. Beethoven
  mantiene el V7 sobre el pedal de tónica y deja la llegada a 1̂ para la corchea débil.

**Notas decisivas**
1. **El mi♭4 de c. 2.** La 4.ª ascendente con puntillo es la nota que se recuerda. Es el pilar: vuelve
   en el tiempo fuerte en c. 4 y c. 6.
2. **El mi♮4 de c. 4.** Una nota cambiada sobre la misma célula hace que la frase siga en vez de
   pararse en la semicadencia. Con re♭4, c. 1–4 serían dos frases de dos compases iguales.
3. **El la♮3 de c. 6.** Es el único cromatismo disonante y el único tritono, y está en la cola. Sin
   él, la segunda mitad es una bajada diatónica de libro.

**La línea interior.**
- Hay una voz principal sobre el eje mi♭4 (5̂): mi♭4 en c. 2, 4 y 6, siempre en el tiempo fuerte y
  siempre larga.
- El si♭4 de c. 3 es una voz superior que asoma una vez (acoplamiento de 2̂).
- Reducción: 3̂ (do4) – 5̂ (mi♭4, c. 2) … 5̂ (c. 4) – ♯5̂ – 6̂ (mi♮, fa, c. 4–5) – 5̂ (c. 6) – 4̂ (re♭4,
  c. 7) – 3̂ – 2̂ – 1̂ (do si♭ la♭, c. 7–8).
- La primera mitad prolonga el 5̂ con bordaduras (superior fa4 cromatizada, inferior re♭4); la segunda
  baja.
- El bajo va en sentido contrario casi siempre (la♭2 → re♭3 → do3 → sol2 contra do4 → si♭3 → mi♭4 →
  re♭4). Es contrapunto de dos voces, no acompañamiento.

**El ritmo como gesto.**
- ♩ ♩ | ♩. ♪ | ♪♪♪♪ | ♩. ♪ | ♩ ♪. 𝅘𝅥𝅰𝅘𝅥𝅰 | ♩ ♩ | ♩ 𝅘𝅥𝅯×4 | ♩ ♪.
- La célula ♩. ♪ (c. 2 y c. 4) lleva el peso; las corcheas de c. 3 son la única subida rápida, y llevan
  a la cima.
- No hay silencios: respira por duración, con las negras con puntillo de c. 2 y c. 4, y en c. 8.
  Tiempo muy lento (♩ = 36): cada negra es una frase pequeña.
- Las semicorcheas *staccato* de c. 7 son la única articulación seca: la bajada se «dice», no se canta.

**La repetición.**
- c. 4 repite la célula y la nota de c. 2, con una nota cambiada. c. 6 vuelve a mi♭4 por tercera vez.
- c. 9–16 = c. 1–8, una 8.ª arriba y con la textura más densa: el regreso conserva la melodía y cambia
  una capa (gramática §1).
- El tema vuelve después dos veces más en el movimiento.

**El «nombre».** Do – si♭ | mi♭ (largo) – re♭: el suspiro de segunda y la 4.ª que se abre con
puntillo, en el registro de tenor. El registro grave forma parte del nombre: el mismo tema en la 8.ª
alta (c. 9) suena a «otra vez», no a «empieza».

---

### Patrones de la tanda B

1. **Una nota cambiada en un sitio ya oído decide el destino** (seis de siete temas).
   - Lo correcto: el consecuente con material propio, o el calco con la cadencia cambiada.
   - El maestro: la misma célula en el mismo sitio, con una sola nota distinta.
   - Ejemplos: Para Elisa c. 7 (sol♯4 → do5, y el arpegio se vuelve cierre); Patética c. 4 (re♭4 →
     mi♮4: la célula de c. 2 sigue en vez de pararse); Oda c. 8 (fa♯5. mi5 mi5 → mi5. re5 re5); Alla
     turca c. 7 (la5 → fa♯5); K. 331 c. 7 (la4 la4 si4 si4 → la4 si4 do♯5 re5, para tener 4̂ arriba);
     K. 525 c. 7 (el silencio de c. 5 se llena con la apoyatura la5).
2. **Dos veces igual; la tercera se acelera o se desvía.**
   - Lo correcto: variar a la segunda, o repetir tres veces.
   - El maestro: cuenta hasta tres.
   - Ejemplos: K. 525 c. 1–2 (sol–re, sol–re; la tercera vez sin silencios y con si5); Para Elisa
     c. 0–1 (mi–re♯ dos veces y sale); Alla turca c. 5–7; K. 331 c. 1–3 (dos peldaños de secuencia y
     el tercero pierde la bordadura); Oda c. 10–11–12.
3. **La nota repetida, en los extremos y en la parte larga del compás.**
   - Lo correcto: que cada nota se mueva.
   - El maestro: repite justo donde la línea cambia de dirección, o en la nota larga.
   - Ejemplos: Oda (fa♯5 fa♯5, la5 la5 en la barra, re5 re5, mi5 mi5: cada giro pasa por una nota
     repetida); K. 331 c. 1–3 (mi5 mi5, re5 re5, la4 la4, si4 si4); K. 525 c. 5 y 7 (sol5 largo
     repetido tras silencio, en síncopa) y c. 9–10.
   - No es universal: cuatro de los siete temas no tienen ninguna. Pero donde hay, hay mucha
     (0,16–0,23).
4. **La cima se repite o se toca de paso; no se estrena en el clímax.**
   - Lo correcto: subir a la nota más aguda una vez, en tiempo fuerte, cerca del final de la frase.
   - El maestro:
     - la toca muchas veces (Oda: la5 en seis compases y nunca más arriba; K. 331: mi5 tres veces, con
       un ámbito de 5.ª en 8 compases; Alla turca c. 4: do6–la5–do6);
     - o la deja en tiempo débil y corta (K. 545 c. 3, do6 en el t. 4; Patética c. 3, si♭4 en una
       corchea débil, abandonado con una 5.ª);
     - o la recupera en vez de superarla (K. 525: re6 en c. 2 y re6 en c. 10).
5. **El salto grande es un cambio de voz, y el relleno se aplaza.**
   - Lo correcto: un salto a la nota expresiva y, en seguida, el relleno por grado.
   - El maestro: salta a la otra voz de una melodía compuesta y rellena 2–4 compases después, o en la
     otra voz.
   - Ejemplos: K. 545 c. 2 (sol5 → si4, 6.ª abajo; el relleno sol5 fa5 mi5 llega en c. 4) y c. 3
     (6.ª arriba, a la5); Patética c. 4 (si♭4 → mi♭4); Para Elisa c. 4 (mi4 → mi5); Alla turca c. 3
     (mi5 → si5).
6. **El arpegio está, pero escondido o como señal.**
   - Lo correcto, para el LLM: dibujar por terceras el acorde que ya suena.
   - El maestro arpegia de cuatro maneras:
     - en la reducción, una nota por compás y escondida con bordaduras (Alla turca: la4–do5–mi5–la5);
     - como llamada en unísono, con silencios y oscilando antes de subir (K. 525 c. 1–4);
     - la armonía que no suena (Para Elisa c. 1: mi–si–re sin acompañamiento es el V7);
     - en la cadencia o en el contraste (K. 545 c. 11; K. 331 c. 19).
   - Matiza §4.3 del estudio: el arpegio no es del pastiche en sí. Lo es arpegiar el acorde que ya da
     el acompañamiento, en cada tiempo, sin otra función.
7. **La disonancia en el tiempo y la resolución una corchea tarde.**
   - Lo correcto: la nota del acorde en el tiempo.
   - El maestro: la disonancia en el tiempo fuerte y la resolución en la débil.
   - Ejemplos: K. 525 c. 6–8 (sol5 con trino sobre el V7, la5 sobre el I); Patética c. 8 (si♭3 sobre
     el pedal de la♭1); K. 331 c. 4 (do♯5 sobre I6/4); Para Elisa c. 7 (do5 sobre el V).
8. **La sorpresa va en la cola o en la costura, no en la cabeza.**
   - Lo correcto: el gesto llamativo al empezar, para enganchar.
   - El maestro: cabeza previsible y repetida, y el acontecimiento justo antes de un regreso o de la
     cadencia.
   - Ejemplos: Oda c. 12 (la4 y la síncopa, la única de 16 compases); Patética c. 6 (la♮3, el único
     tritono); K. 545 c. 9 (do♯5, el único cromatismo de 12 compases); Para Elisa c. 4 (el salto de
     8.ª que reengancha la cabeza).
9. **Una célula rítmica por tema; se varía quitando.**
   - Lo correcto: cambiar de figura cada compás.
   - El maestro: una célula, y la variación es una liquidación.
   - Ejemplos: K. 331 c. 3 pierde la bordadura; Alla turca c. 3 pierde los silencios y c. 5 aumenta la
     figura; la Oda son negras en 13 de 16 compases, y el puntillo y la síncopa solo en las colas.
10. **Respirar cada compás tras la nota de llegada.**
    - Lo correcto: el legato continuo de un tema lírico.
    - El maestro: la llegada en el tiempo, corta, y un silencio (Para Elisa c. 2–4, Alla turca c. 1–2,
      K. 525 c. 1–5), o la nota larga como respiración sin silencio (K. 331, Patética, ♩. ♪).

### Lo que contradice el «manual»

- **Repetir.**
  - La Oda son 4 compases y dos notas cambiadas: 12 de 16 compases repiten el primer grupo.
  - K. 331 c. 5–6 = c. 1–2, y c. 2 = c. 1 una 2.ª abajo. En la Alla turca, la figura del círculo
    aparece siete veces en 8 compases. En K. 525, la llamada se repite literalmente dentro del compás.
  - Ninguno de estos temas «varía para no aburrir» en los primeros 8 compases.
- **Quedarse quieta.**
  - K. 331 tiene un ámbito de 7 semitonos (la4–mi5) en 8 compases; la Oda, una 5.ª (re5–la5) en 15 de 16
    compases.
  - K. 545 bordea en todas las capas (melodía 1̂–7̂–1̂ y 5̂–6̂–5̂, bajo do–re–do, do–si–do).
  - En los temas célebres el ámbito ancho no está en la frase: está entre frases (K. 331 guarda el la5
    para c. 18).
- **No coronar.** La Oda nunca pasa del la5. El clímax de la Patética dura una corchea débil. El único
  acontecimiento de la Oda es un descenso.
- **La nota repetida como estructura** (Oda, K. 331, K. 525): cada giro pasa por ella, y no es un
  relleno rítmico.
- **Disonancia o cromatismo en el sitio más visible y repetido.** El re♯ de Para Elisa está en las dos
  primeras notas. No es color: es el nombre. El re♯ de la Alla turca obedece a la regla de la figura
  (semitono debajo de cada pilar).
- **Sí, «de manual»:**
  - K. 545 por materiales: arpegio de tónica, escalas y Alberti. Se salva por dos 6.ªs, una cima de
    paso y la secuencia literal.
  - La Oda por contorno: grados y un arco por frase. Se salva por la repetición, las notas repetidas y
    una sola sorpresa, colocada en c. 12.
  - Es decir, el contorno «de manual» no es el problema. Lo que separa al maestro es cuánto repite y
    dónde pone su única excepción.
- **Contra el estudio de superficie:**
  - el arpegio aparece en cinco de siete temas, pero con alguna de las cuatro funciones del patrón 6;
  - la nota repetida falta en cuatro de siete temas;
  - Para Elisa tiene saltos de 5.ª o más en el 32 % de los intervalos, más que el pastiche medio, porque
    su melodía compuesta salta de registro en registro.
  - Las tres cifras dependen de cómo se mida (la línea más aguda). Para el compositor, la regla útil es
    la función del salto o del arpegio, no su frecuencia.


---

## Tanda C: romanticismo lírico

Fuentes: los `.ly` de `repertorio/temas/` para la línea, y la textura del corpus (`partitura_texto.py`, más las voces de las fuentes de Mutopia en `repertorio/corpus/fuentes-convertidas/`) para la armonía. Lo que va «(de memoria)» no está comprobado con la fuente. Alturas: do4 = do central. Columnas: **c.–t.** = compás–tiempo (en 12/8 y 6/8, compás/corchea); en «hace»: **C** = cumple, **A** = aplaza, **S** = sorprende.

### C1. Schumann, «Träumerei» op. 15 n.º 7

Fa mayor, 4/4; ♩ = 56 en el MIDI de la fuente (Schumann marcó 100, de memoria). Primera frase: anacrusa y c. 1–4. Las ligaduras de Schumann agrupan así: (do4 fa4~fa4) (mi4 fa4 la4 do5 fa5) (fa5 mi5 re5 do5 fa5) (sol4 la4 si♭4 re5) (fa4 sol4 la4 do5 sol4). Cada grupo empieza en una corchea débil y **sube**.

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | do4 | 0–4 | negra | (anacrusa sola) | 5.º grado | la 4.ª a la tónica | C |
| 2 | fa4 | 1–1 | blanca + corchea | I | fundamental | tras la 4.ª, seguir pronto | A: reposa 2½ tiempos en el grave |
| 3 | mi4 | 1–3½ | corchea | I | bordadura inferior | subir | S leve: retrocede un semitono para tomar impulso |
| 4–5 | fa4 la4 | 1–4, 4½ | corcheas | I | vuelta; del acorde | — | C: empieza el arpegio |
| 6 | do5 | 2–1 | corchea | I | del acorde | otra del acorde o reposo | C |
| 7 | fa5 | 2–1½ | corchea | I | del acorde; cierra la ligadura | tras una 11.ª de subida, compensar bajando | A |
| 8 | fa5 | 2–2 | blanca | IV (si♭2 arpegiado, fa3, re4 en el tenor) | nota común: de fundamental a 5.ª | bajar ya | A: **repite la nota** y deja que el acorde cambie debajo |
| 9 | mi5 | 2–4 | corchea | IV | de paso (tritono con el si♭) | bajar | C |
| 10 | re5 | 2–4½ | corchea | IV | del acorde | do5 | C |
| 11 | do5 | 3–1 | corchea | I6/4 (do3 la3 fa4) | del acorde | si♭4, la4: que siga la escala | C |
| 12 | fa5 | 3–1½ | corchea | I6/4 | del acorde | seguir bajando | **S**: el mismo salto do–fa del c. 2; vuelve el motivo, no la escala |
| 13 | sol4 | 3–2 | corchea | V7 (do3, mi4, si♭3 en el tenor) | 5.ª | algo cerca de fa5 | **S**: cae una 7.ª; otra ligadura, otro registro |
| 14–16 | la4 si♭4 re5 | 3–2½ a 3½ | corcheas | V7 → V9 | paso, 7.ª, 9.ª | que la 7.ª (si♭) baje | A: la 7.ª sube y salta a la 9.ª |
| 17 | fa4 | 3–4 | corchea | I6 (la2) | del acorde | — | cae una 6.ª: tercera ola, más grave |
| 18–20 | sol4 la4 do5 | 3–4½ a 4–1½ | corcheas | V → I | paso, acorde | — | sube otra vez |
| 21 | sol4 | 4–2 | blanca | V (bajo do3 re3 do3 si♭2) | 5.ª de V: semicadencia | re5, que la subida siga | S: cae una 4.ª y se para |

**Contrafácticos.**
- c. 1, fa4 de 2½ tiempos → fa4 negra y corcheas enseguida (lo que haría un LLM para «dar movimiento»). Se pierde el sueño: la larga en el grave es la mitad del gesto.
- c. 2, fa5 repetida en blanca → fa5 mi5 re5 do5 en corcheas, rellenando el salto. Se pierde la nota común que cambia de color (I → IV) y la quietud en la cima.
- c. 3, fa5 en 3–1½ → si♭4 (la escala que baja a la tónica). Se pierde la insistencia: do–fa suena tres veces en tres compases (do4–fa4, do5–fa5, do5–fa5) y por eso es un motivo.
- c. 3, sol4 tras fa5 → mi5 (por grado). Se pierde la segunda voz: el tema baja de registro **por salto** y vuelve a subir por grados.
- c. 6, la5 (do5–la5, una 6.ª) → fa5 otra vez, o una figura nueva. El maestro conserva el ritmo y solo agranda el intervalo: la cima del periodo sale del mismo gesto.

**Notas decisivas.** (1) **fa4 larga del c. 1**: la anacrusa-larga es el ritmo del nombre. (2) **fa5 del c. 2**, a la que se llega por el arpegio y que se queda en blanca: sin ella la subida no tiene meta. (3) **la5 del c. 6**: el mismo salto, una 3.ª más ancho; es la única sorpresa grande del periodo y está en su sitio (el 6.º de 8 compases). Las demás notas (mi4, la4, sol4–la4–si♭4) se pueden cambiar y el tema sigue reconociéndose.

**La línea interior.** Las cimas de los grupos bajan: fa5 (c. 2) → re5 (c. 3) → do5 (c. 4) → sol4 (semicadencia). Es una melodía compuesta al revés del manual: **cada grupo sube por grados y el descenso se hace por saltos entre grupos** (fa5 → sol4, re5 → fa4). En el segundo periodo la cima sube a la5 (c. 6) y baja cromáticamente: mi5 (c. 7) – mi♭5 – re5, con la♭4 (iv prestado) dentro. El tenor es otra melodía: en el c. 2 va con la soprano en el mismo ritmo, en 13.ª y 10.as (re4–do4–si♭3 bajo fa5–mi5–re5) y en el c. 3 se separa (la3 si♭3 la3 sol3 fa3 sol3). El bajo de fondo se queda en fa: fa2 dos compases enteros.

**El ritmo como gesto.** Pesan las largas: fa4 (2½ t), fa5 (2 t), sol4 (2 t), la5 (1½ t). Cada compás tiene una larga en el 1.º o 2.º tiempo y corcheas que suben hacia el siguiente: el compás se lee «llegada – impulso», y como las ligaduras empiezan tras el tiempo, la barra de compás se borra. Respira cada 4 compases: en el c. 4 (sol4 blanca y la anacrusa do4, que es el principio otra vez) y en el c. 8 (ritardando y silencio).

**La repetición.** La cabeza (do–fa larga – mi–fa–la–do) aparece en c. 1, 5, 9, 13 (sobre si♭), 17 y 21: seis veces en 24 compases, y con la repetición de c. 1–8, ocho. Lo que cambia es **un intervalo**, siempre en el mismo sitio (tras el do del 2.º compás de cada frase): 4.ª (c. 2), 6.ª (c. 6, cima la5), 3.ª menor (c. 10, do5–mi♭5, que lleva a sol menor), y la cabeza transportada a si♭ alcanza si♭5 (c. 14), la cima de la pieza. Los c. 17–20 = c. 1–4 nota por nota.

**El «nombre».** La anacrusa de 4.ª a una nota larga y la subida en corcheas por el acorde hasta la misma 4.ª una octava arriba. Es un **arpegio**: lo que el estudio atribuye al pastiche. La diferencia es que es uno solo, lento abajo y rápido arriba, con un mi4 que retrocede, y que no se cambia nunca.

### C2. Chopin, Nocturno op. 9 n.º 2

Mi♭ mayor, 12/8 (cuatro tiempos de negra con puntillo). Primera frase: anacrusa y c. 1–4. El bajo cae en la 1.ª corchea de cada tiempo, el acorde en la 2.ª y 3.ª. «c./n» = compás/corchea (1–12).

| # | nota | c./n | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | si♭4 | 0/12 | corchea | (anacrusa) | 5.º grado | 4.ª a mi♭5 | **S**: salta una 6.ª, a la 3.ª |
| 2 | sol5 | 1/1–4 | 4 corcheas | I | 3.ª | tras la 6.ª, bajar por grado | A: se queda, y pasa al 2.º tiempo |
| 3 | fa5 | 1/5 | corchea | vii°7 sobre pedal de mi♭ (re la♭ do♭) | del acorde | seguir bajando | C |
| 4 | sol5 | 1/6 | corchea | vii°7/pedal | bordadura (vuelta) | mi♭5 | A: vuelve atrás |
| 5 | fa5 | 1/7–9 | negra con puntillo | I | **apoyatura** en tiempo fuerte | que baje ya a mi♭ | A: la sostiene un tiempo entero |
| 6 | mi♭5 | 1/10–11 | negra | I sobre re2 (bajo de paso) | resolución | — | C, pero el re del bajo de paso forma con ella una 9.ª menor |
| 7 | si♭4 | 1/12 | corchea | I/re | anacrusa otra vez | — | C: el mismo arranque |
| 8 | sol5 | 2/1–2 | negra | V7/ii (do mi sol si♭) | 5.ª | otra larga, como en c. 1 | C, pero más corta: la frase acelera |
| 9 | do5 | 2/3 | corchea | V7/ii | fundamental | — | S: cae una 5.ª |
| 10 | do6 | 2/4–5 | negra | V7/ii | fundamental | — | **S**: sube una 8.ª |
| 11 | sol5 | 2/6 | corchea | V7/ii | 5.ª | — | cae una 4.ª |
| 12 | si♭5 | 2/7–9 | negra con puntillo | vii°7/ii sobre fa (mi sol si♭ re♭) | del acorde | — | C |
| 13–14 | la♭5 sol5 | 2/10–12 | negra, corchea | ii (fa menor) | 3.ª, de paso | fa5 | C |
| 15 | fa5 | 3/1–3 | negra con puntillo | V7 (si♭) | 5.ª | — | C |
| 16–17 | sol5 re5 | 3/4–6 | negra, corchea | V7/vi (sol/si) | fundamental, 5.ª | — | C: círculo de quintas |
| 18 | mi♭5 | 3/7–9 | negra con puntillo | vi (do menor) | 3.ª | — | C: la tónica, pero sobre vi |
| 19 | do5 | 3/10–12 | negra con puntillo | vii°7/V (la do mi♭ sol♭) | del acorde | — | C |
| 20 | si♭4 | 4/1 | corchea | V con 4.ª (si♭ mi♭ fa la♭) | fundamental | subir por grado a la cadencia | — |
| 21 | re6 | 4/2 | corchea | V | 3.ª | — | **S**: salto de 10.ª a la cima absoluta, en corchea débil |
| 22–28 | do6 si♭5 la♭5 sol5 la♭5 do5 re5 | 4/3–6 | corchea y semicorcheas | V → V7 | paso; la♭5→do5 cae una 6.ª | — | baja en escala, salta y llega por la sensible |
| 29 | mi♭5 | 4/7–9 | negra con puntillo | I | tónica: cadencia perfecta | — | C |

**Contrafácticos.**
- Anacrusa si♭4 → **mi♭5** (la 4.ª a la tónica, lo «correcto»). Se pierde el suspiro de bel canto: el salto de 6.ª a la 3.ª es la primera palabra.
- c. 1, sol5 de 4 corcheas → sol5 fa5 mi♭5 re5 mi♭5, moviéndose cada corchea. Se pierde la espera; el adorno fa–sol–fa no se entendería como vacilación.
- c. 1/7, **fa5** en el tiempo fuerte sobre I → mi♭5 consonante. Se pierde la apoyatura que hace que la tónica llegue tarde (y luego sobre un re en el bajo).
- c. 2, do5–do6 → sol5 la♭5 si♭5 do6 en escala. Se pierde el salto de octava: el gesto vocal.
- c. 4, si♭4–re6 → fa5 mi♭5 re5 mi♭5. Se pierde la única sorpresa grande de la frase, colocada justo antes de la cadencia.

**Notas decisivas.** (1) **sol5 del c. 1**, con su salto de 6.ª y su duración: el principio del tema es esa espera. (2) **fa5 en 1/7**, la apoyatura del 3.er tiempo: es la que hace del compás un suspiro 3̂–2̂–1̂. (3) **do6 del c. 2**: el salto de octava. Re6 (c. 4) es sorprendente pero sustituible; los adornos de c. 5–8 se cambian en cada vuelta sin que el tema deje de oírse.

**La línea interior.** El c. 1 ya es la frase entera en miniatura: sol5 (3̂) – fa5 (2̂) – mi♭5 (1̂). Los c. 2–4 la amplían: sol5 (3̂) se prolonga con su bordadura la♭5 (sobre ii) y con la octava do5–do6, que es una melodía compuesta (una voz alta do6–si♭5–la♭5–sol5 y una baja do5 que la sostiene); fa5 (2̂, c. 3, sobre V7) pasa por el círculo de quintas hasta mi♭5 sobre vi, que no cierra; el cierre real llega en c. 4 por la sensible re5. El bajo baja por grados en cada compás (mi♭–re, do–fa, si♭–si–do–la).

**El ritmo como gesto.** Las largas (sol5, fa5, si♭5, fa5, mi♭5) caen en los tiempos; las corcheas sueltas son anacrusas o saltos (si♭4, do5, sol5, re5): **lo largo es grado y lo corto es salto**. Solo hay semicorcheas en el c. 4, en la bajada a la cadencia. Respira una vez, en el c. 4 (negra con puntillo y silencio); dentro de la frase, la anacrusa si♭4 repetida (0/12 y 1/12) es una respiración sin silencio: el tema vuelve a tomar aire con la misma nota.

**La repetición.** La forma es A (c. 1–4), A′ (5–8), B (9–12), A″ (13–16). A′ conserva las notas de los tiempos y adorna lo de en medio (gruppettos, escalas cromáticas). Literal: c. 14 = c. 6 y c. 15 = c. 7. Y c. 7 = c. 3 salvo un detalle: la negra sol5 se parte en **sol5 sol5**, una nota repetida. Lo que cambia es la superficie y, en la última vuelta (c. 16), la bajada a la cadencia, que se hace cromática (do♯6 do6 si5 si♭5 la5 la♭5): el adorno crece a cada vuelta y la melodía no.

**El «nombre».** La 6.ª ascendente a sol5 y el fa–sol–fa que vacila antes de caer a mi♭. Dos segundos bastan porque las 6 primeras notas giran en torno a dos alturas.

### C3. Mendelssohn, Canción sin palabras op. 19 n.º 6, «Venetianisches Gondellied»

Sol menor, 6/8, *Andante sostenuto*. La mano izquierda mece (sol2 – acorde – re3) desde el c. 1; un preludio (c. 3–5) canta re4 – fa4 – mi♭4 – re4 en negras con puntillo. La melodía va en terceras y sextas (el dúo de gondoleros); se analiza la voz alta. Primera frase: anacrusa y c. 8–11; segunda: c. 12–17.

| # | nota | c./n | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | re5 | 7/6 | corchea | i (pedal de sol) | 5.ª, anacrusa | bajar por grado | C |
| 2 | do5 | 8/1–2 | negra | V7 sobre pedal de tónica (la do re, fa♯ arriba) | 7.ª | si♭4 | C |
| 3 | si♭4 | 8/3 | corchea | V7/pedal | de paso | la4 | C |
| 4 | la4 | 8/4–5 | negra | V7/pedal | 5.ª | sol4 | C |
| 5 | do5 | 8/6 | corchea | V7/pedal | 7.ª (sube 3.ª) | sol4, cerrar la escala | **A**: vuelve atrás; el compás acaba como empezó |
| 6 | si♭4 | 9/1–2 | negra | i | 3.ª: la 7.ª resuelve | — | C |
| 7 | la4 | 9/3 | corchea | i | de paso | — | C |
| 8 | sol4 | 9/4–5 | negra | i | fundamental | parar: la escala re5→sol4 está completa | C |
| 9 | re4 | 9/6 | corchea | i | 5.ª (cae 4.ª) | quedarse en sol | **S**: sigue cayendo; la frase no cierra en la tónica |
| 10 | mi♭4 | 10/1–2 | negra | iv6/4 sobre pedal (do mi♭ sobre sol) | 3.ª de iv = 6.º grado menor | volver a sol | S: sube un semitono y se queda |
| 11 | mi♭4 | 10/3 | corchea | iv6/4 | repetición | moverse | A |
| 12 | mi♭4 | 10/4 | semicorchea | iv6/4 | repetición (3.ª vez) | — | A |
| 13–14 | fa4 sol4 | 10/4½–5 | semicorchea, corchea | iv6/4 | de paso; 5.ª de iv | seguir subiendo | — |
| 15 | mi♭4 | 10/6 | corchea | iv6/4 | 3.ª de iv | re4 | C |
| 16 | re4 | 11/1–6 | blanca con puntillo | i | 5.ª: el 6.º menor cae al 5.º | — | C: cierra en la 5.ª, abierto |
| 17–23 | re5 do5 si♭4 la4 do5 si♭4 la4 sol4 | 11/6 – 13/3 | igual que 1–8 | igual | igual | — | literal |
| 24 | sol4 | 13/4 | corchea | i | repetición de sol4 | re4, como en c. 9 | **S**: repite sol4 y sube |
| 25–30 | la4 si♭4 do♯5 re5 fa5 mi5 | 13/6 – 14/5 | corcheas | i → V/v | escala y bordadura | — | sube una 9.ª en total |
| 31 | la5 | 15/1–2 | negra (*sfz*) | v (re menor) | 5.ª, cima | — | cima breve: baja enseguida fa5 re5 … la4 |

**Contrafácticos.**
- c. 8/6, do5 → sol4 (terminar la escala). Se pierde el vaivén: la línea da dos pasos abajo y uno arriba, como el remo, y la escala se convierte en escalera (do–si♭–la, do–si♭–la–sol).
- c. 9/6, **re4** → la frase acaba en sol4. Se pierde la caída abierta de una octava entera (re5 → re4), que deja la frase en el agua.
- c. 10, **mi♭4 mi♭4 mi♭4** → mi♭4 fa4 sol4 la4 o mi♭4 re4 do4. Se pierde el lamento: el 6.º menor dicho tres veces, como una sílaba cantada sobre una sola altura.
- c. 11, re4 de compás entero → corcheas de relleno. Se pierde la respiración (la izquierda sigue meciendo: la quietud es de la voz, no de la música).
- c. 13/4, la segunda frase: un LLM la variaría desde el principio. El maestro repite compás y medio exacto y se desvía donde la primera cayó: repite sol4 y sube.

**Notas decisivas.** (1) **mi♭4 repetido del c. 10**: es el único color modal de la frase y es lo que se canta. (2) **re4 de 9/6**: la caída que no cierra; con sol4 la frase sería un ejercicio de escala. (3) **do5 de 8/6**: el paso atrás que hace mecerse la escala. El preludio ya ha dicho (3) y (1)–(2) antes de que empiece la melodía: re4 fa4 mi♭4 re4 es el final de la frase, oído antes que su principio.

**La línea interior.** La voz alta es una sola escala de 5̂ a 1̂ (re5 do5 si♭4 la4 sol4), con un do5 de retroceso, más el descenso al 5̂ grave y la bordadura mi♭–re: re5 | do5–la4 (V7) | si♭4–sol4 (i) | mi♭4 (iv) | re4. La voz baja del dúo va en terceras (si♭4 la4 sol4 fa♯4 la4 | re4 do4 si♭3) y se abre a sexta en el c. 9; en el c. 10 las dos voces están en do4–mi♭4, casi en unísono de color. Debajo, la pedal de sol no se mueve en cuatro compases: la armonía (V7, i, iv) cambia sobre ella.

**El ritmo como gesto.** Negra–corchea (larga–corta) en c. 8 y 9: es el ritmo de la mano izquierda, la góndola. El c. 10 es el único con semicorcheas, justo en el lamento; el c. 11, una blanca con puntillo. Respira cada 4 compases y siempre en la misma nota grave (re4), con la anacrusa re5 una octava arriba para volver a empezar: la respiración es un salto de octava.

**La repetición.** c. 12–13 (hasta 13/3) = c. 8–9 literal. Después, la desviación en el punto exacto de la primera caída (patrón 3 de `gramatica.md`). Más adelante, c. 19 = c. 20 (do5 sol4 la♭4 si4, dos veces) y c. 22–23 insisten en mi♭5 tres veces (mi♭5 la4 mi♭5 la4 | mi♭5, un tritono que oscila). El motivo del preludio (5̂–♭6̂–5̂) vuelve en c. 10–11 y, transportado, en c. 22–24: mi♭5 sobre el vii°7 de V (fa♯ la do mi♭, *pp*) que baja a re5 (del texto de la fuente; la armonía exacta de c. 24 no la he comprobado).

**El «nombre».** Una escala que baja en terceras al paso de la barca, y el mi♭ que se queda. Lo que se recuerda es el ritmo largo–corto y la caída a re.

### C4. Schubert, Impromptu D 899 n.º 3 en sol♭ mayor

Sol♭ mayor, 4/2 (cuatro blancas; t. en blancas), *Andante*. La mano derecha lleva a la vez la melodía y un arpegio continuo en tresillos de corchea (sol♭3–si♭3–re♭4…); el bajo, en redondas y blancas. Primera frase: c. 1–4; segunda: c. 5–8. La melodía es un *lied* sin palabras.

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | si♭4 | 1–1 | redonda | I | 3.ª | — | empieza sin anacrusa, en la 3.ª |
| 2 | si♭4 | 1–3 | blanca | I | repetición | moverse | A |
| 3 | si♭4 | 1–4 | blanca | I | repetición | moverse | A |
| 4 | si♭4 | 2–1 | redonda | vi (mi♭ menor) | nota común: de 3.ª de I a 5.ª de vi | moverse por fin | **A**: 4.ª vez; cambia el acorde, no la nota |
| 5 | sol♭4 | 2–3 | redonda | vi | 3.ª | — | cae una 3.ª: el primer movimiento, a los 6 tiempos de la pieza |
| 6 | la♭4 | 3–1 | redonda | ii6 (la♭ menor sobre do♭) | fundamental | — | C: sube grado |
| 7 | sol♭4 | 3–3 | negra | V7 (re♭) | apoyatura de 4.ª | fa4 | C |
| 8–10 | fa4 mi♭4 re♭4 | 3–3½ a 4½ | negras | V7 | 3.ª, de paso, fundamental | — | C: bajada en negras, lo más grave del tema |
| 11 | sol♭4 | 4–1 | blanca | I6 (si♭ en el bajo) | fundamental | — | sube una 4.ª |
| 12 | si♭4 | 4–2 | blanca | vii∅7/V (do♮ mi♭ sol♭ sobre sol♭) | 7.ª del acorde | — | sube una 3.ª: vuelve a la nota inicial |
| 13 | la♭4 | 4–3 | blanca con puntillo | V | 5.ª; la 7.ª resuelve | — | C: semicadencia |
| 14 | la♮4 | 4–4½ | negra | V | **cromática de paso** | la♭ quieto o sol♭ | **S**: la única alteración, que empuja a si♭ |
| 15–18 | si♭4 ×3 | 5 | = c. 1 | I | — | — | literal |
| 19 | si♭4 | 6–1 | redonda | vi | = c. 2 | — | literal |
| 20 | sol♭4 | 6–3 | **blanca** | vi | 3.ª | redonda, como en c. 2 | A: la mitad |
| 21 | fa4 | 6–4 | blanca | V7/vi (si♭ fa la♭ re♮) | 5.ª | — | **S**: la desviación, en el mismo sitio |
| 22 | mi♭4 | 7–1 | blanca | VI de mi♭ = IV (do♭) | 3.ª | mi♭ menor (resolver el V7/vi) | S: resolución rota |
| 23 | la♭4 | 7–2 | blanca | ii (la♭ menor) | fundamental | — | sube una 4.ª |
| 24–27 | sol♭4 fa4 mi♭4 fa4 | 7–3 a 4½ | negras | V | apoyatura, 3.ª, de paso, 3.ª | re♭4, como en c. 3 | A: gira y no baja |
| 28 | la♭4 | 8–1 | redonda | V7 sobre pedal de tónica | 2̂ (5.ª de V7, 9.ª contra el bajo) | sol♭ ya | A: 4 tiempos |
| 29 | sol♭4 | 8–3 | redonda | I | tónica | — | C: cadencia perfecta |

**Contrafácticos.**
- c. 1–2, si♭4 cuatro veces → si♭4 do5 re♭5 do5 (un arco). Se pierde el canto llano: la melodía recita y la armonía se mueve debajo (I → vi bajo la misma nota).
- c. 4, **la♮4** → la♭4 redonda (o la♭–sol♭). Se pierde la única alteración del periodo; sin ella la vuelta de si♭4 en c. 5 no se «empuja».
- c. 6, sol♭4–**fa4** → sol♭4 redonda, como en c. 2. Se pierde la desviación: el V7/vi que no resuelve (c. 7 va a do♭) y obliga a la segunda frase a cadenciar.
- c. 8, la♭4 de 4 tiempos → la♭4 negra y sol♭4. Se pierde la llegada lenta: el 2̂ sostenido sobre la pedal de tónica es la cadencia que ya está en casa.
- c. 12 (fuera de la tabla), **fa♭5** → mi♭5 directo. Ver la línea.

**Notas decisivas.** (1) **los cuatro si♭4 iniciales** (con el cambio a vi bajo el cuarto): son el tema. (2) **la♮4 del c. 4**: la única nota que no es de la escala, colocada en la costura. (3) **fa4 del c. 6**: una nota que convierte la repetición en consecuente. Son tres sitios de una sola nota; lo demás es casi una escala.

**La línea interior.** La reducción es la del periodo de manual: si♭4 (3̂) prolongado c. 1–2 → la♭4 (2̂, c. 3–4) ∥ si♭4 (3̂, c. 5) → la♭4 (2̂, c. 8) → sol♭4 (1̂). Es la «interrupción» de libro (3̂–2̂ ∥ 3̂–2̂–1̂). Las negras de c. 3 (sol♭ fa mi♭ re♭) son una voz interior que baja una 5.ª para que la melodía vuelva a empezar desde abajo (sol♭4–si♭4 en c. 4). El ámbito del periodo es re♭4–si♭4, **una 6.ª**: muy estrecho. La cima se guarda: la sección siguiente sube por grados la♭4 (c. 9) – si♭4 – re♭5 (c. 10) – do♭5 – re♭5 (c. 11) – **fa♭5** (c. 12), que es la 7.ª del V7/IV que llega tarde, por salto, sobre do♭ (IV), y cae a mi♭5. En c. 10 y c. 12 el mismo ritmo (apoyatura de 3 negras, resolución de 1, la resolución repetida en redonda): re♭5–do♭5–do♭5, fa♭5–mi♭5–mi♭5.

**El ritmo como gesto.** Redondas y blancas sobre tresillos constantes: la melodía no lleva el movimiento, se lo da la mano derecha por dentro. Las negras solo aparecen hacia la cadencia (c. 3, c. 4, c. 7): **el ritmo se acelera al final de cada frase** (c. 1: r b b; c. 2: r r; c. 3: r n n n n; c. 4: b b b. n). No hay un solo silencio en la melodía: respira con las redondas largas y con la llegada de la armonía (V en c. 4, I en c. 8).

**La repetición.** Cinco si♭4 seguidos en c. 1–2; c. 5 = c. 1; c. 6 = c. 2 durante 6 tiempos y se desvía en los dos últimos. En la sección B, la resolución se repite (do♭5 do♭5, mi♭5 mi♭5 mi♭5). De memoria: el tema vuelve después igual, con la misma figuración.

**El «nombre».** Una nota repetida en valores largos sobre el arpegio que ondula. Es una melodía casi inmóvil, como la de Satie (C7), pero aquí la armonía cambia bajo la nota y el bajo se mueve.

### C5. Brahms, Vals op. 39 n.º 15

La♭ mayor, 3/4. La mano derecha canta en sextas y terceras (do5 sobre mi♭4, la♭4 sobre do4); se analiza la voz alta. c. 1–8; c. 9–16 los repiten.

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | do5 | 1–1 | negra con puntillo | I | 3.ª | — | — |
| 2 | la♭4 | 1–2½ | corchea | I | fundamental (cae 3.ª) | — | C |
| 3 | la♭4 | 1–3 | corchea | I | **nota repetida** | moverse | A |
| 4 | do5 | 1–3½ | corchea | I | 3.ª (vuelve) | — | la célula se cierra donde empezó y enlaza con el do5 del c. 2 |
| 5–8 | do5 la♭4 la♭4 do5 | 2 | = c. 1 | I (bajo la♭1) | — | variar | **literal**; solo baja una octava el bajo |
| 9 | re♭5 | 3–1 | corchea | IV6/4 (re♭ fa sobre la♭) | fundamental | — | sube grado |
| 10–11 | mi♭5 re♭5 | 3–1½, 1¾ | semicorcheas | IV6/4 | bordadura superior | — | las únicas semicorcheas |
| 12 | do5 | 3–2 | negra | IV con 7.ª mayor (re♭ fa abajo; mi♭ la♭ do arriba) | el I de la derecha sobre el IV de la izquierda: apoyatura de acorde | re♭ | C en la melodía, S en el acorde |
| 13 | si♭4 | 3–3 | negra | IV con 6.ª (re♭ fa la♭ si♭) | 6.ª añadida | la♭4 | A: no resuelve abajo, sube a do5 |
| 14–16 | do5 la♭4 la♭4 | 4–1 a 3 | = c. 1 | I | — | — | literal |
| 17 | mi♭5 | 4–3½ | corchea | I | 5.ª | do5, como en c. 1–2 | **S**: la única nota cambiada; sube una 5.ª y abre la segunda mitad |
| 18 | fa5 | 5–1 | negra con puntillo | vi7 (fa la♭ do mi♭) | fundamental | — | C |
| 19–20 | do5 do5 | 5–2½, 3 | corcheas | vi7 | 5.ª, repetida | — | la célula, ahora con salto de 4.ª |
| 21 | mi♭5 | 5–3½ | corchea | vi7 | 7.ª | — | C |
| 22–25 | fa5 do5 do5 mi♭5 | 6 | = c. 5 | vi7 | — | variar | literal |
| 26 | sol5 | 7–1 | corchea | iii6 (do menor sobre mi♭) | 5.ª; **cima** | larga en la cima | S: la cima es una corchea |
| 27 | fa5 | 7–1½ | corchea | iii6 | de paso | — | C |
| 28 | mi♭5 | 7–2 | negra | iii6 | 3.ª | — | C |
| 29 | re5 | 7–3 | negra | V7/iii (sol si♮ re fa) | 5.ª | do5 | C |
| 30 | mi♭5 | 8–1 | negra con puntillo | iii (do menor) | 3.ª | do5 (la tónica nueva) | A: cierra en la 3.ª, que es la 5.ª de la♭ |
| 31–33 | sol4 sol4 do5 | 8–2½ a 3½ | corcheas | iii | 5.ª repetida, fundamental | — | la célula con salto de 6.ª; do5 enlaza con el do5 del c. 9 |

**Contrafácticos.**
- c. 1, **la♭4 la♭4** → sol4 la♭4 o la♭4 si♭4 (moverse). Se pierde el balanceo: la nota repetida es el paso de baile, y el salto de vuelta (la♭4–do5) es el giro.
- c. 2 = c. 1 → una secuencia o una variante. Se pierde la sencillez de canción de cuna: el gesto se dice dos veces antes de seguir.
- c. 4/3½, **mi♭5** → do5 (literal) o una frase nueva. Una sola nota cambiada en el sitio conocido decide adónde va la segunda mitad (fa menor).
- c. 7, sol5 corchea → sol5 negra con puntillo (coronar). Se pierde la ligereza: la cima pasa de largo y lo largo es la llegada, mi♭5 en c. 8.
- c. 8, cadencia en do menor (iii) → cadencia en mi♭ (V) o en la♭. Se pierde la sombra; y mi♭5, al ser 5.ª de la♭, ya prepara la vuelta.

**Notas decisivas.** (1) **la♭4 la♭4 del c. 1**: con dos notas distintas el vals no se mece. (2) **mi♭5 de 4–3½**: la nota que convierte cuatro compases quietos en una subida (mi♭5–fa5–sol5). (3) **mi♭5 del c. 8** sobre do menor: el destino. La bordadura re♭5–mi♭5–re♭5 del c. 3 es ornamental: se podría quitar.

**La línea interior.** Dos capas. Arriba, las negras con puntillo: do5 do5 re♭5 do5 | fa5 fa5 sol5 mi♭5, una bordadura (do–re♭–do) y después una subida por grados mi♭5 (c. 4, la corchea) – fa5 – sol5 que vuelve a mi♭5. Abajo, el brazo bajo de la célula se queda quieto (la♭4, la♭4, …; do5, do5; sol4). Es una melodía compuesta de dos voces, una que sube y otra que repite. Cada célula acaba con una corchea que es anacrusa del compás siguiente (do5 → do5, mi♭5 → fa5): el vals no se para en la barra.

**El ritmo como gesto.** Negra con puntillo + tres corcheas en 6 de 8 compases; los c. 3 y 7 (el 3.º de cada cuatro) cambian a corcheas y negras: el único contraste rítmico está en el mismo sitio de cada mitad. No hay silencios: respira la negra con puntillo de cada 1.er tiempo. Lo largo es siempre la nota de arriba; lo corto, la repetida.

**La repetición.** c. 2 = c. 1; c. 6 = c. 5; c. 4 = c. 1 salvo la última corchea; c. 5–8 son c. 1–4 una 4.ª arriba con los intervalos de la célula agrandados (3.ª, 4.ª, 6.ª abajo: do–la♭, fa–do, mi♭–sol). c. 9–16 = c. 1–8 (cambia la última nota). La sección B (c. 17–24) sigue con la misma célula sobre mi♭7, la♭, la♭7, re♭: el ritmo de la célula está en unos 20 de 24 compases.

**El «nombre».** «do — la♭ la♭ do» en sextas: una larga y una nota repetida que rebota. Es casi una canción de cuna: dos alturas y un ritmo bastan para reconocerlo.

### C6. Fauré, *Sicilienne* op. 78

Sol menor, 6/8 (siciliana), versión de violonchelo y piano (`repertorio/sicilienne-faure.ly`). Primera frase: anacrusa y c. 2–5; segunda: c. 6–9. «c./n» = compás/corchea (1–6).

| # | nota | c./n | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| 1 | re3 | 1/6 | corchea | i | 5.ª, anacrusa | sol3 | C |
| 2–3 | sol3 si♭3 | 2/1–3 | negra, corchea | i | del acorde | — | C: arpegio |
| 4–5 | re4 sol4 | 2/4–6 | negra, corchea | i7 (fa3 en el bajo) | del acorde | — | C: el arpegio sigue |
| 6 | si♭4 | 3/1 | corchea con puntillo | mi∅7 (mi♮3 sol si♭ re) | del acorde: la cima | tras el arpegio, que se quede | C, pero el bajo bajó a mi♮: la cima se oscurece |
| 7–8 | la4 sol4 | 3/2½, 3 | semicorchea, corchea | mi∅7 | de paso, del acorde | seguir bajando | C |
| 9 | la4 | 3/4–5 | negra | v6 (re menor sobre fa) | 5.ª | fa♯4 o sol, hacia la cadencia | **A**: vuelve arriba: bordadura sol–la |
| 10 | re4 | 3/6 → 4/1 | corchea ligada a corchea con puntillo | v6 → III (si♭) | fundamental → 3.ª | — | S: cae una 5.ª y se liga por encima de la barra |
| 11 | do4 | 4/2½ | semicorchea | III (do = 9.ª) | bordadura inferior | — | — |
| 12 | mi4 | 4/3 | corchea | do7/si♭ (mi♮) | 3.ª del acorde | re4 | doble bordadura re–do–mi–re |
| 13–15 | re4 do4 mi4 | 4/4–6 | = 4/1–3 | III → do7/si♭ | — | variar, bajar a la cadencia | **literal**: medio compás repetido |
| 16 | re4 | 5/1–4 | negra con puntillo + corchea | V (re mayor) | fundamental: semicadencia | — | C; silencio de corchea, respira |
| 17–20 | re3 sol3 si♭3 re4 | 5/6 – 6/4 | = 1–4 | i | — | — | literal |
| 21 | fa4 | 6/6 | corchea | i7 | 7.ª | sol4, como en c. 2 | **S**: la cima del arpegio baja un grado |
| 22–25 | la♭4 sol4 fa4 sol4 | 7/1–5 | ritmo del c. 3 | fa menor 7/mi♭ → sol7/re (si♮) | 3.ª de fa menor; la♭ = 9.ª menor de sol7 | si♭4 la4 sol4 la4 | **S**: el c. 3 entero un tono abajo; la♭ es la nota cambiada |
| 26 | sol3 | 7/6 → 8/1 | síncopa | sol7 → do7 | fundamental | re4 (caer una 5.ª, como en c. 3) | S: cae una 8.ª |
| 27–28 | fa♯3 la3 | 8/2½, 3 | semicorchea, corchea | do7 (mi♮) → do menor 7 | bordadura; la♮ = 6.ª dórica | — | el c. 4 una 5.ª abajo |
| 29–30 | sol3 fa♯3 | 8/4–5 | corchea con puntillo, semicorchea | re7 | apoyatura de 4.ª → 3.ª | — | — |
| 31 | si♭3 | 8/6 | corchea | re7 | 6.ª menor = anticipación de la 3.ª de i | la3, como en c. 4 | S: la célula cambia su última nota |
| 32 | sol3 | 9/1 | larga | i | tónica: cadencia perfecta | — | C |

**Contrafácticos.**
- c. 2, el arpegio sol3–si♭4 → si♭3 do4 re4 mi♭4 (escala). Aquí el «correcto» del LLM y el maestro coinciden: Fauré arpegia. Lo que lo salva es que el arpegio es **la anacrusa** de la melodía, va en ritmo de siciliana (larga–corta) y no vuelve a aparecer en la frase.
- c. 3/4, **la4** → fa♯4 o sol4 (seguir bajando). Se pierde el vaivén: la línea vuelve a subir antes de caer.
- c. 4, **re4 do4 mi4 | re4 do4 mi4** → re4 do4 si♭3 la3 (bajar a la cadencia). Se pierde el balanceo: la melodía gira sobre sí misma medio compás y medio compás, y la cadencia se aplaza.
- c. 6, **fa4** en lugar de sol4. Con sol4 sería una repetición sin destino; con fa4, el acorde ya es sol menor con 7.ª y lleva a fa menor.
- c. 7, **la♭4** → si♭4 (literal) o la4. Se pierde el oscurecimiento: el consecuente es el antecedente un tono abajo y la♭ es la nota que lo dice.

**Notas decisivas.** (1) **si♭4 del c. 3**, la cima con ritmo con puntillo (corchea con puntillo–semicorchea–corchea): es el gesto de la siciliana. (2) **re4 sincopado y re–do–mi–re del c. 4**: el giro que se repite; si baja por grado, desaparece el balanceo. (3) **la♭4 del c. 7**: la nota cambiada en el sitio conocido (ya en `gramatica.md`, patrón 2).

**La línea interior.** El arpegio es la subida a la nota real; la línea es si♭4 (3̂, c. 3) – la4 (2̂) – re4 (5̂ abajo, prolongado por la doble bordadura) – re4 sobre V: una interrupción en 2̂/V. El consecuente: (fa4) – la♭4 (♭2̂ de paso, color frigio) – sol4 – sol3 – fa♯3 (7̂) – sol3 (1̂). Es melodía compuesta: cada salto abajo (la4 → re4, sol4 → sol3) pasa a la voz baja, donde están las bordaduras; la voz alta (si♭–la, la♭–sol) solo dice dos notas por frase. Los acordes no son los obvios: mi♮ en el bajo bajo la cima (mi∅7), do7 con mi♮ en c. 4 y c. 8 (6.ª dórica), fa menor 7 y sol7 en c. 7.

**El ritmo como gesto.** Una sola figura, la de la siciliana (corchea con puntillo, semicorchea, corchea; o negra, corchea), en todos los compases salvo los de llegada (c. 5, c. 9). La síncopa sobre la barra (re4 en c. 3–4, sol3 en c. 7–8) retiene el aire justo antes de la célula que gira. Respira cada 4 compases, con nota larga y silencio de corchea, y vuelve a tomar la anacrusa re3.

**La repetición.** Medio compás literal (c. 4). La segunda frase es la primera con **tres notas cambiadas** (fa4, la♭4 y si♭3) y el resto transportado por grados. Luego, c. 10–11: el piano toma la melodía en octavas (cambio de portador) y c. 12–14 = c. 4–6 nota por nota en el violonchelo. En 14 compases, la misma frase suena tres veces (una de ellas, transportada y con tres notas cambiadas).

**El «nombre».** El arpegio en larga–corta que sube a si♭4 y el si♭–la–sol con puntillo, seguido del re–do–mi–re que se mece.

### C7. Satie, *Gymnopédie* n.º 1

Re mayor sobre una alternancia fija: sol maj7 (sol2 | si3 re4 fa♯4) en los compases impares y re maj7 (re2 | la3 do♯4 fa♯4) en los pares; el bajo en el 1.er tiempo, el acorde en el 2.º. 3/4, *Lent et douloureux*. Cuatro compases de introducción; la melodía, c. 5–12 de la obra (c. 1–8 del `.ly` de `temas/`).

| # | nota | c.–t. | dur. | acorde | función | qué espera el oído | hace |
|---|---|---|---|---|---|---|---|
| — | silencio | 5–1 | negra | sol maj7 | — | que la melodía entre en el 1.er tiempo | **S**: el 1.er tiempo es del bajo |
| 1 | fa♯5 | 5–2 | negra | sol maj7 | **7.ª mayor** | una nota del triado | S: empieza en la disonancia, que ya estaba en el acorde |
| 2 | la5 | 5–3 | negra | sol maj7 | 9.ª | — | sube una 3.ª: ninguna nota del triado |
| 3 | sol5 | 6–1 | negra | re maj7 | 4.ª (11.ª) en el tiempo fuerte | fa♯5 | C: apoyatura que resuelve |
| 4 | fa♯5 | 6–2 | negra | re maj7 | 3.ª | — | C |
| 5 | do♯5 | 6–3 | negra | re maj7 | 7.ª mayor | mi5 (bajar por grado) | **S**: cae una 4.ª a otra 7.ª |
| 6 | si4 | 7–1 | negra | sol maj7 | 3.ª | — | C |
| 7 | do♯5 | 7–2 | negra | sol maj7 | **♯11 (lidio)** | la4 o re5 por salto | S: bordadura que da el color modal |
| 8 | re5 | 7–3 | negra | sol maj7 | 5.ª | — | C |
| 9 | la4 | 8–1 | blanca con puntillo | re maj7 | 5.ª | sol4 o fa♯4 por grado | cae una 4.ª y se queda un compás |
| 10 | fa♯4 | 9–1 → 12–3 | 4 blancas con puntillo ligadas | sol maj7 → re maj7 → sol maj7 → re maj7 | 7.ª mayor → 3.ª → 7.ª → 3.ª | una cadencia (mi4–re4) o que siga | **A**: se queda 12 tiempos; la nota no cambia, cambia lo que significa |

**Contrafácticos.**
- c. 5, entrar en el 1.er tiempo (fa♯5 en 5–1). Se pierde la flotación: el bajo tiene el tiempo fuerte y la melodía entra con el acorde, en el 2.º, como una voz más del acorde.
- c. 5, empezar en una nota del triado (re5 o si4 sobre sol). Se pierde el color: todas las notas largas o de entrada son 7.as, 9.as o 3.as, nunca la fundamental del bajo.
- c. 6, **do♯5** → mi5 (por grado). Se pierde la caída de 4.ª que abre el segundo arco, más grave.
- c. 7, **do♯5** → la4 o re5 directamente. Se pierde el lidio: el do♯ (♯4 sobre sol) es lo que separa este sol maj7 de uno corriente.
- c. 9–12, **fa♯4 cuatro compases** → mi4 re4 (cerrar). Se pierde lo que la hace célebre: la frase acaba en una nota que no termina.

**Notas decisivas.** (1) **fa♯5 del 2.º tiempo del c. 5**: la entrada tardía en la 7.ª. (2) **sol5–fa♯5 del c. 6**: la única disonancia en un tiempo fuerte, el «doloroso» del título. (3) **fa♯4 de 12 tiempos**: la mitad de la frase es esa nota. Si se cambian, queda una melodía de manual en negras.

**La línea interior.** La superficie va casi toda por grados (7 de 9 intervalos son 2.as o 3.as; los otros dos, 4.as que bajan), pero la reducción es **un arpegio de re mayor que baja una octava en ocho compases**: fa♯5 (c. 5–6) – re5 (c. 7) – la4 (c. 8) – fa♯4 (c. 9–12). Lo que el pastiche haría en un compás (arpegiar el acorde), Satie lo hace con el esqueleto de toda la frase. Es melodía compuesta: un primer arco alto que gira en torno a fa♯5 (fa♯ la sol fa♯) y un segundo, una 4.ª más grave, en torno a do♯5 (do♯ si do♯ re). El bajo no conduce: alterna dos acordes que comparten fa♯ (7.ª de sol, 3.ª de re); por eso la nota final puede quedarse cuatro compases sin que nada pare.

**El ritmo como gesto.** Todo negras, y luego una blanca con puntillo y cuatro más: el ritmo es lo más pobre posible, a propósito. Lo largo está al final (15 de los 24 tiempos de la frase en dos notas). Respira con la nota tenida, no con silencio; el único silencio de la melodía es el de la entrada.

**La repetición.** El acompañamiento es un *ostinato* de dos compases que no cambia en toda la sección. La segunda frase (c. 13 y siguientes) empieza otra vez con fa♯5–la5–sol5–fa♯5–do♯5 y cambia la caída (de memoria; el `.ly` de `temas/` no la incluye). La pieza entera se repite con una segunda estrofa casi igual.

**Por qué es célebre una melodía casi inmóvil.** Su sorpresa es vertical, no horizontal: la línea es muy previsible (grados, un solo ritmo), pero cada nota es un color sobre el acorde, y la misma altura cambia de sentido sin moverse (fa♯ = 7.ª mayor y 3.ª). Tiene un solo gesto, un arco que cae una 10.ª (la5 → fa♯4), y la mitad del tiempo se queda quieta: el oyente lo retiene entero. Es el caso extremo de la lección del estudio: lo muy previsible, con unas pocas notas colocadas.

**El «nombre».** fa♯5–la5 en el 2.º tiempo sobre el vaivén sol–re, y la caída por grados a una nota larga.

### Patrones de la tanda C

1. **La nota expresiva se sostiene; no se rellena enseguida.**
   - Lo correcto: saltar a la nota expresiva y rellenar el salto bajando por grados en el mismo compás.
   - El maestro: llega y **se queda**, y deja la bajada para más tarde o para otra voz.
   - Ejemplos: Chopin, sol5 de 4 corcheas tras la 6.ª (c. 1); Schumann, fa5 en blanca tras el arpegio (c. 2); Fauré, re4 ligado sobre la barra (c. 3–4); Mendelssohn, re4 de compás entero (c. 11).
2. **La altura se repite y la armonía cambia debajo.**
   - Lo correcto: mover la melodía cuando cambia el acorde.
   - El maestro: deja la nota y cambia su sentido.
   - Ejemplos: Schubert, si♭4 cinco veces, 3.ª de I y luego 5.ª de vi (c. 1–2); Schumann, fa5 repetida, de I a IV (c. 2); Satie, fa♯4 durante 4 compases, 7.ª mayor y 3.ª; Chopin, sol5 de I al vii°7 sobre pedal (c. 1).
3. **La nota repetida como impulso o como lamento.**
   - Lo correcto: que cada nota se mueva.
   - El maestro: la repite, en el sitio débil (Brahms, la♭4 la♭4 en cada compás) o en el color (Mendelssohn, mi♭4 ×3 en c. 10).
   - En la vuelta, la nota repetida sustituye a una larga: Chopin c. 7 (sol5 sol5 por la negra del c. 3); Mendelssohn c. 13 (sol4 sol4: ahí empieza la desviación).
4. **Repetición literal y una nota cambiada en el sitio conocido.**
   - Lo correcto: variar todo el consecuente o calcarlo.
   - El maestro: copia y cambia **un intervalo** en el mismo punto rítmico.
   - Ejemplos: Brahms, mi♭5 por do5 en 4–3½, tras c. 2 = c. 1; Schumann, do–fa → do–la (c. 6) → do–mi♭ (c. 10) siempre en el 2.º compás de la frase; Fauré, fa4 y la♭4 (c. 6–7); Schubert, fa4 en 6–4; Mendelssohn, sol4 repetido en 13/4.
   - Confirma los patrones 2 y 3 de `gramatica.md` con cinco compositores más.
5. **Un arpegio, uno solo, que es la firma.**
   - Lo correcto, según el estudio: no arpegiar. El pastiche arpegia un acorde en cada compás.
   - El maestro: arpegia **una vez**, como subida hacia la nota real y en el ritmo de la pieza, y después va por grados y bordaduras.
   - Ejemplos: Schumann, do4–fa4–la4–do5–fa5 (c. 0–2); Fauré, re3–sol3–si♭3–re4–sol4 → si♭4 (c. 1–3); Satie, en el esqueleto (fa♯5–re5–la4–fa♯4 en ocho compases).
   - Es lo que contradice el estudio, aunque solo en parte: lo que separa al maestro no es si arpegia, sino cuántas veces y para qué.
6. **Sube por grados y baja por saltos (al revés del manual).**
   - Lo correcto: el salto sube y el relleno baja.
   - El maestro, en Schumann: cada ligadura sube, y el descenso son saltos entre grupos (fa5 → sol4, una 7.ª; re5 → fa4, una 6.ª).
   - Mendelssohn hace lo contrario y también fuera del manual: escala abajo y caída de 4.ª al 5.º grave (re4); la subida (sol4 → la5) se deja para la segunda frase.
7. **La cima pasa, o se guarda y se colorea.**
   - Lo correcto: la nota más aguda, larga, en tiempo fuerte, cerca del final de la frase.
   - El maestro la toca de paso: Chopin, re6 en corchea débil (4/2); Brahms, sol5 corchea (c. 7); Mendelssohn, la5 negra que baja en seguida (c. 15).
   - O la guarda para otra sección, con un color nuevo: Schubert, fa♭5 en c. 12, la 7.ª del V7/IV que llega por salto; Schumann, si♭5 en c. 14, con la cabeza transportada a IV.
8. **El ámbito se gana por fases.**
   - Lo correcto: usar todo el ámbito en la primera frase.
   - El maestro: una primera frase estrecha, y la segunda o la sección B la abren.
   - Ejemplos: Schubert, re♭4–si♭4, una 6.ª en 8 compases, y después hasta fa♭5; Mendelssohn, re4–re5, y después la5; Brahms, la♭4–mi♭5 en c. 1–4, y después sol5; Schumann, fa5 → la5 → si♭5.
9. **Ritmo fijo, altura móvil.**
   - Lo correcto: cambiar de figura en cada compás para «dar variedad».
   - El maestro: fija una célula durante 6–8 compases y rompe solo un compás de cada cuatro, siempre el mismo.
   - Ejemplos: Brahms, en c. 3 y 7; Fauré, la siciliana en todos los compases salvo los de llegada; Mendelssohn, negra–corchea, con semicorcheas solo en el c. 10; Satie, solo negras.
10. **La frase no acaba en la tónica.**
    - Lo correcto: primera frase con semicadencia de libro y segunda en 1̂.
    - El maestro: cierra en la 5.ª grave (Mendelssohn, re4), en la 3.ª de un grado lejano (Brahms, mi♭5 sobre do menor), en una nota tenida que es 7.ª y 3.ª a la vez (Satie, fa♯4), o sobre V con la 5.ª arriba (Schumann, sol4).
    - Solo Chopin (c. 4) y Schubert (c. 8) cierran en 1̂, y lo hacen como el manual.

### Lo que contradice el «manual» y lo que no

- **Repetir.** Lo que un LLM evitaría está en todas: Brahms, c. 2 = c. 1, c. 6 = c. 5 y c. 9–16 = c. 1–8; Fauré, medio compás literal (c. 4) y c. 12–14 = c. 4–6; Chopin, c. 14–15 = c. 6–7; Schumann, la cabeza seis veces y c. 17–20 = c. 1–4; Mendelssohn, compás y medio literal antes de desviarse; Satie, el *ostinato* y la segunda frase.
- **La nota repetida.** Schubert la usa como tema (si♭4 ×5) y Brahms como ritmo (la♭4 ×2 en cada compás).
- **Quedarse quieto.** Satie, 12 tiempos en fa♯4; Schubert, 6 tiempos sin moverse al principio.
- **Arpegiar.** Schumann y Fauré abren con un arpegio, y Satie lo usa de esqueleto. La lección no es «no arpegies», sino «arpegia una vez y haz de ello el nombre».
- **No coronar.** Chopin pone su re6 en una corchea débil y Brahms su sol5 en una corchea.
- **De manual sí:**
  - la reducción de Schubert (3̂–2̂ ∥ 3̂–2̂–1̂, el periodo interrumpido de libro);
  - el círculo de quintas de Chopin en c. 2–3 y su arco de 4 compases;
  - la escala descendente de Mendelssohn, 5̂ a 1̂.
  - Lo célebre no está en el esqueleto, sino en tres o cuatro notas por frase: la♮4 en Schubert; la 6.ª, la apoyatura fa5 y la octava en Chopin; el do5 que retrocede y el mi♭ repetido en Mendelssohn.
- **Medidas que aquí no se cumplen.**
  - El estudio dice que el maestro tiene más ámbito y respira más. En la primera frase de estas melodías, no: el ámbito es estrecho (patrón 8) y casi no hay silencios. Se respira con notas largas y con anacrusas repetidas (Chopin si♭4, Mendelssohn re5, Fauré re3), una frase de cada 4 compases.
  - Que el maestro tiene menos notas por pulso sí se cumple en todas, y mucho.


---

## Tanda D: rápidas, danzas y ópera

Convenciones. Alturas en español con octava (do4 = do central = C4), **tal como están en los `.ly` de
`repertorio/temas/`** (Vivaldi y Schubert, una 8.ª abajo del original; Verdi, una 8.ª arriba; Grieg,
dos 8.as arriba). «c. N–t» = compás y tiempo. Duraciones: 4 negra, 8 corchea, 16 semicorchea,
8. corchea con puntillo, 2 blanca. Armonía: Vivaldi sale de las partes reales de la fuente
(`repertorio/fuentes/vivaldi-primavera/spring-lys/`: violín 2, viola, violonchelo y bajo cifrado);
Grieg, de la textura del corpus (`salida/grieg-op46-4-pf/grieg-op46-4-pf.texto.md`); el resto va
marcado **(armonía de memoria)**, con la duda dicha donde la hay.

Cifras de superficie de los siete temas (script propio sobre los `.ly`; intervalos entre notas
consecutivas, ligaduras fundidas). Referencia del estudio de superficie (§3.4): nota repetida,
maestro 0,12 y pastiche 0,02; saltos ≥ 5 semitonos, 0,20 y 0,14.

| Tema | notas | alturas distintas | ámbito (st) | nota repetida | paso (1–2 st) | 3.as (3–4 st) | saltos ≥ 5 st | salto máx. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vivaldi, Primavera | 98 | 8 | 14 | 0,13 | 0,67 | 0,04 | 0,16 | 9 |
| Bizet, Toreador | 18 | 8 | 14 | 0,13 | 0,40 | 0,27 | 0,20 | 7 |
| Strauss, Danubio | 36 | 10 | 22 | **0,46** | 0,03 | 0,23 | **0,29** | **18** |
| Verdi, Brindisi | 25 | 8 | 12 | 0,17 | 0,58 | 0,04 | 0,21 | 9 |
| Händel, Aleluya | 42 | **6** | 9 | 0,25 | 0,56 | **0,00** | 0,19 | 9 |
| Grieg, Rey de la montaña | 52 | 17 (8 clases) | 24 | **0,00** | 0,45 | **0,47** | 0,08 | 5 |
| Schubert, Marcha militar | 59 | 17 | 28 | 0,09 | **0,82** | 0,04 | 0,05 | 9 |

Lo primero que se ve: cinco de siete viven con **6–10 alturas**, y casi ninguna usa terceras sueltas
(0,00–0,04 en cuatro de ellas): o paso, o nota repetida, o salto grande. Las dos excepciones (Grieg,
Strauss) son temas-arpegio, y se verá por qué.

---

### D1. Vivaldi, La primavera RV 269, I (ritornello)

Mi mayor, 4/4, Allegro. Bajo: pedal de mi en negras en c. 1–2, 4–5, 7–8 y 10–12; en c. 3 y 6,
mi–mi–la–la♯ | si (cifrado 6/5 sobre la♯: fa♯7/la♯, V de V); en c. 7–9, el cifrado 6/4 → 5/3 sobre
el pedal (la/mi → mi: IV 6/4 de bordadura). Es decir: **13 compases casi sin armonía**: tónica,
bordadura de subdominante sobre el pedal y dos semicadencias.

**Tabla nota a nota** (anacrusa, c. 1 y c. 3; c. 2 = c. 1 nota por nota)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 0 | mi4 | anacr. | 8 | I (pedal) | fundamental | — | arranca en la tónica |
| 1 | sol♯4 | 1–1 | 8 | I | 3.ª | tras la 3.ª ascendente, seguir subiendo (la, si) | **se queda**: aplaza |
| 2 | sol♯4 | 1–1½ | 8 | I | 3.ª repetida | moverse | repite |
| 3 | sol♯4 | 1–2 | 8 | I | 3.ª repetida | moverse ya | repite otra vez: la nota repetida es el motor |
| 4 | fa♯4 | 1–2½ | 16 | I | de paso | bajar a mi | cumple |
| 5 | mi4 | 1–2¾ | 16 | I | fundamental | reposo | cumple, pero en semicorchea: llega débil |
| 6 | si4 | 1–3 | 4. | I | 5.ª | quedarse en mi o rebotar un grado | **salta una 5.ª a la nota más larga del compás**: sorprende (único salto del compás, en el tiempo 3) |
| 7 | si4 | 1–4½ | 16 | I | 5.ª repetida | bajar llenando el salto | repite (impulso) |
| 8 | la4 | 1–4¾ | 16 | I | de paso | sol♯ | cumple: rellena el salto hacia la nota inicial |
| 9 | sol♯4 | 3–1 | 8 | I | 3.ª | sol♯ sol♯ sol♯ (dos compases lo han enseñado) | **se desvía**: primera nota nueva tras 2 compases idénticos |
| 10–11 | la4 si4 | 3–1½ | 16 16 | I | paso | — | sube por grados a la 5.ª |
| 12 | la4 | 3–2 | 8 | IV (la) | fundamental | — | la armonía se mueve **bajo** la melodía por primera vez |
| 13 | sol♯4 | 3–2½ | 8 | V de V (la♯ en el bajo) | de paso, disonante (9.ª) | — | la sorpresa del compás es el la♯ del bajo, no la melodía |
| 14 | fa♯4 | 3–3 | 8 | V | 5.ª | — | cumple |
| 15 | re♯4 | 3–3½ | 8 | V | 3.ª (sensible) | seguir a mi | **arpegio descendente** del V |
| 16 | si3 | 3–4 | 8 | V | fundamental, la nota más grave | — | el único arpegio del tema, guardado para la semicadencia |
| 17 | mi4 | 3–4½ | 8 | — | anacrusa | resolver si → mi | cumple, y es la anacrusa del eco *piano* |

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Vivaldi | Qué se perdería |
|---|---|---|---|
| c. 1, n.º 1–3 | sol♯ la si (escala) o sol♯ si mi (arpegio) | sol♯ sol♯ sol♯ | el motor: la nota repetida en corcheas es el pulso de la fiesta; con escala, el salto de n.º 6 ya no sería un acontecimiento |
| c. 1, n.º 6 | rellenar mi → si por grados | salto de 5.ª a una negra con puntillo | el único peso del compás; sin él no hay «grito» |
| c. 2 | variar (transportar, cambiar el final) | c. 2 = c. 1; y c. 4 = c. 5 = c. 1 | la identidad del ritornello: **el mismo compás 4 veces en 6** |
| c. 6 | repetir c. 3 con su arpegio | fa♯4 negra + silencio | c. 3 enlaza con el eco; c. 6 **cierra** (semicadencia y respiración) |
| c. 7–12 | coronar con mi5 (la tónica arriba) | la cima es do♯5, una bordadura de si4 sobre el IV 6/4 | el tema no corona: en 13 compases no pasa de do♯5 (ámbito si3–do♯5) |

**Notas decisivas**: n.º 1–3 (los tres sol♯), n.º 6 (si4 con puntillo) y el **do♯5 de c. 7**
(si–la–sol♯–la–si–**do♯**–si). Si los tres sol♯ se vuelven escala, el tema deja de ser el de
Vivaldi aunque el resto quede; si el si4 no es largo, no hay acento; el do♯5 es la otra idea (la
bordadura de 6.ª sobre el pedal) y la única nota por encima de si4 en todo el ritornello.

**La línea interior.** Melodía compuesta. Voz superior: si4, tenido (c. 1–2, 4–5) y retomado como
centro en c. 7–8 (si–do♯–si). Voz inferior: sol♯4 → fa♯4 (c. 1–3, el 3 que baja al 2 sobre el V,
**interrupción**), otra vez en c. 4–6. La reducción completa: 3–2 ‖ 3–2 ‖ 5–(6)–5 ‖ 5–(6)–5 ‖
6–5–4–3–2–1 (c. 9: do♯ si la sol♯ fa♯ mi). Dos semicadencias en el 2 y luego la escala completa
desde el 5, bordado por el 6. La única escala larga está en la cadencia (c. 9), y baja.

**El ritmo como gesto.** Una sola célula: ♪♪♪ ♬ | ♩. ♬ (8 8 8 16 16 | 4. 16 16). El peso, en la
negra con puntillo del tiempo 3, siempre la nota más aguda o la del salto. Respira en c. 6
(negra + silencio), c. 10 (mi4 negra + silencio) y c. 13 (mi4 + silencio de negra): **frases de
3 compases** (2 + 1 de cierre), no de 4. El silencio siempre cae en la primera corchea del tiempo 4,
antes de la anacrusa: respira en el mismo sitio del compás.

**La repetición.** Literal y masiva: c. 1 = c. 2 = c. 4 = c. 5; c. 7 = c. 8; c. 10b–11 = c. 7–8;
c. 12–13 = c. 9–10. Lo que cambia es **una capa**: el matiz (f en c. 1, *Piano* en c. 3, *Forte* en
c. 6, *Piano* en c. 10: el eco). Las notas no cambian; cambia el volumen. Y lo único que cambia de
notas lo hace en el final de la unidad (c. 3 → c. 6: arpegio que sigue → negra que cierra).

**El «nombre».** Los tres sol♯ en corcheas y el salto a si4 largo, con el eco *piano* inmediato.
Con ocho alturas y una célula rítmica.

---

### D2. Bizet, Carmen, estribillo del Toreador (preludio)

Fa mayor, 2/4, Allegro giocoso. **(Armonía de memoria.)** c. 1–2 fa (I); c. 3–4 fa, con el si♭ de
c. 3 como bordadura (no sé si en el 2.º tiempo entra ya do7: lo marco); c. 5 do7 (V7); c. 6 fa;
c. 7 sol7 (V de V); c. 8 do (V). Lo de c. 5–8 es seguro por la melodía misma: si♭–sol–do y
fa–re–sol dibujan do7 y sol7 sin ambigüedad.

**Tabla nota a nota** (las 18 notas del estribillo)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | do5 | 1–1 | 4 | I | 5.ª | — | arranca arriba, en la 5.ª |
| 2 | re5 | 1–2 | 8. | I | bordadura superior (6.ª añadida) | tras negra, otra negra o bajar | cumple el grado, pero **con puntillo**: el gesto |
| 3 | do5 | 1–2¾ | 16 | I | vuelta de la bordadura | — | cumple |
| 4 | la4 | 2–1 | 4 | I | 3.ª | seguir bajando a fa (cerrar el arpegio 5–3–1) | baja una 3.ª y **se para** |
| 5 | la4 | 2–2 | 4 | I | 3.ª repetida | fa4, o volver a subir | **repite**: aplaza el cierre |
| 6 | la4 | 3–1 | 8. | I (¿V7?) | 3.ª, tercera vez | algo nuevo ya | **la misma nota otra vez**, con el ritmo de re5 |
| 7 | sol4 | 3–1¾ | 16 | I | bordadura inferior | — | rodea la4 por debajo |
| 8 | la4 | 3–2 | 8. | I | vuelta | — | — |
| 9 | si♭4 | 3–2¾ | 16 | I / V7 | bordadura superior; anticipa la 7.ª de c. 5 | volver a la | rodea la4 por arriba |
| 10 | la4 | 4–1 | 4~8 | I | 3.ª, llegada larga | — | cumple; respira (silencio de corchea) |
| 11 | si♭4 | 5–1 | 4 | V7 | **7.ª en el tiempo fuerte** | repetir c. 1 (do5) | **empieza en la disonancia** |
| 12 | sol4 | 5–2 | 8. | V7 | 5.ª | seguir bajando | cumple (3.ª descendente) |
| 13 | do5 | 5–2¾ | 16 | V7 | fundamental | — | salto de 4.ª en semicorchea: impulso |
| 14 | la4 | 6–1 | 4~8 | I | 3.ª (resuelve el si♭ de n.º 11) | la4 | cumple; respira |
| 15 | fa4 | 7–1 | 4 | V de V | 7.ª en el tiempo fuerte | por secuencia (n.º 11), la 7.ª | **secuencia** de c. 5 una 4.ª abajo |
| 16 | re4 | 7–2 | 8. | V de V | 5.ª | — | sigue la secuencia |
| 17 | sol4 | 7–2¾ | 16 | V de V | fundamental | — | sigue la secuencia |
| 18 | do4 | 8–1 | 4~8 | V | **fundamental, la nota más grave** | mi4 (la secuencia pide la 3.ª, como la4 en c. 6; y el fa4 pide resolver a mi) | **rompe la secuencia**: cae una 5.ª al do4 |

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Bizet | Qué se perdería |
|---|---|---|---|
| c. 1, n.º 2 | corcheas iguales (do re do) | re5 con puntillo y do en semicorchea | el pavoneo: es un ritmo de paso, de desfile |
| c. 2, n.º 5 | la4 fa4 (cerrar el acorde) | la4 la4 | la «pose»: la nota repetida es el torero plantado |
| c. 3 | sol la si♭ do (escala hacia la cima) | la sol la si♭ la: **rodea la4 por los dos lados** | 7 notas de 18 son la4: el centro inmóvil que hace audible el salto a si♭ de c. 5 |
| c. 5, n.º 11 | repetir el arranque (do5) | si♭4, la 7.ª, en el tiempo | el consecuente empieza «mal» a propósito: tensión sin nota nueva |
| c. 8, n.º 18 | mi4 (secuencia exacta; resolver fa → mi) | do4 | la caída a la fundamental grave: el barítono que baja a su nota de pecho. Con mi4 la frase quedaría colgada y blanda |

**Notas decisivas**: el **re5 con puntillo** de c. 1 (el ritmo 8. 16 sobre bordadura es el tema:
con corcheas iguales es una canción de cuna), **la4 la4** de c. 2 (la pose) y el **do4** de c. 8.
El do4 es decisivo porque es la única nota que desobedece a la secuencia: todo lo demás de c. 7 era
previsible por c. 5, y la sorpresa cae en la última nota, en el sitio de más peso (nota larga,
fin de frase).

**La línea interior.** Voz superior (las notas largas en tiempo fuerte): do5 (c. 1) → la4 (c. 2–4)
→ si♭4 (c. 5) → la4 (c. 6): 5–3–4–3, una bordadura de la 3.ª alargada a seis compases. Voz inferior
implícita en c. 5 y 7: sol4–do5 y re4–sol4, las fundamentales rellenando. La 7.ª resuelve dentro de
la melodía la primera vez (si♭4 → la4, c. 5–6) y **no la segunda** (fa4 → do4, c. 7–8): la
resolución a mi queda para el acompañamiento. La línea no avanza: oscila alrededor de la4 y cae.

**El ritmo como gesto.** Dos figuras: negra y 8. 16. Las unidades de 2 compases acaban todas en una
negra ligada a corchea (4~8) y silencio de corchea: **respira cada dos compases** (c. 4, 6, 8: 3
silencios en 8 compases, 0,375 por compás, como el maestro del estudio, 0,34). El peso cae en el
tiempo 1 de los compases pares, siempre en la nota larga; los 16 son siempre anacrusas, nunca
llegadas.

**La repetición.** Rítmica casi total (c. 1, 3, 5, 7 llevan 8. 16; c. 4, 6, 8 son idénticos de
ritmo); melódica en secuencia (c. 7–8 = c. 5–6 una 4.ª abajo) salvo la nota final. Lo que cambia,
cambia en el último sitio y en una nota.

**El «nombre».** El puntillo sobre la bordadura superior (do re. do) y la bajada si♭ sol do la /
fa re sol do, con la caída final al grave.

---

### D3. J. Strauss (hijo), El Danubio azul, vals n.º 1

Re mayor, 3/4, Tempo di valse. **(Armonía de memoria.)** c. 1–6 re (I); c. 7–14 la7 (V7; desde c. 9,
con la 9.ª si en la melodía); c. 15–16 re (I). La entrada del V7 en c. 7 la da el sol5 de la propia
melodía; que c. 5–6 sigan en I lo deduzco de que re–fa♯–la sobre la7 sería un re de 4.ª sin resolver.

**Tabla nota a nota** (anacrusa y c. 1–10)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 0 | re4 | anacr. | 4 | I | fundamental | — | — |
| 1 | re4 | 1–1 | 4 | I | fundamental repetida | moverse (la anacrusa típica sube a la tónica) | **repite**: la anacrusa es la misma nota |
| 2 | fa♯4 | 1–2 | 4 | I | 3.ª | — | arpegio |
| 3 | la4 | 1–3 | 4 | I | 5.ª | seguir el arpegio a re5 | **se para** en la 5.ª |
| 4 | la4 | 2–1 | 2 | I | 5.ª repetida y larga | re5 (coronar) | **repite y se queda**: aplaza la tónica arriba… para siempre |
| 5 | la5 | 2–3 | 4 | I | 5.ª, una 8.ª arriba | re5 | **salto de 8.ª a la misma nota**: sorprende por el registro, no por la altura |
| 6 | la5 | 3–1 | 2 | I | repetida, larga | — | el «pom-pom» cruza la barra |
| 7 | fa♯5 | 3–3 | 4 | I | 3.ª | — | baja una 3.ª |
| 8 | fa♯5 | 4–1 | 2 | I | repetida, larga | — | otro par |
| 9 | re4 | 4–3 | 4 | I | fundamental | re5 (paso del acorde) | **cae una 10.ª**: vuelve al punto de partida |
| 10–13 | re4 fa♯4 la4 la4 | 5–1…6–1 | | I | = c. 1–2 | | repetición literal |
| 14 | la5 | 6–3 / 7–1 | 4, 2 | → V7 | | | par repetido |
| 15 | sol5 | 7–3 | 4 | V7 | **7.ª** | fa♯5 (como n.º 7) | **una sola nota cambiada**: decide el V7 |
| 16 | sol5 | 8–1 | 2 | V7 | 7.ª repetida | — | — |
| 17 | do♯4 | 8–3 | 4 | V7 | 3.ª (sensible) | resolver sol → fa♯ | cae una 11.ª aumentada (18 st) |
| 18 | do♯4 | 9–1 | 4 | V7 | repetida | — | misma anacrusa doble que re–re |
| 19 | mi4 | 9–2 | 4 | V7 | 5.ª | sol4 (el arpegio de 3.ª, paralelo a fa♯–la) | — |
| 20 | si4 | 9–3 | 4 | V9 | **9.ª** | sol4 | **salta una 5.ª a la disonancia**: el arpegio se abre |
| 21 | si4 | 10–1 | 2 | V9 | 9.ª repetida, larga | resolver a la | se queda en la disonancia dos tiempos |
| 22 | si5 | 10–3 | 4 | V9 | 9.ª, 8.ª arriba | — | el mismo salto de 8.ª que n.º 5 |

c. 11–12 = si5 sol5 sol5 do♯4; c. 13–14 = c. 9–10; c. 15–16: si5 → **fa♯5** (I), donde c. 11 ponía sol5.

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Strauss | Qué se perdería |
|---|---|---|---|
| anacr. → c. 1 | la3 → re4 (4.ª ascendente) | re4 → re4 | la entrada a ras de suelo, sin impulso: el agua quieta |
| c. 2 | completar el arpegio en re5 | la4 larga y salto a la5 | **el tema no toca re5 en 16 compases**: nunca corona con la tónica |
| c. 7, n.º 15 | otra nota nueva para el V7 | sol5 en el sitio exacto de fa♯5 | la economía: el oído ya conoce la forma y nota solo el semitono |
| c. 9, n.º 20 | do♯ mi sol (acorde completo) | do♯ mi **si** | la única disonancia larga del tema, y su color |
| c. 15 | sol5 (= c. 11) | fa♯5 | la cadencia: un semitono convierte la repetición en cierre |

**Notas decisivas**: el **salto de 8.ª a la nota repetida** (la4 → la5 la5, c. 2–3: el «pom-pom»),
el **si4 de c. 9** y el **re4–re4** del arranque. Lo demás se deduce: con el par de octava y la 9.ª,
el resto es acorde.

**La línea interior.** Dos registros, dos voces. Abajo, el arpegio (re–fa♯–la; do♯–mi–si), como
trompas. Arriba, los pares: la5–fa♯5 | la5–sol5 | si5–sol5 | si5–fa♯5. La voz de arriba, reducida a
las llegadas largas: **fa♯5 – sol5 – sol5 – fa♯5**, una bordadura 3–4–4–3 estirada a 16 compases. La
de abajo: re4 – do♯4 – do♯4 – (re4): 1–7–7–1. Es el enlace I–V7–I más elemental, a cámara lenta; la
«melodía» es su arpegiación. La cima (si5) se toca **dos veces** (c. 10, 14) y es una disonancia.

**El ritmo como gesto.** Un único ritmo de 4 compases, cuatro veces: ♩♩♩ | 𝅗𝅥 ♩ | 𝅗𝅥 ♩ | 𝅗𝅥 ♩. La
blanca en el tiempo 1 es el peso; la negra del tiempo 3 es la anacrusa del par siguiente, y la nota
repetida **cruza la barra** (es el balanceo del vals: el 3 se apoya en el 1). No hay un solo
silencio hasta c. 16: la respiración es **de registro**, la caída de una 10.ª o una 11.ª al final de
cada unidad. Densidad bajísima: 36 notas en 49 tiempos.

**La repetición.** Unidades 1 y 2 idénticas salvo una nota (fa♯/sol); 3 y 4 idénticas salvo una
nota (sol/fa♯), en quiasmo. Las unidades 1 y 3 tienen el mismo ritmo y contorno, y las alturas bajan
un semitono al arrancar (re → do♯) pero cambian de intervalo (3.ª M + 3.ª m → 3.ª m + 5.ª J). Nota
repetida: 46 % de los intervalos.

**El «nombre».** La tríada de re que sube desde abajo, *pp*, y los dos golpes de eco una 8.ª arriba.

**Honestidad.** Es un tema-arpegio, justo lo que el estudio atribuye al pastiche. Pero no es un
arpegio de relleno: es **un solo gesto** (arpegio de 3 notas + nota larga + par de octava) repetido
cuatro veces, con un semitono de cambio por vuelta, y la nota que rompe el acorde (si4, la 9.ª) está
en el sitio más largo. El pastiche arpegia cada acorde distinto; Strauss arpegia uno y lo repite.

---

### D4. Verdi, La traviata, Brindisi («Libiamo ne' lieti calici»)

Si♭ mayor, 3/8, Allegretto (vals a un pulso por compás). **(Armonía de memoria, insegura en
c. 5–6.)** c. 1–4 si♭ (I); c. 5–6, I con fa5 de 5.ª (podría ser ya fa7); c. 7–8 fa7 (V7); c. 9 si♭,
con do5 de **apoyatura** que resuelve en la última corchea. La melodía está escrita una 8.ª arriba
del tenor.

**Tabla nota a nota** (anacrusa y c. 1–9)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 0 | fa4 | anacr. | 8 | (I) | 5.ª | si♭4 (anacrusa de 4.ª) | — |
| 1 | re5 | 1–1 | 4.~8 | I | 3.ª | un salto mediano o un paso | **salto de 6.ª** a la nota más larga: sorprende |
| 2 | fa4 | 2–2 | 8 | I | 5.ª | tras un salto grande, volver por grado (do5, si♭4) | **vuelve con el mismo salto**: rebote de 6.ª |
| 3 | re5 | 2–3 | 8 | I | 3.ª | — | vuelve arriba |
| 4–6 | re5 fa4 re5 | 3 | 8 8 8 | I | = 2–3 | variar | repite el compás |
| 7 | re5 | 4–1 | 8 | I | 3.ª | salir de re por fin | se queda |
| 8 | do♯5 | 4–2 | 8 | I | **bordadura inferior cromática** | do5 o mi♭5 (diatónicas) | sorprende con un semitono ajeno: el guiño |
| 9 | re5 | 4–3 | 8 | I | vuelta | — | anacrusa del salto |
| 10 | fa5 | 5–1 | 4.~8 | I (¿V7?) | 5.ª, **la cima** | mi♭5 (paso) | sube una 3.ª a la cima y la sostiene: mismo ritmo que n.º 1 |
| 11 | mi♭5 | 6–2 | 8 | (V7) | de paso | — | baja por grado |
| 12 | re5 | 6–3 | 8 | (V7) | de paso | — | — |
| 13 | do5 | 7–1 | 8 | V7 | 5.ª | si♭4 | **se queda en do** y lo adorna |
| 14 | do5 | 7–2 | 16 | V7 | repetida | — | — |
| 15 | si♮4 | 7–2½ | 16 | V7 | **bordadura inferior cromática** (eco del do♯ de n.º 8) | si♭ | otra vez el semitono ajeno |
| 16–17 | do5 re5 | 7–3 | 16 16 | V7 | vuelta + paso | — | grupeto escrito |
| 18–22 | do5 do5 si♮4 do5 re5 | 8 | | V7 | = c. 7 | resolver | **repite el compás** |
| 23 | do5 | 9–1 | 4 | I | **apoyatura** (2 sobre I) | si♭4 en el tiempo | aplaza la tónica un tiempo |
| 24 | si♭4 | 9–3 | 8 | I | fundamental | — | cumple, en la parte débil |

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Verdi | Qué se perdería |
|---|---|---|---|
| anacr. → c. 1 | fa4 → si♭4 o un arranque por grados | fa4 → re5 (6.ª) | el alzar la copa: el salto **es** el brindis |
| c. 2–3 | rellenar la 6.ª (fa si♭ re, o escala) | fa4 re5, fa4 re5 | el balanceo: la melodía es un columpio entre dos notas |
| c. 4 | do5 o mi♭5 | do♯5 | el guiño cromático; sin él, cuatro compases de re5 sonarían a error |
| c. 5 | re5 mi♭5 fa5 (llenar) | re5 → fa5 directo, largo | la cima llega de golpe y sin preparación |
| c. 8 | transportar c. 7 un grado arriba (secuencia) | c. 8 = c. 7 | la insistencia antes de la cadencia: el oyente ya canta con él |
| c. 9 | si♭4 en el tiempo fuerte | do5 → si♭4 (apoyatura) | la cadencia «femenina», de canto: la tónica llega tarde y suave |

**Notas decisivas**: el **re5 tras fa4** (la 6.ª ascendente, larga), el **rebote fa4–re5 repetido**
de c. 2–3 y el **do♯5** de c. 4. La 6.ª y su rebote son el tema; el do♯5 es lo que impide que la
nota repetida (re5, seis veces en cuatro compases) se vuelva monotonía, y su eco (si♮4, c. 7–8) cose
las dos mitades.

**La línea interior.** Melodía compuesta muy clara. Voz superior: **re5** fijo en c. 1–4 (bordado
por do♯5) → **fa5** (c. 5) → mi♭5 → re5 (c. 6) → **do5** (c. 7–8, bordado por si♮4) → **si♭4**
(c. 9). Es decir, 3 prolongado y luego 5–4–3–2–1: la *Urlinie* completa en nueve compases, con el
2 alargado y adornado dos veces. Voz inferior: fa4, una nota tocada a rebote en c. 2–3 y luego
abandonada: un pedal de dominante dentro de la melodía. Las dos bordaduras cromáticas (do♯5 bajo
re5, si♮4 bajo do5) hacen lo mismo en los dos pilares de la línea.

**El ritmo como gesto.** Dos ritmos: la nota larga ligada (4.~8, cinco corcheas) en c. 1 y c. 5, y
las tres corcheas iguales. El peso cae en las dos notas largas, re5 y fa5, cada cuatro compases: la
hipermétrica de vals es de 4 compases (12 corcheas), y la nota larga ocupa casi la mitad de cada
mitad. c. 7–8 aceleran a semicorcheas justo antes de la cadencia. No hay silencios en el fragmento:
el cantante respira en las notas largas, y la frase es de 4 + 4 + 1 (la cadencia sobra del cuadrado,
y por eso suena a canción, no a ejercicio).

**La repetición.** c. 3 = c. 2; c. 8 = c. 7; c. 5–6 repite el ritmo de c. 1–2 con la nota larga una
3.ª arriba. Cambia lo mínimo: re5 → fa5 en el mismo sitio rítmico. Nota repetida: 17 % de los
intervalos; ocho alturas en todo el fragmento.

**El «nombre».** La 6.ª fa–re con la nota larga y el columpio re–fa–re en 3/8.

---

### D5. Händel, El Mesías, «Hallelujah» (comienzo, soprano)

Re mayor, 4/4, Allegro. **(Armonía de memoria.)** Coro homorrítmico. c. 1–2: I – IV – I bajo
«Hal-le-lu-jah» (re5 sobre I, si4 sobre sol, la4 sobre I: el giro plagal); c. 3: re5 fijo mientras
la armonía alterna (creo que I y V/IV de paso; **inseguro**); c. 4: V–I–V–I (do♯–re); c. 5–8, lo
mismo sobre la (V tonicizado): I–IV–I de la, y cadencia mi7 → la en c. 8.

**Tabla nota a nota** (c. 1–5)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | re5 | 1–1 | 4. | I | fundamental | — | arranque en la tónica, largo |
| 2 | la4 | 1–2½ | 8 | I | 5.ª | bajar por grado (do♯5) | **cae una 4.ª** |
| 3 | si4 | 1–3 | 8 | IV | 3.ª de sol | volver a re | sube un grado: el color plagal |
| 4 | la4 | 1–3½ | 8 | I | 5.ª | — | vuelve; **silencio de negra** |
| 5–8 | re5 la4 si4 la4 | 2 | | I–IV–I | = c. 1 | variar | repite el compás entero |
| 9–10 | re5 re5 | 2–4½ | 16 16 | I | anacrusa | — | nota repetida como impulso |
| 11–12 | re5 re5 | 3–1 | 8 8 | I/… | fundamental | moverse, subir al clímax | **se queda** |
| 13–16 | re5 re5 re5 re5 | 3–2½… | 16 16 8 8 | … | | | re5 hasta 9 veces seguidas, con silencios entre medio |
| 17 | do♯5 | 4–1 | 8 | V | sensible | re5 | cumple |
| 18 | re5 | 4–1½ | 4 | I | fundamental | — | síncopa (negra en la parte débil) |
| 19 | do♯5 | 4–2½ | 8 | V | sensible | — | — |
| 20 | re5 | 4–3 | 4 | I | fundamental | — | cierra; silencio |
| 21 | mi5 | 5–1 | 4. | I de la (V) | 5.ª de la | por secuencia, mi5 **si4** do♯5 si4 | cumple el grado de la secuencia |
| 22 | la4 | 5–2½ | 8 | la | fundamental | si4 (secuencia exacta) | **no se transporta**: el la4 se queda; el salto crece de 4.ª a 5.ª |
| 23 | fa♯5 | 5–3 | 8 | IV de la (re) | 3.ª | do♯5 | **salto de 6.ª ascendente** donde c. 1 daba un paso |
| 24 | mi5 | 5–3½ | 8 | la | 5.ª | — | vuelve; silencio |

c. 6 = c. 5; c. 7: fa♯5 mi5 en lugar del re5 inmóvil de c. 3; c. 8: fa♯5 mi5 re5 do♯5, cadencia en la.

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Händel | Qué se perdería |
|---|---|---|---|
| c. 1, n.º 2–3 | re5 do♯5 si4 la4 (escala descendente) | re5 la4 si4 la4 | la 4.ª abajo y el paso al si plagal: la aclamación, no una escala |
| c. 3 | una línea que suba hacia la cima | re5 repetido nueve veces | el grito colectivo: la nota repetida es la multitud |
| c. 5 | transportar c. 1 un grado arriba (mi5 si4 do♯5 si4) | mi5 **la4 fa♯5** mi5 | la nota común: la4 es el eje de las dos frases, y el salto de 6.ª nace de no moverlo |
| c. 7 | repetir c. 3 un grado arriba (mi5 × 9) | mi5 con la bordadura fa♯5 | la intensificación: la segunda vez la nota fija ya tiene vecina |
| c. 1–8 | coronar con una cima única | fa♯5, la cima, aparece cinco veces | la cima repetida (rasgo del maestro en el estudio) |

**Notas decisivas**: la **caída re5–la4 con el si4 plagal** (c. 1: es «Hal-le-lu-jah»), el **re5
repetido** de c. 3 y el **la4 que no se mueve** en c. 5. Si c. 5 fuera una secuencia exacta, el
salto de 6.ª a fa♯5 no existiría, y con él la sensación de que la segunda frase «abre» más que la
primera con las mismas notas.

**La línea interior.** Dos voces. La superior sube por grado a lo largo de ocho compases: re5
(c. 1–4) → mi5 (c. 5–8) → fa♯5 como vecina (c. 7–8) y bajada fa♯–mi–re–do♯ en la cadencia (6–5–4–3
de la). La inferior es un pedal: **la4**, tocado en c. 1, 2, 5 y 6, la nota común de I y V. Es
melodía compuesta con una voz fija; el «movimiento» del tema entero es un solo paso (re → mi).

**El ritmo como gesto.** ♩. ♪♪♪ 𝄽: el ritmo del habla («Hal-le-lu-jah»), acento en «Hal» largo. Lo
que más pesa es el **silencio**: hay silencio en los ocho compases, diez en total, a veces en la
parte débil (c. 3, c. 7: r8 entre grupos de 16 16 8 8), que convierte la nota repetida en síncopa.
Es la melodía que más respira de la tanda (más de una frase por compás). c. 4 desplaza el acento
(negras en la parte débil: do♯8 re4 do♯8).

**La repetición.** c. 2 = c. 1, c. 6 = c. 5; c. 5–8 repite c. 1–4 un grado arriba, pero con dos
cambios en sitios fijos (el la4 que no sube; la vecina fa♯5 en c. 7). **Seis alturas** en ocho
compases (la4, si4, do♯5, re5, mi5, fa♯5), ámbito de 6.ª, **ninguna 3.ª** suelta: paso, nota repetida
o salto de 4.ª–6.ª.

**El «nombre».** «Hal-le-lu-jah»: negra con puntillo, caída de 4.ª, paso arriba y vuelta, con
silencio detrás.

---

### D6. Grieg, Peer Gynt, «En la gruta del rey de la montaña»

Si menor, 4/4, Alla marcia e molto marcato, *pp*. Armonía de la textura del corpus
(`grieg-op46-4-pf`): la mano izquierda es un **pedal si–fa♯** (si0 fa♯1 si0 fa♯1, negras) bajo los
c. 1–3 del tema, y re–la (III) bajo c. 4. Toda la armonía cromática está **en la melodía**, sobre un
bajo que no se mueve. Alturas del `.ly` de temas (dos 8.as arriba de la fuente).

**Tabla nota a nota** (c. 1–4, 26 notas; c. 5–8 = c. 1–4 una 8.ª arriba)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | si3 | 1–1 | 8 | i (pedal) | fundamental | — | arranca en la tónica, en el grave |
| 2–4 | do♯4 re4 mi4 | 1–1½…2½ | 8 | i | paso | seguir la escala | cumple |
| 5 | fa♯4 | 1–3 | 8 | i | 5.ª | sol4 (la escala sigue) | — |
| 6 | re4 | 1–3½ | 8 | i | 3.ª | sol4 | **da la vuelta**: cae una 3.ª, la escala era un amago |
| 7 | fa♯4 | 1–4 | 4 | i | 5.ª, primera negra | — | rebote 5–3–5: llega y se planta |
| 8 | mi♯4 | 2–1 | 8 | (V de V sobre el pedal) | **cromática**: sensible de fa♯ | sol4 o mi4 diatónico | **sorprende**: medio tono abajo |
| 9 | do♯4 | 2–1½ | 8 | id. | 3.ª abajo | — | el mismo rebote que n.º 6 |
| 10 | mi♯4 | 2–2 | 4 | id. | vuelta, negra | — | se planta en la cromática |
| 11 | mi4 | 2–3 | 8 | (♭II sobre el pedal) | otro semitono abajo | re4 | **sigue resbalando** |
| 12 | do4 | 2–3½ | 8 | ♭II (do mayor) | **do♮: ♭2 frigio / napolitano** | do♯4 | el color del troll |
| 13 | mi4 | 2–4 | 4 | id. | vuelta, negra | — | — |
| 14 | si3 | 3–1 | 8 | i | fundamental | re4 (seguir bajando) | **reinicia**: vuelve a c. 1 |
| 15–20 | do♯ re mi fa♯ re fa♯ | 3 | 8 | i | = c. 1 | negra en fa♯4 | sin negra: sigue corriendo |
| 21 | si4 | 3–4½ | 8 | i | 8.ª de la tónica | — | **4.ª ascendente**: la única nota que cambia de c. 1 a c. 3 |
| 22 | la4 | 4–1 | 8 | III (re) | **la♮: 7.º natural, sin sensible** | la♯4 (sensible) | sorprende: modal |
| 23–25 | fa♯4 re4 fa♯4 | 4–1½…2½ | 8 | III | arpegio de re | — | **el único arpegio del tema** |
| 26 | la4 | 4–3 | 2 | III | 5.ª de re | si4 o la♯4 | se queda en la♮, larga: final abierto |

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Grieg | Qué se perdería |
|---|---|---|---|
| c. 1, n.º 6 | si do♯ re mi fa♯ **sol la si** (la escala completa) | fa♯ re fa♯ | el sigilo: la escala se interrumpe antes de llegar arriba |
| c. 2 | mi4 do♯4 mi4 \| re4 si3 re4 (secuencia diatónica por grados) | **mi♯** do♯ mi♯ \| **mi♮ do♮** mi | el resbalón cromático: es lo que hace al tema grotesco y no solo modal |
| c. 3 | variar el compás (otro giro) | = c. 1 salvo la última nota (si4) | el oído reconoce y espera la negra; la corchea de más y el salto a si4 bastan para empujar |
| c. 4 | semicadencia en fa♯ con la♯ (V) | arpegio de re y la♮ larga | la frase acaba en III, sin sensible: no cierra, pide volver a empezar (y vuelve, una y otra vez, hasta el final de la pieza) |
| c. 5–8 | frase nueva, o consecuente que cierre | c. 1–4 una 8.ª arriba, nota por nota | la pieza entera: su forma es la repetición con *crescendo* y *accelerando* |

**Notas decisivas**: el **mi♯4** y el **do♮4** de c. 2, y el **la♮4** largo de c. 4. Con mi♮ y do♯ en
c. 2 el tema es una escalita en si menor; con la♯ en c. 4, una marcha correcta. El mi♯ y el do♮ son
dos sorpresas fuertes colocadas en el mismo compás, y el la♮ deja la frase abierta.

**La línea interior.** Melodía compuesta, de dos voces en terceras mayores que bajan **por
semitonos**. Arriba: fa♯4 (c. 1) → mi♯4 → mi4 (c. 2) → re4 (c. 3, tercera nota). Abajo: do♯4 → do4
(c. 2) → si3 (c. 3, primera nota). Es una bajada cromática 5–♯4–4–3 sobre 2–♭2–1, escondida en los
rebotes de 3.ª. El reinicio de c. 3 no es un «volver a empezar»: es la llegada de la voz inferior a
si. En c. 4, la voz de arriba se para en la4 (el 7 natural) en vez de subir a si: la resolución se
deja para la repetición.

**El ritmo como gesto.** Corcheas *staccato* y negras de llegada: ♪♪♪♪♪♪♩ | ♪♪♩ ♪♪♩ | ♪♪♪♪♪♪♪♪ |
♪♪♪♪𝅗𝅥. La negra es el pie del troll que se planta (c. 1–2: cada 3.ª de rebote termina en negra).
c. 3 **no se planta** (ocho corcheas seguidas): la prisa antes de la única blanca, que es la única
respiración de la frase (c. 4). Una frase de 4 compases, una respiración; el ímpetu está en la
repetición, no en el fraseo.

**La repetición.** Es el extremo de la tanda: c. 3 = c. 1 con una nota distinta, c. 5–8 = c. 1–4 una
8.ª arriba, y la respuesta (c. 10–17 del corpus) es el mismo dibujo en fa♯ (fa♯ sol♯ la♯ si do♯ la♯
do♯ | **re** la♯ re do♯ la♯ do♯): el resbalón de c. 2 vuelve como re♮ → do♯, ahora diatónico. Lo que
cambia es el registro, la tonalidad de paso y, en la obra, el tempo y la orquesta: la melodía no.

**El «nombre».** La escala de cinco notas que sube y rebota (5–3–5), con el resbalón cromático del
segundo compás, *staccato* y *pp* en el grave.

**Honestidad.** Es el único tema de la tanda con **cero notas repetidas** y muchas terceras (47 %):
su motor es el rebote de 3.ª, no la nota repetida. Lo «de maestro» aquí es otra cosa: repetición
literal extrema y dos sorpresas cromáticas en un solo compás, sobre un bajo inmóvil.

---

### D7. Schubert, Marcha militar D 733 n.º 1

Re mayor, 2/4, Allegro vivace. **(Armonía de memoria.)** c. 1 I; c. 2 V7; c. 3 I; c. 4 I (o V:
dudoso); c. 5 I; c. 6 vi o IV (si menor o sol; dudoso); c. 7–8 V7; c. 9 V7 → c. 10 I; c. 11 V7;
c. 12 I; c. 13–14 = c. 9–10; c. 15 mi7 (V de V); c. 16 la (V): semicadencia o cadencia en la.
Alturas del `.ly` (una 8.ª abajo del primo).

**Tabla nota a nota** (c. 1–4 y los puntos clave de c. 6–10)

| # | nota | c.–t | dur. | acorde | función | qué espera el oído | qué hace |
|---|---|---|---|---|---|---|---|
| 1 | la4 | 1–1 | 4 | I | 5.ª | (tras la introducción en re–la) | arranca en la 5.ª |
| 2 | sol4 | 1–2 | 8 | I | de paso | — | baja por grado |
| 3 | fa♯4 | 1–2½ | 8 | I | 3.ª | mi4 | cumple |
| 4 | mi4 | 2–1 | 4 | V7 | 5.ª | re4 | cumple |
| 5 | fa♯4 | 2–2 | 8 | V7 | bordadura superior | re4 | **aplaza** la bajada con una vuelta |
| 6 | mi4 | 2–2½ | 8 | V7 | vuelta | re4 | — |
| 7 | re4 | 3–1 | 4 | I | fundamental | — | **la línea 5–4–3–2–1 ya ha llegado**, en el 3.er compás |
| 8–9 | mi4 fa♯4 | 3–2 | 8 8 | I | paso | sol4 (seguir subiendo) | — |
| 10 | la3 | 4–1 | 8. | I (¿V?) | 5.ª | sol4, la4 | **cae una 6.ª** al grave |
| 11 | si3 | 4–1¾ | 16 | | bordadura superior | — | el puntillo: el tambor |
| 12 | la3 | 4–2 | 8 | | vuelta | — | silencio de corchea: respira |
| 13–15 | la4 sol4 fa♯4 | 5 | 4 8 8 | I | = c. 1 | mi4 (= c. 2) | repite |
| 16 | si4 | 6–1 | 4 | vi o IV | 3.ª / fundamental | mi4 | **una nota cambiada en el sitio conocido** |
| 17–22 | sol la sol fa♯ sol fa♯ | 7 | 8 16 16 8 16 16 | V7 | 7.ª con bordaduras | — | trino escrito: se queda en sol–fa♯ |
| 23–30 | mi mi fa♯ sol la si do♯ re | 8 | 16 × 8 | V7 | escala | — | **escalera** de una 7.ª: lanza al registro de arriba |
| 31–35 | mi5 mi5 mi5 re5 mi5 | 9 | 8 16 16 8 8 | V7 | 5.ª repetida + bordadura inf. | resolver | fanfarria: **nota repetida** |
| 36–38 | fa♯5 sol5 la5 | 10 | 8 8 4 | I | paso hacia la 5.ª | — | sube a la5 negra |

c. 11 mi5 fa♯5 sol5 (V7) | c. 12 fa♯5 mi5 re5 (I) | c. 13–14 = c. 9–10 | c. 15 **sol♯5** la5 si5. do♯6
(V de V) | c. 16 la5.

**Contrafácticos**

| Lugar | Lo «correcto» | Lo que hace Schubert | Qué se perdería |
|---|---|---|---|
| c. 3–4 | seguir subiendo (sol4 la4) o cadencia en re4 | caída de 6.ª a la3 con 8. 16 8 | el redoble: el registro grave es la percusión de la marcha |
| c. 6 | repetir c. 2 (mi4) o secuencia | si4 (vi/IV) | la desviación del consecuente en su 2.º compás |
| c. 7 | un arco que suba a la cima | sol–fa♯–sol–fa♯ (trino escrito) | la tensión del V7 sin moverse de sitio |
| c. 9 | arco nuevo arriba | mi5 mi5 mi5 re5 mi5 | la trompeta: nota repetida en el pulso |
| c. 15 | repetir c. 11 (mi5 fa♯5 sol5) | **sol♯5** la5 si5 do♯6 | la modulación a la sin compás nuevo: un sostenido en el sitio conocido |

**Notas decisivas**: la **caída a la3 con el puntillo** (c. 4), el **mi5 repetido** de c. 9 y el
**sol♯5** de c. 15. La caída y la fanfarria son el carácter militar; el sol♯5 es el destino.

**La línea interior.** c. 1–3, en las cabezas de compás: la4 (c. 1) – [sol fa♯] – mi4 (c. 2) – re4
(c. 3): **la bajada 5–4–3–2–1 completa en tres compases**. El tema empieza por la cadencia y luego
tiene que hacer algo (la caída al grave, la segunda frase que se desvía). c. 9–12, una 8.ª arriba: mi5
– fa♯ sol **la5** – mi5 fa♯ sol – fa♯ mi **re5**: 2–3–4–5 y 2–3–4 | 3–2–1. La primera mitad baja del 5
al 1; la segunda sube del 2 al 5 y vuelve a cerrar en el 1, una 8.ª arriba. La escalera de c. 8 es la
costura de registro entre las dos.

**El ritmo como gesto.** c. 1–3: ♩ ♪♪ (largo–corto–corto, el paso de marcha). c. 10–12: ♪♪ ♩
(corto–corto–largo): **el ritmo de la segunda mitad es el de la primera al revés**. c. 4 (8. 16 8
𝄾) es el redoble y la respiración. c. 7–8 doblan la densidad (semicorcheas) justo en el V7, antes de
la fanfarria. Respira en c. 4 y c. 16; en medio, la nota larga de c. 10, 12 y 14 hace de pausa.

**La repetición.** c. 5 = c. 1; c. 13–14 = c. 9–10; c. 9–12 vuelven con la cadencia cambiada
(c. 15). La forma: repite hasta el sitio donde cerraba y ahí se desvía (gramática §3), dos veces.

**El «nombre».** El paso de marcha la–sol fa♯ | mi–fa♯ mi | re–mi fa♯ con el redoble grave
la3–si3–la3, y la fanfarria en mi5.

**Honestidad.** Es el tema más «de manual» de la tanda: 82 % de pasos, una escalera de semicorcheas
(c. 8) y un trino escrito. Pero la escala sale una sola vez, en la costura, y el resto del oficio es
de maestro: nota repetida en la fanfarria, salto de 6.ª al grave, el desvío por una nota.

---

### Patrones de la tanda D

1. **Lo vivo se sostiene con una nota que no se mueve.**
   - Lo correcto: en un tempo rápido, llenar de notas distintas para que «pase algo».
   - El maestro: fija una nota y deja que el ritmo la mueva; la altura nueva llega rara y cuenta.
   - Ejemplos: Vivaldi c. 1 (sol♯4 × 3); Händel c. 3 (re5 nueve veces, con silencios); Verdi c. 1–4
     (re5 seis veces como voz de arriba); Bizet c. 2–4 (la4 en 7 de las 18 notas); Strauss (46 % de
     intervalos de nota repetida); Schubert c. 9 (mi5 × 4). Cinco de siete temas usan **6–10 alturas**.

2. **El salto grande va a la nota larga; el paso, a la corta.**
   - Lo correcto: saltos de 3.ª repartidos y notas largas donde «toca» (final de compás).
   - El maestro: el único salto del gesto cae en la nota de más duración y en tiempo fuerte o
     semifuerte; los pasos y las bordaduras van en las figuras cortas.
   - Ejemplos: Vivaldi c. 1 (mi4 → si4, negra con puntillo); Verdi anacr. → c. 1 (fa4 → re5, cinco
     corcheas) y c. 5 (re5 → fa5, ídem); Strauss c. 2 (la4 → la5, blanca); Händel c. 1 (re5 largo y luego
     la 4.ª abajo en corchea). Casi no hay 3.as sueltas: 0,00–0,04 en Vivaldi, Verdi, Händel y Schubert.

3. **Melodía compuesta con una voz fija.**
   - Lo correcto: una sola línea que sube y baja en arco.
   - El maestro: dos voces implícitas, y una de ellas es un pedal o casi.
   - Ejemplos: Händel (la4 eje en c. 1, 2, 5, 6; la voz de arriba solo da un paso re5 → mi5); Verdi
     (fa4 de rebote bajo re5); Vivaldi (si4 arriba, sol♯–fa♯ abajo); Grieg (dos voces en 3.as que bajan
     por semitonos: fa♯–mi♯–mi–re sobre do♯–do–si, c. 1–3); Strauss (arpegio grave y pares agudos,
     cuya reducción es fa♯5–sol5–sol5–fa♯5 en 16 compases).

4. **Una nota cambiada en el sitio conocido decide el destino** (confirma gramática §2).
   - Lo correcto: escribir una frase nueva para cambiar de armonía o modular.
   - El maestro: repite el gesto y cambia una nota, en el mismo sitio rítmico.
   - Ejemplos: Strauss c. 3/7/11/15 (fa♯5 – sol5 – sol5 – fa♯5: I – V7 – V7 – I); Schubert c. 15
     (sol♯5 por mi5: modula a la); Bizet c. 8 (do4 donde la secuencia pedía mi4); Grieg c. 3 (si4 en la
     última corchea, única diferencia con c. 1); Händel c. 5 (la4 que no se transpone).

5. **La sorpresa va en la última nota de la unidad o en una sola nota cromática.**
   - Lo correcto: un poco de novedad en todas partes.
   - El maestro: todo previsible salvo una nota, y esa nota está al final del gesto o es un semitono
     ajeno en medio de una nota repetida (el «contraste de expectativa» del estudio).
   - Ejemplos: Verdi do♯5 (c. 4) y si♮4 (c. 7–8) dentro de notas repetidas; Grieg mi♯4 y do♮4 (c. 2);
     Strauss si4 (c. 9: la 9.ª, en la nota larga); Bizet do4 (c. 8); Vivaldi la♯ en el bajo (c. 3), con
     la melodía previsible encima.

6. **Repetición literal, cambio de capa.**
   - Lo correcto: no repetir un compás tal cual.
   - El maestro: repite compases enteros y cambia el matiz, el registro o la armonía de debajo.
   - Ejemplos: Vivaldi (c. 1 = c. 2 = c. 4 = c. 5, con el eco f/*p*); Grieg (c. 5–8 = c. 1–4 una 8.ª
     arriba); Verdi (c. 2 = c. 3, c. 7 = c. 8); Händel (c. 2 = c. 1, c. 6 = c. 5); Strauss (unidades 1
     y 2, 3 y 4, idénticas salvo una nota).

7. **No coronar: la tónica aguda se niega o la cima es una vecina.**
   - Lo correcto: subir a la tónica (o a la 3.ª) en la octava de arriba en el clímax.
   - El maestro: la cima es una bordadura o una disonancia, y a menudo se repite.
   - Ejemplos: Strauss no toca re5 en 16 compases y su cima (si5) es la 9.ª de V, dos veces; Vivaldi no
     pasa de do♯5 (la 6.ª bordada sobre IV 6/4); Händel toca fa♯5 cinco veces como vecina de mi5; Grieg
     acaba en la♮4 sin subir a si.

8. **El arpegio, uno y en su sitio.**
   - Lo correcto: arpegiar cada acorde para «definir la armonía».
   - El maestro: o no arpegia, o arpegia una vez en la cadencia, o convierte un único arpegio en el
     gesto que se repite.
   - Ejemplos: Vivaldi c. 3 (fa♯–re♯–si, solo en la semicadencia); Grieg c. 4 (re mayor, solo al final
     de la frase); Strauss (un arpegio de tres notas, siempre con el mismo ritmo, cuatro veces).

9. **Empezar en la disonancia o en la cadencia.**
   - Lo correcto: el consecuente empieza en nota del acorde, y la línea baja al 1 al final.
   - El maestro: el consecuente puede empezar en la 7.ª en el tiempo fuerte, y la línea puede llegar al
     1 en el tercer compás.
   - Ejemplos: Bizet c. 5 (si♭4, 7.ª de do7, en el tiempo); Schubert c. 1–3 (5–4–3–2–1 completa en tres
     compases, y luego cae al grave); Verdi c. 9 (do5 de apoyatura antes de la tónica).

10. **Respirar con el silencio o con el registro, en el mismo sitio del compás.**
    - Lo correcto: frases de 4 compases que fluyen sin cortes.
    - El maestro: corta en un sitio fijo del compás y con frecuencia, o respira por una caída de
      registro.
    - Ejemplos: Händel (diez silencios en 8 compases); Bizet (cada 2 compases, siempre 4~8 𝄾); Vivaldi
      (frases de 3 compases, el silencio siempre en la primera corchea del tiempo 4); Strauss (sin
      silencios: respira por la caída de una 10.ª o una 11.ª cada 4 compases).

### Lo que contradice el «manual»

- **Nota repetida justo donde el manual se movería.** Vivaldi c. 1 (tres sol♯ al empezar), Händel
  c. 3 (re5 × 9), Bizet c. 2 (la4 la4 en el sitio de cerrar el acorde), Strauss (la anacrusa re4–re4 y
  todos los pares que cruzan la barra), Verdi c. 1–4, Schubert c. 9. Un LLM no repetiría nunca la
  anacrusa (Strauss) ni el compás 1 en el 2 (Vivaldi, Händel).
- **Quedarse quieta.** Bizet rodea la4 durante tres compases; Händel mueve la voz de arriba un solo
  grado en ocho compases; Verdi tiene re5 cuatro compases. La quietud es la base contra la que la
  sorpresa se oye.
- **No coronar.** Strauss niega la tónica aguda; Vivaldi y Händel tienen la cima como vecina. El
  manual pondría la nota más aguda en el clímax, y una sola vez.
- **Arpegiar, pero aquí.** Vivaldi y Grieg guardan su único arpegio para el final de la frase.
  Strauss es la excepción que confirma la regla: un tema-arpegio, pero de un solo gesto repetido.
- **Saltos grandes en lo rápido, sin rellenar.** Verdi rebota la 6.ª sin llenarla nunca; Strauss
  salta 8.ª, 10.ª y 11.ª aumentada; Bizet y Schubert caen una 5.ª o una 6.ª al grave al final de la
  unidad. El manual «llenaría el hueco» (salto y paso contrario); aquí el salto se repite tal cual o
  cae al registro grave, como un cambio de voz.
- **Lo que sí es «de manual».** Schubert, c. 7–8 (trino escrito y escalera de semicorcheas de una 7.ª)
  y, en parte, el arranque de Grieg (escala de cinco notas). En los dos casos la escala sale una vez y
  hace de costura o de amago, no de material de relleno. Y Grieg no repite notas: su motor es el
  rebote de 3.ª (47 % de 3.as), lo que el estudio atribuye al pastiche; lo salva la repetición literal
  y el cromatismo colocado.
- **Cómo se sostiene lo rápido con pocas alturas.** Tres recursos, juntos: (1) **una célula rítmica**
  por tema (Vivaldi 8 8 8 16 16 | 4. 16 16; Bizet 4 | 8. 16; Händel 4. 8 8 8 𝄽); (2) **la nota repetida
  como pulso**, para que el ritmo se oiga sin cambiar de altura; (3) **las alturas nuevas, racionadas**:
  la nota que no se ha oído llega una vez por frase, en la nota larga o al final (si4 de Vivaldi, fa5
  de Verdi, si4 de Strauss, sol♯5 de Schubert). El manual hace lo contrario: muchas alturas, poco
  ritmo, y la sorpresa repartida.


---

# §2. Contraste: nuestros temas

## Contraste: nuestros temas, nota a nota

> Fuente: `partitura_texto.py` sobre cada obra (Csárdás: la versión del commit e7684ac), con el
> cifrado de su `plan.toml`. Alturas en español con octava (do4 = do central). Duraciones:
> sc = semicorchea, ♪ = corchea, ♪. = corchea con puntillo, ♩ = negra, ♩. = negra con puntillo,
> 𝅗𝅥 = blanca. «t.» = tiempo del compás; en 6/8 doy la corchea (corch. 1–6). Las medidas de cada tema
> (notas repetidas, saltos, notas por negra) salen de un recuento de los intervalos de la melodía en
> los compases citados; comparar con la tabla de §3.4 de `discriminador-superficie.md` (maestro:
> nota repetida 0,12, saltos ≥ 3 st 0,38, saltos ≥ 5 st 0,20, 1,63 notas por pulso, 0,34
> respiraciones por compás).

### E1. Rondó brillante (estribillo A1, c. 1–20)

2/4, ♩ = 132, violín en la cuerda Sol, p. El antecedente (c. 1–8) y el consecuente una 8.ª arriba
(c. 9–20, con la cadencia evitada del c. 16). Las notas del antecedente:

```
c.1  I      la3 la3 la3 | fa♯4 mi4          c.5  IV     la3 la3 fa♯4 | re4 re4 si4
c.2  V65 I  mi4 re4 do♯4 si3 | do♯4 la3     c.6  V7/V   fa♯4 fa♯4 re♯5 | do♯5 si4 la4 fa♯4
c.3  V43    sol♯3 sol♯3 sol♯3 | mi4 re4     c.7  Cad64  la4 la4 la4 | fa5 mi5
c.4  I6     do♯4 si3 do♯4 re4 | mi4 —       c.8  SC:V   re5 do♯5 si4 la4 | sol♯4 —
```

**1. Nota a nota (c. 1–4)**

| # | Nota | c.–t. | Dur. | Acorde (bajo) | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1 | la3 | 1–1 | sc | I (la2) | fundamental | la tónica | cumple | no: abrir picado en la cuerda Sol, en lo grave, es un gesto con carácter |
| 2 | la3 | 1–1¼ | sc | I | nota repetida | que se mueva | aplaza | no: la repetición es el impulso |
| 3 | la3 | 1–1½ | ♪ | I | nota repetida (3.ª vez) | ya, movimiento | aplaza y tensa | no: lo más «de maestro» del tema |
| 4 | fa♯4 | 1–2 | ♪ | I (mi2) | apoyatura 6–5, en el tiempo | un paso (si3, do♯4) o el mi4 del acorde | sorprende: 6.ª mayor (9 st) a nota ajena | a medias: el salto a la nota expresiva es fórmula, pero la repetición lo prepara |
| 5 | mi4 | 1–2½ | ♪ | I | resolución | mi4 | cumple | sí: salto y caída inmediata por grado, el «suspiro» de libro |
| 6 | mi4 | 2–1 | sc | V65 (sol♯2) | fundamental, repetida sobre la barra | movimiento | aplaza | no: la nota que sigue igual al cambiar el acorde |
| 7 | re4 | 2–1¼ | sc | V65 | 7.ª | do♯4 | cumple | — |
| 8 | do♯4 | 2–1½ | sc | V65 | de paso | si3 | cumple | — |
| 9 | si3 | 2–1¾ | sc | V65 | 5.ª | do♯4 | cumple | — |
| 10 | do♯4 | 2–2 | ♪ | I (la2) | 3.ª | do♯4 o la3 | cumple | — |
| 11 | la3 | 2–2½ | ♪ | I | fundamental | cierre del giro | cumple | sí: c. 2 entero es relleno del salto (mi–re–do♯–si–do♯–la), cuatro semicorcheas en un solo sentido |
| 12 | sol♯3 | 3–1 | sc | V43 (si2) | 3.ª (sensible) | la célula otra vez | cumple | no |
| 13 | sol♯3 | 3–1¼ | sc | V43 | repetida | — | cumple | no |
| 14 | sol♯3 | 3–1½ | ♪ | V43 | repetida | — | cumple | no |
| 15 | mi4 | 3–2 | ♪ | V43 | fundamental: **nota del acorde** | la apoyatura, como en el c. 1 | la promete y no la da: salto de 6.ª menor a una consonancia | sí: la célula pierde su gesto armónico a la primera; es un arpegio sol♯–mi |
| 16 | re4 | 3–2½ | ♪ | V43 | 7.ª (del acorde) | do♯ | cumple | sí: un «suspiro» sin disonancia, decorativo |
| 17 | do♯4 | 4–1 | sc | I6 (do♯3) | 3.ª; resuelve la 7.ª | do♯4 | cumple | — |
| 18 | si3 | 4–1¼ | sc | I6 | bordadura inferior | — | cumple | — |
| 19 | do♯4 | 4–1½ | sc | I6 | vuelta | — | cumple | — |
| 20 | re4 | 4–1¾ | sc | I6 | de paso | mi4 | cumple | — |
| 21 | mi4 | 4–2 | ♪ (+ silencio) | I6 | 5.ª | respiro | cumple y respira | no: la primera respiración, en su sitio |

Lo que viene: c. 5, la célula en disminución, dos por compás (la3 la3 fa♯4 · re4 re4 si4); el si4 del
t. 2½ anticipa la fundamental del V7/V. c. 6, otro salto de 6.ª (fa♯4 → re♯5), otra vez a nota del
acorde, y la cola si4–la4–fa♯4 por terceras. c. 7, la promesa: la4 ×3 → **fa5** (6.ª menor) → mi5. c. 8,
re5–do♯5–si4–la4–sol♯4: seis notas por grado que bajan justo lo que subió el salto.

**2. Notas decisivas.** Tres: la la la del c. 1 (t. 1–1½), el fa♯4 del c. 1 t. 2 y el **fa5 del c. 7
t. 2**. Si el fa♯ fuera mi, la célula sería un arpegio; si el fa5 fuera fa♯5, no habría obra (la
promesa organiza los 183 compases). En cambio, **ninguna nota de los compases pares es decisiva**: c. 2,
4, 8, 12, 14, 15, 17 y 19 se pueden cambiar por cualquier otra escala de cuatro semicorcheas sin que el
tema se resienta. El tema tiene nombre en los impares y relleno en los pares.

**3. La línea interior.** Es melodía compuesta y es lo mejor del antecedente: las llegadas de cada
salto (mi4 c. 1–2, re4 c. 3, do♯4 c. 4) bajan 5̂–4̂–3̂, y las notas repetidas (la3, sol♯3, la3) son una
voz grave que borda la tónica. En c. 5–8 la voz de arriba sube por registro (fa♯4, re♯5, mi5: el 5̂
trasladado una 8.ª) y cae a sol♯4. En el consecuente la línea de fondo **da dos vueltas** sobre
mi5–la5 (c. 9–15 y, tras la cadencia evitada, c. 16–19) antes de coronar en si5 (c. 18). La segunda
vuelta está justificada por la cadencia evitada; pero las dos suben por escala al la5.

**4. El ritmo como gesto.** No cambia cada compás: alterna dos figuras, la célula (♬♪ ♪⁀♪: c. 1, 3,
7, 9, 11, 16) y la carrera (♬♬ ♪♪: c. 2, 4, 8, 10, 12, 14, 15, 17, 19). La célula lleva el peso y se
sostiene; la carrera es anónima. La entropía rítmica es baja (solo sc y ♪ hasta el c. 13; ni una
síncopa, ni una nota más larga que la negra). Respira con silencio en el c. 4 t. 2½ y el c. 8 t. 2½;
después, del c. 9 al 19, **once compases sin aire**, salvo las negras la5 (c. 13) y si5 (c. 18).

**5. La repetición.** Bien: c. 9–10 = c. 1–2 a la 8.ª, nota por nota (la armonía cambia solo en el
t. 2 del c. 10 y las notas siguen valiendo), y el c. 16 = c. 9 literal (la cabeza tapa la cadencia).
La célula repite cuando la armonía cambia (c. 3 sobre V43, c. 11 con 7.ª sobre V42/IV): variar ahí es
razonable. Las carreras nunca vuelven igual (c. 12, 14, 15, 17 y 19 son cinco escalas distintas), y
eso es variación por defecto, no por necesidad.

**6. El «nombre».** Sí: la nota repetida picada y el suspiro de 6.ª se reconocen en dos segundos (el
usuario ya se quedó con la nota repetida en el cuaderno piloto). Lo que se reconoce es el ritmo y la
repetición; el salto de 6.ª solo, no (ver E3: es el mismo salto de la Humoresque).

**7. Diagnóstico «de manual».**
- **Salto y relleno**, en dos escalas: dentro de la célula (c. 1, 3, 7, 9, 16: salto de 6.ª y caída
  por grado) y entre compases (c. 7–8: la4 → fa5 y seis notas por grado hasta sol♯4; c. 1–2 igual).
- **Saltos grandes pero frecuentes**: seis de 6.ª en ocho compases (c. 1, 3, 5 ×2, 6, 7); 0,19 de
  saltos ≥ 5 st (como el maestro), pero repartidos con regularidad de metrónomo, uno por compás impar.
  La sorpresa está repartida; solo el fa♮ del c. 7 está colocado.
- **Arpegio disfrazado**: los saltos de c. 3 (sol♯3–mi4) y c. 6 (fa♯4–re♯5) caen en notas del acorde,
  y c. 6 acaba si4–la4–fa♯4 por terceras.
- **Arco por compás** en las carreras: c. 14 sube, c. 15 baja, c. 17 sube, c. 19 baja; cada compás una
  dirección.
- **Cima única coronando**: si5, negra, c. 18 (90 % de la frase), alcanzado por escala desde re5 (c. 17)
  con 4.ª final; no se repite.
- **Respiración escasa** en el consecuente (c. 9–19).
- **Lo que no es de manual** (y hay que conservar): la nota repetida (0,19 de intervalos 0, más que el
  maestro), la repetición literal de c. 9–10 y 16, la voz grave que borda la tónica y el fa♮ sin
  explicar del c. 7.

### E2. Tarantela en mi menor (lema c. 1–2; T1 c. 5–24; T2 c. 35–48)

6/8, ♩. = 138, violín. El lema (f, solo): si5 ♩ do6 ♩ si5 ♩ | la5 ♪ si5 ♪ la5 ♪ re♯5 ♩. (calderón).
T1 (p) lo convierte en tema: la cabeza Si–Do–Si en **tres negras que cruzan el 6/8** (hemiolia).

```
c.5  i          si5 ♩  do6 ♩  si5 ♩             c.9   V65/iv    si5 do6 si5 re6 mi6 re6 (♪)
c.6  V65        la5 ♩  si5 ♪  la5 ♩  fa♯5 ♪      c.10  iv        do6 re6 do6 la5 si5 la5
c.7  V7         fa♯5 ♩ sol5 ♩ fa♯5 ♩            c.11  viio7/V V  sol5 mi5 do♯5 fa♯5 si5 la♯5
c.8  i          mi5 ♩  si4 ♪  mi5 ♩  sol5 ♪      c.12  SC:V      si5 ♩. —
```

**1. Nota a nota (c. 5–8)**

| # | Nota | c.–corch. | Dur. | Acorde (bajo) | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1 | si5 | 5–1 | ♩ | i (mi2) | 5.ª | el 6/8 de tarantela (♩♪) | cumple la altura, rompe el metro (negra) | no |
| 2 | do6 | 5–3 | ♩ | i | bordadura superior de semitono (♭6̂), acentuada a contratiempo | la 2.ª mitad del compás en la corch. 4 | sorprende: el acento cae en la corch. 3 (hemiolia) | rítmicamente no; melódicamente sí: 5–♭6–5 es el gesto más gastado del menor |
| 3 | si5 | 5–5 | ♩ | i | vuelta | — | cumple | — |
| 4 | la5 | 6–1 | ♩ | V65 (re♯2) | 7.ª | si5 o fa♯5 | cumple | — |
| 5 | si5 | 6–3 | ♪ | V65 | fundamental (bordadura sup.) | — | cumple | — |
| 6 | la5 | 6–4 | ♩ | V65 | 7.ª | — | cumple | — |
| 7 | fa♯5 | 6–6 | ♪ | V65 | 5.ª | sol5 / mi5 | cumple | sí: ♩♪♩♪ es el ritmo tipo de tarantela, sin giro propio |
| 8 | fa♯5 | 7–1 | ♩ | V7 (si1) | 5.ª, repetida sobre la barra | movimiento | aplaza | no: la única nota repetida de c. 5–12 |
| 9 | sol5 | 7–3 | ♩ | V7 | bordadura (♭6 de si) | la cabeza transportada | cumple: la cabeza una 4.ª abajo | no: la cabeza vuelve igual, con hemiolia |
| 10 | fa♯5 | 7–5 | ♩ | V7 | vuelta | mi5 | cumple | — |
| 11 | mi5 | 8–1 | ♩ | i (mi2) | fundamental | mi5 | cumple: cierra en 1̂ al 4.º compás | sí: cierre a la tónica demasiado pronto |
| 12 | si4 | 8–3 | ♪ | i | 5.ª, salto de 4.ª abajo | — | — | sí |
| 13 | mi5 | 8–4 | ♩ | i | fundamental, salto de 4.ª arriba | — | — | sí |
| 14 | sol5 | 8–6 | ♪ | i | 3.ª | — | — | sí: mi–si–mi–sol es el acorde de tónica dibujado |

**2. Notas decisivas.** Una, y es rítmica: el **do6 del c. 5 en la corch. 3**, la bordadura acentuada
que cruza el compás. Si se pone en la corch. 4 (♩♪♩♪ normal), el tema desaparece. El re♯5 con calderón
del lema (c. 2 corch. 4) es la otra: deja el grito en la sensible. Fuera de eso, c. 8, 11 y 16 (los
compases de llegada) son intercambiables: cualquier dibujo de mi menor serviría.

**3. La línea interior.** c. 5–8: si5 (5̂) – la5 (sobre V) – fa♯5 – mi5 (1̂): un 5–4–2–1 que **cierra en
el 4.º compás**; la presentación ya ha terminado la historia. c. 9–12: si5–do6–re6–**mi6** (c. 9) y
caída a si5 (c. 12): un arco. c. 13–24 repite el plan con la cabeza y luego **sube por grados, un
escalón por compás**: do6 (c. 17), re6–mi6 (c. 18), mi6–re♯6 (c. 19), fa♯6–**sol6** (c. 20), y tras la
cadencia rota (c. 21, mi6 sobre VI) vuelve al si5 (c. 23) y al mi6 (c. 24). La línea avanza, pero por
escalera: es la «escalera» que el analizador de oficio ya avisa.

**4. El ritmo como gesto.** Sí lo hay y se sostiene: la hemiolia ♩♩♩ (c. 5, 7, 13, 15, 20, 23) contra el
♩♪♩♪ (c. 6, 8, 14, 16), y la disminución en corcheas (c. 9–10, 17–18). Es el mejor rasgo del tema: una
síncopa estructural, el rasgo que más le falta al resto (§3.4: síncopas 0,10 por compás en el maestro
frente a 0,01). Respira poco: silencio en el c. 12 y el c. 24; en veinte compases, dos (0,1 por
compás). El motor no se para nunca, y en una tarantela eso se puede defender; en el tema, no tanto.

**5. La repetición.** Bien: c. 13–14 = c. 5–6 literal; c. 15–16 = c. 7–8 una 8.ª abajo (fa♯4 sol4 fa♯4 |
mi4 si4 mi5 sol5), con la misma armonía; c. 17–18, la disminución de c. 9–10 en secuencia; c. 23, la
cabeza literal sobre la cadencia. Es economía de verdad: la cabeza vuelve seis
veces en veinte compases. Pero casi no hay **nota repetida** (0,03; el maestro 0,12): en una tarantela,
donde la nota repetida es el idioma, es una ausencia notable.

**6. El «nombre».** Sí, por el ritmo: tres negras contra el 6/8. Por las alturas, no: si–do–si en mi menor
es la bordadura de toda la música en menor (la misma de En vela, mi–fa–mi en la menor, y del fa♮→mi del
Rondó: ver la comparación).

**7. Diagnóstico «de manual».**
- **Arpegio** en los compases de llegada: c. 8 (mi5 si4 mi5 sol5), c. 11 (sol5 mi5 do♯5, el 7.ª
  disminuida por terceras), c. 16 (mi4 si4 mi5 sol5, una 8.ª y media de tónica). Es la respuesta por
  defecto a la cabeza.
- **Escalera** c. 17–20 (un grado por compás hasta la cima).
- **Cima única coronando**: sol6, c. 20 (el 16.º de 20 compases, 80 %), f, sin repetir, y después la
  cadencia rota.
- **Cierre en 1̂ en el c. 8**: la presentación se cierra sola; el maestro dejaría el 1̂ para el final.
- **Respiración escasa** (dos silencios en veinte compases).
- **Lo que no es de manual**: la hemiolia (sorpresa métrica fija, no repartida), la cabeza repetida
  literalmente, la 8.ª baja del c. 15 (cambio de registro a armonía igual).

**T2 (sol mayor, c. 35–48), en breve.** si4 ♩ do5 ♪ si4 ♩ la4 ♪ (c. 35, I) | si4 ♩. la4 ♩. (c. 36, V43:
retardo) | sol4 ♩ si4 ♪ re5 ♩ mi5 ♪ (c. 37, I6) | mi5 compás entero (c. 38, IV) | mi5 ♩. la4 ♩. (c. 39) | re5 mi5
re5 ♪ si4 ♩. (c. 40) | la4 compás entero (c. 41, SC). Consecuente c. 42–45 = c. 35–38 a la 8.ª, literal; c. 46
**mi♭6** (iv6, mezcla) y c. 49 **si♭5** sobre ♭VI (cadencia rota): dos sorpresas colocadas, sobre una
base que se repite. Es el tema más «de maestro» de la obra: 0,75 notas por negra, una nota de un compás
entero cada 2–3 compases (c. 38, 41, 45, 48, 49), repetición literal y dos colores escasos. El punto
débil es el c. 37: **sol4–si4–re5–mi5, arpegio que sube a la nota expresiva** (la 6.ª añadida), que
además es el mismo salto de 6.ª (sol4–mi5) de los otros temas, en arpegio. El mi5 tenido que pasa de
6.ª añadida (c. 37) a 3.ª de IV (c. 38) es bueno: la nota que cambia de función sin moverse.

### E3. Humoresque en fa (tema de A1, c. 3–12)

2/4, ♩ = 66, violonchelo, p; el piano, acordes a contratiempo en la m.d. Frase de 10 compases que acaba en
semicadencia.

```
c.3  I      do4 ♪.  la4 sc | sol♯4 ♪ la4 ♪        c.8   V      mi4 ♪.  do5 sc | si4 ♪ do5 ♪
c.4  V65    si♭4 ♪. la4 sc | sol4 ♪ mi4 ♪         c.9   vi     fa4 sc  re5 ♪. | do♯5 sc re5 ♪.
c.5  V43    sol3 ♪. mi4 sc | re♯4 ♪ mi4 ♪         c.10  ii6    do5 ♪.  si♭4 sc | la4 ♪ sol4 ♪
c.6  I6     fa4 ♪.  sol4 sc | la4 ♪ —             c.11  V65/V  fa4 ♩ | mi4 re4 do4 si3 (sc)
c.7  IV     re4 ♪.  si♭4 sc | la4 ♪ si♭4 ♪        c.12  SC:V   do4 ♩ | —
```

**1. Nota a nota (c. 3–6 y la llegada a la cima, c. 9)**

| # | Nota | c.–t. | Dur. | Acorde (bajo) | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1 | do4 | 3–1 | ♪. | I (fa2) | 5.ª | la tónica o el 5.º | cumple | — |
| 2 | la4 | 3–1¾ | sc | I | 3.ª; salto de 6.ª mayor (9 st) en la semicorchea débil | un paso | sorprende (la 1.ª vez) | sí: salto a la nota de llegada, que además es del acorde (arpegio do–la) |
| 3 | sol♯4 | 3–2 | ♪ | I | bordadura inferior cromática, en el tiempo | la4 | el «guiño» | a medias: es el adorno de salón más común, pero aquí es la idea |
| 4 | la4 | 3–2½ | ♪ | I | vuelta | — | cumple | — |
| 5 | si♭4 | 4–1 | ♪. | V65 (mi2) | 7.ª, en el tiempo | la4 (paso) | cumple | — |
| 6 | la4 | 4–1¾ | sc | V65 | de paso | — | cumple | — |
| 7 | sol4 | 4–2 | ♪ | V65 | fundamental | — | cumple | — |
| 8 | mi4 | 4–2½ | ♪ | V65 | 3.ª (sensible) | — | cumple | sí: si♭–(la)–sol–mi es el V7 por terceras, de arriba abajo |
| 9 | sol3 | 5–1 | ♪. | V43 (sol2) | 5.ª; salto de 6.ª mayor abajo desde mi4 | resolución de la sensible (fa4) | aplaza: deja la sensible colgando y baja de registro | no: el salto hacia abajo es lo mejor del compás (aunque sea otra 6.ª, en espejo) |
| 10 | mi4 | 5–1¾ | sc | V43 | 3.ª; otra 6.ª mayor | — | cumple la fórmula | sí: el mismo salto, una 3.ª abajo |
| 11 | re♯4 | 5–2 | ♪ | V43 | bordadura inferior cromática | mi4 | cumple | sí: el guiño, repetido |
| 12 | mi4 | 5–2½ | ♪ | V43 | vuelta | fa4 | cumple | — |
| 13 | fa4 | 6–1 | ♪. | I6 (la2) | fundamental; resuelve la sensible | fa4 | cumple | — |
| 14 | sol4 | 6–1¾ | sc | I6 | de paso | la4 | cumple | — |
| 15 | la4 | 6–2 | ♪ (+ silencio) | I6 | 3.ª | respiro | cumple y respira | no: la única respiración hasta el c. 12 |
| 16 | fa4 | 9–1 | sc | vi (re3) | 3.ª | el ♪. de siempre | sorprende: el ritmo se invierte (lombardo) | no: el único cambio de ritmo de la frase |
| 17 | re5 | 9–1¼ | ♪. | vi | fundamental; 6.ª mayor; **la cima** | — | cumple la escalera | sí: cima única alcanzada por salto, que luego se rellena (c. 10–12) |
| 18 | do♯5 | 9–2 | sc | vi | bordadura inferior cromática | — | cumple | sí |
| 19 | re5 | 9–2¼ | ♪. | vi | vuelta | — | cumple | — |

**2. Notas decisivas.** No las hay. El guiño cromático es el rasgo, pero está en c. 3 (sol♯), c. 5
(re♯), c. 8 (si♮) y c. 9 (do♯); el salto de 6.ª, en c. 3, 5, 7, 8 y 9. Ninguna nota concreta es
insustituible, porque **el tema es una plantilla aplicada a cada acorde**: nota con puntillo, 6.ª
arriba, vecina de abajo, vuelta. Es el diagnóstico más claro de los cinco.

**3. La línea interior.** El tema es, de hecho, **dos voces en 6.as paralelas** comprimidas en una: la
grave (las notas con puntillo: do4, sol3, re4, mi4, fa4) y la aguda (las llegadas: la4, mi4, si♭4,
do5, re5). En c. 6–9 la aguda sube por grados (la4–si♭4–do5–re5) y, de c. 7 a c. 9, la grave la sigue a la 6.ª (re4–mi4–fa4):
**un escalón por compás hasta la cima** (c. 9, 70 % de la frase), y después todo baja por escala
(c. 10–12: do5–si♭4–la4–sol4–fa4–mi4–re4–do4–si3–do4). La línea de fondo avanza, pero es un arco único
de libro: subida por escalera y bajada por escala. Lo único que rompe la plantilla es el c. 5 (el sol3 cae una
6.ª y deja la sensible mi4 sin resolver), y es justo lo que suena con más carácter.

**4. El ritmo como gesto.** Hay figura y se sostiene… demasiado: ♪. sc | ♪ ♪ en **seis compases
seguidos** (c. 3–8), idéntica. El balanceo es el de la *Humoresque* de Dvořák, así que el género se
reconoce, pero sin una sola variación hasta el c. 9 (lombardo) el ritmo es una rejilla. Respira una vez
(c. 6, t. 2½) y al final (c. 12): 0,2 por compás. No hay síncopa ni nota larga hasta el c. 11.

**5. La repetición.** No hay ni un compás repetido literalmente en A1, aunque la armonía de c. 3 (I)
vuelve en c. 6 (I6): se varía por defecto. Lo que se repite es la plantilla, transportada. En A2,
c. 13 = c. 3 literal (bien), y luego todo cambia (c. 14, V42/IV), así que **la mitad del primer
compás es lo único que el oyente oye dos veces**. Nota repetida: **ninguna** (0,00; el maestro 0,12).

**6. El «nombre».** Se reconoce el género (*humoresque*: puntillo y guiño) más que la pieza. A los dos
segundos se oye «una humoresca»; a los diez, la misma fórmula sobre otro acorde.

**7. Diagnóstico «de manual».**
- **Salto a la nota expresiva y relleno**, en cada compás: c. 3, 5, 7, 8, 9 (cinco saltos de 6.ª en
  siete compases; 0,25 de saltos ≥ 5 st, **más** que el maestro, pero todos iguales); el relleno de la
  cima (c. 9) son diez notas por grado (c. 10–12).
- **Arpegio**: c. 4 (si♭–sol–mi), y cada salto de 6.ª cae en nota del acorde (do–la, sol–mi, mi–do).
- **Escalera**: c. 6–9, la4 → si♭4 → do5 → re5, un grado por compás.
- **Cima única coronando**: re5, c. 9, la única, en mf y con *ritardando* escrito (♩ = 63): la cima
  señalada con todos los medios a la vez.
- **Ritmo de rejilla**: la misma figura seis compases seguidos (lo contrario de «cambiar cada compás»,
  pero igual de mecánico).
- **Sorpresa repartida por igual**: el guiño cromático en cada compás deja de ser guiño.
- **Nada de nota repetida, respiración escasa.**
- **Lo que no es de manual**: la caída de 6.ª al sol3 que deja colgada la sensible (c. 5 t. 1), el lombardo de la cima (c. 9) y
  el fa4 de negra del c. 11, la primera nota larga, que frena antes de la bajada.

### E4. Csárdás, versión e7684ac (lassú c. 3–6; tema del friss c. 19–34)

Lassú: 4/4, ♩ = 58 con *rubato*, violonchelo en las cuerdas Do y Sol, sobre el pedal sol1–re2. Friss:
2/4, ♩ = 126 → 136. La idea germinal (plan): ♭3̂–♯4̂–5̂ de la escala gitana (si♭–do♯–re), en lombardo, y
su espejo una 4.ª arriba (mi♭–fa♯–sol).

```
c.3  i        si♭2 sc do♯3 ♪. re3 ♩~sc | mi♭3 re3 do3 (sc) si♭2 ♪. la2 sc
c.4  i  V7    sol2 𝅗𝅥 | — — ♪ re3 ♪
c.5  VI6 iv64 mi♭3 sc fa♯3 ♪. sol3 ♩~♪. fa3 mi♭3 (fusas) | re3 ♪. do3 sc
c.6  VII i I  si♭2 ♪. la2 sc sol2 ♩ | si4 𝅗𝅥 (armónico)
```

**1a. Nota a nota, lassú (c. 3–6)**

| # | Nota | c.–t. | Dur. | Acorde (bajo) | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1 | si♭2 | 3–1 | sc | i (sol1) | 3.ª | — | — | — |
| 2 | do♯3 | 3–1¼ | ♪. | i | ♯4̂, apoyatura cromática acentuada; 2.ª aumentada | re3 o do♮ | sorprende por el color | del estilo, sí: es *la* fórmula gitana de catálogo |
| 3 | re3 | 3–2 | ♩ ligada | i | 5.ª, nota larga | — | cumple y se queda | no: la llegada se sostiene, bien |
| 4–7 | mi♭3 re3 do3 si♭2 | 3–3¼ a 4 | sc ×3, ♪. | i | bordadura (♭6̂) y bajada por grados | — | cumple | sí: el giro ♭6–5 y la escala de vuelta |
| 8 | la2 | 3–4¾ | sc | i | de paso | sol2 | cumple | — |
| 9 | sol2 | 4–1 | 𝅗𝅥 | i | fundamental; cierra en 1̂ | — | cumple; respira (t. 3–4½) | sí: cadencia a la tónica en el 2.º compás del tema |
| 10 | re3 | 4–4½ | ♪ | V7 | anacrusa | la repetición | cumple | — |
| 11 | mi♭3 | 5–1 | sc | VI6 (sol1) | fundamental de VI | — | — | — |
| 12 | fa♯3 | 5–1¼ | ♪. | VI6 | sensible, apoyatura cromática; la célula una 4.ª arriba | — | cumple: secuencia | sí: transportar la célula es la única forma de seguir |
| 13 | sol3 | 5–2 | ♩ ligada a ♪. | VI6 → iv64 | 3.ª y luego 5.ª: la nota se queda mientras cambia el acorde | — | aplaza | no: la nota tenida que cambia de función |
| 14–17 | fa3 mi♭3 re3 do3 | 5–3¾ a 4¾ | fusas, ♪., sc | iv64 | bajada por grados | — | cumple | sí |
| 18 | si♭2 | 6–1 | ♪. | VII (fa1) | 4.ª: apoyatura sobre el VII | la2 | cumple | — |
| 19 | la2 | 6–1¾ | sc | VII | 3.ª | sol2 | cumple | — |
| 20 | sol2 | 6–2 | ♩ | i (CAI) | fundamental: **la 2.ª cadencia en sol2 en tres compases** | — | cumple | sí: dos cierres iguales |
| 21 | si4 | 6–3 | 𝅗𝅥 | I (Sol mayor) | 3.ª mayor, armónico; salto de 17.ª (28 st) | silencio o sol | sorprende de verdad | no: la sorpresa colocada (el recurso firma) |

**1b. Nota a nota, friss (c. 19–24)**

| # | Nota | c.–t. | Dur. | Acorde | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1–2 | si♭3 do♯4 | 19–1, 1¼ | sc sc | i | 3.ª y ♯4̂ (2.ª aum.) | — | la célula X, comprimida | del estilo |
| 3–5 | re4 re4 re4 | 19–1½, 2, 2½ | ♪ ×3 | i | 5.ª, **repetida tres veces** (címbalo) | movimiento | aplaza | no: la nota repetida, el gesto del maestro |
| 6 | mi♭4 | 20–1 | ♪ | i6 (si♭2) | bordadura superior ♭6̂ | re4 | cumple | sí: el ♭6–5 otra vez |
| 7 | re4 | 20–1½ | ♪ | i6 | 5.ª | — | cumple | — |
| 8–9 | si♭3 sol3 | 20–2, 2½ | ♪ ♪ | i6 | 3.ª, fundamental | — | cumple | sí: re–si♭–sol, la tríada de tónica hacia abajo |
| 10–14 | mi♭4 fa♯4 sol4 sol4 sol4 | 21 | sc sc ♪ ×3 | VI6 (sol2) | la célula **una 4.ª arriba, exacta** | — | cumple | sí: secuencia literal de 2 compases |
| 15 | la4 | 22–1 | ♪ | iv6 (mi♭2) | 6.ª añadida / apoyatura a sol | sol4 | cumple | — |
| 16–18 | sol4 mi♭4 do4 | 22–1½ a 2½ | ♪ ×3 | iv6 | arpegio de iv hacia abajo | — | cumple | sí: la misma respuesta arpegiada que en el c. 20 |
| 19 | re4 ×4 | 23–1 | sc ×4 | V7 (re2) | 5.ª, repetida | — | aplaza | no |
| 20 | do4 si♭3 la3 si♭3 | 23–2 | sc ×4 | V7 | giro | — | cumple | — |
| 21–23 | la3 fa♯3 re3 | 24 | ♪ ♪ ♩ | V | arpegio de V hacia abajo; SC | — | cumple | sí: tercer arpegio descendente en cinco compases |

**2. Notas decisivas.** El do♯ (c. 3 t. 1¼; c. 19 t. 1¼) y las tres re4 del c. 19. Pero el do♯ es
decisivo **del estilo, no de la obra**: ♭3–♯4–5 es la marca de toda csárdás de catálogo. Cambiarlo
por do♮ mata el «húngaro», no este tema; lo que lo distinguiría de otro no está en las alturas. En el
lassú, la única nota que es de esta obra es el si4 armónico del c. 6.

**3. La línea interior.** Lassú: re3 (5̂, c. 3) → sol2 (1̂, c. 4); sol3 (1̂ alto, c. 5) → sol2 (c. 6). La
línea de fondo **no avanza: cierra dos veces en la tónica en cuatro compases**, siempre bajando por
escala hasta el sol2 de la cuerda Sol (la queja del usuario, «lento y muy grave», tiene ahí su raíz:
la melodía vive entre sol2 y sol3 y siempre vuelve al suelo). Friss: re4 (c. 19) – sol4 (c. 21) –
la4–sol4 (c. 22) – re4 (c. 23) – re3 (c. 24): 5̂ – 1̂ – (2̂) – 5̂ – 5̂ bajo; da una vuelta y se queda en
el 5.º. En el consecuente (c. 25–34): re4 – sol4 – la4 (negra, f, c. 28) – mi4/sol4 (viio7/V) – re4
– mi♭4 (c. 31, cadencia rota) – sol4 (c. 32) – sol3 (c. 34): la cima la4 del c. 28 es la misma del
c. 22; la línea da vueltas en sol4–la4 sin escalón nuevo.

**4. El ritmo como gesto.** Lassú: el lombardo (sc + ♪.) lleva el peso, y bien, aunque está en cada
célula y en cada bajada (c. 3 t. 4, c. 5 t. 4, c. 6 t. 1): de rasgo pasa a tic. Friss: ♬♪♪♪ | ♪♪♪♪,
dos compases que se repiten (c. 19–20, 21–22, 25–26, 27–28): figura fija. **Respiración: ninguna en
dieciséis compases** (c. 19–34 sin un silencio; solo tres negras, c. 24, 28 y 34). Densidad 2,5 notas
por negra a ♩ = 126–136: el motor no deja oír la frase, y el usuario lo oyó «excesivamente rápido».

**5. La repetición.** Bien: c. 25 = c. 19 y c. 27 = c. 21 (con doble cuerda); nota repetida 0,15 en el
friss, la única obra de las cinco por encima del maestro (0,12). Mal: la repetición es **secuencia a la
4.ª** (c. 19–20 → 21–22, y en el lassú c. 3 → c. 5), es decir, repetir transportando para no repetir.
La armonía i → VI6 cambia, y aun así el oído oye «lo mismo, más arriba».

**6. El «nombre».** Se reconoce la csárdás, no esta csárdás. La 2.ª aumentada en lombardo es el sello del
género; lo que tendría que darle nombre (un giro propio, un ritmo propio) no está.

**7. Diagnóstico «de manual».**
- **Fórmula de catálogo como idea germinal**: ♭3–♯4–5 (c. 3, 5, 19, 21, 25, 27).
- **Salto (o chasquido) y relleno descendente**: c. 3–4 (re3 → sol2 por escala), c. 5–6 (sol3 → sol2,
  una 8.ª entera por grados).
- **Arpegio como respuesta**: c. 20 (re–si♭–sol), c. 22 (sol–mi♭–do), c. 24 (la–fa♯–re), c. 29
  (mi–sol | si♭–sol), c. 32 (do–mi♭–sol): la mitad de los compases del friss.
- **Secuencia transportada** como única continuación (c. 3→5, 19→21).
- **Cadencias repetidas en la tónica** (lassú c. 4 y 6) y registro que siempre baja al suelo.
- **Respiración nula** en el friss.
- **El ♭6–5** (mi♭–re) como nota expresiva por defecto (c. 3 t. 3¼, c. 20 t. 1).
- **Lo que no es de manual**: las notas repetidas de címbalo (c. 19, 21, 23), la nota tenida que cambia
  de función (sol3, c. 5) y el si4 armónico (c. 6): la sorpresa más fuerte y mejor colocada de las cinco
  obras, al final de la frase, sobre la tónica que de pronto es mayor.

### E5. Romanza «En vela» (tema de A, c. 3–10)

3/4, ♩ = 72, violín, p; el piano, arpegios en corcheas (la3–do4–mi4…) sobre un bajo en blanca con
puntillo. Ocho compases, CAI en 3̂. El usuario: 4,0, «recuerdas el tema», 4; su momento favorito, el
piano cantándolo en A2 (c. 11–14): «podría hasta parecer una canción».

```
c.3  i       mi5 ♩  fa5 ♪ mi5 ♪ re♯5 ♪ mi5 ♪       c.7   i        mi5 ♩  fa5 ♪ mi5 ♪ re♯5 ♪ mi5 ♪
c.4  iv6     fa5 𝅗𝅥  la5 ♩                          c.8   VI       do6 𝅗𝅥  la5 ♩
c.5  iiø65   re5 ♩  mi5 ♪ re5 ♪ do♯5 ♪ re5 ♪        c.9   iio6 V7  fa5 ♩  re5 ♩  si4 ♩
c.6  SC:V    si4 𝅗𝅥  mi5 ♩                          c.10  CAI:i    do5 𝅗𝅥.
```

**1. Nota a nota (el tema entero)**

| # | Nota | c.–t. | Dur. | Acorde (bajo) | Función | Qué espera el oído | Qué hace | ¿De manual? |
|---|---|---|---|---|---|---|---|---|
| 1 | mi5 | 3–1 | ♩ | i (la2) | 5.ª | — | cumple | no: empezar en la nota larga del 5.º, sin anacrusa ni salto |
| 2 | fa5 | 3–2 | ♪ | i | bordadura superior de semitono (♭6̂) | mi5 | cumple | a medias: es la bordadura de todo menor |
| 3 | mi5 | 3–2½ | ♪ | i | vuelta | — | cumple | — |
| 4 | re♯5 | 3–3 | ♪ | i | bordadura inferior cromática | mi5 | cumple: la bordadura doble (grupeto escrito) | a medias |
| 5 | mi5 | 3–3½ | ♪ | i | vuelta: **mi5 por 3.ª vez en un compás** | — | cumple | no: la altura que vuelve es una nota repetida disfrazada |
| 6 | fa5 | 4–1 | 𝅗𝅥 | iv6 (fa2) | 3.ª de iv: **la bordadura del c. 3 se hace nota del acorde y se alarga** | mi5 (que resuelva) | aplaza: se queda en el fa | no: la nota decisiva; el motivo cambia de función |
| 7 | la5 | 4–3 | ♩ | iv6 | fundamental; 3.ª arriba | re5 o mi5 | cumple | — (anacrusa al c. 5) |
| 8 | re5 | 5–1 | ♩ | iiø65 (re2) | 3.ª; **salto de 5.ª abajo** (7 st) | un paso | sorprende un poco | no: uno de los dos únicos saltos grandes |
| 9 | mi5 | 5–2 | ♪ | iiø65 | bordadura superior (de tono) | — | cumple: el giro un grado abajo | no: secuencia tonal, con la armonía nueva |
| 10 | re5 | 5–2½ | ♪ | iiø65 | vuelta | — | cumple | — |
| 11 | do♯5 | 5–3 | ♪ | iiø65 | bordadura inferior cromática | re5 | cumple | — |
| 12 | re5 | 5–3½ | ♪ | iiø65 | vuelta | — | cumple | — |
| 13 | si4 | 6–1 | 𝅗𝅥 | V (mi2) | 5.ª; SC | — | cumple; respira | no: la nota larga como respiración |
| 14 | mi5 | 6–3 | ♩ | V | fundamental; 4.ª arriba; anacrusa | la vuelta del tema | cumple | no: prepara la repetición |
| 15–19 | mi5 fa5 mi5 re♯5 mi5 | 7 | ♩ ♪ ♪ ♪ ♪ | i | **= c. 3, nota por nota** | lo mismo | cumple | no: repetición literal a armonía igual |
| 20 | do6 | 8–1 | 𝅗𝅥 | VI (fa2) | 3.ª de VI; **6.ª menor arriba** (8 st) | **fa5**, como en el c. 4 (mismo bajo fa2, misma figura) | **sorprende**: la nota esperada (fa5), una 6.ª más arriba | no: la sorpresa del maestro, escasa y preparada por la repetición |
| 21 | la5 | 8–3 | ♩ | VI | fundamental | — | cumple: la figura del c. 4 | — |
| 22 | fa5 | 9–1 | ♩ | iio6 (re2) | 5.ª de iiø | — | cumple | sí |
| 23 | re5 | 9–2 | ♩ | iio6 | 3.ª | — | cumple | sí |
| 24 | si4 | 9–3 | ♩ | V7 (mi2) | 5.ª | — | cumple | sí: fa–re–si, la tríada disminuida por terceras en tres negras: el compás más flojo |
| 25 | do5 | 10–1 | 𝅗𝅥. | i | 3.ª; CAI | — | cumple; respira | — |

**2. Notas decisivas.** Tres, y por eso el tema se recuerda: el **fa5 del c. 3 t. 2** (la bordadura),
el **fa5 del c. 4 t. 1** (la misma nota, ahora larga y consonante: el oído la oye «quedarse») y el
**do6 del c. 8 t. 1** (la nota que el oído esperaba que fuera fa5). Cambiar el c. 4 por mi5 o el c. 8
por fa5 deja un tema correcto y sin historia. Las notas que se pueden cambiar sin pérdida son las del
c. 9 (fa–re–si): ahí el tema es de manual.

**3. La línea interior.** Es la única de las cinco en que **el motivo y la línea de fondo son la misma
cosa a dos escalas**: mi5 (c. 3) – **fa5** (c. 4) – re5/si4 (c. 5–6) – **mi5** (c. 6 t. 3 y c. 7): la
bordadura mi–fa–mi de un tiempo se repite en cuatro compases. Y después la línea sube a do6 (3̂ alto,
c. 8) y baja por la–fa–re–si a do5 (3̂, c. 10): interrupción en 3̂, abierta, que pide el A2. Hay dos voces:
la de arriba (mi5–fa5–mi5–do6) y la de abajo (re5–si4–…–si4–do5), y el registro trabaja (si4–do6, el
ámbito se abre solo en el c. 8). El ámbito es estrecho, 13 st (el maestro, 22): aquí no se parece al
maestro, y no le hace falta en ocho compases.

**4. El ritmo como gesto.** Dos figuras y nada más: el giro (♩ ♪♪♪♪: c. 3, 5, 7) y la nota larga con
anacrusa (𝅗𝅥 ♩: c. 4, 6, 8), alternadas con rigor, hasta las tres negras de la cadencia y la blanca con
puntillo. La figura se sostiene y **respira cada dos compases** con la blanca (c. 4, 6, 8, 10): 0,5
por compás, por encima del maestro (0,34). 1,0 notas por negra, la más baja de los temas principales (solo el 2.º tema de la Tarantela baja más; el
maestro, 1,63). Lo que le falta: una síncopa, una nota más corta que la corchea, un compás que rompa la
alternancia antes del c. 9.

**5. La repetición.** c. 7 = c. 3 literal; c. 5 = c. 3 en secuencia, un grado abajo, con la armonía
nueva (iiø65); c. 6 y c. 8, la figura del c. 4. Repite cuando la armonía se repite (i en c. 3 y 7) y
varía cuando la armonía cambia (c. 8, VI en lugar de iv6). Y la variación del c. 8 es mínima en el
ritmo y máxima en la altura: un solo cambio, donde más se oye. En A2 el piano repite la cabeza literal
(c. 11–12 = c. 3–4) y luego se va a III: la escucha favorita del usuario es justo **la repetición
literal**, en otro timbre.

**6. El «nombre».** Sí: mi–fa–mi–re♯–mi y el fa que se queda. Se reconoce en un compás porque el giro es
corto, lento, vuelve igual tres veces en cinco compases y gira alrededor de una nota (mi5) que el oído
ya tiene. El riesgo es el contrario: el giro es tan común (5–♭6–5 con la sensible de abajo) que «me
recuerda a alguna melodía» puede ser un elogio o una alarma.

**7. Diagnóstico «de manual».**
- **Arpegio** en el c. 9 (fa5–re5–si4, tres negras por terceras): el único compás sin idea.
- **Cima única**: do6, c. 8, no vuelve; pero está en el 75 % y llega por sorpresa, no por escalera: es
  la forma buena de coronar.
- **Sin nota repetida literal** (0,04: solo mi5 sobre la barra del c. 6 al 7) y **sin síncopa**.
- **Cadencia en 3̂ por tríada (c. 9–10)**: correcta y previsible.
- **Lo que no es de manual** (casi todo): repetición literal, la nota que cambia de función (fa5 c. 3
  → c. 4), dos saltos grandes en ocho compases (c. 5 la5→re5, c. 8 mi5→do6), una sola sorpresa colocada
  donde la repetición creó la expectativa, y respiración cada dos compases.

### Comparación entre los cinco temas

| Tema | Compases | Notas por negra | Nota repetida | Saltos ≥ 5 st | Ámbito | Silencios | Cima |
|---|---|---:|---:|---:|---:|---:|---|
| Rondó, estribillo | 1–20 | 2,67 | **0,19** | 0,14 | 27 st | 2 en 20 c. | si5, 1 vez, c. 18 (90 %) |
| Tarantela, T1 | 5–24 | 1,28 (1,9 por ♩.) | 0,03 | 0,13 | 27 st | 2 en 20 c. | sol6, 1 vez, c. 20 (80 %) |
| Tarantela, T2 | 35–54 | 0,75 | 0,07 | 0,11 | 21 st | 0 (notas de un compás) | mi6, 4 veces |
| Humoresque, A | 3–12 | 1,85 | **0,00** | **0,25** | 19 st | 2 en 10 c. | re5, c. 9 (70 %) |
| Csárdás, lassú | 3–6 | 1,31 | 0,00 | 0,10 | 12 st (+ armónico) | 2 en 4 c. | si4 armónico, c. 6 |
| Csárdás, friss | 19–34 | 2,47 | **0,15** | 0,12 | 19 st | **0 en 16 c.** | la4, 2 veces |
| **En vela, A** | 3–10 | **1,04** | 0,04 | 0,12 | 13 st | 0, pero blanca cada 2 c. | do6, c. 8 (75 %) |
| *Maestro (§3.4)* | — | *1,63* | *0,12* | *0,20* | *22,6 st* | *0,34 respiraciones/c.* | *se repite más* |

**Por qué En vela funciona mejor, nota a nota.**
1. **El motivo es también la línea de fondo.** La bordadura mi5–fa5–mi5 de un tiempo (c. 3) se repite en
   cuatro compases (mi5 c. 3 → fa5 c. 4 → mi5 c. 6–7). Ningún otro tema hace eso: en el Rondó y la
   Humoresque la célula se aplica a cada acorde y la línea de fondo es una escalera aparte.
2. **Una nota cambia de función.** El fa5 de paso del c. 3 vuelve como fa5 largo y consonante en el c. 4.
   El oído oye que la nota se queda, y eso es lo que se recuerda. (Los demás solo lo hacen de paso: el
   sol3 del c. 5 del lassú, el mi5 del c. 37–38 de T2.)
3. **Lo previsible y la sorpresa están separados.** c. 7 = c. 3 literal, y justo donde la repetición pide
   fa5 (c. 8, mismo bajo fa2) llega do6. Es la única sorpresa de altura del tema. En los demás la sorpresa
   está repartida: un salto de 6.ª por compás (Rondó, Humoresque) o un guiño cromático por compás
   (Humoresque).
4. **Respira y va despacio**: una blanca cada dos compases y 1,0 notas por negra. Da tiempo a oír las tres
   notas decisivas.
5. **Pocos saltos, y distintos**: una 5.ª que baja (c. 5) y una 6.ª que sube (c. 8). En el resto el salto
   es siempre el mismo y en el mismo sitio del compás.
6. Lo que **no** explica su éxito: no tiene nota repetida literal, ni ámbito ancho, ni síncopa. En esos
   tres ejes está igual de cerca del pastiche que los demás. Su ventaja está en la forma de la frase, no
   en la superficie que mide el discriminador, y eso cuadra con que el modelo la ponga por debajo del Rondó, la Tarantela y la Humoresque (§5).

**Lo que tienen en común los otros cuatro.** Una célula con identidad (el Rondó y la Csárdás la
construyen sobre la nota repetida, y es lo mejor que tienen), pero aplicada **a cada acorde**, con
relleno por escala o arpegio entre una aparición y otra, sin repetir los compases de relleno y sin parar.
El tema se reconoce por su ritmo y su célula, pero no hay notas que no se puedan cambiar fuera de ella.

### Defectos recurrentes (con ejemplos)

1. **El salto de 6.ª como gesto expresivo por defecto, uno por compás.** Rondó c. 1, 3, 5, 6, 7, 9, 11
   y 16; Humoresque c. 3, 5, 7, 8 y 9; Tarantela T2 c. 37 (sol4–mi5 en arpegio); Csárdás c. 31
   (sol3–mi♭4). En En vela, una vez (c. 8), y es la nota que se recuerda.
2. **Salto y relleno por grados, en las dos escalas.** Rondó c. 7–8 (la4→fa5 y seis notas hasta sol♯4);
   Humoresque c. 9–12 (re5 y diez notas hasta do4); Csárdás lassú c. 3–4 y c. 5–6 (bajadas por escala
   hasta sol2).
3. **El arpegio como respuesta y como llegada.** Tarantela c. 8, 11 y 16; Csárdás c. 20, 22, 24, 29 y 32;
   Humoresque c. 4; Rondó c. 6; En vela c. 9. Es el compás que se escribe cuando no hay idea.
4. **La escalera hacia una cima única al 70–90 %.** Rondó c. 17–18 (si5); Tarantela c. 17–20
   (do6–re6–mi6–sol6); Humoresque c. 6–9 (la4–si♭4–do5–re5). La cima no se repite nunca.
5. **El tema como plantilla por acorde, sin notas decisivas.** Humoresque A (nota con puntillo, 6.ª
   arriba, vecina cromática, vuelta: c. 3, 5, 7, 8, 9); Csárdás friss (célula y arpegio hacia abajo, cada
   dos compases). La sorpresa repartida (el guiño en cada compás) deja de sorprender.
6. **Repetir transportando en vez de repetir.** Csárdás c. 3→5 y c. 19→21 (a la 4.ª); Humoresque c. 3→5;
   y los compases de relleno nunca vuelven igual (las cinco escalas del Rondó en c. 12–19; ningún compás
   literal en A1 de la Humoresque, aunque el I vuelve en el c. 6). Donde sí hay repetición literal
   (Rondó c. 9–10 y 16; Tarantela c. 13–14; T2 c. 42–45; En vela c. 7), es lo mejor del tema.
7. **Respiración escasa y ritmo de rejilla.** Csárdás friss, ningún silencio en 16 c.; Rondó c. 9–19;
   Tarantela T1, 2 silencios en 20 c.; Humoresque, el mismo ♪. sc ♪ ♪ seis compases seguidos (c. 3–8).
   Casi sin síncopas (solo la hemiolia de la Tarantela) ni notas largas en los temas rápidos.
8. **El ♭6̂–5̂ como nota expresiva de serie**, y la nota repetida solo cuando está planeada. Si–do–si
   (Tarantela c. 5), mi–fa–mi (En vela c. 3), fa♮–mi (Rondó c. 7), mi♭–re (Csárdás c. 3 y 20): en cuatro de
   cinco obras, la misma bordadura de semitono superior. La nota repetida aparece donde la célula la
   lleva (Rondó 0,19; friss 0,15) y en ningún otro sitio (Humoresque 0,00; Tarantela T1 0,03).

---

# §3. Patrones transversales

Este apartado junta los patrones de las cuatro tandas. Solo entran los que salen en tres tandas o
más. Cada uno lleva la forma «lo correcto haría X; el maestro hace Y» y sus ejemplos remiten a §1.
Al final de cada patrón se dice cómo están nuestros temas (§2).

### P1. La nota que se queda: lo expresivo es la duración

- **Lo correcto:** la melodía lleva el movimiento, a una nota por tiempo, y crea la tensión saltando a
  la nota aguda.
- **El maestro:** sostiene o repite una altura, y es la armonía de debajo la que cambia su sentido. La
  nota pasa de consonancia a disonancia o de 3.ª a 5.ª sin moverse.
- **Ejemplos:**
  - Bach, Air, c. 1: fa♯5, 5½ tiempos, que acaba en 7.ª mayor;
  - Händel, «Cara sposa», c. 12–13: si4 sobre i–ii°–i⁶₄–V;
  - Schubert, D 899/3, c. 1–2: si♭4 ×5, de 3.ª de I a 5.ª de vi;
  - Schumann, c. 2: fa5 de I a IV;
  - Satie: fa♯4, 7.ª mayor y 3.ª a la vez;
  - Gounod, c. 1–2: redondas sobre el arpegio de Bach.
- **En lo rápido**, lo mismo con la nota repetida: el re5 ×9 del «Hallelujah», el re5 de Verdi en
  cuatro compases y el la4 del Toreador, que está en 7 de sus 18 notas.
- **Nuestros temas.** Solo «En vela» lo hace de verdad: el fa5 de paso del c. 3 vuelve largo y
  consonante en el c. 4. Hay destellos en otros dos: el sol3 tenido de la Csárdás (c. 5) y el mi5 de
  la T2 de la Tarantela (c. 37–38). En el resto, ninguna nota pasa de la negra en los temas rápidos.

### P2. La primera frase gira; no hace un arco

- **Lo correcto:** subir a una cima y bajar, un arco por frase o por compás, usando el registro desde
  el principio.
- **El maestro:** rodea una nota y vuelve a ella en un ámbito de 4.ª a 6.ª. El ámbito ancho se gana
  por fases, entre frases y no dentro de la primera.
- **Ejemplos:**
  - Schubert, *Ave Maria*: si♭4 tres veces en 9 tiempos;
  - Gounod: mi–fa–sol–re–mi;
  - Haydn: si–la–do–si;
  - Dvořák: 3̂–5̂–5̂–3̂–2̂–1̂ en un compás;
  - K. 331: 7 semitonos en 8 compases;
  - la Oda: una 5.ª en 15 de 16 compases;
  - el Impromptu: una 6.ª en 8 compases, y fa♭5 solo en el c. 12;
  - el «Hallelujah»: 9 semitonos.
- **Esto matiza el estudio de superficie**, que da al maestro 4 semitonos más de ámbito. Es verdad del
  fragmento de 12–32 compases, no de su primera frase.
- **Nuestros temas.** El Rondó (27 semitonos) y la Tarantela T1 (27) abren el ámbito entero en el
  primer periodo. «En vela» (13) lo guarda, y su do6 llega una sola vez, por sorpresa.

### P3. Repetir, y cambiar una nota en el sitio conocido

- **Lo correcto:** el consecuente con material nuevo, o el calco con la cadencia cambiada; variar a
  la segunda vez «para no aburrir».
- **El maestro:**
  - repite el compás o la frase **literalmente**;
  - cuenta hasta tres: dos veces igual, y la tercera se acelera, se agranda o se desvía;
  - el desvío es **una nota o un intervalo en el mismo punto rítmico**.
- **Ejemplos del intervalo que crece en el mismo sitio:**
  - Schumann: el salto tras el do es una 4.ª (c. 2), una 6.ª (c. 6, la cima) y una 3.ª menor (c. 10,
    hacia sol menor);
  - Strauss: fa♯5, sol5, sol5, fa♯5 en la misma nota de cada unidad;
  - Brahms, op. 39/15: c. 2 = c. 1, salvo el mi♭5 en 4–3½.
- **Ejemplos del desvío final:**
  - Dvořák, c. 11: el cierre fa–mi♭–re♭ invertido en re♭–mi♭–fa, que da la cima;
  - *Para Elisa*, c. 7: sol♯4 → do5;
  - Patética, c. 4: re♭4 → mi♮4;
  - *Alla turca*, c. 7: la5 → fa♯5;
  - la Oda, c. 8: fa♯5. mi5 mi5 → mi5. re5 re5;
  - *Marcha militar*, c. 15: el sol♯5 modula.
- **Cuánto se repite:**
  - el Largo de Dvořák tiene 7 compases distintos de 12;
  - la Oda, 4 compases y dos notas cambiadas;
  - Vivaldi: c. 1 = c. 2 = c. 4 = c. 5, con eco f/p;
  - Grieg: c. 5–8 = c. 1–4 una 8.ª arriba.
- **Nuestros temas.**
  - Donde repiten literalmente es lo mejor del tema: el Rondó, c. 9–10 y 16; la Tarantela, c. 13–14;
    «En vela», c. 7 = c. 3.
  - Fuera de eso, varían por defecto: las cinco escalas del Rondó (c. 12–19) y ningún compás literal
    en la Humoresque, aunque el I vuelva en el c. 6.
  - O transportan en vez de repetir: la Csárdás, a la 4.ª (c. 3 → 5 y c. 19 → 21).

### P4. La nota repetida es estructura, no relleno

- **Lo correcto:** cada nota se mueve.
- **El maestro:** repite la altura en el giro, que pasa por una nota repetida, en la anacrusa, en la
  llegada o en la recitación del texto.
- **Ejemplos:**
  - la Oda: cada cambio de dirección pasa por una nota repetida, 0,23 de los intervalos;
  - Dvořák: la♭4–la♭4, y sin ella «Goin' home» es una escala;
  - Brahms, *Wiegenlied*: sol4–sol4;
  - K. 331: mi5 mi5 | re5 re5;
  - Vivaldi: sol♯4 ×3;
  - Strauss: 0,46 de los intervalos, con la anacrusa re4–re4 y los pares que cruzan la barra.
- **No es universal.** Falta en 4 de los 7 temas clásicos (K. 545, *Alla turca*, *Para Elisa*,
  Patética) y en Grieg. Pero donde está, está mucho: entre 0,13 y 0,46, frente al 0,02 del pastiche.
  Es un rasgo de tipo de tema (cantable, de danza o de recitación), no una cuota.
- **Nuestros temas.** Hay nota repetida donde la célula la trae: los la3 ×3 del Rondó (0,19) y los re4
  ×3 del friss (0,15), que son lo mejor de cada uno. En ningún otro sitio: la Humoresque 0,00, la
  Tarantela T1 0,03 y «En vela» 0,04.

### P5. Pocos saltos, y cada uno con un oficio

- **Lo correcto:** saltar a la nota expresiva, a menudo y siempre igual, y rellenar en seguida por
  grados en sentido contrario.
- **El maestro:** casi todo por grado, y un salto grande por frase, con una de estas funciones:
  - **cambio de voz** en una melodía compuesta, con el relleno 2–4 compases después o en la otra voz:
    K. 545, c. 2–3; *Para Elisa*, c. 4; Patética, c. 4; Schumann, que sube por grados y baja por
    saltos entre ligaduras;
  - **a la nota larga**, con el paso en las notas cortas: Vivaldi, mi4 → si4 con puntillo; Verdi,
    fa4 → re5; Strauss, la4 → la5 en blanca;
  - **caída al grave al final de la unidad**, como un cambio de registro: Bizet, Schubert;
  - **salto sin relleno, repetido tal cual**: Verdi rebota la 6.ª y nunca la llena.
- **Nuestros temas.** El salto de 6.ª es un gesto de serie, uno por compás impar y siempre en el mismo
  sitio del compás: Rondó c. 1, 3, 5, 6, 7, 9, 11 y 16; Humoresque c. 3, 5, 7, 8 y 9. Su relleno es
  inmediato y por escala: Rondó c. 7–8; Humoresque c. 9–12, diez notas. «En vela» tiene dos saltos en
  ocho compases, distintos (una 5.ª que baja en el c. 5, una 6.ª que sube en el c. 8), y el segundo
  es la nota que se recuerda.

### P6. La cima no corona

- **Lo correcto:** la nota más aguda una sola vez, en tiempo fuerte, larga, hacia el 70–90 % de la
  frase, alcanzada por escalera y marcada con *f* o *ritardando*.
- **El maestro:** la toca de paso o en un tiempo débil, la repite o la deja para otra sección. La
  cumbre emocional es otra nota: la larga, el retardo o el intervalo cambiado.
- **Ejemplos:**
  - Bach: si5, una semicorchea débil;
  - Chopin: re6 en una corchea débil;
  - la Oda: nunca pasa del la5, que suena en seis compases;
  - Strauss: no toca nunca la tónica aguda, y su cima es la 9.ª de V, dos veces;
  - Vivaldi: do♯5 es una bordadura;
  - «Hallelujah»: fa♯5 cinco veces, como vecina;
  - Patética: si♭4 una corchea débil, abandonado con una 5.ª;
  - Schumann y el Impromptu la guardan para la segunda frase o la sección B.
- **Excepciones:** el himno de Haydn (sol5 *fz* en el c. 12) y Schubert. Es también lo que dice
  `gramatica.md` §17–18.
- **Nuestros temas.** Los cuatro coronan por escalera:
  - Rondó: si5, una vez, al 90 %;
  - Tarantela: sol6, al 80 %;
  - Humoresque: re5, al 70 %, con *mf* y *ritardando*: la cima señalada con todos los medios a la vez;
  - Csárdás: es la excepción, la4 dos veces.

  «En vela» corona una vez, pero por sorpresa y no por escalera: es la manera buena.

### P7. El arpegio, una vez y con oficio

- **Lo correcto, según el LLM:** dibujar por terceras el acorde de cada compás para «definir la
  armonía», sobre todo en los compases de respuesta y de llegada.
- **El maestro:** arpegia poco, y cuando lo hace, el arpegio tiene un oficio:
  - **es el nombre** del tema, y no se cambia nunca: «Träumerei», do4–fa4–la4–do5–fa5; la
    *Sicilienne*; el *Danubio*, un arpegio de tres notas siempre con el mismo ritmo;
  - **baja** para rellenar un salto o deletrear una disonancia: Händel, do5–la4–fa♯4–re♯4, la 7.ª
    disminuida hasta la sensible; Brahms, c. 9–10;
  - va en la **cadencia** o la semicadencia, una vez: Vivaldi, c. 3; Grieg, c. 4; K. 545, c. 11;
  - va escondido en la **reducción**, una nota por compás: *Alla turca*, la–do–mi–la;
  - es la **armonía que no suena**: *Para Elisa*, c. 1, el V7 a solo.
- **Esto matiza el estudio de superficie.** El arpegio aparece en 5 de los 7 temas clásicos. Lo que
  delata al pastiche no es arpegiar: es arpegiar en cada compás el acorde que ya toca el
  acompañamiento.
- **Nuestros temas.** El arpegio es el compás que se escribe cuando no hay idea:
  - Tarantela, c. 8, 11 y 16;
  - Csárdás, c. 20, 22, 24, 29 y 32: la mitad de los compases del friss;
  - Humoresque, c. 4;
  - Rondó, c. 6;
  - «En vela», c. 9, su compás más flojo.

### P8. Ritmo fijo, altura móvil

- **Lo correcto:** cambiar de figura cada compás «para dar variedad», o, al revés, una rejilla que no
  cambia nunca.
- **El maestro:** fija una célula durante 6–8 compases y la rompe **un compás de cada cuatro, siempre
  en el mismo sitio**, o la varía quitándole algo (liquidación).
- **Ejemplos:**
  - Brahms, op. 39/15, en c. 3 y 7;
  - Mendelssohn, en c. 10;
  - la Oda: negras en 13 de 16 compases, y el puntillo y la síncopa solo en las colas;
  - Dvořák: larga–corta–LARGA, alisada solo al llegar;
  - K. 331, c. 3: pierde la bordadura;
  - *Alla turca*: pierde los silencios.
- **Nuestros temas.** Los dos extremos:
  - la rejilla: la Humoresque repite ♪. sc ♪ ♪ seis compases seguidos sin romperla hasta el c. 9;
  - la alternancia mecánica: en el Rondó, célula y carrera; en el friss, dos compases que se repiten.

  La hemiolia de la Tarantela es la excepción buena: una ruptura métrica fija, siempre en el mismo
  sitio.

### P9. La sorpresa: una, colocada y preparada por la repetición

- **Lo correcto:** un poco de novedad en todas partes, un guiño por compás y el gesto llamativo al
  empezar «para enganchar».
- **El maestro:** todo previsible salvo una nota por frase, y esa nota está:
  - en la cola o en la costura, justo antes de un regreso o de la cadencia;
  - o es un semitono ajeno en medio de notas repetidas.

  La repetición crea la expectativa que la sorpresa rompe. Es el «contraste de expectativa» del
  estudio de superficie: el IC medio es más bajo y su desviación, más alta.
- **Ejemplos:**
  - la Oda, c. 12: el la4 y la única síncopa de 16 compases;
  - Patética, c. 6: la♮3, el único tritono;
  - K. 545, c. 9: do♯5, el único cromatismo de 12 compases;
  - Verdi: do♯5 y si♮4 dentro de las notas repetidas;
  - Grieg: mi♯4 y do♮4;
  - Strauss: si4 en la nota larga.
- **Nuestros temas.**
  - La Humoresque reparte el guiño cromático en cada compás (sol♯, re♯, si♮, do♯), y deja de ser
    guiño.
  - El Rondó reparte el salto de 6.ª.
  - Las sorpresas colocadas son tres:
    - el do6 de «En vela», c. 8: donde la repetición pedía fa5;
    - el si4 armónico de la Csárdás, c. 6;
    - el fa♮5 del Rondó, c. 7.

### P10. Respirar a menudo, y en el mismo sitio del compás

- **Lo correcto:** una línea continua, *legato*, de cuatro compases o más.
- **El maestro:** corta cada 1–2 compases, con un silencio o una nota larga, y casi siempre en el mismo
  punto del compás.
- **Ejemplos:**
  - Händel, «Cara sposa»: t. 1 de c. 17, 19 y 21;
  - Bizet: cada 2 compases;
  - Vivaldi: la 1.ª corchea del t. 4;
  - Brahms, *Wiegenlied*: t. 2;
  - el «Hallelujah»: diez silencios en 8 compases;
  - Dvořák: una blanca cada dos compases.
- **Dónde se respira con notas largas:** en el romanticismo lírico casi no hay silencios en la primera
  frase; se respira con las notas largas y las anacrusas repetidas.
- **Nuestros temas.**
  - El friss de la Csárdás: 0 silencios en 16 compases;
  - el consecuente del Rondó: 11 compases sin aire;
  - la Tarantela T1: 2 silencios en 20 compases.
  - «En vela» respira cada dos compases con la blanca: 0,5 respiraciones por compás, más que la
    media de los maestros.

### P11. La frase no cierra en la tónica (salvo la última)

- **Lo correcto:** semicadencia de libro en el antecedente y 2̂–7̂–1̂ con sensible en el consecuente.
- **El maestro:** cierra en la 5.ª grave, en la 3.ª, en un grado lejano o sin sensible, y guarda la
  cadencia perfecta.
- **Ejemplos:**
  - Dvořák: si♭4 → re♭5, de 6̂ a 8̂, sin do;
  - Gounod: re → mi, de 2̂ a 3̂;
  - Mendelssohn: re4;
  - Brahms, op. 39/15: mi♭5 sobre do menor;
  - Händel: la sensible repetida sin resolver.

  Es `gramatica.md` §9–10 a la escala de la frase.
- **Nuestros temas.**
  - La Tarantela T1 cierra en 1̂ en el c. 8: la presentación ya ha acabado la historia.
  - El lassú de la Csárdás cierra dos veces en sol2 en tres compases.
  - «En vela» cierra en 3̂, abierto.

### P12. Lo rápido: pocas alturas, una célula y la nota nueva racionada

- **Lo correcto:** en un tempo vivo, muchas notas distintas para que «pase algo».
- **El maestro:** junta tres recursos:
  1. una célula rítmica por tema;
  2. la nota repetida como pulso, para que el ritmo se oiga sin cambiar de altura;
  3. las alturas nuevas, racionadas: una por frase, en la nota larga o al final.
- **Ejemplos:** cinco de los siete temas de la tanda D usan 6–10 alturas, y el «Hallelujah», 6.
- **Nuestros temas.** El friss de la Csárdás (2,5 notas por negra a ♩ = 126–136) y las carreras del
  Rondó hacen lo contrario: muchas alturas, el ritmo fijo y la sorpresa repartida.

### Lo que **no** separa: el esqueleto «de manual»

En muchas célebres el esqueleto es de libro:
- el periodo interrumpido 3̂–2̂ ∥ 3̂–2̂–1̂ de Dvořák y de Schubert, D 899/3;
- el círculo de quintas de Chopin;
- la escala de 5̂ a 1̂ de «Cara sposa» y de Mendelssohn;
- el contorno de la Oda;
- los materiales de K. 545;
- el himno de Haydn casi entero.

Ninguna célebre se salva por la originalidad del contorno. Se salvan por dos cosas:
- **cuánto repiten**;
- **dónde ponen sus 3 o 4 excepciones**, que son las notas decisivas (§4).

La consecuencia para el compositor es incómoda: evitar el esqueleto de manual no sirve de nada. Lo que
hay que evitar es la superficie de manual:
- el salto expresivo por compás;
- el relleno inmediato;
- el arpegio de respuesta;
- la escalera a la cima;
- la variación por defecto.

---

# §4. Las notas decisivas: una tipología

Cada analista marcó 2–3 notas por melodía, las que, si se cambian, matan el tema. Son unas 80 en las 28.
Casi todas caen en seis tipos:

| Tipo | Qué es | Ejemplos (§1) | ¿En nuestros temas? |
|---|---|---|---|
| **1. La repetida que niega el movimiento** | donde el oído espera que la línea siga, la nota se repite | la♭4–la♭4 (Dvořák), sol♯4 ×3 (Vivaldi), mi5 mi5 (K. 331), sol4–sol4 (Brahms, *Wiegenlied*), si♭4 ×4 (Schubert, D 899/3), re5 ×9 («Hallelujah»), la4–la4 (Bizet) | sí, en la célula: la3 ×3 (Rondó, c. 1), re4 ×3 (Csárdás, c. 19) |
| **2. La larga que cambia de función** | se queda y la armonía la vuelve otra cosa | fa♯5 (Bach), si4 («Cara sposa»), fa5 («Träumerei», c. 2), fa4 larga («Träumerei», c. 1), fa♯4 (Satie), sol5 (Chopin) | **solo «En vela»** (fa5, c. 3 → c. 4); a medias, el sol3 de la Csárdás (c. 5) y el mi5 de la T2 de la Tarantela (c. 37–38) |
| **3. El intervalo cambiado en el sitio conocido** | la misma célula y el mismo punto rítmico, con otro intervalo o la dirección invertida | re♭5–mi♭5–fa5 (Dvořák, c. 11), la5 («Träumerei», c. 6), mi♭5 (Brahms, op. 39/15), sol5 (Strauss), do5 (*Para Elisa*, c. 7), mi♮4 (Patética, c. 4), fa♯5 (*Alla turca*, c. 7) | **«En vela»**: do6 por fa5 (c. 8); el sol5 del Rondó (c. 11) |
| **4. La única nota ajena, colocada** | un cromatismo, un tritono o una síncopa en toda la frase, en la cola o en la costura | la4 sincopado (la Oda, c. 12), la♮3 (Patética, c. 6), do♯5 (K. 545, c. 9), mi♯4 y do♮4 (Grieg), do♯5 (Verdi), sol♯5 (*Marcha militar*, c. 15) | el fa♮5 del Rondó (c. 7) y el si4 armónico de la Csárdás (c. 6). La Humoresque lo reparte y lo pierde |
| **5. La disonancia en el nombre** | la apoyatura o el cromatismo está en la cabeza y se repite siempre igual | re♯5 (*Para Elisa*), la apoyatura fa5 (Chopin), sol5–fa♯5 (Satie), el arpegio de 7.ª disminuida de Händel | el fa♯4 del Rondó (c. 1, 6–5); el do6 de la Tarantela (c. 5, por ritmo) |
| **6. La llegada que evita la fórmula** | cadencia sin sensible, sobre 3̂ o en un grado lejano | si♭4 → re♭5 (Dvořák), re → mi (Gounod), la caída a re4 (Mendelssohn), re♯4 repetido («Cara sposa», c. 24) | no: nuestras llegadas son 2̂–1̂ o tríadas (Tarantela, c. 8; «En vela», c. 9–10) |

**Dónde están las notas decisivas.**
- **En la nota larga o en la repetida**, casi nunca en las notas de paso cortas. Las notas
  intercambiables son las de los compases de movimiento: escalas, giros de cadencia y relleno.
- **En las notas que vuelven.** Una nota es decisiva porque aparece en el sitio que la repetición ha
  vuelto previsible. Sin repetición no puede haber nota decisiva de los tipos 3 y 4: no hay sitio
  conocido.
- **Son pocas:** 2–3 por frase. El resto del tema puede ser de manual, y suele serlo.

**El diagnóstico de nuestros temas, en una línea.** Tienen notas decisivas de tipo 1 y 5, que caben
dentro de la célula. Les faltan las de tipo 2, 3 y 6, que dependen de la frase: de que algo se quede,
vuelva o llegue de otro modo. Por eso, en el Rondó y la Humoresque, ninguna nota de los compases pares
es decisiva (§2, E1.2 y E3.2).

---

# §5. Ejercicio: tres temas nuestros como los escribiría un maestro

Solo análisis; no se compila. Cada cambio cita el patrón (P1–P12, §3) o el tipo de nota decisiva
(§4) que lo justifica. Se eligen tres temas que fallan por razones distintas:
- la Humoresque, el tema como plantilla;
- el Rondó, la célula buena con relleno entre células;
- la Csárdás, la fórmula de catálogo que siempre cae al suelo.

«En vela» no se toca: es el modelo.

Notación: sc, semicorchea; ♪, corchea; ♪., corchea con puntillo; ♩, negra; 𝅗𝅥, blanca; 𝄾, silencio de
corchea. Alturas con do4 = do central.

## 5.1. Humoresque en fa, A1 (c. 3–12), 2/4, violonchelo

**Diagnóstico (§2, E3).** Es la plantilla «nota con puntillo, 6.ª arriba, vecina cromática, vuelta»
aplicada a cada acorde. Tiene:
- cinco saltos de 6.ª en siete compases;
- ningún compás repetido;
- ninguna nota repetida;
- una escalera de c. 6 a c. 9 hasta la única cima, re5;
- diez notas de relleno por grado.

No tiene ninguna nota decisiva.

**Idea del maestro.** La cabeza dos veces igual, para que se quede; el salto, solo en la cabeza; la
segunda presentación, con el salto quitado (liquidación); y el lombardo del c. 9 como único
acontecimiento, ya sin escalera. Para poder repetir, la armonía de c. 7–8 pasa a ser la de c. 3–4
(P3: repetir cuando la armonía se repite; aquí se hace repetir la armonía).

| c. | Plan actual → nuevo | Original | Propuesta | Por qué |
|---|---|---|---|---|
| 3 | I | do4 ♪. la4 sc · sol♯4 ♪ la4 ♪ | **igual** | Es el nombre: la 6.ª y el guiño, una vez (tipo 5). |
| 4 | V65 | si♭4 ♪. la4 sc · sol4 ♪ mi4 ♪ | si♭4 ♪. la4 sc · **sol4 ♩** | Sin el arpegio si♭–sol–mi del V7 (P7): la célula llega y **se queda** (P1). La sensible la pone el piano. Respira con la nota larga (P10). |
| 5 | V43 | sol3 ♪. mi4 sc · re♯4 ♪ mi4 ♪ | **mi4 ♪. mi4 sc** · re♯4 ♪ mi4 ♪ | La célula sin su salto: liquidación (P8). La nota repetida ocupa el sitio del salto (tipo 1). El oído esperaba la 6.ª y no llega; así la 6.ª se guarda. Se pierde la sensible colgada del original (la caída a sol3), que E3 valoraba; es el precio de guardar el salto. |
| 6 | I6 | fa4 ♪. sol4 sc · la4 ♪ 𝄾 | **igual** | Cierre del primer bloque con silencio (P10). |
| 7 | IV → **I** | re4 ♪. si♭4 sc · la4 ♪ si♭4 ♪ | **= c. 3** (do4 ♪. la4 sc · sol♯4 ♪ la4 ♪) | Primera de las dos veces iguales (P3). El oyente reconoce la cabeza. |
| 8 | V → **V65** | mi4 ♪. do5 sc · si4 ♪ do5 ♪ | **= c. 4** (si♭4 ♪. la4 sc · sol4 ♩) | Segunda vez igual. La nota larga hace previsible lo que viene. |
| 9 | vi | fa4 sc re5 ♪. · do♯5 sc re5 ♪. | **igual** | El lombardo es la única ruptura rítmica (P8) y llega tras dos bloques idénticos, no tras una escalera (P6, P9). El re5 es ahora la tercera vez, que se agranda (P3). |
| 10 | ii6 | do5 ♪. si♭4 sc · la4 ♪ sol4 ♪ | re5 ♪. do5 sc · **si♭4 ♪ si♭4 ♪** | El cambio de dirección pasa por una nota repetida, como en la Oda (P4). Sale de la cima sin escala de diez notas (P5). |
| 11 | V65/V | fa4 ♩ · mi4 re4 do4 si3 (sc) | **la4 ♪. sol4 sc · sol4 ♩** | La apoyatura la4 → sol4 en el tiempo y la nota larga (P1). No hay escala de relleno. |
| 12 | SC:V | do4 ♩ · 𝄽 | **do4 ♩ · 𝄽**, desde sol4 | Caída de 5.ª al grave al final de la unidad, como cambio de registro (P5: Bizet, Schubert). La sensible si3, al bajo. |

**Resultado.**
- **Saltos grandes:** tres, en c. 3, 7 y 9. Dos son la misma cabeza y el tercero es el que se agranda.
- **Compases literales:** c. 7–8 = c. 3–4.
- **Notas repetidas:** en c. 5, 10 y 11.
- **Respiraciones:** cuatro, en c. 4, 6, 8 y 12, cada dos compases.
- **Notas decisivas:**
  - el la4 del c. 3, la 6.ª, de tipo 5;
  - el mi4 mi4 del c. 5, el salto negado, de tipo 1;
  - el re5 lombardo del c. 9, de tipo 3, porque llega en el sitio que han preparado dos cabezas
    iguales.

El guiño cromático queda en c. 3, 5, 7 y 9. Se oye como rima, no como tic, porque cae siempre en el
mismo sitio del compás y las alturas de alrededor se repiten.

## 5.2. Rondó brillante, estribillo (c. 1–20), 2/4, violín

**Diagnóstico (§2, E1).**
- **El antecedente (c. 1–8) es bueno y se conserva entero.** Tiene la nota repetida, el salto de 6.ª a
  una nota ajena que resuelve y la promesa del fa♮5 en el c. 7.
- **El problema está en el consecuente (c. 9–20):**
  - once compases sin aire;
  - cinco escalas distintas en los compases pares;
  - un arco por compás en c. 14–15;
  - la escalera de c. 17 (re5 mi5 fa♯5 sol♯5 | la5) hasta una cima única, si5 en el c. 18, que
    corona al 90 %.

**Idea del maestro.**
- **El c. 14 repite la armonía y el compás de la promesa.** El c. 14 está sobre el mismo Cad64 que el
  c. 7. Repetir ahí el c. 7 hace del fa♮ una rima, no un accidente.
- **La cabeza sale tres veces seguidas, y la tercera agranda el salto.** El salto pasa de 6.ª a 8.ª, y
  la nota de llegada se queda.
- **El si5 sale del tema y se guarda para la última vuelta del estribillo.** Es el registro como reloj
  de la forma (`gramatica.md` §18).
- **Se abre una respiración antes de la cadencia evitada.**

| c. | Plan | Original | Propuesta | Por qué |
|---|---|---|---|---|
| 1–8 | — | — | **igual** | Ya hace P3, P4 y P9. |
| 9–13 | — | — | **igual** | c. 9–10 = c. 1–2 a la 8.ª. El c. 11 cambia una nota en el sitio conocido (sol5 por fa♯5, tipo 3). En c. 12–13, el la5 corchea y el la5 negra son una nota repetida que se hace larga (P1). |
| 14 | Cad64 | do♯5 re5 mi5 fa♯5 (sc) · mi5 ♪ la5 ♪ | **= c. 7: la4 la4 la4 · fa5 ♪ mi5 ♪** | Misma armonía que el c. 7: se repite (P3). La promesa del fa♮ vuelve en el mismo sitio armónico y se convierte en rima (tipo 4, ahora preparado). Desaparece el arco sube-baja de c. 14–15. |
| 15 | V7 | sol♯5 fa♯5 mi5 re5 (sc) · do♯5 ♪ si4 ♪ | re5 do♯5 si4 la4 (sc) · **sol♯4 ♪ 𝄾** | Es la respuesta del c. 8, literal, sobre la misma función: c. 14–15 = c. 7–8. Respira antes de la cabeza (P10), y el sol♯4 sube un semitono a su primera nota, la4, como la puerta que resuelve en el tema (`gramatica.md` §6). |
| 16 | I6 | la4 la4 la4 · fa♯5 ♪ mi5 ♪ | **igual** | La cabeza tapa la cadencia (cadencia evitada). Es la 1.ª de las tres cabezas. |
| 17 | IV | re5 mi5 fa♯5 sol♯5 (sc) · la5 ♪ fa♯5 ♪ | **la4 la4 la4 · fa♯5 ♪ re5 ♪** | 2.ª cabeza, sin escalera (P6). Misma figura, con la resolución a re5 de IV. |
| 18 | V65/V | si5 ♩ · la5 ♪ fa♯5 ♪ | **la4 la4 la4 · la5 ♩** | 3.ª cabeza, y el salto crece de 6.ª a 8.ª en el sitio conocido, como en «Träumerei» (P3, tipo 3). El la5 se queda y el bajo, re♯, lo vuelve 7.ª de si7 (P1). La cima es una nota ya oída (c. 12–13), no estrenada (P6). |
| 19 | Cad64 V7 | mi5 ♪ la5 ♪ · sol♯5 fa♯5 mi5 re5 (sc) | **igual** | La bajada tiene por fin sentido: es la primera escala desde el c. 13. |
| 20 | CAI:I | do♯5 re5 do♯5 si4 (sc) · do♯5 ♩ | **igual** | — |

**Resultado.**
- **El consecuente tiene tres respiraciones:** el la5 largo de c. 13, el silencio de c. 15 y el la5 de
  c. 18. Antes, once compases sin aire.
- **La cabeza suena nueve veces en 20 compases,** frente a seis, y la última agranda el salto. Los
  c. 14–15 repiten literalmente los c. 7–8.
- **Las escalas nuevas bajan de cinco a dos,** c. 12 y c. 19.
- **El si5 queda libre para el último estribillo,** donde la promesa (fa♮ → fa♯) puede coincidir con
  el récord de registro.

Es el tema con menos cambios: lo que tenía de maestro, que es la célula y la nota repetida, ya estaba.
Faltaba que el resto del consecuente se callara o repitiera.

## 5.3. Csárdás, lassú (c. 3–6), 4/4, violonchelo sobre pedal sol1–re2

**Diagnóstico (§2, E4).**
- **La idea germinal es la fórmula de catálogo:** ♭3̂–♯4̂–5̂ en lombardo.
- **El c. 5 transporta el c. 3 a la 4.ª,** en vez de repetirlo.
- **La línea siempre baja por escala hasta el sol2,** y cierra en la tónica dos veces en tres
  compases (c. 4 y 6).
- **El registro vive entre sol2 y sol3.** De ahí sale la queja del usuario: «lento y muy grave».
- **Lo único propio es el si4 armónico del c. 6,** la 3.ª mayor que llega de pronto.

**Idea del maestro.**
- **La fórmula se queda**, porque es el estilo. El nombre lo da otra cosa: una nota tenida que el piano
  vuelve disonante (P1, tipo 2).
- **La primera frase no cierra:** queda en 2̂ (P11).
- **El c. 5 repite el c. 3 literal y se desvía en el sitio conocido:** sube una 6.ª en lugar de quedarse
  (P3).
- **El suelo sol2 se toca una sola vez,** justo antes del armónico, para que el salto de registro sea el
  mayor de la frase (P5, `gramatica.md` §18).

| c. | Plan actual → nuevo | Original | Propuesta | Por qué |
|---|---|---|---|---|
| 3 | i → **i, VI6 en el t. 3** | si♭2 sc · do♯3 ♪. · re3 ♩~sc · mi♭3 re3 do3 (sc) · si♭2 ♪. la2 sc | si♭2 sc · do♯3 ♪. · **re3 𝅗𝅥.** | La célula llega a re3 y **se queda** tres tiempos. En el t. 3 el piano pasa a VI6 (mi♭–sol–si♭ sobre la pedal), y el re3, sin moverse, se vuelve 7.ª mayor: la disonancia nace de la nota tenida (P1; Bach, Air). Desaparecen la bordadura ♭6–5 y la escala de vuelta (P5). |
| 4 | i V7 → **iv64 → V** | sol2 𝅗𝅥 · 𝄽 · 𝄾 re3 ♪ | do3 ♪. si♭2 sc · **la2 𝅗𝅥** · 𝄾 **la2 ♪** | Bajada por grado desde la nota larga hasta 2̂ sobre V: semicadencia, sin tónica (P11). El la2 repetido es la anacrusa (tipo 1) y sube un semitono a la primera nota del tema (si♭2): la puerta resuelve en el tema (`gramatica.md` §6). |
| 5 | VI6 iv64 → **i, VI6 en el t. 3** | mi♭3 sc fa♯3 ♪. sol3 ♩~♪. fa3 mi♭3 (fusas) · re3 ♪. do3 sc | **= c. 3 en t. 1–2** (si♭2 sc · do♯3 ♪. · re3 ♩) · **si♭3 𝅗𝅥** | Dos veces igual: la célula sin transportar (P3). En el t. 3, donde el c. 3 se quedaba, salta una 6.ª menor a si♭3, nota larga (P5: el salto va a la nota larga). Es el único salto de la frase y el techo nuevo del registro (P2: el ámbito se gana). Es el mismo VI6 sobre el que el re3 del c. 3 era 7.ª mayor; ahora la melodía está en su 5.ª: la tensión se resuelve subiendo. |
| 6 | VII i I → **V7 i I** | si♭2 ♪. la2 sc · sol2 ♩ · si4 𝅗𝅥 (armónico) | la3 ♪ · fa♯3 ♪ · **sol2 ♩** · **si4 𝅗𝅥** (armónico) | Baja por grado a la sensible sobre V7, y la sensible resuelve una 7.ª mayor más abajo, en el sol2 del suelo: el único de la frase. Desde ahí, el armónico. El salto si♭→si♮ (la 3.ª negada que se afirma) es ahora el mayor de la frase en registro, y llega desde el único 1̂. |

**Resultado.**
- **La línea de fondo cambia.** Antes: re3 → sol2 ‖ sol3 → sol2, dos cierres en la tónica. Ahora: re3
  (tenido) → la2 (2̂, abierto) ‖ re3 → si♭3 (3̂ arriba) → fa♯3 → sol2 (1̂, una vez) → si4.
- **El registro sube antes de caer.**
- **Hay tres notas decisivas:**
  - el re3 tenido que se vuelve disonante, de tipo 2;
  - el si♭3 del c. 5, la desviación en el sitio conocido, de tipo 3;
  - el sol2 único, que da sentido al armónico, de tipo 6 al revés: la tónica que por fin llega y se
    vuelve mayor.
- **La fórmula ♭3–♯4–5 se queda**, pero ya no es el nombre.

**Aviso.** La propuesta conserva el registro grave, el compás y la pedal del plan. Si el usuario
rechaza el lassú grave en sí, ningún arreglo nota a nota basta. Habría que subir el lassú una octava
o pasarlo a la cuerda La, y dejar el registro grave para el clímax aumentado (c. 109).

## 5.4. Lo que estas tres reescrituras no prueban

- **Están escritas aplicando los patrones.** Pueden ser tan «de manual» como las originales, solo que
  con otro manual. La única prueba es la escucha: un kit a ciegas con cada tema en dos versiones, la
  actual y la reescrita, con la pregunta «¿cuál se te queda?».
- **El discriminador de superficie las puntuaría mejor**, porque tienen más repetición literal, más
  nota repetida y menos arpegio. Por eso no puede ser el juez: los cambios se hicieron pensando en sus
  rasgos.

---

# §6. Preguntas abiertas

1. **¿Dónde está el umbral de la repetición?** La Oda repite 12 de 16 compases y es célebre. El
   usuario oyó «repetitiva» la op. 75/4 de Dvořák (`gramatica.md` §1). Hipótesis: el maestro repite
   la melodía y cambia una capa (matiz, registro, armonía o portador), y la op. 75/4 no cambia casi
   ninguna. Ninguna de las 28 lecturas lo mide.
2. **¿Las notas decisivas lo son de verdad, o las vemos porque conocemos el tema?** Es el sesgo del
   análisis a posteriori.
   - **Prueba propuesta:** un kit a ciegas de 6–8 célebres en dos versiones, la original y el
     contrafáctico de §1 con una sola nota cambiada. Por ejemplo: el la♭4 repetido de Dvořák por
     si♭4, el do6 de «En vela» por fa5, el fa5 de «Träumerei» c. 2 rellenado o el la4 sincopado de la
     Oda por re5.
   - **Pregunta:** «¿cuál es mejor?».
   - Si el usuario no distingue, la tipología de §4 es literatura.
   - **Hecha en §7, sin el usuario y con tres jueces independientes:** cambiar la nota decisiva no se
     nota más que cambiar una nota de control, sino menos (16/24 frente a 21/24). Lo que los jueces
     detectan es la repetición rota.
3. **La nota repetida, ¿es un rasgo o un tipo de tema?**
   - Falta en *Para Elisa*, K. 545, *Alla turca*, la Patética y Grieg, todos célebres.
   - Está en los temas cantables, de danza o con texto.
   - No sabemos si en nuestros temas instrumentales rápidos conviene ponerla por regla o solo donde la
     célula la pida.
4. **¿Cómo se mide la «nota que cambia de función»?** Es el patrón más fuerte de las lentas y el que
   mejor explica «En vela», pero ningún rasgo del analizador lo ve.
   - **Propuesta:** contar, por frase, las alturas tenidas o repetidas a través de un cambio de
     acorde, en las que cambia el intervalo con el bajo.
   - Antes de usarlo como aviso, hay que calibrarlo con las 28.
5. **El arpegio con oficio frente al arpegio de relleno.** La regla «arpegia una vez y haz de ello el
   nombre» es clara de leer y difícil de medir. Una aproximación: avisar del arpegio que no se repite
   igual y que dibuja el acorde que el acompañamiento ya suena. No está probada.
6. **El ámbito.** El estudio de superficie da al maestro más ámbito, y aquí la primera frase es
   estrecha. Las dos cosas pueden ser ciertas, porque el ámbito se abre entre frases. Falta medirlo
   por frase y no por fragmento.
7. **¿Cuánto del «nombre» es ritmo y cuánto altura?**
   - La Tarantela se reconoce por la hemiolia.
   - Satie, por la armonía y la apoyatura.
   - «Träumerei», por un arpegio.

   No sabemos si el oyente recuerda antes el ritmo o el contorno. Un kit con el ritmo del tema y otras
   alturas, frente a las alturas con otro ritmo, lo diría.
8. **El texto.** En la mitad de la tanda A y en el *Brindisi*, la nota repetida y la respiración las
   decide la prosodia. No está claro qué la sustituye en lo instrumental: quizá el arco o la
   articulación de la cuerda.
9. **¿Los jueces LLM premiarán la reescritura?** El estudio de discriminación dice que prefieren el
   pastiche. Si la crítica puntúa peor las versiones de §5, es otra prueba de que el juez no sirve
   para esto, y la escucha decide.
10. **Las armonías de memoria.** Ocho lecturas, y pasajes de otras dos, se apoyan en una armonía recordada, marcada
    en cada tanda. Si alguna de esas notas decisivas depende de un acorde mal recordado, cae. Hay que
    contrastarlas con la fuente cuando se transcriban.

---

# §7. Validación: contrafácticos de una sola nota, con evaluadores independientes

**Pregunta.** ¿Las «notas decisivas» de §1 y §4 lo son de verdad, o las vemos porque conocemos el tema
(§6, pregunta 2)? Sin escucha del usuario: tres evaluadores independientes, a ciegas.

**Predicción.** Si las notas decisivas son reales, al cambiarlas por la alternativa «correcta» de §1 (la
versión **a**), los jueces deben separar el original de la copia **más** a menudo que cuando se cambia
una nota cualquiera (la versión **b**, de control).

## 7.1. Diseño

- **12 melodías**, elegidas antes de ver ningún juicio: Dvořák, *Wiegenlied*, Gounod, Chopin op. 9/2,
  Brahms op. 39/15, Bizet, Verdi, «Hallelujah», Grieg, Vivaldi, *Para Elisa* y «Träumerei». Hay al
  menos una de cada tipo de §4 menos el 2.
  - Quedan fuera las que no admiten un cambio de una sola nota: la Oda, K. 525, el *Danubio* y Satie.
- **Versión a.** La nota decisiva, sustituida por la alternativa que §1 escribió como «lo correcto».
  Por ejemplo, la♭4 → si♭4 en Dvořák (c. 1) o do♮4 → do♯4 en Grieg (c. 2).
- **Versión b.** Una nota que el análisis no marcó como decisiva:
  - en la misma clase métrica y con la misma duración;
  - movida el mismo intervalo;
  - sin salir de la escala.
- **Ficheros.**
  - Los cambios, uno por uno y con su justificación: `melodias-nota-a-nota/contrafacticos.toml`.
  - Las 36 versiones: `versiones/`, generadas por `generar.py`.
  - La clave, en base64: `datos/clave.b64`.
- **Juez 1, D+E** (exp3, con los cinco ejemplos resueltos; `kit-juez/instrucciones.md`).
  - Melodía sola, transportada una 2.ª mayor arriba para dificultar el reconocimiento.
  - 48 juicios: 12 melodías × {a, b} × los dos órdenes.
  - 12 subagentes nuevos, cada uno con 4 pares de melodías distintas, sin repetir melodía en un lote.
- **Juez 2, superficie.** `herramientas/superficie.py`, sin tocar, sobre O, a y b.
- **Juez 3, memoria.** El modelo «recuerda» todo lo que tiene en contexto, así que la memoria se fuerza
  con un cuello de botella, en dos fases y con agentes distintos:
  1. Un subagente lee 3 melodías, hace una tarea distractora y, sin volver a mirarlas, deja de cada una
     una **huella de 40 palabras como máximo**.
  2. Otro subagente, que no ha visto las melodías, recibe la huella, el ritmo exacto y la tonalidad, y
     pone una altura a cada nota.

  Son 36 reconstrucciones: cada melodía, una vez en cada versión y en lotes distintos. La medida
  principal es si se reconstruye bien **la nota cambiada**.

Datos y respuestas: `datos/` (`superficie.json`, `juez.json`, `memoria.json`) y `respuestas/`. Se
recalculan con `evaluar.py todo`.

## 7.2. Resultados

| Melodía (cambio a) | D+E: elige O frente a a | frente a b | Superficie O − a | O − b | Memoria: la nota decisiva en O | la nota a en a | la nota b en b |
|---|---|---|---|---|---|---|---|
| Dvořák (la♭4 repetida, c. 1) | 2/2 | 2/2 | +0,92 | +0,81 | sí | sí | sí |
| *Wiegenlied* (sol4 repetida, c. 1) | 1/2 | 2/2 | +0,37 | −0,40 | sí (reconocida) | no | no (vuelve a O; reconocida) |
| Gounod (sol5, c. 3) | 2/2 | 2/2 | +0,43 | +0,02 | sí | sí | sí |
| Chopin (apoyatura fa5, c. 1) | 1/2 | 2/2 | +0,00 | −0,45 | **no: escribe la de a** | sí | sí |
| Brahms op. 39/15 (mi♭5, c. 4) | 0/2 | 2/2 | +0,02 | −0,25 | sí | sí | no (vuelve a O) |
| Bizet (do4 final, c. 8) | 0/2 | 0/2 | −0,16 | −0,35 | sí | sí | sí |
| Verdi (do♯5, c. 4) | 2/2 | 2/2 | +0,26 | −0,40 | **no: escribe la de a** | sí | no (vuelve a O) |
| «Hallelujah» (la4, c. 5) | 2/2 | 1/2 | +0,09 | −0,55 | sí | sí | sí |
| Grieg (do♮4, c. 2) | 2/2 | 2/2 | −0,36 | +0,36 | sí | sí | sí |
| Vivaldi (sol♯4 repetida, c. 1) | 2/2 | 2/2 | +0,52 | +0,09 | sí | sí | no |
| *Para Elisa* (do5, c. 7) | 1/2 | 2/2 | −0,71 | −0,30 | sí | sí | no (vuelve a O) |
| «Träumerei» (la5, c. 6) | 1/2 | 2/2 | +0,61 | +0,34 | **no: escribe la de a** | sí | no |
| **Total** | **16/24** | **21/24** | O > a en **9/12** | O > b en **5/12** | **9/12** | **11/12** | **6/12** |

**Juez D+E: la predicción falla, y al revés.**
- Separa el original de b (21/24, p < 0,001) mejor que de a (16/24, p = 0,08 frente al azar).
- Por melodía, a sale peor que b en 5 y mejor en 1 (prueba de signos, p = 0,22).
- Los dos órdenes coinciden en 11/12 con b y en 8/12 con a.
- La confianza media es la misma (3,4) en las dos condiciones.
- Sin los 5 juicios en que el juez reconoce bien la obra (Dvořák tres veces, *Wiegenlied* y Grieg), el
  resultado no cambia: 13/21 frente a 19/22.
- En Brahms op. 39/15 y en Bizet, **los dos órdenes prefieren la versión corregida**.

**Superficie: a favor, pero por una razón mecánica.**
- El original puntúa más que a en 9/12, y más que b en 5/12. Por melodía, a puntúa menos que b en
  10/12 (prueba de signos, p = 0,04).
- La diferencia la explican los rasgos de información:
  - la alternativa «correcta» es, por definición, la más esperada;
  - baja la sorpresa media (`ic_medio`), la complejidad y la entropía de la predicción;
  - el modelo premia esa sorpresa.
- El tamaño del cambio es el mismo en las dos versiones: |O − a| medio 0,37 y |O − b| medio 0,36.
- El modelo dice que a es «más previsible», que es como se definió a. No dice que esa nota sea la
  decisiva: su docstring advierte que no ve los errores de una sola nota.

**Memoria: el recuerdo corrige hacia lo esperado.**
- En el original, la nota decisiva se pierde en 3 de 12: Chopin, Verdi y «Träumerei». Las tres veces
  el decodificador escribe **exactamente la alternativa «correcta» de §1**.
- La nota de control del original se pierde en 1 de 12.
- En a, la nota «correcta» se conserva en 11/12.
- En b, la nota de control cambiada se conserva solo en 6/12. Cuatro veces vuelve a la original
  (Brahms op. 39/15, Verdi, *Para Elisa* y *Wiegenlied*).
- La exactitud global es parecida en las tres versiones (O 0,79, a 0,74, b 0,81; por melodía, sin
  diferencia).

La nota decisiva **no es más memorable** que su corrección: es lo contrario.

## 7.3. Qué ven los jueces

El juez D+E justifica casi siempre su elección por **la coherencia con las repeticiones del propio
tema**, no por la calidad de la nota: «la primera exposición de la célula debe ser la que luego
vuelve», «c. 5 = c. 6 como c. 1 = c. 2». Como solo se cambia una aparición, el resultado depende de
qué hace el cambio con las repeticiones:

- **a rompe una repetición literal del tema** (Dvořák: c. 1 ≠ c. 3 = c. 9; Vivaldi: c. 1 ≠ c. 2 = c. 4 =
  c. 5; Grieg: c. 2 ≠ c. 6; «Hallelujah»: c. 5 ≠ c. 6). Elige el original en **8/8**.
- **a crea una repetición o una secuencia exacta** (op. 39/15: con a, c. 4 = c. 1; *Para Elisa*: c. 7
  = c. 3; Bizet: la secuencia exacta). Elige el original en **1/6**.
- **El resto** (*Wiegenlied*, Gounod, Chopin, Verdi, «Träumerei»): **7/10**.

Los controles b cayeron, casi todos, en compases que el tema repite (op. 39/15, c. 6 = c. 5; Dvořák,
c. 5 = c. 7; Grieg, c. 4 frente a c. 8…). Por eso el juez los detecta y la memoria los deshace. La
regla «mismo intervalo y misma posición métrica» no iguala lo que importa: **si el cambio rompe una
repetición o la crea**.

## 7.4. Conclusión

1. **La teoría de la nota decisiva, tal como está en §4, no se sostiene con estos jueces.** Cambiar la
   nota decisiva no se nota más que cambiar una nota cualquiera; se nota menos. Cuando se nota, es
   porque rompe una repetición. Cuando la corrección crea una repetición, el juez la prefiere. La
   memoria tampoco la guarda: la sustituye por la alternativa de manual. Con un juez de texto no hay
   prueba de que esas notas sean «las que matan el tema»; parte de §4 puede ser racionalización a
   posteriori.
2. **Otra explicación que encaja con los tres jueces.** Lo que el oído (o su sustituto) retiene y
   defiende es **la red de repeticiones**: célula, retorno literal, secuencia. Una nota que rompe esa
   red se oye como error y se olvida. Una que la completa se oye como correcta. Las notas decisivas de
   §4 son, casi por definición, los puntos de **menos redundancia**: donde la alternativa esperada es
   igual de verosímil. Que valgan, si valen, no se ve en la nota sola. Dependería de la armonía (fuera
   de este kit, que es solo melodía), del intérprete o de una escucha repetida que los jueces no
   simulan.
3. **Lo que sí queda respaldado** son los patrones de repetición de §3: P3 (repetir y cambiar en el
   sitio conocido), P4 (la nota repetida es estructura) y P9 (la sorpresa, preparada por la
   repetición). El juez separa 21/24 veces el original de una copia que rompe su repetición.
4. **Para componer:** la prioridad es la red de repeticiones y su coherencia: cada retorno, idéntico
   o cambiado a propósito y en todas sus apariciones. Buscar «la nota genial» suelta es secundario y no
   está validado.

**Límites.**
- 12 melodías, 2 juicios por celda y jueces LLM sobre texto, sin sonido ni armonía.
- Las de tipo 2 (la larga que cambia de función) dependen de la armonía y casi no están: Gounod es la
  única.
- Los controles no se igualaron en «rompe o no una repetición».

**Siguiente prueba**, también sin el usuario: repetir el diseño con los cambios aplicados **en todas
las apariciones** de la célula (Dvořák, c. 1, 3 y 9 a la vez). Con controles que tampoco rompan
ninguna repetición, la coherencia queda fuera de la comparación. Y con armonía (las 6–8 que la tienen
en el corpus), para dar una oportunidad a los tipos 2 y 6.
