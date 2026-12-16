# Biblioteca de lecturas

Cuándo leerla: en **F1**, al elegir la obra real que sirve de andamio (`obra-completa.md` §1), y
en **F3–F6**, cuando haga falta una técnica concreta (una costura, un regreso, una coda). El
crítico la usa en F9 con la pregunta de discriminación de cada ficha.

## Para qué sirve

El compositor aprende el lenguaje como un alumno de composición: leyendo muchas partituras buenas,
compás a compás, hasta que entiende por qué funcionan. Las cifras de `obra-completa.md` dicen
*cuánto*; estas fichas dicen *cómo* y *por qué*, con el compás donde ocurre.

Una ficha no es estadística. Es la lectura atenta de una obra: qué pasa, por qué funciona y qué se
puede aprender para componer. Las cifras que aparecen (compases, ámbitos, porcentajes) están para
apoyar la lectura, no para sustituirla.

## Cómo se hace una ficha

1. Saca la partitura en texto, compás a compás:
   `python herramientas/partitura_texto.py <ly>` → `salida/<obra>/<obra>.texto.md`.
2. Saca el mapa de repetición, que da para cada compás la clase de su melodía (`L` literal, `T`
   transportada, `V` variada, `r` mismo ritmo, `N` nueva, `-` silencio), el compás del que viene
   (`<n`) y si vuelve también la textura (`TEX<n`):
   `python docs/investigacion/anatomia-corpus/anatomia.py mapa <id del corpus.toml>`
   (para Fauré, `faure-berceuse` y `faure-sicilienne`).
3. Lee la partitura entera, de verdad. El mapa orienta; la ficha sale de la lectura. Lo que no se
   ve en la partitura (pedal, *rubato*, una intención) se dice que no se ve.
4. Cita las notas con mesura: una célula, una cima, un bajo. Es dominio público, pero se trata de
   entender, no de copiar.
5. Cuidado con el texto: une las voces de un pentagrama en una sola línea, así que las duraciones de
   un compás pueden no sumar; ante la duda, mira el `.ly`.

Nombre del archivo: `<compositor>-<obra>.md`, en minúsculas y sin tildes (`faure-sicilienne.md`,
`dvorak-op75-1.md`). Si la obra del corpus es un fragmento (una exposición, un aria sin su
Allegro), se dice en la identidad y la ficha se limita a lo que hay.

## Esquema fijo de la ficha

```markdown
# <Compositor>: <obra>

> Fuente: `<ruta del .ly>` · corpus: `<id>` · leída el <fecha>

## 1. Identidad
Autor, obra, plantilla, carácter, tempo, compás, duración aproximada y número de compases.

## 2. Mapa
Tabla: sección | compases | función (inicio, medio, final; apretado o suelto) | tonalidad | qué es.

## 3. El tema
Cómo está hecho y por qué se recuerda: la frase (cuántos compases y cómo se divide), la célula,
la cima (nota y compás), el bajo. Con palabras y algún dato concreto.

## 4. Qué vuelve y cómo
Cada regreso: literal, variado (qué capa cambia) o comprimido (qué se quita).

## 5. Costuras
Cada transición, con sus compases: qué cambia, qué hilo continúa, cómo se prepara.

## 6. Tensión y cima
Cómo se prepara, con qué ejes (registro, dinámica, armonía, densidad, ritmo) y dónde cae
(compás y porcentaje de la obra).

## 7. Final
Cómo cierra y qué rima con el comienzo.

## 8. El piano o el acompañamiento
Sus figuras, cuánto dura cada una y cuándo es socio (tema, contracanto, imitación).

## 9. Tres trucos de oficio
Tres técnicas concretas, con sus compases, que se puedan reutilizar como técnica, no como notas.

## 10. Por qué es redonda
3–5 frases.

## 11. Preguntas de discriminación
Dos o tres cambios pequeños y concretos (con compases) que la estropearían. De cada uno: qué se
pierde, qué eje pone a prueba (forma, llegadas, repetición, costura, textura, color) y lo seguro
que es el juicio. Sirven para entrenar al juez.

## 12. Lo bueno frente a lo correcto
Los puntos de decisión de la obra, en una tabla: compás | qué hace el compositor | qué habría
hecho un compositor correcto pero mediocre (la alternativa obvia, concreta) | por qué la solución
real es mejor. Cinco a ocho filas.

## 13. Lo que solo se ve leyendo despacio
Relaciones motívicas escondidas, rimas entre secciones lejanas, el detalle que hace que una costura
no se note. Lo que no está en el mapa ni se oye a la primera.
```

