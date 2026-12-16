# Grupo: compositores de bandas sonoras

> Biblioteca de ADN, grupo «cine». Un fichero por compositor (`cine-<apellido>.md`) con la misma plantilla de 12 apartados. Este documento recoge lo común: las convenciones, una tabla comparativa, las técnicas del oficio, lo que sirve para la música de concierto breve para cuerda y piano, y unos diferenciadores rápidos.
> Es conocimiento para más adelante: hoy no lo aplica ninguna fase de la skill.
> Toda esta música está protegida. Se describen procedimientos, no se transcriben temas. Cada fichero tiene un apartado 9 («Firmas que NO hay que copiar»).

## 1. Ficheros

Por orden de prioridad del encargo:

| Fichero | Compositor |
|---|---|
| `cine-williams.md` | John Williams |
| `cine-morricone.md` | Ennio Morricone |
| `cine-barry.md` | John Barry |
| `cine-zimmer.md` | Hans Zimmer |
| `cine-herrmann.md` | Bernard Herrmann |
| `cine-rota.md` | Nino Rota |
| `cine-goldsmith.md` | Jerry Goldsmith |
| `cine-horner.md` | James Horner |
| `cine-shore.md` | Howard Shore |
| `cine-newman.md` | Thomas Newman |
| `cine-desplat.md` | Alexandre Desplat |
| `cine-hisaishi.md` | Joe Hisaishi |
| `cine-korngold.md` | Erich Wolfgang Korngold |
| `cine-steiner.md` | Max Steiner |
| `cine-rozsa.md` | Miklós Rózsa |
| `cine-mancini.md` | Henry Mancini |
| `cine-elfman.md` | Danny Elfman |
| `cine-yared.md` | Gabriel Yared |
| `cine-portman.md` | Rachel Portman |
| `cine-iglesias.md` | Alberto Iglesias |
| `cine-johannsson.md` | Jóhann Jóhannsson |
| `cine-richter.md` | Max Richter |
| `cine-goransson.md` | Ludwig Göransson |
| `cine-gudnadottir.md` | Hildur Guðnadóttir |

## 2. Convenciones de cifrado y transformaciones

- **Cifrado**: el ASCII de `armonia.md` §8, interpretado por `herramientas/cifrados.py`. Ejemplos: `I`, `iv`, `V65`, `V7/IV`, `bVI`, `bvi` (tríada **menor** sobre ♭6̂), `#iv`, `ii/o7`, `N6`, `Al6`, `Cad64`.
- **Colores fuera de la gramática**: `i(M7)` (menor con 7.ª mayor), `I(add9)`, `IV(M7)`, `V7sus4` o `V7(sus4)`, `I+` (aumentado; este sí está en la gramática). En `plan.toml` se escribe el acorde base (`i`, `I`, `IV`, `V7`) y el color en el comentario, porque el validador no reconoce esas extensiones.
- **`X/I`** = acorde X sobre pedal de tónica. Es notación descriptiva; en `plan.toml`, `X` y la nota «sobre pedal».
- **Transformaciones neorriemannianas** (sobre tríadas; P, L, R son involuciones, y las compuestas se leen de izquierda a derecha):

| Transformación | Qué hace | Desde Do mayor | En cifrado (desde mayor) | Desde menor (do menor) | Asociación en el cine (Lehman, Murphy, Cohn) |
|---|---|---|---|---|---|
| **P** (paralela) | cambia la 3.ª | Do → do | `I → i` | do → Do | Luz/sombra súbita, «la misma escena, otro ánimo» |
| **R** (relativa) | 5.ª ↔ 6.ª | Do → la | `I → vi` | do → Mi♭ | Suave, diatónica |
| **L** (sensible) | fundamental ↔ sensible | Do → mi | `I → iii` | do → La♭ | Suave; en menor da `i → bVI` |
| **PL** | | Do → La♭ | `I → bVI` | | Asombro cálido, «apertura» (Williams, Horner) |
| **LP** | | Do → Mi | `I → III` | do → la♭ (`i → bvi`) | En mayor, brillo. En menor, la progresión Tarnhelm: el mal y lo mágico (Williams, Shore) |
| **PR** | | Do → Mi♭ | `I → bIII` | | Heroico, épico |
| **RP** | | Do → La | `I → VI` | | Elevación luminosa |
| **PLP** (polo hexatónico) | | Do → la♭ | `I → bvi` | | Lo siniestro, lo uncanny (Cohn; Herrmann) |
| **S** (slide) | conserva la 3.ª | Do → do♯ | `I → #i` | | Extrañamiento |
| **Tritono mayor** | | Do → Fa♯ | `I → #IV` | | Lo alienígena, la ciencia ficción (Murphy, 2006) |
| **F** (*far fifth*, Lehman) | | Do → sol | `I → v` | do → Fa (`i → IV`, la «quinta fantástica») | Aventura, asombro oceánico; la entrada en la fantasía (Patrick, 2023) |

