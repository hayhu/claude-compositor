# Teoría de la melodía: de los síntomas a las causas

Encargo del 14-12-2026. El discriminador de superficie (`discriminador-superficie.md`) separa la
melodía del maestro de su pastiche LLM: repite células cuando la armonía vuelve, usa notas repetidas,
arpegia poco, salta poco pero lejos, respira y coloca la sorpresa. Eso son **síntomas**. Este estudio
busca las **causas**: qué fuerzas o principios producen una melodía que canta. Para eso recorre los
tratados y la investigación, de Reicha (1814) a Larson (2012). Después convierte las teorías en
medidas y las pone a prueba con los mismos pares maestro–pastiche.

Todo está en `docs/investigacion/teoria-melodia/`. Las hipótesis se registraron antes de medir, en
`hipotesis.md`. Los scripts usan la biblioteca estándar y numpy, y no tocan nada del discriminador.

## Resumen

1. **Las hipótesis registradas fallan casi todas.** De ocho, ninguna sobrevive a la corrección de Holm.
   - La más clara es la de la polifonía implícita como «salto anclado» (T1), que sale **al revés**: el
     pastiche ancla sus saltos tan a menudo como el maestro, o más.
   - La *step-progression* de las cimas (T4), el magnetismo de Larson (T6) y el «salto arriba y relleno»
     del exp. 3 (T8) no separan nada.
2. **Lo que sí separa, y se repite en los 9 pares de validación, es otra cosa**: el *tamaño* y la
   *función* del salto.
   - El pastiche salta a la 3.ª y la 4.ª. El maestro salta a la 5.ª, la 6.ª y la octava.
   - Saltos de 5–6 semitonos: M < P en 8/21 pares, y 0/9 en validación.
   - Saltos de 7–9 semitonos: M > P en 21/8, y 9/0 en validación.
   - Saltos de 7.ª u octava: M > P en 21/1. **Los 38 pastiches no escriben casi ninguno** (19 en total,
     frente a 754 en los 170 maestros).
3. **El salto del maestro es ligero y vuelve; el del pastiche es pesado y se va.**
   - El maestro llega a su salto fuera del pulso (0,52 frente a 0,33), sobre una nota no más larga
     (0,15 frente a 0,31), a menudo tras una nota repetida (22/6), y **hacia el centro de la tesitura**
     (18/11, y 8/1 en validación; no lo explica ningún rasgo del discriminador).
   - El del pastiche es el «salto expresivo» de los manuales:
     - cae en la parte fuerte, sobre una nota larga y hacia fuera;
     - luego se **rellena por grados** (relleno del hueco de Meyer: 0,15 frente a 0,00; 17/6).
   - Es exactamente lo que enseña nuestra `melodia-y-motivo.md` («salto de 6.ª ascendente con
     recuperación»).
4. **El maestro reposa en el campo tonal.**
   - Pasa más tiempo sobre la tríada de tónica local: 0,58 frente a 0,55 en 21/8 pares, 8/1 en
     validación y 9/1 en los pares de cuerda. Sobrevive al control por los rasgos del discriminador
     (23/6).
   - Concentra sus clases de altura: menos entropía, en 20/9.
   - Su línea de tiempos fuertes avanza más por grado o nota común (*step-progression* de Hindemith en
     el nivel del compás): 21/8, aunque no se repite en validación (3/5).
   - El pastiche, en cambio, hace más olas por compás (8/18, y 1/8 en validación): un arco pequeño en
     cada compás. Y su «línea de valles» va más por grado (8/21 y 2/7), la base regular de esas olas.
5. **Reicha acierta, y es medible.**
   - El maestro corta en miembros cortos: 3,5 compases de media frente a 5,4, en 23/3 pares y 8/0 en
     validación.
   - Empareja miembros de la misma longitud: 11/2 pares. Es la «simetría musical» del *rhythme*.
   - El pastiche escribe una línea larga, sin cesura y sin compañero.
6. **La hipótesis de la melodía compuesta queda a medias.** La melodía compuesta existe en el maestro,
   con dos líneas a una 6.ª o más que bajan por grados (Mozart K. 457, c. 9–11). El arpegio del
   pastiche no se escinde (§4). Pero no es lo que más pesa:
   - la proporción de saltos anclados a otra línea es igual en los dos;
   - lo que cambia es que el maestro abre más el intervalo, el suficiente para que el oído oiga dos
     corrientes (según van Noorden y Bregman);
   - y que su salto **vuelve** al registro de partida o al centro.

   Lo que el juez LLM lee como «esqueleto de acordes» se explica mejor así: una melodía que **prolonga**
   pocas notas estables. Lo hace con la nota repetida, la octava, el regreso de registro y la bordadura.
   Ese es el sentido de Schenker y de Zuckerkandl.

**La causa, en una frase.** El maestro escribe la melodía como **prolongación de pocas notas
estables**: insiste en ellas, las cambia de registro y vuelve, y deja que la línea de fondo avance por
grados en los tiempos fuertes. El pastiche escribe una **trayectoria**: cada compás, una ola que salta
hacia fuera, a una nota larga, y se rellena. La primera se oye como un sitio al que se vuelve; la
segunda, como un viaje que no vuelve a pasar por el mismo lugar.

---

## 1. Las teorías

Cada teoría va con tres apartados: qué dice, cómo se aplicaría al componer y cómo se mide. Si se ha
medido, va también lo que dicen los datos (§3). Las fuentes comprobadas por los subagentes llevan su
referencia; lo que no se pudo comprobar en el texto se marca *[sin verificar]*.

### 1.1 Anton Reicha, *Traité de mélodie* (París, 1814)

**Lectura.**
- Leído de primera mano, en el OCR completo de archive.org
  (`archive.org/stream/traitdemlodieabs00reic`). Es el ejemplar de la UNC, con 77 láminas de
  ejemplos.
- La prosa se lee bien. Las láminas, no: el OCR de los pentagramas sale como ruido.

**Qué dice.** La melodía se enseña por su construcción, no por su invención. La invención del motivo
no se puede prescribir; la construcción sí.
- **Dessin**: el motivo. Tiene dos notas o más, y lo cierra un pequeño reposo, el *quart de cadence*
  (una nota más larga o un silencio).
- **Membre**: uno o varios *dessins* hasta una semicadencia. «Plus le mouvement est lent, plus les
  membres doivent être petits.»