**La profundidad manda sobre la cantidad.** Una ficha vale por cuánto explica el porqué de cada
decisión: por qué la frase se alarga justo ahí, por qué el bajo hace eso en la cadencia, por qué el
tema vuelve de esa manera. Describir lo que pasa es correcto; explicar por qué es mejor que la
alternativa obvia es lo que enseña a distinguir lo bueno de lo correcto, que es lo que el
compositor, el crítico y el juez necesitan aprender.

## Cómo se usa

- **F1, el andamio.** Busca en el índice una obra del mismo carácter y duración. Su ficha da el
  mapa (§2), el mapa de repetición (§4) y la colocación de la cima y la coda (§6–§7) que se copian
  al plan. No se copia ninguna nota.
- **F3–F6, la técnica.** Cuando una costura, un regreso o un final no salen, busca en
  [gramatica.md](gramatica.md) el patrón y lee las fichas que lo ejemplifican. Los trucos (§9)
  están escritos para reutilizarse como técnica.
- **F9, el juez.** La pregunta de discriminación (§11) de cada ficha es un caso de entrenamiento:
  la obra real y su versión estropeada, ¿cuál es mejor y por qué? Si el crítico no distingue la
  obra real de su variante, la rúbrica tiene un agujero.
- **La gramática** ([gramatica.md](gramatica.md)) recoge lo que se repite en muchas fichas. Crece
  con cada tanda de lecturas.

## Índice

Carácter: **R** rápido, **M** moderado, **L** lento. «Fragmento» si el corpus no tiene la obra
entera.