- **Ciclo hexatónico** (P y L alternando): `I | i | bVI | bvi | III | iii | I`. Cada paso mueve una sola voz por semitono; es un giro sin salida (Herrmann).
- **Regla del proyecto** (`armonia.md` §4): un recurso fuerte (mediante, polo hexatónico, tritono) se usa 1–3 veces, en un lugar importante, sobre un fondo diatónico.

## 3. Tabla comparativa

| Compositor | Melodía | Armonía dominante | Ritmo / ostinato | Textura / timbre | Firma dramática | Útil para cuerda + piano |
|---|---|---|---|---|---|---|
| **Williams** | Salto amplio ascendente + bajada por grado; leitmotivs | Diatónica + mediantes (`I–bVI`, `I–III`), lidio, `bVI–bVII–I` | Marcha, ostinato de acción | Metales sobre cuerda en movimiento | El tema completo se retrasa hasta la revelación | Alta (tema y mediantes) |
| **Morricone** | Notas largas, micro-células | Casi inmóvil, modal, andaluza | Galope, pulso ritual | Timbre-objeto + acumulación de capas | El tiempo dilatado; crecer por repetición | Media-alta (acumulación por registro) |
| **Barry** | Lenta, en octavas, notas largas | 7.as mayores, `i(M7)`, línea cromática | Lento; ostinato de un acorde | Cuerda en octavas + metal grave | Una emoción sostenida durante toda la secuencia | Muy alta |
| **Zimmer** | Motivo de 2–4 notas | Bucle eólico en estado fundamental | Ostinato de semicorcheas 3+3+2 | Capas híbridas, registros extremos | La saturación por capas | Media (el ostinato funciona, la masa no) |
| **Herrmann** | Células, sin tema largo | `i(M7)`, ciclos de 3.as, hexatónico | Ostinato giratorio | Paleta cerrada (solo cuerda) | Psicología; tensión sin cadencia | Muy alta (*Psicosis* es solo cuerda) |
| **Rota** | Canción de vals o marcha | Clásica + cromatismo de cabaret | Vals, marcha, tarantela | Banda de pueblo, circo | La fiesta triste | Muy alta |
| **Goldsmith** | Temas de 4.as, motivos en contrapunto | Cuartal, bitonal, lidio | Métricas aditivas (7/8) | Bloques, técnicas extendidas | Economía, precisión | Alta (ostinatos irregulares al piano) |
| **Horner** | Pentatónica celta; motivo de peligro | Modal lenta | 3/4, 6/8; acción con yunque | Solista étnico + cuerda + coro | Lirismo de belleza y tristeza | Media-alta |
| **Shore** | Leitmotiv por cultura | Modal (bien) frente a cromática (mal) | 5/4 mecánico; danza | Leitmotiv tímbrico, coro | Fragmentos que se completan al final | Alta (el sistema de temas) |
| **T. Newman** | Antimelodía, patrón | Suspendida, sin V | Ostinatos desfasados (5 contra 4) | Capas finas, percusión afinada | Contención; *crescendo* de redención | Alta (piano) |
| **Desplat** | Célula de 3–4 notas | Francesa, *planing*, 7.as y 9.as | Relojería en 6/8 | Cámara: arpa, flauta, celesta | La melancolía en movimiento | Muy alta |
| **Hisaishi** | Pentatónica de canción | `IV–V7–iii7–vi`, 7.as | Pulso minimalista, vals | Piano → orquesta | El asombro infantil y la nostalgia | Muy alta |
| **Korngold** | Saltos de 7.ª y octava, cromática | Straussiana, 9.as, voces interiores | Fanfarria, *rubato* | Ópera orquestal | Ópera sin canto; transformación temática | Muy alta (su Concierto para violín) |
| **Steiner** | Canción y leitmotiv | Romántica, disminuidas | El de la imagen | Orquesta de estudio | Sincronía total | Media (como gesto) |
| **Rózsa** | Modal húngara, lombarda | Modos, 5.as paralelas, `bII` | Danza húngara, marcha | Bloques modales, theremin | El *noir* psicológico, la épica | Alta |
| **Mancini** | Canción AABA, notas-guía | ii–V, 7.as y 9.as | *Riff* de bajo, *swing*, vals | Flautas, vibráfono | La canción como tema | Alta |
| **Elfman** | En menor, vals o marcha | Mediantes menores, aumentadas | Arpegios rápidos 6/8 | Coro, celesta | La ironía tierna, lo grotesco | Alta |
| **Yared** | Larga, vocal, imitable | Retardos encadenados | *Rubato*, danzas antiguas | Cámara con contrapunto | Memoria, interioridad | Muy alta |
| **Portman** | Canción con apoyaturas | Diatónica pastoral | Arpegio de piano | Cuerda transparente y madera | Calidez, humor tierno | Muy alta |
| **Iglesias** | Pocas notas, sin cierre | Ambigua, frigia, pedal | Habanera, bolero, ostinato | Contrapunto de cuerda | El suspenso emocional | Muy alta |
| **Jóhannsson** | Casi nula; arpegio o coral | Tríadas modales lentas, drone | Pulso grave | Drones, cinta, voces | El tiempo físico | Media (el drone en el piano) |
| **Richter** | Notas largas que entran por capas | Bucle con bajo descendente | Lento, notas repetidas | Cuerda + piano | Una sola curva de *crescendo* | Alta (como sección) |
| **Göransson** | Motivo prosódico | Modal en bloques | Arpegio que acelera | Instrumento-concepto + producción | Del solo al tutti | Media-alta |
| **Guðnadóttir** | Semitonos en notas larguísimas | Estática, oscura, *clusters* | Casi sin pulso | Violonchelo amplificado | La interioridad; masa que crece | Muy alta (violonchelo + piano) |