- **Période**: miembros simétricos. Acaba «toujours, et sans exception» con una cadencia perfecta en la
  tónica.
- **Rhythme**: el número de compases que hace iguales a los miembros y coloca las cadencias a
  distancias iguales. Es «la symétrie musical».
  - El mejor es de 4 compases; le siguen el de 2, el de 6 y el de 8.
  - Los de 3 y 5 «exigen un compagnon»: un grupo impar cojea solo y se juzga por pares.
- **Cadencias melódicas**:
  - perfecta, solo en la tónica;
  - semicadencia, nunca en el 4.º ni en el 6.º grado;
  - *trois-quarts de cadence*, el final de período en la dominante;
  - interrumpida.
  Todas, en tiempo fuerte; con apoyatura, la última nota cae en el débil.
- **Unidad**: pocas ideas madre (Haydn hizo obras maestras con dos o tres), desarrolladas por
  repetición del miembro, del *dessin* o del *petit dessin*, que sube, baja o modula. Saca 124
  compases de un tema de 8 de Mozart y lo llama «el secreto de Haydn».
- **Ocho causas de fracaso**: entre ellas, divisiones poco claras, monotonía de cadencias y de
  registros, falta de unidad y períodos demasiado largos.
- **El acompañamiento**: las cadencias armónicas coinciden con las melódicas, y la armonía cambia
  despacio bajo la melodía.

**Al componer.** Primero el *rhythme*: cuántos compases tiene cada miembro y dónde cae cada cadencia,
con su grado. Después los *dessins*, pocos, cada uno cerrado por su reposo. El período se alarga
cambiando la cadencia perfecta por una semicadencia, no añadiendo material.

**Cómo se mide** (`reicha.py`):
- miembros entre respiraciones;
- miembros seguidos de la misma longitud;
- cadencias en tiempo fuerte;
- semicadencias en el 4.º o el 6.º grado;
- reposos por compás.

**Datos.**
- El maestro respira en miembros de 3,3 compases y el pastiche en miembros de 6,7 (todos los pares:
  3/31, p < 0,001).
- El maestro empareja miembros iguales: 0,17 frente a 0, en 14/3.
- El maestro cadencia más en tiempo fuerte: 15/9, p = 0,04.
- Los grados de semicadencia no separan. Las dos melodías respetan la regla del 4.º y el 6.º.
- **El pastiche hace justo lo que Reicha llama defecto**: miembros largos, sin simetría y sin cesura.
- Nuestras obras: miembros de 4,0 compases, y ninguno emparejado (mediana 0).

### 1.2 Ernst Toch, *The Shaping Forces in Music* (1948)

**Qué dice** *[sin verificar en el texto: sigue con derechos y no hay copia libre]*.
- La melodía es una **línea de olas**: olas pequeñas dentro de olas grandes. Las cimas de las pequeñas
  dibujan la ola grande.
- La cima no se gasta: volver a la misma nota alta debilita.
- La línea y la armonía son fuerzas distintas que se reparten la tensión.

**Al componer.** Pocas olas grandes, de 4 a 8 compases. Dentro de ellas, olas pequeñas que no lleguen
todas a su propia cima.

**Cómo se mide.** Cimas locales por compás (`cimas_por_compas`) y la línea de las cimas.

**Datos.**
- El pastiche hace más olas: 1,17 cimas por compás frente a 0,89, en 18/8 pares y 8/1 en validación.
- Es el «arco en cada compás» que vieron los jueces que acertaban (exp. 3, §9.2).
- Lo explican en parte los rasgos del discriminador (R² = 0,63), porque más saltos cortos dan más
  cimas.

### 1.3 Ernst Kurth, *Grundlagen des linearen Kontrapunkts* (1917)

**Qué dice.** Comprobado en Rothfarb (ed.), *Ernst Kurth: Selected Writings*, caps. «Polyphonic
structure» y «Polyphonic melody».
- La melodía es movimiento, con una energía «cinética» que pasa de nota en nota.
- En Bach, la armonía nace cuando esa energía queda «atrapada» en los acordes.
- Distingue la **Realstimme** (la línea nota a nota) de las **Scheinstimmen** (voces aparentes): notas
  no contiguas que el registro relaciona y que forman líneas de borde o de cima. Es la polifonía
  implícita de las suites para instrumento solo de Bach.
- Davis (2011, *MTO* 17.1) dice que Kurth no dio un método para fijar esas voces. Sus indicios son la
  prominencia de registro, la disonancia y la interrupción de la dirección.

**Al componer.** Una sola línea puede llevar dos voces si el salto entre ellas es amplio y cada una
avanza por grados (§4).

**Cómo se mide.** En `modelos.py`:
- saltos anclados a otra línea;
- descomposición óptima en dos corrientes por proximidad de altura;
- proporción de grados dentro de cada corriente.

**Datos.** §4.

### 1.4 Paul Hindemith, *Unterweisung im Tonsatz* / *The Craft of Musical Composition*, vol. 1 (1937/1942)

**Qué dice.** Comprobado en la tesis de Desbruslais (Oxford, 2013) y en la reseña de Heiden (1942).
- **Step-progression (Sekundgang)**: se unen la cima con la cima siguiente, el valle con el valle y la
  nota rítmicamente prominente con la siguiente, ignorando lo que hay en medio. Esa línea debe avanzar
  por 2.ª mayor o menor.
- **Degree-progression**: los grupos de notas que se oyen como armónicamente relacionados.
- **Harmonic fluctuation**: el flujo y reflujo de la tensión armónica, por clases de acorde.
- Analiza el *Dies irae*, Machaut, una invención de Bach, *Tristán*, Stravinski, Schönberg y su
  *Mathis*. Del *Tristán* dice que la melodía cede el primer puesto a la armonía.
- Crítica de Desbruslais: el concepto es vago.

**Al componer.** Que la línea de las notas acentuadas y largas sea una escala lenta. La superficie
puede saltar si el fondo avanza por grados.

**Cómo se mide.**
- `cimas_por_grado`: la línea de las cimas.
- `valles_por_grado`: la línea de los valles.
- `fuertes_por_grado`: la nota que suena en cada tiempo fuerte, por grado o nota común.
- `fuertes_por_grado_octava`: lo mismo, con equivalencia de octava.
- `largas_por_grado`: la línea de las notas largas.