| Ficha | Obra | Carácter | Compases |
|---|---|---|---|
| [faure-sicilienne](faure-sicilienne.md) | Fauré, *Sicilienne* op. 78, violonchelo y piano | M (Andantino) | 86 |
| [faure-berceuse](faure-berceuse.md) | Fauré, *Berceuse* op. 16, violín y piano | M | 111 |
| [schubert-ungarische-melodie](schubert-ungarische-melodie.md) | Schubert, *Ungarische Melodie* D 817, piano | M | 103 (127 con la repetición) |
| [dvorak-op75-1](dvorak-op75-1.md) | Dvořák, Piezas románticas op. 75 n.º 1, violín y piano | M (Allegro moderato) | 80 |
| [dvorak-op75-2](dvorak-op75-2.md) | Dvořák, op. 75 n.º 2, Allegro maestoso | R | 77 (123 con repeticiones) |
| [dvorak-op75-3](dvorak-op75-3.md) | Dvořák, op. 75 n.º 3, Allegro appassionato | R | 47 (73 con repeticiones) |
| [dvorak-op75-4](dvorak-op75-4.md) | Dvořák, op. 75 n.º 4, Larghetto | L | 40 |
| [dvorak-op96-lento](dvorak-op96-lento.md) | Dvořák, Cuarteto op. 96, II. Lento | L | 97 |
| [dvorak-sinf9-largo](dvorak-sinf9-largo.md) | Dvořák, Sinfonía n.º 9, II. Largo, orquesta | L | 127 |
| [beethoven-kreutzer-presto](beethoven-kreutzer-presto.md) | Beethoven, Sonata «Kreutzer», III. Presto, violín y piano | R, fragmento (exposición) | 174 |
| [beethoven-op30-2-finale](beethoven-op30-2-finale.md) | Beethoven, Sonata op. 30 n.º 2, IV. Finale, violín y piano | R, fragmento (hasta la reexposición) | 165 |
| [beethoven-op69-scherzo](beethoven-op69-scherzo.md) | Beethoven, Sonata op. 69, II. Scherzo, violonchelo y piano | R, fragmento (sin coda) | 305 |
| [beethoven-op79-vivace](beethoven-op79-vivace.md) | Beethoven, Sonata op. 79, III. Vivace, piano | R | 133 |
| [beethoven-patetica-rondo](beethoven-patetica-rondo.md) | Beethoven, Sonata «Patética», III. Rondo, piano | R | 210 |
| [beethoven-op10-2-presto](beethoven-op10-2-presto.md) | Beethoven, Sonata op. 10 n.º 2, III. Presto, piano | R | 300 (con repeticiones) |
| [mozart-alla-turca](mozart-alla-turca.md) | Mozart, Sonata K. 331, Rondo alla turca, piano | R | 216 (con repeticiones) |
| [mendelssohn-scherzo-op16-2](mendelssohn-scherzo-op16-2.md) | Mendelssohn, op. 16 n.º 2, Scherzo, piano | R | 108 |
| [rieding-op35-allegro](rieding-op35-allegro.md) | Rieding, Concierto op. 35, III. Allegro moderato, violín y piano | R (obra de estudiante) | 92 |
| [bach-arioso-bwv156](bach-arioso-bwv156.md) | Bach, Arioso BWV 156, arr. Franko, violonchelo y piano | L | 20 |
| [bach-air-bwv1068](bach-air-bwv1068.md) | Bach, Suite BWV 1068, Air | L | 19 (sin repeticiones) |
| [bach-brandenburgo1-adagio](bach-brandenburgo1-adagio.md) | Bach, Brandeburgo n.º 1, II. Adagio | L | 39 |
| [handel-cara-sposa](handel-cara-sposa.md) | Händel, *Rinaldo*, «Cara sposa» | L, fragmento (sin el Allegro) | 81 |
| [vivaldi-rv356-largo](vivaldi-rv356-largo.md) | Vivaldi, op. 3 n.º 6 RV 356, II. Largo | L | 14 |
| [vivaldi-rv356-nachez](vivaldi-rv356-nachez.md) | El mismo Largo, arr. Nachéz, violín y piano (comparado con el original) | L | 14 |
| [vivaldi-invierno-largo](vivaldi-invierno-largo.md) | Vivaldi, *L'inverno*, II. Largo | L | 18 |
| [vivaldi-rv519-largo](vivaldi-rv519-largo.md) | Vivaldi, op. 3 n.º 5 RV 519, II. Largo | L | 12 |
| [vivaldi-rv549-largo](vivaldi-rv549-largo.md) | Vivaldi, op. 3 n.º 1 RV 549, II. Largo e spiccato | L | 43 |
| [vivaldi-rv578-larghetto](vivaldi-rv578-larghetto.md) | Vivaldi, op. 3 n.º 2 RV 578, III. Larghetto | L | 47 |
| [vivaldi-rv310-largo](vivaldi-rv310-largo.md) | Vivaldi, op. 3 n.º 3 RV 310, II. Largo | L | 32 |
| [vivaldi-primavera-largo](vivaldi-primavera-largo.md) | Vivaldi, *La primavera*, II. Largo | L | 39 |
| [vivaldi-verano-adagio](vivaldi-verano-adagio.md) | Vivaldi, *L'estate*, II. Adagio – Presto | L | 22 |

### Tanda 2: la forma breve y completa

42 fichas del corpus ampliado (`repertorio/corpus/<id>.ly`), leídas el 14-12-2026. Sus patrones, lo que
enseñan, las incidencias del corpus y sus 126 preguntas de discriminación están en
[gramatica-tanda2.md](gramatica-tanda2.md). Piano solo salvo que se diga otra cosa. Compases del texto,
con las repeticiones desplegadas cuando el corpus las despliega (la equivalencia, en §1 de cada ficha).