## 4. Técnicas comunes del cine

| Técnica | Qué es | Quién la representa | Cómo se mide o reconoce |
|---|---|---|---|
| **Leitmotiv** | Un tema o motivo asociado a un personaje, lugar o idea, que vuelve transformado (modo, ritmo, instrumento, armonía, fragmento) | Steiner, Korngold, Williams (55 en *Star Wars*), Shore (50–90) | `mel_reuso_motivo` alto |
| **Leitmotiv tímbrico** | El instrumento *es* la idea | Morricone, Shore, Göransson | El cambio de timbre marca la aparición |
| **Mickey-mousing** | La música imita cada movimiento visual | Steiner (años 30–40) | Hoy se considera excesivo; en concierto, solo como gesto puntual |
| **Hit point** (punto de sincronía) | Un acento musical que coincide con un corte o un gesto | Todos; Williams con medida | En concierto: el acento en el cambio de sección |
| **Ostinato** | Figura repetida que impulsa o inmoviliza | Herrmann (célula), Zimmer (semicorcheas), Goldsmith (7/8), Desplat (relojería), Newman (desfase) | `tex_ostinato` alto |
| **Mediante cromática / pantriadismo** | Tríadas consonantes encadenadas sin función, por 3.as | Williams, Horner, Shore, Elfman; estudiado por Lehman | `arm_tercera` alto con `arm_quinta_desc` bajo |
| **Progresión Tarnhelm** (`i → bvi`) | Tríadas menores a 3.ª mayor | El mal en Williams y Shore (Lehman) | |
| **Polo hexatónico y tritono mayor** | Lo siniestro y lo alienígena | Herrmann; la ciencia ficción (Murphy) | |
| **Pedal** | Nota tenida (tónica, dominante, drone) con armonía cambiante encima | Todos; extremo en Jóhannsson, Guðnadóttir, Newman | `bajo_repetida` alto, `arm_en_tonica` alto |
| **Bucle armónico** | 2–8 acordes repetidos sin cadencia | Zimmer, Richter, Morricone | `arm_cadencias_8` bajo, `mel_repeticion` alto |
| **Acumulación por capas** | El mismo material, con una capa más en cada vuelta | Morricone, Zimmer, Richter, Göransson | `exp_reguladores_8` largos |
| **Clímax de cuerda en unísono u octavas** | La melodía en violines (y trompas) en octavas, *ff*, ensanchada | Williams, Barry, Horner, Korngold | Equivale al «clímax textural» de `enganche.md` §4 |
| **Cadencia de Hollywood** | `bVI – bVII – I` (también `IV – bVII – I`, `iv – I`) | Williams, Horner, Zimmer | Lehman, «Hollywood Cadences» |
| **Modulación de apoteosis** | La repetición del tema sube un tono, un semitono o una 3.ª menor | Williams, Barry, Hisaishi | `arm_tonalidades` |
| **Temp track** | Música provisional que el director monta antes de la partitura; condiciona el resultado | Yared lo critica | Advertencia: no componer «a la manera de» un temp |
| **Música antes del rodaje** | La música guía la puesta en escena | Morricone con Leone, Guðnadóttir en *Joker*, Zimmer con suites | Forma musical propia, más «de concierto» |
| **Retrasar el tema** | Fragmentos primero, el tema completo en el momento clave | Williams, Shore | Encaja con `enganche.md` §3 («anticipación») |
| **El acorde menor con 7.ª mayor** | `i(M7)`: misterio, peligro, vértigo | Herrmann, Barry, Iglesias | |