**Datos.**
- La línea de **cimas** no separa (15/13).
- La de los **valles** separa al revés: el pastiche va más por grado (8/21, y 2/7 en validación).
- La línea de los **tiempos fuertes** del maestro va más por grado o nota común:
  - 0,43 frente a 0,30, en 21/8 pares;
  - con equivalencia de octava, 21/5;
  - sobrevive al control por los rasgos del discriminador (19/10 y 24/5);
  - **pero no se repite en validación** (3/5): queda como indicio.

### 1.5 Victor Zuckerkandl, *Sound and Symbol* (1956)

**Qué dice.** Comprobado en las referencias de Arnheim (1974) y en el índice del libro.
- El tono no es una frecuencia: es una **cualidad dinámica**, el lugar que ocupa en un campo de
  fuerzas.
- Cada grado «quiere» algo: la sensible tira hacia la tónica y el 4.º hacia el 3.º. La tónica es
  reposo.
- La melodía es movimiento *en* ese campo, no de una altura a otra (caps. I y VIII).

**Al componer.** Saber en cada nota dónde está el reposo y si la melodía se apoya en él o se aleja.

**Cómo se mide.**
- `dur_triada_tonica`: proporción del tiempo sobre la tríada de tónica local.
- `entropia_clases_dur`: cuánto se concentra la melodía en pocas clases de altura.
- La resolución de la sensible.

**Datos.**
- **Es el hallazgo más limpio de este estudio.**
  - El maestro pasa más tiempo en la tríada de tónica: 0,58 frente a 0,55, en 21/8 pares, 8/1 en
    validación y 9/1 en cuerda.
  - Es lo que más sobrevive al control por los rasgos del discriminador: 23/6, p < 0,001, con R² = 0,29.
- Además, concentra las clases de altura: entropía 2,92 frente a 2,97 bits, en 20/9 pares, 3/6 en
  validación y 24/5 tras el control.
- Ni la sensible ni las notas largas inestables separan.
- La melodía del maestro **reposa** más.

### 1.6 Steve Larson, *Musical Forces* (2012); Larson (2004)

**Qué dice.**
- Tres fuerzas metafóricas:
  - **gravedad**: la nota inestable baja;
  - **magnetismo**: la nota inestable va a la estable más cercana, con un tirón que crece al acercarse,
    1/d²;
  - **inercia**: un patrón de movimiento sigue igual, por ejemplo un grado tras otro en el mismo
    sentido.
- La valoración de una continuación es F = w_G·G + w_M·M + w_I·I, con M = 1/d_to² − 1/d_from².
- Con los datos de Lake, el programa predijo el 80 % de las continuaciones cantadas (Larson 1993,
  CogSci). Los pesos de la regresión son w_I = 1,2, w_G = 0,4 y w_M = 0,1, con r = 0,95 (Blutner,
  resumiendo a Larson y VanHandel 2005).
- Las fuerzas actúan en todos los niveles de una reducción de tipo Schenker. Los patrones que mejor
  ceden a las tres, como 5-4-3, son los más básicos.

**Al componer.** Saber qué fuerza sigue cada nota y cuál desafía. La melodía expresiva desafía la
gravedad en sitios elegidos.

**Cómo se mide.**
- Un modelo logístico de continuación (`modelos.py`), con las 25 alturas candidatas a ±12 st.
- Rasgos: G, M, I, proximidad, unísono, inversión de Schellenberg y llegada a la tríada de tónica.
- Se ajusta en los 129 maestros sin par, con 11 916 continuaciones.
- Además, la proporción de notas inestables que van a la estable más cercana (magnetismo) y la de
  grados seguidos de un grado en el mismo sentido (inercia).

**Datos.**
- **Con la proximidad dentro del modelo, la gravedad y el magnetismo pesan cero**: w_G = 0,04 y
  w_M = −0,01.
- Lo que queda es la inercia (0,45) y la llegada a una nota estable (1,4). En este corpus, el
  magnetismo es «grado conjunto hacia la tríada».
- Las fuerzas no separan al maestro del pastiche en bits por nota (15/14).
- La inercia, sí, débilmente: 28/10 en todos los pares, p = 0,04. El maestro sigue más las escalas,
  como la *step inertia* de Huron.
- El magnetismo, apenas: 24/14, p = 0,045.
- Los maestros son *menos* predecibles por la proximidad (24/5), por sus saltos amplios y sus notas
  repetidas.
- **Las fuerzas describen bien cualquier melodía tonal correcta, y la del pastiche lo es.** No miden lo
  que falta.

### 1.7 Narmour (1990) y Schellenberg (1997)

**Qué dicen.** Narmour describe la implicación y la realización: un intervalo pequeño implica seguir
en el mismo sentido, y uno grande, invertirlo. Schellenberg lo reduce a dos factores:
- **proximidad**: el tamaño del intervalo;
- **inversión**: +1 si se invierte el sentido tras un salto ≥ 7 st y −1 si no; +1,5 si la nota vuelve
  a ≤ 2 st de la penúltima.

Fuente: Schellenberg y otros (2002, *JEP: General*).

**Cómo se mide.** `bits_schellenberg`, en el mismo modelo logístico.

**Datos.**
- Igual que Larson: el maestro es menos predecible (22/7). Ninguna de las dos teorías ve la causa.
- La inversión tras el salto sí dice algo cuando se separa por su sentido respecto a la tesitura
  (§1.10).

### 1.8 Schenker y la disminución; Forte y Gilbert; Rothgeb

**Qué dice.**
- La superficie **prolonga** una línea de fondo, la *Urlinie* con su *Kopfton*. Los medios son:
  - el arpegio de la tríada (*Brechung*);
  - la bordadura;
  - la progresión lineal (*Zug*);
  - la transferencia de registro (*Höher-* y *Tieferlegung*);
  - el desdoblamiento de dos voces en una línea (*Ausfaltung*), que es la melodía compuesta;
  - el *Übergreifen*.

  La versión pedagógica es la de Forte y Gilbert (*Introduction to Schenkerian Analysis*, 1982), y
  Rothgeb la traduce y la aplica *[referencias generales, sin verificar página]*.
- El oficio barroco de la disminución (`references/disminucion.md`) es la misma idea desde el
  intérprete. La nota estructural cae en su sitio y el adorno lleva a la siguiente.

**Al componer.** Primero las pocas notas que la melodía prolonga, en los tiempos fuertes. Luego cómo
se prolonga cada una: repetida, bordada, en otra octava o con su arpegio.

