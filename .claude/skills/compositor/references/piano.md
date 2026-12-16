# Piano: escritura idiomática

Cuándo leerlo: F6 y F7 en cualquier plantilla con piano; en lo lento con cuerda, sobre todo §8. Los límites de
tocabilidad que comprueba el analizador están en `herramientas/instrumentos.py`.

## 1. Registros

| Zona | Altura aproximada | Carácter |
|---|---|---|
| Grave profundo | A0–C2 | Potente, oscuro; turbio en acordes cerrados |
| Grave | C2–C3 | Cálido, resonante: bajos y octavas |
| Medio | C3–C5 | Cantabile; donde vive la armonía |
| Agudo | C5–C7 | Brillante, claro |
| Sobreagudo | C7–C8 | Campana, cristal, delgado |

**Límites graves de los intervalos** (orientativos: por debajo, el intervalo se emborrona):

| Intervalo | No más grave que | Intervalo | No más grave que |
|---|---|---|---|
| 2.ª menor | E3 | 4.ª justa | A2 |
| 2.ª mayor | E♭3 | 5.ª justa | B♭1 |
| 3.ª menor | C3 | 6.ª menor | F2 |
| 3.ª mayor | B♭2 | 8.ª | cualquiera |

Consecuencia: en el grave, acordes **abiertos** (fundamental + 5.ª + 10.ª), nunca terceras
cerradas.

## 2. Límites físicos

- **Abertura**: cómoda hasta la 8.ª; 9.ª solo para manos grandes (el analizador da un aviso);
  10.ª o más, imposible a la vez: hay que **arpegiarla** (`<c e g c' e'>\arpeggio`; el
  analizador acepta los acordes con `\arpeggio`) o repartirla entre las manos.
- **Notas por mano**: máximo 5; en pasajes rápidos, 3–4.
- Las octavas rápidas y repetidas cansan: resérvalas para los clímax.
- Cruce de manos o paso de notas al otro pentagrama: `\change Staff = "piano-der"` (los
  pentagramas tienen nombre en las plantillas).

## 3. Texturas (de más ligera a más densa)

```lilypond
% Bajo y acorde (vals 3/4), m.i. en \fixed c
g,4 <b d'> <b d'> |
% Arpegio amplio romántico (4/4), m.i. en \fixed c: abarca más de una 10.ª gracias al pedal
d,8 a, f a d' a f a, |
% Acordes repetidos en tresillos, m.d. en \fixed c'
\tuplet 3/2 { <f a d'>8 q q } \tuplet 3/2 { q q q } \tuplet 3/2 { <e g cis'> q q } \tuplet 3/2 { q q q } |
% Melodía con acompañamiento en la misma mano (dos voces), m.d. en \fixed c'
<< { a'2 g'4 f' } \\ { r8 <c' f'> q q r <bes e'> q q } >> |
```
(`q` repite el acorde anterior.)

| Textura | Carácter | Cuándo |
|---|---|---|
| Notas largas o acordes tenidos | Calma, espacio | Introducción, coda, bajo una melodía de cuerda muy activa |
| Coral (4 voces) | Solemnidad, himno | Tema en A', coda |
| Bajo y acorde (vals, marcha) | Danza, ligereza | Piezas de carácter |
| Arpegio amplio (nocturno) | Fluidez, lirismo romántico | **Acompañamiento por defecto** en estilo romántico lento. En el dúo, nunca solo: con una voz interior o una nota que canta en la m.d. (§8) |
| Bajo de Alberti | Claridad clásica | Con moderación: en romántico suena anticuado |
| Acordes repetidos (corcheas, tresillos) | Pulso, intensidad creciente | Transiciones, subida al clímax |
| Síncopas a contratiempo | Anhelo, inquietud | Sección B |
| Melodía en octavas | Grandeza | Clímax |
| Trémolo de acordes | Tensión máxima | Clímax (con moderación) |
| 3 contra 2 (tresillos frente a corcheas) | Flotación, riqueza rítmica | Nocturnos y romanzas |

**Varía la textura por sección** (plan F6). La misma figura durante toda la obra fue uno de
los fallos de la línea base. Pero dentro de la sección, **sostén la figura** al menos una frase
(`tex.figura`); o haz del piano un socio (`piano.socio`). Cambiarla cada compás suena a catálogo: nosotros la
cambiábamos cada 1,8 compases y el corpus lo hace cada 2,9 (`obra-completa.md` §11).

## 4. Pedal

