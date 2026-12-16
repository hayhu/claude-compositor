# Forma

Cuándo leerlo: F3 (plan formal). También en F7, si una sección «no funciona».
Fuentes de técnica: W. Caplin, *Classical Form*; A. Schoenberg, *Fundamentals of Musical
Composition*.

## 1. Unidades, de menor a mayor

| Unidad | Tamaño típico | Qué es |
|---|---|---|
| Motivo | 1–2 compases (2–6 notas) | La célula reconocible: ritmo y perfil |
| Idea básica | 2 compases | Motivo(s) que forman un gesto completo |
| Frase | 4 compases | Termina en una cadencia o en una articulación clara |
| Tema | 8 compases (16 si es compuesto) | Oración, período o híbrido |
| Sección | 8–32 compases | A, B, transición, coda… |

## 2. Los dos temas fundamentales

### Oración (8 compases)
```
| presentación (4)                 | continuación (4)                          |
| idea básica (2) | repetición (2) | fragmentación · secuencia → cadencia (CAP/SC) |
```
- La **repetición** de la idea básica puede ser literal, secuencial o «tónica → dominante»
  (la misma idea sobre I y luego sobre V).
- La **continuación** acelera: fragmenta el motivo en unidades de 1 compás o medio,
  aumenta el ritmo armónico y a menudo sube por secuencia. Después, la cadencia.
- Da impulso hacia delante. Es ideal para temas enérgicos y para la sección B.

### Período (8 compases)
```
| antecedente (4)                                  | consecuente (4)                                   |
| idea básica (2) | idea contrastante (2) → SC/CAI | idea básica (2) | contrastante modif. (2) → CAP |
```
- Es pregunta y respuesta: el consecuente repite el comienzo y cierra con más fuerza.
- **Período modulante**: el consecuente cadencia en otra tonalidad (V, o III en menor).
- Da equilibrio y es fácil de recordar. Es ideal para el tema principal de una pieza lírica.

### Híbridos y temas compuestos
- Los cuatro híbridos de Caplin: antecedente + continuación; antecedente + cadencial; idea
  básica compuesta + continuación; idea básica compuesta + consecuente.
- Período de 16 compases: el antecedente y el consecuente son, a su vez, oraciones de 8.

## 3. Formas para piezas de 1,5 a 4 minutos

| Forma | Esquema | Va bien para | Nota |
|---|---|---|---|
| Ternaria (lied) | A B A' (+ coda) | Nocturno, romanza, elegía, canción sin palabras | **Opción por defecto.** B contrasta en tonalidad, carácter y textura |
| Ternaria pequeña | a a' b a'' | Piezas de 1–2 min, temas de variaciones | b = «contraste» breve, a menudo sobre dominante |
| Binaria redondeada | ‖: A :‖: B A' :‖ | Danzas, piezas clásicas | Sin `\repeat`: escribirla entera (convenciones) |
| Rondó | A B A C A (+ coda) | Finales alegres, danzas | El estribillo vuelve con la melodía literal y **un** cambio colocado, más corto cada vez (§6). |
| Tema y variaciones | T V1 V2 … Vn (+ coda) | Mostrar oficio; 3–5 variaciones | Cada variación con un procedimiento distinto (§6) |
| Arco | A B C B' A' | Piezas con narrativa | C es el centro emocional |
| Sonatina | Expo (T1 en I, T2 en V/III) · desarrollo breve · reexpo (T1 y T2 en I) | Primeros movimientos | Para cuando la pieza pida dramatismo |

## 4. Proporciones y número de compases

**Compases totales** = duración (min) × tempo (pulsos/min) ÷ pulsos por compás.
Ejemplo: 3 min, negra = 72, 4/4 → 3 × 72 ÷ 4 = **54 compases**.
El pulso es la **unidad del metrónomo**: en 6/8 con ♩. = 54 hay 2 pulsos por compás
→ 3 × 54 ÷ 2 = 81 compases.

Reparto orientativo de una ternaria: `forma.proporciones` (el andamio real manda). A' suele ser **más corta**
que A: se suprime una repetición o se comprime (`forma.regresos-menguan`). El clímax global se planifica en F2,
por carácter (`clim.sitio`).

## 5. Funciones de las secciones