**Cómo se mide.**
- La línea de los tiempos fuertes, con y sin equivalencia de octava.
- Los saltos de octava (transferencia de registro).
- El tiempo sobre la tríada de tónica.

**Datos.**
- Los saltos de 7.ª, 8.ª o 9.ª, que son en su mayoría transferencias de registro, son casi exclusivos
  del maestro: 0,032 por nota frente a 0,000, en 21/1 pares.
- Tras la octava, el maestro sube por el arpegio hasta la nota que ya tenía: Mozart K. 421/2, c. 2–3.
- Junto con el campo tonal (§1.5) y la línea de fondo (§1.4), es lo que mejor apoyan los datos.

### 1.9 Meyer; Rosner y Meyer (1982); Gjerdingen (1988)

**Qué dicen.**
- **Gap-fill**: un salto crea un hueco que la melodía rellena después.
- **Changing-note**: el esquema 1–7…2–1 (o 1̂–7̂–4̂–3̂, el «Meyer» de Gjerdingen) alrededor de un eje.
- Rosner y Meyer muestran que los oyentes clasifican melodías por estos arquetipos. Gjerdingen sigue el
  esquema 1-7…4-3 hasta su auge, hacia 1770.

**Cómo se mide.** `hueco_rellenado`: tras un salto ≥ 5 st, la melodía baja por grados en sentido
contrario y cubre al menos la mitad del hueco en 6 notas.

**Datos.**
- **El relleno del hueco es del pastiche**: 0,15 frente a 0,00, en 17/6 pares (8/21 tras el control).
  En validación, 3/4.
- El arquetipo de Meyer, enseñado como regla, es la firma del imitador. El maestro no rellena el
  hueco: **vuelve** de un salto con otro, o repite la nota (§3.3).
- El *changing-note* (girar alrededor de un eje) está más cerca de lo que hace el maestro (§1.5), pero
  no se ha medido como esquema. `esquemas.py` ya mostró que los esquemas de Gjerdingen no discriminan.

### 1.10 Huron, von Hippel y Huron (2000)

**Qué dicen.** Huron (*Sweet Anticipation*, 2006) recoge cinco regularidades: proximidad, inercia del
grado, regresión tras el salto, arco melódico y declinación. Von Hippel y Huron muestran que la
«inversión tras el salto» se explica en gran parte por la tesitura: los saltos acaban cerca de los
extremos, y desde allí solo se puede volver.

**Cómo se mide.**
- `saltos_hacia_la_media`: si el salto acerca la melodía al centro de su tesitura.
- `inversion_tras_salto_hacia` y `_lejos`: si invierte el sentido después, según hacia dónde iba.

**Datos.**
- **El maestro salta hacia el centro**: 0,53 frente a 0,43, en 18/11 pares, 8/1 en validación y 19/10
  tras el control (R² = 0,03).
- El pastiche salta hacia fuera, a la nota expresiva.
- El maestro invierte incluso tras los saltos que van hacia el centro, donde la tesitura no lo obliga:
  0,67 frente a 0,40 (21/5). Es un rebote: va a la otra voz y vuelve.
- Al revés que en la regla de von Hippel, en el maestro la inversión no es solo un efecto de la
  tesitura.

### 1.11 La melodía en la canción: Perricone, Pattison, Webb

**Qué dicen.**
- **Pattison**: hay frases «pesadas al principio» (empiezan en la parte fuerte, sobre algo estable) y
  «pesadas al final». Al pasar del verso al estribillo cambia la forma de la frase (longitud, número,
  ritmo), y el contraste se nota en la primera frase de la sección nueva.
- **Perricone** (Berklee): la melodía debe ser «independiente», bien formada sin el acompañamiento,
  construida desde el centro tonal y desde el motivo.
- **Webb** (*Tunesmith*): un acorde interesante obliga a una melodía interesante *[el resto, sin
  verificar]*.
- La idea común es la **repetición con contraste de forma**: el gancho vuelve igual y lo que cambia es
  la longitud y el ritmo de las frases.

**Al componer.** Una frase gancho, corta, que vuelve literal. El contraste se hace cambiando la
longitud de la frase, no las notas del gancho.

**Cómo se mide.** Ya lo mide el discriminador: *m-types* literales, y miembros y simetría con Reicha.

### 1.12 Los compositores

- **Richard Strauss** (paráfrasis; Werbeck, *Cambridge Companion*, 2010): durante casi cincuenta años,
  su punto de partida fue un tema de 2 a 4 compases que llegaba solo. Lo demás, ampliarlo a 8, 16 o 32,
  era trabajo. A sus alumnos les pedía arcos de 16 a 32 compases.
- **Chaikovski** (carta 763 a von Meck, 1878; paráfrasis): la idea llega de golpe y crece como una
  planta. Cuando falla la inspiración entra la técnica «fría», y se notan las costuras.
- **Brahms** (Henschel, *Personal Recollections*, 1907): «There is no real creating without hard work».
  La idea es un regalo, y hay que hacerla propia trabajándola.
- **Rajmáninov** (*The Etude*, octubre de 1919): una melodía bien concebida implica su armonía.
- **Mozart** (según Michael Kelly, 1826): la melodía es la esencia de la música.
- **Haydn** (según Griesinger, 1810): el *fliessender Gesang*, el canto que fluye, es la condición de
  la buena música; lamentaba que los compositores no supieran cantar. La frase «cántala sin
  acompañamiento» no se pudo verificar.
- **Saint-Saëns** (1885/1900): la armonía es ciencia y la melodía, inspiración.
- **Dvořák** (*New York Herald*, 1893): halló en las melodías populares el espíritu, no las notas.
- **Stravinski** (*Poética musical*): Bellini heredó la melodía sin pedirla, un don que le faltó a
  Beethoven.
- **Puccini**: no se encontró ninguna cita con fuente fiable.

**Lo común.** Para casi todos, la melodía es una **idea corta**, de 2 a 4 compases, que se recibe. El
oficio está en lo que se hace con ella, y eso es la economía de Reicha y de Haydn. Encaja con el
discriminador: el maestro **reutiliza** su idea. El pastiche, sin una idea que defender, escribe
material nuevo en cada compás.

---

## 2. Datos y método

**Las mismas melodías que el discriminador.** `cargar.py` reutiliza su carga, solo leyéndola, y vuelca
estos grupos:
- **170 maestros**: 129 sin par, que sirven para ajustar y para el control, y los maestros de los pares;
- **38 pastiches**:
  - 29 de entrenamiento: PS01–PS26 y SA1–SA3;
  - **9 de validación**, los PV01, PV03–PV10, del encargo de validación del discriminador. Son
    pastiches normales sobre originales que no se usaron al explorar;