- **Pedal sincopado**: se cambia en cada cambio de armonía, levantando y pisando justo
  después de atacar el nuevo acorde: `\sustainOff\sustainOn` en la nota del nuevo acorde,
  dentro de `pianoPedal`.
- Imprescindible en los arpegios amplios y en el *legato* de acordes.
- Evítalo en pasajes de bajo por grados (emborrona), en *staccato* seco y donde cambie la
  armonía sin cambiar el pedal.

## 5. El piano se apaga

- Una nota tenida pierde intensidad enseguida. El piano **no puede hacer *crescendo* sobre
  una nota tenida** (la cuerda sí).
- Las melodías de piano necesitan movimiento, notas repetidas o un acompañamiento que las
  sostenga. Los valores muy largos en la melodía del piano suenan vacíos.

## 6. Equilibrio en el dúo con cuerda

- **Deja libre el registro de la melodía de cuerda**: los acordes del piano, por encima o
  por debajo de ella, nunca encima de la misma octava.
- En *f*, el piano puede tapar al violonchelo, sobre todo con la mano izquierda en el
  registro medio-grave. Aclara la textura o separa los registros.
- **Intercambio de papeles**: el piano canta el tema (por ejemplo, en A') mientras la cuerda
  hace contracanto o notas largas.
- Las introducciones e interludios del piano son momentos de textura plena (la cuerda calla).
- No dobles la melodía de la cuerda en la mano derecha del piano a la misma altura: borra
  el timbre de la cuerda. A la octava, de forma puntual, sí sirve para reforzar un clímax.

## 7. Dinámicas y notación

- Dinámicas en `pianoDin` (entre los pentagramas), que se aplican a las dos manos.
- Si las manos llevan dinámicas distintas (por ejemplo, la melodía *mf* sobre un
  acompañamiento *p*), en ese tramo `pianoDin` **no lleva nada** y cada mano lleva la suya.
  Si no, en el MIDI la dinámica de `pianoDin` pisa la de la mano. Al volver a una dinámica
  común, se escribe de nuevo en `pianoDin`.
- Destaca la melodía con dinámica o con acentos (`->`, `--`) dentro de las texturas de dos
  voces.
- Indicación de pedal: siempre en `pianoPedal`, debajo de la mano izquierda.

## 8. La voz interior del piano en el dúo lento (`piano.voz-interior`, `piano.voz-escritura`)

Cuándo leerlo: F6 y F7 de toda obra **lenta** de cuerda y piano; F8 ante `[piano sin voz interior]`.

**Por qué.** En el Nocturno de las dos orillas (`obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`) la m.d. calla
o rellena en 39 de 64 compases, y Schumann (op. 28 n.º 2) le gana por eso: «el tenor y el bajo forman un dúo en
décimas». La barcarola de Mendelssohn está pensada para un pianista que también canta. Al pasarla al dúo, el canto
se fue al violonchelo y la m.d. quedó vacía. Los dúos lentos reales no dejan ese hueco:

| Dúo lento | m.d. muda (compases) | Huecos del solista que llena la m.d.* |
|---|---|---|
| Dvořák, op. 75 n.º 1–4 | 0 % | 69–99 % |
| Mozart, K. 379, Adagio | 0 % | 96 % |
| Fauré, *Berceuse* op. 16 · *Sicilienne* op. 78 | 5 % · 0 % | 82 % · 50 % |
| Bach, BWV 1017 (Siciliano); Händel, HWV 361 y 370 (realizados) | 0 % | 60–97 % |
| Nuestra «En vela» | 0 % | 84 % |
| **Nocturno de las dos orillas** | **61 %** | **18 %** |

\* Pulsos en que el solista no ataca (se queda o calla) y la m.d. sí. Medido con los eventos del corpus.

**Las cuatro técnicas, leídas en partituras reales** (con `partitura_texto.py`):

1. **El dúo tenor–bajo en décimas, bajo un halo.** Schumann, op. 28 n.º 2, c. 1–8:
   - el canto es el **tenor** (La♯3–Sol♯3–Si3–La♯3), en el registro medio, tocado con los pulgares;
   - el bajo va con él en 10.as (Fa♯3–Mi♯3–Sol♯3–Fa♯3);
   - encima, la m.d. toca un halo a contratiempo (— Do♯4 La♯4 Do♯4); debajo, el arpegio de la m.i.
   - En el dúo, el violonchelo es el tenor. Al piano le quedan el halo de arriba y un bajo que dialoga con él en
     10.as en tiradas cortas, no la fundamental por compás.
2. **La figura lleva la armonía y una de sus notas canta.**
   - Mozart, K. 379, Adagio, c. 13–17: el violín sostiene notas largas. La cumbre de cada arpegio de la m.d. es una
     apoyatura que resuelve (Fa♯4–Sol4, Mi♯4–Fa♯4, Sol♯4–La4, La♯4–Si4, Si♯4–Do♯5, Do♯5–Re5). Juntas trazan
     una línea cromática que sube hacia la cadencia, sobre un bajo en 8.as que sube por grados (La–Si–Do♯–Re♯–Mi–Fa♯).
   - Chopin, op. 27 n.º 2, c. 29: la melodía se queda en La4 todo el compás. Dentro del arpegio de la m.i., una nota
     sube por semitono (Re♭4→Re♮4) hacia el acorde siguiente.
   - Mendelssohn, op. 19 n.º 6, c. 11–12: al revés. Una nota interior tenida (Re4, dos compases) bajo la
     melodía en 3.as y 6.as.
3. **El contracanto en los huecos.** Dvořák, op. 75 n.º 4, c. 8 y 14: el violín se queda en la cadencia. La m.d.
   contesta con el giro cadencial en acordes ([Si♭4 Re5]–[La4 Do5 Fa♯5]–[Si♭4 Re5 Sol5]): el piano acaba la frase
   que el solista deja tenida. En c. 19–20, el violín baja a la cuerda grave y se queda en Fa4.
   Encima, el arpegio de la m.d., en 8.as quebradas, lleva la línea.
4. **La melodía en el piano y la cuerda en contrapunto.**
   - Mozart, K. 379, Adagio: el piano expone el tema solo (c. 1–12) y el violín lo toma en c. 13.
   - Fauré, *Sicilienne* op. 78, c. 51–53: la m.d. canta arriba (Fa6–Mi♭6–Re6–Do6–Si♭5–La♭5). El violonchelo
     baja a ser una línea de bajo que sube por grados (Si♭2–Fa3–Sol3 | La♭3–Si♭3–Do4), en movimiento contrario.
   - Schumann, op. 28 n.º 2, sección B (c. 17–20): la melodía sube a la voz superior de la m.d., con el arpegio dentro
     de la misma mano y el bajo en 8.as por grados.

**La regla, por sección** (`piano.voz-interior`; F6). En una obra lenta de cuerda y piano, cada sección dice en `textura`
qué hace la **m.d.** con una línea propia:
- una voz interior por grados;
- una nota que canta dentro de la figura;
- un contracanto en los huecos;
- o el tema.

Callar es una decisión de unos compases (la entrada del solista, un recitativo), no el estado normal: los dúos reales
casi nunca la dejan muda (tabla de arriba). Cómo se escribe (`piano.voz-escritura`):
- **se mueve cuando el solista se queda** (movimiento oblicuo): en la nota larga, en la cadencia, en el silencio. Donde
  el solista se mueve, la voz interior se queda o va por movimiento contrario. Nunca dobla la melodía en su ritmo (3.as
  o 6.as paralelas) más de una frase seguida;
- **al pulso estructural o más lenta** (en 6/8, negras con puntillo), por grados. No es un papel nuevo en cada compás:
  la figura y su voz se sostienen la sección (§3; `obra-completa.md` §11);
- **en el registro libre**: por debajo del solista si canta en el agudo, encima si canta en el grave (§6). En el
  violonchelo en la cuerda La (La3–La4), la voz va del alto (Re4–Si4) o hace el halo por encima;
- **dentro del bloque**: en la repetición inmediata dentro del tema, la voz interior vuelve con el bloque. En un regreso
  interno, es la capa que cambia (regla 9: «la textura primero»);
- **el color va en ella.** El cromatismo de paso de la voz interior (Re♭→Re♮ en Chopin, las apoyaturas de Mozart) da
  vocabulario cromático sin gastar el color firma del clímax (`escalas.md`, «El color en lo lento»).

**Se comprueba.** `[piano sin voz interior]` (`herramientas/analisis_voz_interior.py`). En cada compás en que canta la
melodía, mira si el piano tiene una **línea propia**: al menos 2 pasos por grado, fuera del bajo, que no doblan la
melodía. El aviso salta si la fracción de compases con línea propia queda por debajo del P10 de los maestros del mismo
carácter y la misma textura (`docs/investigacion/calibracion-caracter.md`; el umbral y la mediana, en
`piano.voz-interior`). Nuestras obras van de 0,00 a 0,18: apunta a la mediana, no al umbral. Nombra los tramos sin
voz interior de ≥ 4 compases. La barcarola, el Alberti y los acordes repetidos no cuentan como línea.