| Sección | Qué hace | Recursos típicos |
|---|---|---|
| Introducción | Fija el carácter y el tempo; puede anticipar el motivo | Pedal de tónica o de dominante, acompañamiento solo, gesto de «telón» |
| Exposición del tema (A) | Presenta el material principal con claridad | Período u oración; textura estable; dinámica contenida |
| Transición | Mueve hacia otra tonalidad o sección | Fragmentación, secuencia, liquidación, termina en SC o sobre la nueva dominante |
| Contraste (B) | Nueva tonalidad, carácter, textura o registro | Relativa, dominante, mediantes (también cromáticas); acompañamiento distinto |
| Retransición | Prepara el regreso de A | **Pedal de dominante** de la tónica principal, anticipaciones del motivo, crescendo o calma |
| Regreso (A') | Vuelve el tema **reconocible**: la melodía, literal o casi, con **una** capa nueva (§6) | Reorquestado, en otro registro, con contracanto, con otra figura de acompañamiento o acortado |
| Coda | Cierra y deja huella | Pedal de tónica, cadencias plagales, liquidación del motivo, recuerdo de B, registros extremos, *morendo* |

### Transiciones que se oyen venir

Un cambio de sección que llega sin preparar no se entiende: el oyente se pierde. En la escucha
a ciegas de H6 fue la queja más repetida («algún cambio que no entendí», «cambios raros», y el
interés se cortó justo al empezar una sección B). **Cada cambio de sección se prepara con al
menos uno de estos recursos en sus últimos 1–2 compases:**
1. **Anticipar** la figura, el ritmo o el acompañamiento de la sección siguiente.
2. **Puente** de dinámica o de agógica (*crescendo*, *rit.*) que lleve al nuevo carácter.
3. **Nota común o acorde pivote** que una las dos tonalidades.
4. **Liquidar** el material que se va (fragmentarlo, espaciarlo) antes del nuevo.

Lo que hay que evitar es cambiar **todo a la vez** tras una doble barra: tonalidad, tempo,
textura, ritmo y registro de golpe. Si se quiere un corte, que sea uno solo y con intención
(un silencio, un *subito*), y que el resto se mantenga.

## 6. Regreso y variación: el bloque se reconoce, las capas cambian debajo

**La repetición inmediata es del bloque entero** (`rep.inmediata`). Dentro del tema (el
consecuente, la segunda vuelta de una frase), la melodía vuelve **con
su bajo y su acompañamiento**: el maestro repite el acompañamiento cuando repite la melodía (23
pares a 0) y rearmoniza el 19 % de las repeticiones; el pastiche, el 64 %
(`docs/investigacion/discriminador-armonia-capas.md`). El cambio va en **un solo sitio**, hacia la
meta: una nota del bajo, la cadencia, o una nota de la melodía en el sitio conocido
(`melodia-y-motivo.md` §4, `dos-voces.md` §7). En el plan, la sección que repite un bloque lo
declara con `repite_de` en `[secciones.bajo]` y dice en `sorpresa` qué cambia y dónde.

**Identidad reconocible, capas que cambian debajo** (`rep.regreso`). Lo que se queda es la identidad: la
melodía que vuelve y se reconoce. Debajo, en cada **regreso interno**, cambia al menos una capa: el bajo primero
(en el maestro, el bajo cambia en el 75 % de los regresos, la textura en el 62 % y la armonía, porque cambia el
bajo, en el 58 %), el transporte, el registro o el portador. Las dos lecturas al revés son defecto: el regreso
en el que no cambia nada debajo es del compositor menor; el que lo cambia todo, también la melodía, del
pastiche. Y el techo de densidad (`rep.densidad`): nada de repetición anidada (el período repetido dentro de sí
**y** la sección repetida enseguida).

**Matiz del género.** En las obras de solista con piano, el maestro varía más el
acompañamiento de la repetición, porque el tema cambia de portador. Ese cambio de portador ya es
el cambio colocado: no se le suma otro.

En los regresos lejanos (A', el estribillo del rondó), el tema debe ser **reconocible**: las notas de la
melodía vuelven literales o casi (`rep.regreso-literal`). En cada regreso se eligen **uno o dos** de estos
procedimientos, y al menos uno cambia una capa **debajo** de la melodía (1–4 u 8; el 8, primero). Lo que no se
hace es repetir una sección entera con todas sus capas iguales, ni dos regresos seguidos sin cambio debajo
(`rep.sin-cambio`).

Los procedimientos:
1. Cambio de instrumento o de registro (del violín al violonchelo, una octava abajo).
2. Contramelodía nueva en otro instrumento.
3. Nueva figura de acompañamiento (de acordes sostenidos a arpegios, de corcheas a tresillos).
4. Reharmonización de 1–2 compases clave (intercambio modal, dominante secundaria): **una
   decisión colocada** (la cadencia del regreso, o la sorpresa del plan), nunca la manera por
   defecto de repetir. `[repetición rearmonizada]` avisa si en la mayoría de las
   repeticiones de la melodía el acompañamiento cambia de armonía; la deliberada va en
   `[[licencias]]`.
5. Ornamentación melódica (notas de paso, apoyaturas, grupetos discretos).
6. Compresión (se omite una frase) o extensión (cadencia evitada antes del final).
7. Cambio de dinámica o carácter (A *p dolce* → A' *f appassionato*, o al revés).
8. **Un bajo nuevo bajo la misma melodía** (`bajo.regreso`; el cambio más frecuente del maestro):
   otro tipo de línea (`dos-voces.md` §2), el bajo en el t. 3 o un bajo que baja por grados en
   contrario. La armonía que cambia con él no es una «rearmonización por variar»: sale del bajo.

La melodía literal no es un defecto: es lo normal en el repertorio. El defecto es el regreso
sin **ningún** cambio debajo, tras una sección larga (el usuario oyó «repetitivo» un regreso así
en Dvořák op. 75/4; `memoria/perfil-gusto.md`) o dentro de la misma sección (los «cuatro
arranques idénticos sobre el mismo bajo» del Scherzo del reloj), o el regreso tan variado que no
se reconoce.

## 7. Fraseo irregular

Las frases siempre cuadradas (4 + 4 + 4…) suenan mecánicas, como pasa en la línea base.
**Irregularidades en cada sección larga, pero no en la primera exposición del tema** (`forma.asimetria`,
`forma.exposicion-cuadrada`). El tema se expone cuadrado (4 + 4 u 8 + 8), como en las 13 obras del
corpus. La irregularidad va en las transiciones, las extensiones cadenciales, el desarrollo, los
regresos y la coda, con una como mucho dentro del tema. Sin una regularidad previa, la irregularidad
no se oye.

**El suelo medible** es el de `forma.asimetria`. Las 11 unidades del scherzo de Beethoven op. 69 miden 8, 8, 8, 6, 20, 5, 10, 15,
11, 13 y 4 (6 de 11 no son múltiplo de 4); las del Scherzo del reloj v2, todas múltiplo de 8, y el
crítico lo vio en las dos rondas («19 frases de 8 compases»). Las particellas que lo corrigieron
(un atasco de 11 compases, una reexposición comprimida de 8 + 5) ganaron a ciegas en los dos
órdenes. En lo rápido, esta es la sorpresa que cuenta (`enganche.md` §6).
- **Atasco**: la célula se queda enganchada uno o dos compases de más («el reloj atascado») antes
  de seguir.
- **Compresión**: la reexposición omite un miembro o una frase (8 + 5 en lugar de 8 + 8).
- **Extensión cadencial**: repetir el gesto cadencial o evitar la cadencia (rota, o V–I6) y
  volver a intentarla.
- **Expansión interna**: alargar un compás clave (una nota tenida, una secuencia de un
  eslabón más).
- **Elisión**: el último compás de una frase es el primero de la siguiente (4 + 4 → 7).
- **Frases de 3, 5 o 6 compases**, con intención expresiva.
- **Anacrusa y desplazamiento**: un tema que empieza en anacrusa o en un tiempo débil.

## 8. Cadencias en la forma

Abreviaturas usadas en `plan.toml`: **CAP** (auténtica perfecta: V–I, ambos en estado
fundamental, la soprano en la tónica), **CAI** (auténtica imperfecta), **SC** (semicadencia,
en V), **CR** (rota, V–vi o V–bVI), **PL** (plagal, IV/iv–I), **CF** (frigia: iv6–V en menor).

- La CAP en la tónica se reserva para **finales de sección importantes** y para el final.
- No conviene encadenar dos CAP en la tónica sin algo entre medias, salvo en la coda.
- Una frase importante puede evitar su CAP con una CR, para hacerla esperar y llegar más
  fuerte después.
- Final de B: normalmente SC o pedal de dominante, para «pedir» el regreso de A.
- **El final de la obra se oye como cierre**: CAP en la tónica con la melodía en la tónica
  (o plagal tras la CAP) y ralentización escrita. Un final abierto (sobre V, en la 5.ª, sin
  cadencia) solo si el encargo lo pide. En H6, el final abierto de «En vela» se oyó como «parece
  que no supo terminar».

## 9. Lista de comprobación para el plan formal (F3)

- [ ] Compases totales coherentes con la duración y el tempo (`forma.compases`).
- [ ] Cada sección con función, tonalidad, cadencia final y nivel de tensión.
- [ ] B contrasta por carácter (`forma.b-contraste`; en lo rápido `forma.b-pie-rapido`, en lo lento
      `forma.b-lento`).
- [ ] A' es más corta que A; la melodía vuelve y la capa que cambia (§6) está elegida
      (`rep.regreso-literal`, `forma.regresos-menguan`).
- [ ] **Mapa de repeticiones**: qué bloques se repiten (`repite_de`) y, en cada regreso, qué capa
      cambia **debajo** de la melodía (`cambia`), el bajo primero (`rep.regreso`). La repetición
      inmediata dentro del tema cambia una cosa hacia la meta. Ninguna repetición rearmoniza «por
      variar» sobre el mismo bajo.
- [ ] **Densidad** (`rep.densidad`): sin repetición anidada; nunca dos regresos seguidos sin cambio
      debajo (`rep.sin-cambio`).
- [ ] El tema se expone cuadrado; la asimetría, en las demás secciones (`forma.asimetria`).
- [ ] **Materiales, no secciones** (`forma.materiales`, `forma.vuelve`, `forma.tema-veces`) y economía de ideas
      (`forma.economia`).
- [ ] Las cadencias varían; la CAP en la tónica solo en los finales de sección importantes.
- [ ] La coda tiene contenido (no son solo notas tenidas) y ese contenido sale de la obra: ni
      material, ni tonalidad, ni tempo nuevos, salvo un escalón de *stretta* (`coda.sin-novedades`).
- [ ] Cada cambio de sección tiene su preparación en la fila de la sección que acaba (§5,
      «Transiciones que se oyen venir»).
- [ ] El final cierra: CAP (o plagal tras la CAP) en la tónica, con la melodía en la tónica (§8).