- **34 tramos de nuestras obras**.

Los PI (pastiches informados) y PV02, PV11 y PV12 no compilaban aún y no entran.

**Método.**
- Prueba de signos por pares con permutación (20 000).
- Holm sobre las 8 hipótesis registradas.
- **Control**: cada medida se predice con 7 rasgos de superficie del discriminador (arpegio, saltos,
  saltos grandes, nota repetida, grados, notas por pulso y ámbito) en los 129 maestros sin par. En los
  pares se compara el residuo. Si el residuo separa, la teoría ve algo que el discriminador no veía.
- Las medidas nuevas salieron de explorar los 29 pares de entrenamiento. **Cuentan como confirmadas
  solo si se repiten en los 9 de validación.**

## 3. Resultados

### 3.1 Las hipótesis registradas

| | Teoría | Medida | M | P | M>P | M<P | p | p Holm | Validación |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| T1 | Kurth: polifonía implícita | saltos ≥ 5 st anclados | 0,73 | 0,75 | 11 | 18 | 0,04 | 0,25 | 1/7, **al revés** |
| T2 | Kurth | grados dentro de las 2 corrientes | 0,84 | 0,72 | 18 | 11 | 0,010 | 0,08 | 8/1; pero R² = 0,64 y el residuo va al revés |
| T3 | Kurth | ganancia de 2 corrientes | 0,23 | 0,25 | 17 | 12 | 0,23 | 0,85 | 3/6 |
| T4 | Hindemith | línea de las cimas por grado | 0,33 | 0,36 | 15 | 13 | 0,88 | 0,88 | 3/6 |
| T5 | Hindemith / Schenker | línea de tiempos fuertes por grado | 0,43 | 0,30 | 21 | 8 | 0,027 | 0,19 | 3/5 |
| T6 | Larson | magnetismo | 0,28 | 0,28 | 17 | 12 | 0,34 | 0,85 | 7/2 |
| T7 | Larson | inercia | 0,42 | 0,35 | 20 | 9 | 0,17 | 0,85 | 8/1 |
| T8 | exp. 3, §9.3 | compás «salto arriba y relleno» | 0 | 0 | 5 | 10 | 0,17 | 0,85 | 0/2 |

Medianas en los 29 pares de entrenamiento. **Ninguna pasa Holm.** La T2 es la que más se acerca, pero
es otra forma de decir «arpegia menos» (R² = 0,64 con los rasgos base).

### 3.2 Lo que separa y se repite en validación

| Medida | Teoría | M | P | Entrenamiento | Validación | Tras el control |
|---|---|---:|---:|---|---|---|
| saltos de 4.ª y tritono (5–6 st), por nota | — | 0,064 | 0,091 | 8/21, p = 0,04 | **0/9**, p = 0,004 | — |
| saltos de 5.ª y 6.ª (7–9 st), por nota | — | 0,051 | 0,021 | 21/8, p = 0,001 | **9/0**, p = 0,004 | — |
| saltos ≥ 7.ª (≥ 10 st), por nota | Schenker: transferencia | 0,032 | 0,000 | 21/1, p < 0,001 | 5/1 | 16/13, p = 0,04 |
| saltos hacia el centro de la tesitura | von Hippel y Huron | 0,53 | 0,43 | 18/11, p = 0,016 | **8/1**, p = 0,017 | **19/10**, p = 0,003 |
| tiempo sobre la tríada de tónica | Zuckerkandl, Schenker | 0,58 | 0,55 | 21/8, p = 0,017 | **8/1**, p = 0,009 | **23/6**, p < 0,001 |
| entropía de las clases de altura | Zuckerkandl | 2,92 | 2,97 | 9/20, p = 0,003 | 3/6, p = 0,07 | **5/24**, p < 0,001 |
| línea de los valles por grado | Hindemith | 0,29 | 0,39 | 8/21, p = 0,03 | **2/7**, p = 0,05 | **3/26**, p < 0,001 |
| cimas por compás (olas) | Toch | 0,89 | 1,17 | 8/18, p = 0,02 | **1/8**, p = 0,017 | ns (R² = 0,63) |
| miembros por compás | Reicha | 0,24 | 0,16 | 22/3, p < 0,001 | **8/0**, p = 0,008 | — |
| miembros seguidos de igual longitud | Reicha | 0,25 | 0,00 | 11/2, p = 0,005 | 3/1 | — |
| relleno del hueco | Meyer | 0,00 | 0,15 | 6/17, p = 0,003 | 3/4 | 8/21, p = 0,001 |
| inversión tras un salto hacia el centro | — | 0,67 | 0,40 | 21/5, p = 0,002 | 4/5 | 22/7, p = 0,002 |
| inercia | Larson, Huron | 0,42 | 0,35 | 20/9 | 8/1 | 20/9, p = 0,05 |

**Qué es confirmado y qué no.**
- **Confirmados**: lo que separa en entrenamiento y en validación, en negrita.
- **Indicios**: lo que separa en entrenamiento y tras el control, pero no en validación.
- La validación tiene solo 9 pares: 8/1 da p ≈ 0,02, y 3/6 no dice nada.

### 3.3 Qué clase de salto da cada uno (`saltos.py`, 38 pares)

| El salto ≥ 5 st… | M | P | M>P | M<P | p |
|---|---:|---:|---:|---:|---:|
| llega fuera del pulso | 0,52 | 0,33 | 21 | 12 | 0,02 |
| llega a una nota más larga que la de partida | 0,15 | 0,31 | 11 | 27 | 0,03 |
| llega a la parte fuerte | 0,24 | 0,33 | 12 | 25 | 0,06 |
| sale de una nota repetida | 0,05 | 0,00 | 22 | 6 | 0,001 |
| va seguido de una nota repetida | — | — | 14 | 5 | 0,04 |
| es de octava | 0,07 | 0,00 | 20 | 2 | < 0,001 |
| va hacia el centro | 0,52 | 0,46 | 21 | 12 | 0,02 |
| sube | 0,53 | 0,66 | 13 | 22 | 0,09 |

**Dos saltos distintos.**
- **El del pastiche** sube, cae en la parte fuerte, llega a una nota larga y se aleja del centro.
  Después se rellena bajando por grados. Es el salto expresivo de los manuales.