| Ficha | Obra | Carácter | Compases |
|---|---|---|---|
| [schumann-op15-1](schumann-op15-1.md) | Schumann, *Kinderszenen* n.º 1, «Von fremden Ländern und Menschen» | M, lírica | 22 (44 con las repeticiones) |
| [schumann-op15-7](schumann-op15-7.md) | Schumann, *Kinderszenen* n.º 7, «Träumerei» | L | 24 (32 con la repetición) |
| [schumann-op28-2](schumann-op28-2.md) | Schumann, Romanza op. 28 n.º 2 | L | 42 |
| [schumann-op68-11](schumann-op68-11.md) | Schumann, *Álbum para la juventud* n.º 11, «Sicilianisch» (comparada con Fauré) | M, danza | 78 |
| [schumann-op68-8](schumann-op68-8.md) | Schumann, op. 68 n.º 8, «Wilder Reiter» | R | 32 (24 en la edición) |
| [schumann-op68-12](schumann-op68-12.md) | Schumann, op. 68 n.º 12, «Knecht Ruprecht» | R, scherzo y trío | 112 (72 en la edición) |
| [chaikovski-op39-5](chaikovski-op39-5.md) | Chaikovski, *Álbum para la juventud* op. 39 n.º 5, Marcha de los soldados de madera | R, marcha | 48 |
| [chaikovski-op39-16](chaikovski-op39-16.md) | Chaikovski, op. 39 n.º 16, Vieja canción francesa | M, lírica | 32 |
| [chaikovski-op37-1](chaikovski-op37-1.md) | Chaikovski, *Las estaciones*, Enero: Junto al fuego | L | 103 |
| [chopin-op28-4](chopin-op28-4.md) | Chopin, Preludio op. 28 n.º 4 | L | 25 |
| [chopin-op28-7](chopin-op28-7.md) | Chopin, Preludio op. 28 n.º 7 | M, mazurca | 16 |
| [chopin-op28-20](chopin-op28-20.md) | Chopin, Preludio op. 28 n.º 20 | L | 13 |
| [chopin-op9-2](chopin-op9-2.md) | Chopin, Nocturno op. 9 n.º 2 | L | 33 (34 en la edición) |
| [chopin-op64-1](chopin-op64-1.md) | Chopin, Vals op. 64 n.º 1 | R, vals | 140 (125 en la edición) |
| [chopin-op69-2](chopin-op69-2.md) | Chopin, Vals op. 69 n.º 2 | M, vals | 145 (sin desplegar la 2.ª parte) |
| [chopin-op33-1](chopin-op33-1.md) | Chopin, Mazurca op. 33 n.º 1 | M, mazurca | 48 |
| [brahms-op39-15](brahms-op39-15.md) | Brahms, Vals op. 39 n.º 15 | M, vals | 44 |
| [grieg-op12-7](grieg-op12-7.md) | Grieg, Piezas líricas op. 12 n.º 7, «Albumblad» | M, lírica | 64 |
| [grieg-op46-4](grieg-op46-4.md) | Grieg, *Peer Gynt*, «En la gruta del rey de la montaña» (piano) | R, marcha en crescendo | 88 |
| [grieg-op54-3](grieg-op54-3.md) | Grieg, Piezas líricas op. 54 n.º 3, «Troldtog» | R, scherzo y trío | 194 |
| [mendelssohn-op19-6](mendelssohn-op19-6.md) | Mendelssohn, Canciones sin palabras op. 19 n.º 6, *Venetianisches Gondellied* | L, barcarola | 46 |
| [mendelssohn-op53-5](mendelssohn-op53-5.md) | Mendelssohn, op. 53 n.º 5, *Volkslied* | R | 83 |
| [mendelssohn-op102-3](mendelssohn-op102-3.md) | Mendelssohn, op. 102 n.º 3 | R, ligero | 95 (65 en la edición) |
| [schubert-d780-3](schubert-d780-3.md) | Schubert, Momento musical D 780 n.º 3 | M, danza | 78 |
| [schubert-d899-2](schubert-d899-2.md) | Schubert, Impromptu D 899 n.º 2 | R, brillante | 283 |
| [schubert-d935-2](schubert-d935-2.md) | Schubert, Impromptu D 935 n.º 2 | M, minueto y trío | 148 (238 con las repeticiones) |
| [beethoven-woo59](beethoven-woo59.md) | Beethoven, Bagatela WoO 59, «Para Elisa» | M, rondó | 124 (105 en la edición) |
| [beethoven-op49-1-2](beethoven-op49-1-2.md) | Beethoven, Sonata op. 49 n.º 1, II. Rondo | R, rondó | 164 |
| [beethoven-op79-andante](beethoven-op79-andante.md) | Beethoven, Sonata op. 79, II. Andante | L | 34 |
| [beethoven-op49-2-2](beethoven-op49-2-2.md) | Beethoven, Sonata op. 49 n.º 2, II. Tempo di Menuetto | M, rondó-minueto | 120 |
| [beethoven-op2-1-3](beethoven-op2-1-3.md) | Beethoven, Sonata op. 2 n.º 1, III. Menuetto | M, minueto y trío, sin el *da capo* | 146 |
| [mozart-k331-menuetto](mozart-k331-menuetto.md) | Mozart, Sonata K. 331, II. Menuetto | M, minueto y trío, sin el *da capo* | 200 |
| [mozart-k545-3](mozart-k545-3.md) | Mozart, Sonata K. 545, III. Rondo | M, rondó | 81 |
| [mozart-k379-adagio](mozart-k379-adagio.md) | Mozart, Sonata K. 379, I. Adagio, violín y piano | L, introducción que acaba en V | 82 |
| [haydn-hobxvi27-2](haydn-hobxvi27-2.md) | Haydn, Sonata Hob. XVI:27, II. Menuetto | M, minueto y trío, sin el *da capo* | 132 |
| [haydn-hobxvi27-3](haydn-hobxvi27-3.md) | Haydn, Sonata Hob. XVI:27, III. Presto | R, variaciones | 224 |
| [haydn-op76-3-3](haydn-op76-3-3.md) | Haydn, Cuarteto op. 76 n.º 3, III. Menuetto | R, minueto y trío, sin el *da capo* | 200 |
| [mozart-k421-3](mozart-k421-3.md) | Mozart, Cuarteto K. 421, III. Menuetto | M, minueto y trío, sin el *da capo* | 126 |
| [bach-bwv1006-gavota](bach-bwv1006-gavota.md) | Bach, Partita BWV 1006, Gavotte en rondeau, violín solo | M, rondeau | 110 (108 tocados) |
| [bach-bwv1007-4](bach-bwv1007-4.md) | Bach, Suite BWV 1007, Sarabande, violonchelo solo | L, zarabanda | 16 (32 con las repeticiones) |
| [handel-hwv370-4](handel-hwv370-4.md) | Händel, Sonata HWV 370, IV. Allegro, violín y bajo realizado | R, giga | 52 (104 con las repeticiones) |
| [bach-bwv1017-1](bach-bwv1017-1.md) | Bach, Sonata BWV 1017, I. Largo, violín y clave (comparada con Fauré y Schumann) | L, siciliana | 52 |