## 5. Qué sirve para música de concierto breve (cuerda + piano)

Ordenado por utilidad para el proyecto (obras de 2–5 minutos, violín o violonchelo + piano, romántico por defecto):

1. **El dúo «tema en octavas + piano en acordes largos»** (Barry, Korngold, Williams). Es la reducción más natural del clímax de cuerda del cine. En el clímax, el violín y el violonchelo en octavas; el piano en acordes de las dos manos. Es un «clímax textural» (`enganche.md` §4) distinto del registral agudo, que el oyente ya notó repetido en H6.
2. **La mediante cromática con nota común** como sorpresa única (`I → bVI` o `I → III` en la entrada de B o en el clímax; `iv–I` en la coda). Es pantriadismo dosificado: encaja con `armonia.md` §4 (1–3 recursos fuertes).
3. **La célula y el ostinato del piano** (Herrmann, Desplat, Newman, Goldsmith). Dan al acompañamiento una identidad propia, más allá del arpegio de Alberti, y resuelven el «acompañamiento genérico». Útil en las secciones B o en los scherzos.
4. **El sistema de 2–3 leitmotivs con identidad completa** (Shore): modo + intervalo-semilla + ritmo + registro + instrumento. Fuerza el contraste real entre secciones (`enganche.md` §2.6) y la reaparición transformada (§2.2).
5. **Retrasar el tema completo**: fragmentos en A y B, y el tema entero en el clímax o la coda. Es anticipación (`enganche.md` §1). Úsese con cuidado, porque el principio 1 de `enganche.md` exige que el motivo se capte al principio: presentar la **cabecera** clara y reservar la **frase completa**.
6. **La acumulación por capas** (Morricone, Richter) para una sección de *crescendo*. En dúo, por registro (octava arriba), por densidad del piano (nota → octava → acorde → trémolo) y por doble cuerda. Limitar a 3–4 vueltas y cambiar una capa en cada una, como pide `enganche.md` §6 (corregido el 14-12-2026; antes citaba una regla de «literal < 20 %» que ya no existe: ver `obra-completa.md` §4).
7. **El violonchelo como voz interior** (Guðnadóttir, Barry): notas larguísimas, semitonos, el registro que sube a lo largo de la obra. Es un tipo de clímax «grave y oscuro» o de masa (`enganche.md` §4).
8. **Los géneros de danza con doble emoción** (Rota, Iglesias, Elfman): vals o marcha alegre con melodía en menor. El contraste está entre las capas, no entre las secciones.
9. **Paleta cerrada por sección** (Herrmann): prohibirse un registro o una técnica en una sección (sordina, piano solo en el grave) y liberarla en el clímax. Es fácil de escribir en el plan de textura (F6).
10. **La cadencia de Hollywood** (`bVI–bVII–I`) y el iv prestado al final. Úsese **una vez**, en el final: repetida suena a cine.

**Lo que NO traslada bien**: la masa sonora (Zimmer, Jóhannsson), la sincronía con imagen (Steiner), los timbres-objeto (silbido, theremin, tambor parlante), la forma de una sola curva sin contraste (Richter) y el bucle eólico de 4 acordes durante toda la obra, que choca con la exigencia de contraste y de cadencias del estilo romántico de la skill.

## 6. Diferenciadores rápidos

Si oyes… piensa en…