- **El del maestro** es más amplio. Sale de una nota repetida o de la parte fuerte, llega fuera del
  pulso, sobre una nota breve, y vuelve hacia el centro. A menudo es una octava. No es un
  acontecimiento de la línea: **es un cambio de registro dentro de una prolongación**.

## 4. La hipótesis de la melodía compuesta

**Hipótesis.** Lo que el juez lee como «arpegio» del maestro es una melodía compuesta, con dos líneas
que avanzan por grados, y el arpegio del pastiche no lo es.

**Veredicto: a medias.**

1. **La melodía compuesta existe en el maestro y no en el pastiche.** El ejemplo de manual es Mozart,
   K. 457/1, c. 9–11:

   ```
   c. 9:  G4/1,5  ^Eb5/0,5
   c.10:  F#4  ^D5  ^^E4  ^C5          (corcheas)
   c.11:  D4  ^B4 |
   ```

   - Son dos líneas a distancia de 10.ª, que bajan por grados: mi♭5–re5–do5–si4 arriba y
     sol4–fa♯4–mi4–re4 abajo.
   - Cada salto, de 6.ª o 7.ª, va de una voz a la otra.
   - En texto, un lector ve «arpegios de acordes disminuidos». El oído oye dos escalas.

   Otros casos:
   - Mendelssohn, op. 102/3, c. 8–9: pedal de mi5 con una voz grave que sube, mi4–fa4.
   - Händel, HWV 361/4, c. 3–4: caída de octava, mi5 → mi4, y escala que sube desde la nota grave.
2. **El arpegio del pastiche no se escinde.**
   - Sus cadenas de terceras (0,15 por nota frente a 0,03) se mueven en un ámbito de 3.ª–5.ª, por
     debajo de los 5–7 semitonos con que la línea empieza a partirse en dos corrientes. Davis toma la
     4.ª justa como el menor salto que puede señalar un cambio de voz. Según van Noorden y Moore y
     Gockel, la escisión depende del tempo.
   - Ejemplo: PS13, c. 6–7, mi♭5–sol5–si♭5–do6. Es una sola línea que sube por el acorde hasta la cima.
3. **Pero la proporción de saltos anclados no los separa**: 0,73 frente a 0,75, y al revés en la
   validación.
   - El pastiche también vuelve a la nota de antes tras un salto de 4.ª, en una especie de bordadura
     saltada.
   - Lo que cambia es la **anchura**: los saltos anclados de 5.ª–6.ª son 0,041 frente a 0,017 por nota
     (22/7; validación 8/1). Los de 4.ª, 0,036 frente a 0,070 (9/20; validación 0/9).
   - El maestro abre el intervalo lo bastante para que se oigan dos voces. El pastiche se queda en la
     4.ª, que no se escinde y suena a una línea angulosa.
4. **La descomposición en dos corrientes** (T2–T3) no añade nada al arpegio: R² = 0,64 y 0,90. El
   modelo de dos voces por proximidad no distingue el desdoblamiento de Mozart del arpegio de Händel
   cuando las dos voces se cruzan.

**Hipótesis reformulada** (para la siguiente tanda; es medible):
- lo que el juez llama «esqueleto de acordes» son **saltos amplios que vuelven**, de 5.ª, 6.ª u
  octava, hacia el centro y fuera del pulso;
- junto con la **nota repetida** y más tiempo sobre la **tríada de tónica**.

Son la prolongación de pocas notas estables por transferencia de registro, desdoblamiento y
repetición. Leído en texto parece acompañamiento, porque el acompañamiento también prolonga acordes.

## 5. Ejemplos compás a compás

`python -I docs/investigacion/teoria-melodia/ejemplos.py PS21 PS13 PS03 --compases 1-8`.
Duraciones en pulsos; `*` = parte fuerte; `^` = salto ≥ 5.ª; `^^` = ≥ 7.ª.

**Beethoven, op. 79/2 (Andante, 9/8, sol menor), frente a PS21.**

```
maestro  c.1: *G4/1  Bb4/0,67  C5/0,33  D5/0,67  D5/0,33
         c.2: *D5/0,67  Bb4/0,33  G4/0,67  Bb4/0,33  A4/1
         c.3: = c.1
         c.4: *D5/0,67  Bb4/0,33  C5/0,33  Eb5/0,33  A4/0,33  Bb4/1
         c.5: *D5/0,67  Bb4/0,33  C5/0,67  D5/0,33  Eb5/0,67  Eb5/0,33
         c.6: *Eb5/0,67  C5/0,33  A4/0,33  C5/0,33  A4/0,33  Bb4/0,33  Bb4/0,33  C5/0,33
pastiche c.1: *D5  Eb5  D5  Bb4  G4  Bb4  D5
         c.3: *Bb4  D5  ^G5  Bb5  G5  F5  D5
         c.5: *D5  F5  Bb5  A5  F5  G5  E5
         c.6: *F5  A5  C6  A5  F#5  G5  F5
         c.7: *D5  ^Bb5  A5  C6  Bb5  G5
```

- **El maestro** se queda en sol4–mi♭5 y repite el c. 1 en el c. 3. La nota se repite sobre la barra
  (re5 → *re5).
- Su línea de partes fuertes, sol4–re5–sol4–re5 | re5–mi♭5–re5–mi♭5, prolonga re5 con su bordadura
  superior. Es el *Kopfton* 5̂ con 6̂.
- **El pastiche** sube a do6 por terceras (re5–fa5–si♭5; fa5–la5–do6). Hace una ola por compás y no
  repite ninguno.
- Su línea de partes fuertes no vuelve nunca al mismo sitio: re5–sol5–si♭4–fa5–re5–fa5–re5–la5.

**Schubert, D 935/2 (Impromptu en la♭, 3/4), frente a PS13.**

```
maestro  c.1: *Eb4  Ab4  Ab4  Bb4 | c.2: *Ab4  G4  Bb4 | c.3: *Bb4  Ab4  Bb4 | c.4: *C5/2  ^Eb4
         c.5: ^*C5  C5  Db5 | c.6: *C5  Bb4  C5 | c.7: *Bb4  Ab4  ^Eb5  Db5 | c.8: *C5/2  Eb5
pastiche c.1: *C5/2  Eb5  C5 | c.3: *Eb5  G5  ^C5  Bb4 | c.5: *Eb5/2  F5  Eb5
         c.6: *Eb5  G5  Bb5 | c.7: *C6  Ab5  Bb5 | c.8: *Ab5/2 …
```