## Incidencias del corpus encontradas al leer (tanda 1)

Ninguna se ha corregido en `repertorio/`; se anotan para revisarlas.

- `corpus.toml` clasifica op. 75 n.º 1–3 como «lento»; n.º 3 es un *Allegro appassionato* y n.º 2,
  un *Allegro maestoso*.
- `corpus.toml` dice que RV 519 empieza en fa♯ menor; en las notas se lee la mayor desde el c. 1.
- Op. 75 n.º 1: la mano izquierda no despliega la segunda repetición (el texto se desalinea desde
  c. 53) y las dinámicas del piano tampoco; el *Poco meno mosso* cae en c. 41 y corresponde a c. 76.
- Op. 75 n.º 2, Air, Arioso, RV 578 y la *Ungarische Melodie*: las repeticiones no se despliegan.
  Mozart: la repetición de B′ con casillas suena con las dos casillas seguidas (c. 184–185).
- Kreutzer: en c. 66 el violín tiene re♮6 sobre si mayor; el piano, al repetirlo (c. 82), re♯6.
  Los c. 127–147 (Adagio en el original) se tocan al tempo del Presto.
- Op. 79: el c. 58 cierra en si4 en lugar de re5, quizá errata de la edición.
- RV 578, c. 41: el bajo baja a la1, por debajo del do2 del violonchelo.
- `partitura_texto.py` omite las apoyaturas (Schubert) y une las voces de un pentagrama.