- Salto de 5.ª u octava ascendente en metales, cuerdas corriendo debajo y `I–bVI` → **Williams**.
- Un solo timbre raro (silbido, voz sin texto, armónica) que vuelve con más capas cada vez, sobre 2 acordes → **Morricone**.
- Cuerda lenta en octavas, metal grave tenido, una voz interior que baja cromáticamente sobre un acorde menor → **Barry**.
- Semicorcheas de cuerda con acentos 3+3+2 sobre `i–bVI–bIII–bVII`, que crecen sin cambiar el tempo → **Zimmer**.
- Una célula de 3–4 notas girando sin fin sobre `i(M7)`, con solo cuerda o un color de bloque → **Herrmann**.
- Vals o marcha de banda con trompeta o clarinete, alegre por fuera y triste por dentro → **Rota**.
- Ostinato de piano en 7/8, acordes de 4.as y un tema lírico de 4.as y 5.as abiertas → **Goldsmith**.
- Flauta irlandesa o gaita sobre cuerda modal, coro, y un motivo de cuatro notas amenazante → **Horner**.
- Cada pueblo con su modo y su instrumento (violín celta, Hardanger, trompa), coro en lengua inventada → **Shore**.
- Marimba o piano con notas sueltas en un patrón que no cuadra con el compás, sobre `I(add9)–IV(add9)` → **T. Newman**.
- Arpa, flauta y *pizzicato* en relojería de 6/8, 7.as paralelas, melancolía rápida → **Desplat**.
- Piano solo con una canción pentatónica sobre `IV–V7–iii7–vi`, y luego la orquesta → **Hisaishi**.
- Saltos de 7.ª en un tema de amor con voces interiores cromáticas y 9.as straussianas → **Korngold**.
- La música hace cada golpe y cada paso, con temas de canción → **Steiner**.
- Ritmo lombardo, modos con 2.ª aumentada, 5.as paralelas o theremin *noir* → **Rózsa**.
- Una canción AABA con 7.as y 9.as en flautas y vibráfono, o un *riff* de bajo de jazz → **Mancini**.
- Coro de niños, celesta, vals en menor con mediantes menores → **Elfman**.
- Un aria de cuerda en contrapunto con retardos encadenados, aire mediterráneo → **Yared**.
- Arpegio de piano, clarinete o flauta con apoyaturas, pastoral inglés → **Portman**.
- Cuerda grave y media entrelazada, sin cadencia, con un ritmo de bolero o de habanera de fondo → **Iglesias**.
- Un drone de minutos, tríadas modales lentísimas, cinta y voces → **Jóhannsson**.
- Un bajo que desciende en bucle, el violín que entra arriba por capas, piano sobrio → **Richter**.
- Un instrumento-concepto (tambor parlante, violín de vibrato extremo) fundido con producción → **Göransson**.
- Un violonchelo grave que avanza por semitonos sobre un acorde y la masa que crece por debajo → **Guðnadóttir**.

## Fuentes generales
- F. Lehman, *Hollywood Harmony: Musical Wonder and the Sound of Cinema*, Oxford UP, 2018: [reseña en Project MUSE](https://muse.jhu.edu/article/743082/pdf); [ficha de Tufts](https://as.tufts.edu/music/people/faculty/frank-lehman).
- F. Lehman, *Reading Tonality through Film: Transformational Hermeneutics and the Music of Hollywood* (tesis, Harvard, 2012): [DASH](https://dash.harvard.edu/handle/1/10288956).
- F. Lehman, «Hollywood Cadences: Music and the Structure of Cinematic Expectation», *Music Theory Online* 19/4, 2013.
- S. Murphy, «The Major Tritone Progression in Recent Hollywood Science Fiction Films», *Music Theory Online* 12/2, 2006.
- R. Cohn, «Uncanny Resemblances: Tonal Signification in the Freudian Age», *JAMS* 57/2, 2004 (el polo hexatónico). Ver también «PL Voice Leading and the Uncanny in Pop Music», *MTO*: [enlace](https://mtosmt.org/ojs/index.php/mto/article/view/139/101).
- M. Patrick, «The Fantasy Fifth», *Intégral* 36, 2023: [enlace](https://theory.esm.rochester.edu/integral/36-2023/patrick/).
- M. Bribitzer-Stull, sobre la progresión Tarnhelm y el leitmotiv: [PDF](https://core.ac.uk/download/213419468.pdf); *Understanding the Leitmotif*, Cambridge UP, 2015.
- Tufts Now, «Professor turns to the dark side» (Lehman y *Star Wars*): [enlace](https://now.tufts.edu/2018/01/12/professor-turns-dark-side).
- Hooktheory, «Cinematic chord progressions»: [enlace](https://www.hooktheory.com/blog/cinematic-chord-progressions/).
- C. Gorbman, *Unheard Melodies: Narrative Film Music*, Indiana UP, 1987; K. Kalinak, *Settling the Score*, University of Wisconsin Press, 1992.
- Wikipedia, «Mickey Mousing»: [enlace](https://en.wikipedia.org/wiki/Mickey_Mousing).
- Las fuentes particulares están al final de cada `cine-*.md`.