- **En el maestro**, la línea de partes fuertes es una *step-progression* de Hindemith: la♭4–si♭4–do5.
  Luego do5 se prolonga con su bordadura re♭5 (c. 5–6).
- El único salto amplio (do5 → mi♭4 → do5, c. 4–5) **vuelve**: baja al registro del comienzo y sube a
  la nota que dejó. Es un salto entre voces, no hacia una meta.
- **El pastiche** sube por arpegio hasta do6 en la parte fuerte del c. 7: la cima coronada con la nota
  más aguda, como vio el exp. 3.

**Mozart, K. 421/2 (Andante, 6/8), c. 2–3 y 6.**

```
c.2: *F4/0,67  G4  F4  G4  A4  ^^A3  C4  F4 | c.3: *A4  ^C4  F4  A4  C5  C5  C5
c.6: *C5  A4  C5  F5  A5  A5  A5
```

- Una caída de octava (la4 → la3) y un arpegio que sube hasta la misma nota (la4) y la supera hasta do5,
  repetido tres veces.
- **Este arpegio del maestro es una transferencia de registro**: lleva la4 a la octava de abajo y lo
  devuelve. No dibuja el acorde de cada compás.
- La nota repetida (do5 ×3 y la5 ×3) es el *quart de cadence* de Reicha: el reposo del *dessin*.

## 6. Síntesis: las causas

Cada causa va con la teoría que la explica, cómo se compone con ella y cómo se mide.

1. **Prolongar pocas notas estables** (Schenker, Zuckerkandl).
   - La melodía elige 1–3 notas estructurales por frase, sobre todo de la tríada, y las *prolonga*:
     repetidas, bordadas, en otra octava o con su arpegio.
   - De ahí salen la nota repetida, la repetición del compás cuando la armonía vuelve, la baja entropía
     de alturas y el tiempo sobre la tríada.
   - Medida: `dur_triada_tonica`, `entropia_clases_dur` y `fuertes_nota_dominante`.
2. **El salto amplio que vuelve** (Kurth, Schenker, von Hippel y Huron).
   - Saltar es cambiar de registro o de voz, no ir a una meta. Por eso el salto es amplio, de 5.ª, 6.ª
     u octava, ligero (fuera del pulso, nota breve) y vuelve al centro.
   - Medida: los saltos por tamaño, `saltos_hacia_la_media` y la tipología de `saltos.py`.
3. **El fondo avanza por grados; la superficie, no tanto** (Hindemith, Schenker).
   - La línea de los tiempos fuertes avanza por grado o se queda en la nota común.
   - Medida: `fuertes_por_grado` y `fuertes_por_grado_octava`. Es un indicio: no se repite en
     validación.
4. **Miembros cortos y emparejados** (Reicha, Pattison).
   - La melodía respira cada 2–4 compases, y un miembro se contesta con otro de la misma longitud.
   - Medida: `miembros_por_compas` y `miembros_simetricos`.
5. **Pocas olas grandes, no una por compás** (Toch).
   - Medida: `cimas_por_compas`.

**Lo que es del imitador, y lo enseñan los manuales.** El arpegio que dibuja cada acorde, el salto
expresivo de 4.ª o 6.ª a la nota larga en la parte fuerte, el relleno del hueco por grados, una ola
por compás y el miembro largo sin cesura.
- Son reglas de Meyer, de Narmour y de nuestra propia `melodia-y-motivo.md`: el «salto de 6.ª
  ascendente con recuperación», «tras un salto mayor de 4.ª, cambia de dirección y avanza por grado».
- **Son descripciones correctas de lo que un oyente espera, no instrucciones de lo que hace un
  maestro.** El imitador las convierte en receta y por eso suena a receta.

**Propuestas.** No se han aplicado: este estudio no toca la skill.
1. En `melodia-y-motivo.md` §2:
   - la «recuperación del salto» se matiza: el maestro vuelve de un salto amplio con otro salto, hacia
     el centro, o con la nota repetida;
   - el relleno por grados es la opción del imitador;
   - el salto típico es de 5.ª, 6.ª u octava, fuera del pulso.
2. En F5, antes de escribir notas, la **línea de fondo**:
   - las 1–3 notas por frase que se prolongan, en los tiempos fuertes, por grado o nota común;
   - cómo se prolonga cada una.
   Después, la superficie.
3. En F5–F6, el **plan de Reicha**: miembros de 2–4 compases, emparejados, cada uno con su cadencia y
   su grado.
4. Avisos en `analisis_oficio.py`, umbrales al p10 de los maestros:
   - saltos de 5.ª–8.ª por nota;
   - saltos de 4.ª frente a los de 5.ª;
   - tiempo en la tríada de tónica;
   - miembros por compás.
   Se validan como siempre: con pastiches nuevos y con un kit a ciegas.

## 7. Nuestras obras

Medianas de los 34 tramos, frente a las de maestros y pastiches:

| Medida | Maestros | Pastiches | Nuestras |
|---|---:|---:|---:|
| saltos de 4.ª (5–6 st) por nota | 0,063 | 0,091 | 0,074 |
| saltos de 5.ª–6.ª (7–9 st) por nota | 0,050 | 0,021 | **0,073** |
| saltos ≥ 7.ª por nota | 0,025 | 0,000 | 0,003 |
| saltos hacia el centro | 0,50 | 0,43 | 0,50 |
| tiempo en la tríada de tónica | 0,580 | 0,547 | 0,566 |
| entropía de clases de altura | 2,85 | 2,97 | **2,98** |
| cimas por compás | 1,05 | 1,17 | 0,93 |
| miembros emparejados | — | 0 | 0 |
| relleno del hueco | 0,00 | 0,15 | 0,02 |

- Las reglas de la skill ya han movido algunas cosas: el salto de 5.ª–6.ª (incluso de más), el
  relleno, las olas y el salto hacia el centro.
- Faltan tres:
  - **la octava**: casi nunca la escribimos;
  - **la concentración en pocas notas**: nuestra entropía es la de un pastiche;
  - **los miembros emparejados**.
- Las tres son de la misma causa: la prolongación.

## 8. Preguntas abiertas

Lo que ninguna teoría explica todavía:

1. **El enganche.**
   - Ninguna medida dice por qué una melodía se queda en la memoria. `memorabilidad.py` ya lo intentó.
   - Las fuerzas y los esquemas describen la gramática. Strauss y Chaikovski hablan de una idea de 2–4
     compases que «llega».
   - ¿Qué tiene esa idea? ¿Ritmo, un intervalo o la relación con su armonía? Ninguna teoría de las
     leídas lo dice.
2. **¿Por qué funciona la repetición literal?** Reicha y Haydn la piden, el discriminador la mide y el
   juez LLM la castiga. Ninguna teoría dice cuánta repetición es la justa ni dónde deja de funcionar.
   La Romanza op. 75/4 se oyó «repetitiva».
3. **La melodía compuesta con dos voces que se cruzan.** El modelo de dos corrientes por proximidad no
   separa el desdoblamiento real del arpegio. Hace falta un modelo con la armonía (Davis: la disonancia
   como indicio de voz) o con el tempo (la frontera de coherencia de van Noorden). No se ha probado.
4. **¿Qué nota se prolonga?** Medimos que el maestro reposa más en la tríada. No sabemos elegir *cuál*
   nota debe ser el *Kopfton* de una frase, ni cómo pasa de una a otra a lo largo de una obra. Sería el
   análisis schenkeriano automático, que no existe de forma fiable.
5. **La línea de fondo** (T5) separa en entrenamiento y tras el control, pero no en validación. ¿Es un
   efecto del estilo, que sí aparece en el lento, o un falso positivo? Hacen falta más pares.
6. **¿Es del imitador o de la música?** Los rasgos del pastiche pueden ser «lo que escribe un LLM» más
   que «lo que escribe un compositor correcto». No hay pastiches humanos para comparar.
7. **El ritmo.** Ninguna de estas teorías trata el ritmo de la melodía como causa. Reicha habla de
   *rhythme* en compases, no en duraciones. La síncopa y la entropía de las duraciones separan en el
   discriminador, y no tenemos una teoría de por qué.
8. **La relación con la letra.** Pattison y Reicha piensan en la melodía vocal. Nuestra música es
   instrumental, y no sabemos qué parte de la prosodia se transfiere.
9. **¿Más allá de lo correcto?** Todas las teorías describen la melodía tonal *correcta*, y el pastiche
   lo es. Lo que diferencia al maestro sale aquí como desviación de las reglas de los manuales (el
   salto sin relleno, la nota repetida, la octava). ¿Hay una teoría positiva de esa desviación, o solo
   la lista de lo que el imitador no hace?

## 9. Limitaciones

- **Tamaño.** 29 + 9 pares: los resultados que sobreviven son grandes, pero 8/1 en validación es poco.
- **La melodía del piano** es la nota más aguda de la mano derecha. En los pasajes de figuración,
  como Chopin op. 66, mezcla voces. Por eso se repiten los resultados con los 10 pares de cuerda: el
  tiempo en la tríada da 9/1 y los saltos ≥ 7.ª, 8/1.
- **El tono local** se estima con Krumhansl-Kessler sobre melodía y bajo. La tríada de tónica es local,
  no la del acorde, para no depender de las etiquetas de acorde, que en el discriminador fueron un
  artefacto.
- **Lecturas indirectas.** Toch y parte de Huron no se leyeron en su texto. Reicha se leyó en OCR, sin
  las láminas. Las citas de Reicha salen de un paso intermedio y no se han cotejado con la imagen.
- **Medidas exploradas.** Las de §3.2 salieron de explorar el entrenamiento. Solo la validación les da
  valor, y es pequeña.

## Reproducir

```powershell
python -I docs/investigacion/teoria-melodia/cargar.py      # melodías → datos/melodias.json
python -I docs/investigacion/teoria-melodia/modelos.py     # → datos/medidas.json, resultados.json (~40 s)
python -I docs/investigacion/teoria-melodia/saltos.py      # tipología de saltos y control → datos/saltos.json
python -I docs/investigacion/teoria-melodia/reicha.py      # reglas de Reicha → datos/reicha.json
python -I docs/investigacion/teoria-melodia/ejemplos.py PS21 PS13 --compases 1-8
```

| Fichero | Qué es |
|---|---|
| `hipotesis.md` | T1–T8, registradas antes de medir |
| `cargar.py` | vuelca las melodías del discriminador (solo lee sus ficheros) |
| `modelos.py` | polifonía implícita, Hindemith, Larson (con el modelo logístico), Zuckerkandl, Meyer, Huron, estadística |
| `saltos.py` | tipología de los saltos y control por residuo |
| `reicha.py` | miembros, simetría y cadencias |
| `ejemplos.py` | maestro y pastiche compás a compás |
| `datos/*.txt` | la salida de consola de cada script |

## Fuentes

- Reicha, *Traité de mélodie* (1814): https://archive.org/stream/traitdemlodieabs00reic/traitdemlodieabs00reic_djvu.txt
- Larson (1993), CogSci: https://escholarship.org/uc/item/5s89q20s
- Larson (2012), *Musical Forces*: https://muse.jhu.edu/book/13634
- Blutner, sobre los pesos de Larson: http://www.blutner.de/Documents/musical%20forces%20and%20two%20gauge%20models.pdf
- Hindemith, según Desbruslais (2013): https://ora.ox.ac.uk/objects/uuid:eadcc792-503f-46e3-960c-e1d08ccb8cd0
- Hindemith, según Heiden (1942): https://pmf.regroupement-rcms.org/media/public/documents/ART-HEB-1942-01.pdf
- Kurth, en Rothfarb (ed.): https://www.cambridge.org/core/books/ernst-kurth-selected-writings/polyphonic-melody/891CA91B50947264D0E53EA6D4A1A93A
- Davis (2011), *MTO* 17.1: https://mtosmt.org/issues/mto.11.17.1/mto.11.17.1.davis.html
- Moore y Gockel (2012): https://pmc.ncbi.nlm.nih.gov/articles/PMC3282308
- Schellenberg y otros (2002): https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/JEPGeneral.pdf
- Pattison: https://www.patpattison.com/art-of-phrasing
- Chaikovski, carta 763: https://en.tchaikovsky-research.net/pages/Letter_763
- Rajmáninov, *The Etude* (1919): https://etudemagazine.com/etude/1919/10/national-and-radical-impressions-in-the-music-of-to-day-and-yesterday.html
- Henschel (1907): https://imslp.org/wiki/Personal_Recollections_of_Johannes_Brahms_(Henschel,_George)
