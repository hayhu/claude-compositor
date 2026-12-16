# Guía de la biblioteca de ADN de compositores

> Una guía para leer sin saber música. Resume las 71 fichas de
> `.claude/skills/compositor/references/adn/` y tres notas de investigación
> (`docs/investigacion/utilidad-adn.md`, `melodias-que-enganchan.md` y `huella-del-metodo.md`).
> No añade nada que no esté en esas fuentes: los detalles y las referencias bibliográficas están en
> cada ficha. Los términos técnicos que aparecen se explican en el glosario (§5).

---

## 1. Qué es la biblioteca y cómo se usa

### Qué es

Es un archivo de «retratos de oficio». Hay una ficha por compositor que cuenta **qué lo hace
reconocible, cómo trabajaba y cómo escribir algo «a su manera» para violonchelo o violín y piano sin
copiarle**. No guarda partituras: guarda costumbres, como las de un escritor (frases largas o cortas,
palabras preferidas, cómo empieza y cómo acaba).

Son 71 ficheros:

- **43 fichas de música de concierto**, del Barroco al siglo XX (una de ellas reúne a Albinoni y a
  los dos hermanos Marcello);
- **24 fichas de cine** (`cine-*.md`), de Max Steiner a Hildur Guðnadóttir;
- **3 fichas de grupo** (`grupo-*.md`) que comparan a los compositores de una misma familia;
- un **índice** (`README.md`) con una frase por compositor.

Unas 100 000 palabras en total.

### Cómo se construyó

Es material de investigación del hito H8, «componer desde modelos reales». Cada ficha cierra con sus
**fuentes**:

- tratados y estudios de referencia: Gjerdingen sobre el estilo galante, Caplin sobre la forma
  clásica, Rosen, Ratner y Dreyfus sobre Bach;
- testimonios de la época: Forkel sobre Bach, Griesinger sobre Haydn, George Sand sobre Chopin;
- para el cine, artículos de musicología (Frank Lehman sobre la armonía de Hollywood), entrevistas y
  páginas web.

Cuando algo no tiene fuente, las fichas de cine lo dicen: «procede del conocimiento general del
repertorio; es orientativo».

En los autores del siglo XX y del cine, cuya música sigue protegida, las fichas **describen técnicas,
no temas**: no transcriben melodías.

### Qué apartados tiene cada ficha

Todas siguen la misma plantilla de 12 apartados, con pequeñas diferencias entre las de concierto y
las de cine:

| N.º | Fichas de concierto | Fichas de cine | Para qué sirve |
|---|---|---|---|
| 1 | Huella en 10 segundos | igual | Lo que delata al autor en cuanto empieza a sonar |
| 2 | Melodía | Melodía y tema | Cómo son sus melodías: si saltan o van paso a paso, su extensión, sus giros |
| 3 | Armonía | igual | Qué acordes usa y cómo los encadena |
| 4 | Ritmo y métrica | Ritmo, pulso y ostinato | Sus danzas, sus acentos, sus figuras repetidas |
| 5 | Textura y escritura instrumental | Textura y orquestación | Quién toca qué y cómo trasladarlo a cuerda y piano |
| 6 | Forma y proceso | Dramaturgia | Cómo empieza, cómo crece y cómo acaba una pieza |
| 7 | Método de trabajo | igual | Cómo componía: bajo primero o melodía primero, al piano o de cabeza, con bocetos… |
| 8 | Recetas aplicables | igual | Fórmulas concretas de 4 a 16 compases para usar en una obra del proyecto |
| 9 | Firmas que NO hay que copiar | igual | Las melodías y los gestos famosos que, copiados, serían plagio o caricatura |
| 10 | Obras para estudiar | Escuchas para estudiar | Repertorio de referencia |
| 11 | Medidas esperables | igual | Valores orientativos para medir la obra con la herramienta `perfil_estilo.py` |
| 12 | En qué se distingue de sus vecinos | Raíces clásicas | Cómo no confundirlo con otro parecido; en el cine, de qué clásicos bebe |

La primera línea de cada ficha, en cursiva bajo el título, resume al compositor en una frase.

### Cómo la usa el compositor (Claude) al componer «a la manera de»

Según el `README.md`, el flujo es este:

1. **Al recibir el encargo** («a la manera de X»), lee la ficha de X entera y la de su grupo.
   Apunta la *huella en 10 segundos*, el *procedimiento central* y el *método de trabajo*, porque el
   método decide cómo se compone. Por ejemplo, Bach se compone desde el bajo; Dvořák, inventando una
   melodía de aire popular y vistiéndola de armonías distintas cada vez.
2. **Al hacer el plan**, las *recetas* dan los encadenamientos de acordes y el reparto entre la cuerda
   y el piano. Las *medidas esperables* sirven de margen cuando no hay obras transcritas del autor
   con las que comparar.
3. **Para no hacer un pastiche**, consulta las *firmas que no hay que copiar* y *en qué se distingue
   de sus vecinos*. El fallo típico es el **«estilo medio» que no es nadie**: por eso hay que elegir
   **un** procedimiento central y pocos colores, no el catálogo entero.
4. **En la crítica**, los diferenciadores de las fichas de grupo comprueban que la obra se parece al
   compositor pedido y no a su vecino.

Lo aprendido en las pruebas añadió dos reglas:

- **ADN antes que modelo** (`utilidad-adn.md`). La primera Romanza en sol «a la manera de Dvořák» se
  construyó sobre el análisis de una sola obra. Las medidas salieron perfectas, pero los jueces a
  ciegas la detectaron en el 80 % de los casos: su esqueleto sonaba a cliché. Lo que suena a Dvořák
  auténtico es lo **común a muchas obras**, y eso es lo que recoge una ficha de ADN. Desde entonces
  el plan debe citar al menos 4 hábitos de la ficha, sacados de obras distintas, y del modelo solo
  se toma el procedimiento central.
- **La línea va primero** (`huella-del-metodo.md`). Se explica en el §4 de esta guía.

Las fichas de cine son, de momento, conocimiento de reserva. Según `grupo-cine.md`, «hoy no lo
aplica ninguna fase de la skill». Sirven para encargos de carácter («un tema de aventura», «un
ostinato que crece»).

---

## 2. Mapa de compositores

En cada fila, **«su huella»** resume la frase de la ficha y **«cómo reconocerlo al oír»** traduce su
apartado 1 a sensaciones. El agrupamiento sigue a las fichas de grupo, con dos ajustes: Fauré va con
los franceses del cambio de siglo (como en `grupo-romantico-sxx.md`) y Soler con los españoles.

### 2.1 Barroco (c. 1680–1750)

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Henry Purcell** (1659–1695) | Una melodía libre que canta sobre un bajo que se repite sin cesar, y que no termina a la vez que él. | Un bajo corto que vuelve en bucle; choques ásperos, «a la inglesa», entre una nota y su versión alterada; lamentos que bajan nota a nota. |
| **Arcangelo Corelli** (1653–1713) | Dos violines que se persiguen y se enganchan uno en otro sobre un bajo que camina. | Una tensión que pasa de una voz a otra y se resuelve en cadena; un bajo regular de corcheas; claridad total, nada sobra. |
| **Albinoni y los Marcello** (1671–1751; 1673–1747; 1686–1739) | Un solista que canta como un cantante de ópera sobre un bajo sencillo y regular. | Frases largas con notas largas pensadas para adornar; adagios en menor muy expresivos; menos «motor» que Vivaldi. |
| **Antonio Vivaldi** (1678–1741) | Energía de motor: una célula de 4 notas repetida escalón a escalón sobre un bajo que martillea. | Un bajo de notas repetidas; la misma figura subiendo o bajando 3 o 4 veces; ecos fuerte-suave; un solista brillante sobre un acompañamiento mínimo. |
| **Georg Philipp Telemann** (1681–1767) | El políglota: frases claras y regulares que mezclan el gusto italiano, el francés y el polaco. | Frases simétricas, textura ligera, ritmos con puntillo y danzas; humor y cambios súbitos de carácter. |
| **Jean-Philippe Rameau** (1683–1764) | Armonía de teórico con alma de teatro, vestida de adornos franceses y de danzas. | Casi cada nota larga lleva un adorno (trino, mordente); corcheas tocadas largo-corto; piezas con título que retratan algo (*La gallina*). |
| **Johann Sebastian Bach** (1685–1750) | Un bajo que siempre va a alguna parte y una melodía que contiene, ella sola, dos o tres voces. | Un movimiento continuo que no se detiene hasta la cadencia; un bajo que camina; voces que se imitan; tensiones encadenadas; finales de frase densos, con trino. |
| **Georg Friedrich Händel** (1685–1759) | Grandeza por contraste de bloques: una idea sencilla, un silencio y la respuesta de todo el conjunto. | Armonía firme y sencilla; silencios generales dramáticos; solo frente a todos; un «frenazo» de ritmo (hemiolia) en cada cadencia. |
| **Domenico Scarlatti** (1685–1757) | Sonatas breves y nerviosas en las que cada idea se dice dos veces. | Repeticiones inmediatas; acordes con notas «pegadas» que suenan a rasgueo de guitarra; notas repetidas, saltos y cruces de manos; giros súbitos al menor. |
| **Giovanni Battista Pergolesi** (1710–1736) | El patetismo napolitano: dos voces que se lamentan en terceras sobre un bajo que pulsa. | «Suspiros» de dos notas separados por silencios; tensiones que se pasan de una voz a otra; frases cortas y claras. |

### 2.2 Galante y Clasicismo (c. 1730–1827)

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Christoph Willibald Gluck** (1714–1787) | «Noble sencillez»: melodía sin adornos de lucimiento sobre una armonía clara. | Una melodía casi hablada, de notas largas; un acompañamiento que pinta la emoción (trémolos, notas repetidas); contrastes de bloques, no complejidad. |
| **Franz Joseph Haydn** (1732–1809) | Un motivo diminuto que lo engendra todo y un ingenio que juega con lo que el oyente espera. | El mismo motivo en casi cada compás; silencios inesperados, *forte* súbito, falsos finales; frases de 5 a 7 compases; aire de danza popular. |
| **Luigi Boccherini** (1743–1805) | El violonchelo que canta en la región del violín, con galantería suave y sabor madrileño. | Un violonchelo muy agudo; cada frase repetida en eco más suave; notas tenidas de fondo; efectos de guitarra y ritmos de danza. |
| **Wolfgang Amadeus Mozart** (1756–1791) | Melodía de ópera en el instrumento, sobre frases perfectamente equilibradas, con sombras cromáticas. | Un tema que pregunta fuerte y responde suave; frases de 4+4 compases con una sorpresa en el sitio exacto; nubes súbitas al menor en medio de la luz. |
| **Ludwig van Beethoven** (1770–1827) | Un motivo elemental llevado a presión hasta un objetivo. | Un motivo rítmico obsesivo; acentos que contradicen el compás; contrastes extremos de volumen y de registro; *crescendos* largos y finales (codas) enormes. |

### 2.3 Romanticismo (c. 1820–1910)

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Franz Schubert** (1797–1828) | Una canción larga y sencilla sobre un acompañamiento que no cambia y, de pronto, la misma frase en menor. | El piano repite el mismo dibujo durante mucho rato; un cambio de luz mayor-menor sobre la misma frase; saltos a tonos lejanos con una nota que se queda sonando, muy suave. |
| **Felix Mendelssohn** (1809–1847) | Claridad clásica con calor romántico: canción sin palabras o *scherzo* ligerísimo. | Melodía arriba, acompañamiento fluido y bajo independiente, tres planos nítidos; o bien notas cortas, rápidas y muy suaves, «de elfos». |
| **Fryderyk Chopin** (1810–1849) | Un canto de ópera italiana en la mano derecha, adornado con cascadas de notas. | Adornos rapidísimos que se salen del compás; un arpegio amplio con pedal; voces interiores que bajan por semitonos; tempo flexible (*rubato*); en las mazurcas, acento en el 2.º o el 3.er tiempo. |
| **Robert Schumann** (1810–1856) | Una figura rítmica obsesiva que contradice el compás, con la melodía escondida dentro. | Síncopas persistentes; la melodía en una voz interior, envuelta en arpegios; piezas que empiezan «a mitad de camino» y acaban sin cerrar; lo impetuoso y lo soñador alternándose. |
| **Franz Liszt** (1811–1886) | Un tema que se transforma (lírico, heroico, diabólico) en una forma libre y continua. | El mismo tema con caracteres opuestos; pasajes declamados sin compás y cadenzas virtuosas; un piano que suena a orquesta; acordes inestables. |
| **César Franck** (1822–1890) | Modulación continua por deslizamiento, con textura de órgano. | La tonalidad cambia cada pocos compases sin que se note el salto; acordes llenos y ligados; un tema que vuelve en todos los movimientos; un coral final luminoso. |
| **Johannes Brahms** (1833–1897) | Una melodía amplia doblada en terceras o sextas, un bajo que le da réplica y un compás que se tambalea. | Sonido denso y cálido en el registro medio; la sensación de que el compás cambia (2 contra 3); un bajo con vida propia; a menudo empieza «fuera de casa». |
| **Camille Saint-Saëns** (1835–1921) | Claridad, elegancia y oficio francés. | Frases regulares con finales nítidos; piano brillante y ligero; algún toque exótico puntual (habanera, escalas orientales). |
| **Piotr Ilich Chaikovski** (1840–1893) | Una melodía que se eleva en oleadas y cae en escalas cargadas de suspiros. | Una frase repetida cada vez más alta y más fuerte hasta el clímax; escalas descendentes con apoyaturas; valses; contrastes de luz y sombra muy marcados. |
| **Edward Elgar** (1857–1934) | Una melodía ancha, *nobilmente*, de saltos amplios que caen y se recuperan. | Saltos grandes seguidos de pasos cortos; figuras que bajan escalón a escalón; mayor que se tiñe de menor; melancolía contenida. |
| **Serguéi Rajmáninov** (1873–1943) | Una melodía larga que gira alrededor de una nota, sobre un piano espeso, hasta un único clímax. | Una melodía que da vueltas como un canto litúrgico; voces interiores que «se derriten» hacia abajo; sonido de campanas; un solo gran punto culminante; final con golpe seco. |

### 2.4 Nacionalistas y españoles

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Padre Antonio Soler** (1729–1783) | El heredero ibérico de Scarlatti: sonatas más largas y galantes, con viajes rápidos a tonos lejanos. | Figuras repetidas de teclado; cambios súbitos de tonalidad; ritmos de fandango, seguidilla o jota; trinos largos. |
| **Antonín Dvořák** (1841–1904) | Una melodía cerrada de aire popular, repetida y recoloreada con armonías nuevas sobre una nota tenida. | Una canción cuadrada, a menudo de 5 notas (pentatónica); el acorde cambia bajo una nota que se mantiene; lamento lento que salta a danza rápida; ritmo de «chasquido» (lombardo); terceras y sextas cálidas. |
| **Edvard Grieg** (1843–1907) | Una frase corta de aire noruego repetida en eco sobre un bordón. | Frases de 2 compases con su eco; un bordón grave de quinta vacía, como de gaita o de violín popular; una voz interior que baja por semitonos; una nota «elevada» con sabor de folclore. |
| **Jean Sibelius** (1865–1957) | Fragmentos que se van uniendo hasta formar el tema completo al final. | Ostinatos y notas tenidas larguísimos; una nota larga que acaba en un giro rápido; un mismo acorde durante muchos compases; aire antiguo, «rúnico». |
| **Isaac Albéniz** (1860–1909) | El piano convertido en guitarra. | Acordes rasgueados con notas de adorno; punteado seco sobre un bajo de danza andaluza; una copla adornada en modo frigio en el registro medio. |
| **Enrique Granados** (1867–1916) | Romanticismo de salón, a lo Schumann y Chopin, vestido de majismo madrileño. | Melodías nostálgicas muy adornadas; ritmos de jota y tonadilla; voces interiores que cantan; pasajes de aire improvisado. |
| **Manuel de Falla** (1876–1946) | El cante jondo destilado. | Una melodía de pocas notas que insiste en una sola, con adornos; modo frigio; acordes que nacen de la guitarra; ritmo implacable y piezas muy concisas. |

### 2.5 Francia en el cambio de siglo y siglo XX

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Gabriel Fauré** (1845–1924) | Una línea larga y tranquila que flota sobre un arpegio continuo mientras la armonía resbala y vuelve. | Un arpegio que nunca se para; la armonía se va a un sitio lejano y a los dos compases ha vuelto; un sabor «antiguo» y nuevo a la vez; volumen contenido. |
| **Claude Debussy** (1862–1918) | La armonía deja de ir a alguna parte. | Acordes que se deslizan en bloque; escalas de las teclas negras o de tonos enteros; notas de fondo que no cambian; la sonoridad es el tema; mucho *pp*. |
| **Erik Satie** (1866–1925) | Austeridad y repetición. | Dos acordes que se alternan sin resolver; un tempo lento que no cambia; el mismo volumen toda la pieza; bloques repetidos sin transición. |
| **Maurice Ravel** (1875–1937) | Precisión de relojero. | Acordes con una nota «extraña» que no se resuelve; danzas antiguas (minueto, pavana) y españolas; un ostinato que se mantiene mientras todo cambia; escritura exacta y virtuosa. |
| **Béla Bartók** (1881–1945) | Modos campesinos, ritmos cojos de danza, simetrías y un piano percutido, o la «música nocturna». | Compases desiguales (2+2+3); acordes de notas pegadas golpeados; o, al contrario, trinos, susurros y ruidos de la noche en *pp*. |
| **Serguéi Prokófiev** (1891–1953) | Una melodía clara que de pronto «se equivoca» por un semitono y vuelve como si nada. | Una «nota equivocada» que se corrige al compás siguiente; motor rítmico de *toccata*; gavotas y minuetos con armonía moderna; lirismo casi infantil. |
| **Dmitri Shostakóvich** (1906–1975) | Una línea larga y desnuda en un modo oscurecido que se rompe en marcha o vals grotesco. | Un instrumento solo durante mucho rato, muy suave; marchas implacables; un vals «torcido»; ironía y lamento en el mismo material. |
| **Samuel Barber** (1910–1981) | Una línea vocal larguísima en arco que crece despacio hasta un clímax agudo y se apaga. | Una melodía que sube paso a paso; acordes con notas añadidas; un clímax muy preparado, un silencio y una vuelta tranquila; sin ironía. |
| **Astor Piazzolla** (1921–1992) | Tango nuevo: el ritmo 3-3-2, un bajo de lamento, fugas de herencia barroca y armonías de jazz. | Acentos del tango (3+3+2); un bajo que baja por semitonos; efectos percusivos de la cuerda (golpes, rascados, latigazos); una melodía melancólica que se arrastra. |
| **Arvo Pärt** (n. 1935) | Dos voces que se mueven por una regla. | Una voz que da pasos cortos alrededor de una nota y otra que solo toca las notas de un acorde fijo; mucho silencio; lentitud; resonancia de campana. |

### 2.6 Cine

El agrupamiento en subfamilias es de esta guía, para orientarse; las fichas no lo hacen.

**El Hollywood clásico**

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Max Steiner** (1888–1971) | El padre del acompañamiento sinfónico: un tema para cada personaje y la música pegada a cada gesto. | La música «hace» cada paso, caída o puñetazo; temas de canción romántica; citas de himnos y canciones populares. |
| **Erich Wolfgang Korngold** (1897–1957) | El romanticismo vienés llevado a Hollywood: cada película, una «ópera sin canto». | Temas de amor de saltos enormes; fanfarrias brillantes; armonía rica, con mucho cromatismo interior. |
| **Miklós Rózsa** (1907–1995) | Modos húngaros al servicio de dos mundos: el cine negro y la épica antigua. | Ritmos angulosos (lombardo); cuerda nerviosa y grave con disonancia oscura; o quintas paralelas, coros y marchas romanas; a veces el theremín. |
| **Bernard Herrmann** (1911–1975) | Células de 2 a 4 notas repetidas obsesivamente sobre acordes ambiguos: la música como estado mental. | Figuras que giran sobre sí mismas; el acorde menor con 7.ª mayor; una paleta cerrada (solo cuerda en *Psicosis*); registros y volúmenes extremos; sin tema largo. |

**Canción, banda y jazz**

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Nino Rota** (1911–1979) | Valses y marchas de banda de pueblo o de circo con una melancolía dulce debajo. | La fiesta y la tristeza en la misma frase; trompeta, trombón con *glissando*, acordeón; la misma frase en mayor y luego en menor. |
| **Henry Mancini** (1924–1994) | Jazz y canción americana en la orquesta de cine. | Canciones de 32 compases con notas largas que caen en las notas «de color» del acorde; flautas, vibráfono y piano; un bajo de jazz en las persecuciones; humor «de puntillas». |
| **Ennio Morricone** (1928–2020) | Una idea mínima y un timbre insólito repetidos y acumulados hasta un clímax coral. | Un silbido, una armónica o una voz sin palabras como identidad; armonía casi inmóvil; el mismo tema 3 a 5 veces, cada vez con una capa más; ruidos convertidos en música. |
| **John Barry** (1933–2011) | Cuerdas que cantan muy despacio en octavas y metales graves: melancolía elegante y peligro sofisticado. | Cuerda lenta en octavas; el acorde menor con 7.ª mayor; una voz interior que baja por semitonos sobre un acorde fijo; muy pocas notas. |

**El gran sinfonismo moderno**

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Jerry Goldsmith** (1929–2004) | Ostinatos en compases irregulares y armonía áspera, al servicio de temas líricos muy limpios. | Ritmos «cojos» (7/8) en la acción; acordes de cuartas superpuestas; un tema lírico abierto, de saltos de 4.ª o 5.ª; timbres raros y electrónica integrada. |
| **John Williams** (1932– ) | Un tema que abre con un gran salto hacia arriba, fanfarria de metales sobre cuerdas veloces y acordes que cambian por terceras: lo heroico vuelto asombro. | Un salto ascendente grande seguido de una bajada por grados; metales arriba y cuerda corriendo debajo; cambios de acorde «mágicos»; clímax en octavas, ensanchado. |
| **Howard Shore** (1946– ) | Un sistema de temas en el que cada pueblo tiene su modo, su instrumento y su intervalo. | Cada lugar suena distinto (violín y flauta irlandesa para lo pastoral, trompa para lo noble, metales y percusión metálica para el mal); coros en lenguas inventadas; temas que se completan tras mucho tiempo. |
| **James Horner** (1953–2015) | Melodía lírica de raíz celta y rusa sobre armonías modales lentas. | Flauta irlandesa, gaita o voz femenina sin texto sobre la cuerda; temas pentatónicos con adornos de folclore; un motivo de peligro de cuatro notas que vuelve de película en película. |
| **Danny Elfman** (1953– ) | Fantasía gótica y circense. | Coro de niños sin texto; celesta y cajas de música; valses en menor y marchas grotescas; cambios súbitos de lo tierno a lo grotesco. |

**Cámara, canción y lirismo contemporáneo**

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Gabriel Yared** (1949– ) | Lirismo de cámara mediterráneo con formas casi de concierto. | Melodías largas de respiración vocal; contrapunto real a lo Bach; tensiones encadenadas; un color oriental ocasional. |
| **Joe Hisaishi** (1950– ) | Una canción pentatónica, sencilla y nostálgica, envuelta en pulsos minimalistas de piano. | Piano solista con melodía de 5 notas y notas largas al final de cada frase; acordes de balada «con brillo»; ostinatos de corcheas; lo íntimo que se abre a la orquesta. |
| **Alberto Iglesias** (1955– ) | Cuerdas que se entrelazan en una armonía tensa que casi nunca se resuelve, con ritmos populares transfigurados. | Violas, violonchelos y violines cruzándose en el registro medio; inquietud sin reposo; un bolero, una habanera o un tango de fondo, nunca de pastiche. |
| **Thomas Newman** (1955– ) | Ostinatos pequeños y desfasados sobre una armonía suspendida: la emoción en susurro. | Piano de notas sueltas con mucho pedal; marimba o percusión afinada en patrones que no cuadran con el compás; acordes que no cierran. |
| **Rachel Portman** (1960– ) | Lirismo pastoral inglés que nace al piano. | Arpegios de piano; cuerda transparente con clarinete, flauta u oboe; melodías claras con suspiros; aire de vals. |
| **Alexandre Desplat** (1961– ) | Precisión de relojería. | Ostinatos finos y rápidos de arpa, flauta, celesta o *pizzicato*; células de 3–4 notas; acordes franceses en bloque; un instrumento «local» inesperado; melancolía en movimiento. |

**Texturas, bucles y producción**

| Compositor | Su huella en una frase | Cómo reconocerlo al oír |
|---|---|---|
| **Hans Zimmer** (1957– ) | Pocas notas y mucho sonido. | Cuerdas en semicorcheas con acentos 3+3+2; un bucle de cuatro acordes menores durante minutos; motivos de 2–4 notas; crecimiento por capas hasta un muro de metales graves. |
| **Max Richter** (1966– ) | Una progresión de 4 a 8 acordes en bucle sobre un bajo que desciende, con cuerdas que entran por capas. | Un bajo que baja y vuelve; el violín que entra arriba al cabo de un rato; piano sobrio; la emoción por repetición lenta y *crescendo*. |
| **Jóhann Jóhannsson** (1969–2018) | Notas tenidas durante minutos y acordes larguísimos, a menudo en bucle de cinta. | Un fondo inmóvil (*drone*); acordes que cambian sin dirección en *crescendos* lentísimos; voces como textura; golpes graves amenazantes. |
| **Hildur Guðnadóttir** (1982– ) | El violonchelo como voz interior del personaje. | Un violonchelo grave, amplificado, que avanza por semitonos en notas larguísimas; muy pocos acordes, oscuros; una masa orquestal que crece por debajo. |
| **Ludwig Göransson** (1984– ) | La investigación de campo y la producción como parte de la composición. | Un timbre-identidad grabado (un tambor parlante, un violín de vibrato extremo) fundido con orquesta y electrónica de *hip-hop*; ostinatos que crecen por oleadas. |

---

## 3. Las familias: lo que comparten y lo que los distingue

### 3.1 Barroco (c. 1680–1750)

**Lo que comparten** (`grupo-barroco-clasico.md` §2):

- **Una emoción por movimiento.** Un solo material, un ritmo y una textura de principio a fin. El
  contraste está entre movimientos, no dentro de cada uno.
- **Se piensa desde el bajo.** El teclado rellena la armonía sobre un bajo cifrado. Componer «bajo
  primero» es históricamente fiel.
- **Hilado de la idea** (*Fortspinnung*): idea inicial, repetición escalonada y cadencia, en frases
  de longitud irregular.
- **Movimiento continuo** en un valor rítmico, y tensiones preparadas (retardos) como lenguaje.
- **Modulación solo a tonos vecinos**, cada uno confirmado con una cadencia.
- **Volumen en bloques** (fuerte o suave, ecos), casi sin *crescendos* escritos.
- **Los adornos los pone el intérprete** en los movimientos lentos, salvo en Bach y los franceses,
  que los escriben.

**Lo que los distingue**, en preguntas que se pueden hacer al oír:

| Pareja | Pregunta |
|---|---|
| Vivaldi / Corelli | ¿Un solista virtuoso que repite una célula sobre un bajo de notas repetidas? Vivaldi. ¿Dos voces iguales que se enganchan en retardos sobre un bajo que camina? Corelli. |
| Bach / Vivaldi | Si las voces interiores también tienen motivos y cada escalón de la secuencia varía, Bach. Si el acompañamiento son acordes en bloque y la secuencia es literal, Vivaldi. |
| Bach / Händel | Bach llena el espacio, con pocas pausas y más cromatismo. Händel respira: silencios generales, bloques sencillos y un *adagio* final. |
| Händel / Purcell | Los dos escriben bajos en bucle y lamentos, pero Purcell desfasa la melodía respecto al bajo y busca choques. Händel alinea frases y cadencias. |
| Rameau / Bach | Acordes que derivan de un bajo «fundamental», adornos franceses y danzas con título: Rameau. Contrapunto de líneas: Bach. |
| Scarlatti / Soler | Piezas cortas y abruptas con repeticiones dobles: Scarlatti. Más largas y galantes, con viajes lejanos planificados: Soler. |
| Pergolesi / Corelli | Los dos usan retardos, pero la frase corta con suspiros y el bajo que pulsa son de Pergolesi. El bajo que camina y las frases encadenadas sin pausa, de Corelli. |
| Telemann / Bach | Frase regular y textura clara con colores nacionales: Telemann. Densidad y elaboración: Bach. |

La tabla del grupo tiene además una columna, **«rasgo que lo delata»**, que resume a cada uno. Por
ejemplo: el contrapunto en todas las voces (Bach), las secuencias de 3–4 escalones con ecos
(Vivaldi), los retardos encadenados que se alternan (Corelli) o la austeridad sin adornos (Gluck).

### 3.2 Galante y Clasicismo (c. 1730–1827)

**Lo que comparten:**

- **La frase se arma con fórmulas** de bajo y melodía con nombre propio (los «esquemas galantes» de
  Gjerdingen).
- **La melodía manda.** El acompañamiento es un arpegio de Alberti o acordes repetidos, y los
  acordes cambian más despacio que en el Barroco.
- **Frases simétricas** de pregunta y respuesta (4+4), con extensiones y sorpresas.
- **Contraste dentro del mismo movimiento**: varios temas de carácter distinto.
- **La forma sonata** como drama entre dos tonalidades.
- **Contrastes súbitos de volumen**, acentos (*sf*) y, con Beethoven, *crescendos* largos.
- **La apoyatura** como suspiro expresivo principal.

**Lo que los distingue:**

| Pareja | Pregunta |
|---|---|
| Haydn / Mozart | Un solo motivo que lo genera todo, silencios y frases de 5–7 compases: Haydn. Varios temas cantables, frases de 4+4, cromatismo en las voces interiores y sombra súbita al menor: Mozart. |
| Mozart / Beethoven | Equilibrio, simetría, desarrollo breve y finales limpios: Mozart. Motivo a presión, acentos contra el compás, notas tenidas y *crescendos* largos, coda enorme: Beethoven. |
| Haydn / Beethoven | Los dos desarrollan motivos. Si la sorpresa es ingeniosa y breve (una broma, un silencio), Haydn. Si es un conflicto que se resuelve tras una lucha larga, Beethoven. |
| Boccherini / Haydn | Repetición con eco y color de volumen sobre notas tenidas: Boccherini. Transformación del motivo: Haydn. |
| Gluck / Mozart | Notas largas sin adorno sobre una figura constante: Gluck. Melodía ornamentada y variada con armonía rica: Mozart. |

La ficha de Beethoven distingue además **tres periodos** (temprano, medio y tardío), cada uno con una
sonata para violonchelo y piano: op. 5, op. 69 y op. 102.

### 3.3 Romanticismo (c. 1820–1900)

**Lo que comparten** (`grupo-romantico-sxx.md` §2):

- **Primer romanticismo** (Schubert, Mendelssohn, Chopin, Schumann, Liszt joven):
  - manda la **melodía de canción**, y el acompañamiento es una **figura constante**;
  - la armonía se colorea con cambios mayor-menor, saltos por terceras con una nota común y
    cromatismo de las voces interiores, pero la forma sigue siendo clásica;
  - la **pieza breve de carácter** (nocturno, canción sin palabras, impromptu) y el **ciclo** de
    piezas sustituyen a la gran sonata.
- **Romanticismo tardío** (Brahms, Franck, Chaikovski, Saint-Saëns, Liszt tardío):
  - hay dos caminos: **desarrollar sin parar un motivo y el contrapunto** (Brahms, Franck) o
    **construir por oleadas** (Chaikovski);
  - más densidad, compases que se tambalean y formas grandes en un solo arco.

**Lo que los distingue:**

| Pareja | Pregunta |
|---|---|
| Brahms / Schumann | Síncopa obsesiva en piezas cortas que empiezan fuera de la tónica: Schumann. Arcos largos, frenado de compás en la cadencia, bajo que contrapuntea: Brahms. |
| Brahms / Dvořák | Brahms desarrolla sin repetir literalmente. Dvořák repite el tema y cambia la armonía, el instrumento y el modo, sobre un pedal. |
| Schubert / Mendelssohn | Schubert salta por **terceras** con una nota común y se queda en el tono lejano. Mendelssohn modula por **quintas**, con transiciones elegantes y simetría. |
| Chopin / Liszt | Adorno vocal y cromatismo interior en piezas breves: Chopin. Gesto grande, recitativo y transformación del tema en una forma continua: Liszt. |
| Chaikovski / Rajmáninov | Secuencias de 2 compases y escalas descendentes, textura clara: Chaikovski. Melodía en espiral de poca extensión, textura densa, campanas: Rajmáninov. |
| Saint-Saëns / Fauré | Saint-Saëns cierra con claridad clásica. Fauré difumina el cierre y desliza la armonía. |
| Franck / Fauré | Franck modula sin parar, con textura de órgano. Fauré es ligero y vuelve pronto. |
| Barber / Rajmáninov | Línea por grados con tensiones encadenadas y compás variable, menos piano: Barber. Espiral, densidad pianística y campanas: Rajmáninov. |

### 3.4 Nacionalismos (c. 1860–1920)

**Lo que comparten:**

- **Bordones y pedales**: notas de fondo que no cambian, como en la gaita.
- **Modos de sabor popular**: la escala de cinco notas, el mixolidio, el lidio y el frigio andaluz.
- **Ritmos de danza**: furiant, springar, malagueña, jota.
- **Un instrumento popular imitado** y convertido en textura: el violín de Hardanger, la guitarra,
  la gaita.
- **Melodías cerradas y repetidas**, a las que se cambia el color (armonía, instrumento, modo) en
  vez de desarrollarlas.

**Lo que los distingue:**

| Pareja | Pregunta |
|---|---|
| Dvořák / Grieg | Temas amplios, danzas de furiant o polka, forma sinfónica: Dvořák. Frases de 2 compases en eco, bordón de quinta vacía, voz interior cromática, miniatura: Grieg. |
| Sibelius / Grieg | Sibelius construye una forma larga que **crece** desde fragmentos. Grieg **yuxtapone** bloques breves. |
| Albéniz / Granados / Falla | Albéniz: piano-guitarra exuberante, andaluz. Granados: salón romántico «goyesco», muy adornado. Falla: cante jondo destilado, conciso, melodías de poca extensión. |

Soler es anterior (siglo XVIII) y no es nacionalista, pero comparte con ellos los ritmos de danza
española y los giros andaluces. Bartók aparece tanto en el nacionalismo temprano como en el
siglo XX.

### 3.5 Francia en el cambio de siglo (c. 1880–1925)

**Lo que comparten:**

- **Modos heredados del canto gregoriano**, y una «dominante» debilitada: los finales evitan el
  cierre clásico de tensión y reposo.
- **Acordes ricos que no necesitan resolverse**: suenan estables por sí mismos.
- **Acordes que se deslizan en bloque** y escalas poco habituales.
- **Claridad**, volumen contenido y formas antiguas o por bloques.

**Lo que los distingue:**

| Pareja | Pregunta |
|---|---|
| Fauré / Debussy | Fauré: la armonía **se desliza y vuelve** a casa en 2–4 compases. Debussy: la armonía **no vuelve**; los acordes flotan sobre una nota de fondo y la forma se hace por bloques. |
| Fauré / Ravel | Fauré: arpegio repartido entre las manos y línea larga sin adorno. Ravel: acordes fijos de muchas notas, danzas antiguas, escritura virtuosa. |
| Debussy / Ravel | Debussy disuelve la forma y la función de los acordes. Ravel conserva frases cerradas, cadencias y formas clásicas. |
| Satie / Pärt | Satie: dos acordes alternos, sin regla. Pärt: una regla estricta sobre un único acorde. |

### 3.6 Siglo XX (c. 1900–1990)

**Lo que comparten:**

- **La tonalidad se sostiene por insistencia** (notas tenidas, figuras repetidas) más que por la
  cadencia.
- **El ritmo como motor de la obra**: compases cojos, *toccata*, 3-3-2, marcha.
- **Procesos sistemáticos**: simetrías, rotaciones, las reglas de Pärt.
- **Técnicas antiguas reutilizadas a conciencia**: passacaglia, fuga, gavota.

**Lo que los distingue:**

- **Prokófiev / Shostakóvich**: Prokófiev es diatónico, con un desvío de semitono que vuelve, y
  luminoso. Shostakóvich usa modos oscurecidos, líneas solas e ironía sombría.

### 3.7 Cine

**Lo que comparten** (`grupo-cine.md` §4). Son técnicas del oficio, cada una con sus representantes:

| Técnica | En llano | Quién la representa |
|---|---|---|
| Leitmotiv | Un tema asociado a un personaje o idea, que vuelve transformado | Steiner, Korngold, Williams (55 en *Star Wars*), Shore |
| Leitmotiv tímbrico | El instrumento *es* el personaje | Morricone, Shore, Göransson |
| *Mickey-mousing* | La música imita cada movimiento de la imagen | Steiner (hoy se considera excesivo) |
| Ostinato | Figura repetida que empuja o paraliza | Herrmann, Zimmer, Goldsmith, Desplat, Newman |
| Cambio de acorde por terceras | Acordes consonantes encadenados «sin lógica clásica», que producen asombro o extrañeza | Williams, Horner, Shore, Elfman |
| Bucle armónico | 2–8 acordes repetidos sin cadencia | Zimmer, Richter, Morricone |
| Acumulación por capas | El mismo material, con una capa más en cada vuelta | Morricone, Zimmer, Richter, Göransson |
| Clímax en octavas | La melodía en violines y trompas a la vez, fuerte y ensanchada | Williams, Barry, Horner, Korngold |
| Cadencia de Hollywood | Un final de frase heroico y luminoso | Williams, Horner, Zimmer |
| Modulación de apoteosis | El tema se repite más agudo | Williams, Barry, Hisaishi |
| Retrasar el tema | Fragmentos primero, el tema completo en el momento clave | Williams, Shore |
| El acorde menor con 7.ª mayor | Misterio, peligro, vértigo | Herrmann, Barry, Iglesias |

**Lo que el cine asocia a ciertos cambios de acorde.** Según los estudios que cita la ficha (Lehman,
Murphy, Cohn):

- un acorde mayor que se vuelve menor: la misma escena con otro ánimo;
- ciertos saltos por terceras: asombro cálido (Williams, Horner), lo heroico, la elevación;
- dos acordes menores a distancia de tercera mayor: el mal y lo mágico (la progresión «Tarnhelm»);
- otra combinación de terceras (el «polo hexatónico»): lo siniestro (Herrmann);
- dos acordes mayores a distancia de tritono: lo alienígena, la ciencia ficción.

La regla del proyecto es usar un recurso fuerte de 1 a 3 veces, en un lugar importante, sobre un
fondo sencillo.

**Lo que los distingue.** `grupo-cine.md` §6 da una lista «si oyes… piensa en…»; de ella salen
las columnas «cómo reconocerlo» del §2.6.

**Lo que sirve para una obra breve de cuerda y piano** (§5 del grupo), por orden de utilidad: el dúo
«tema en octavas y piano en acordes largos»; un único cambio de acorde por terceras como sorpresa;
una célula u ostinato propio en el piano; 2–3 temas con identidad completa; retrasar el tema
completo; la acumulación por capas (3–4 vueltas); el violonchelo como voz interior; danzas con doble
emoción (un vals alegre con melodía triste); «prohibirse» un registro hasta el clímax, y la cadencia
de Hollywood **una sola vez**, al final, porque repetida «suena a cine».

**Lo que no se traslada bien**: la masa sonora (Zimmer, Jóhannsson), la sincronía con la imagen
(Steiner), los timbres-objeto (silbido, theremín, tambor parlante), la forma de una sola curva sin
contraste (Richter) y el bucle de cuatro acordes durante toda la obra.

---

## 4. Señas de identidad que más se repiten y delatores de una imitación

### 4.1 Rasgos que reaparecen en muchas fichas

Leyendo juntos los apartados 1 de todas las fichas, hay recursos que funcionan como seña de
identidad de varios autores. Lo que distingue a cada uno no es el recurso, sino **cómo** lo usa:

| Recurso | En llano | Dónde aparece como seña |
|---|---|---|
| **Nota de fondo que no cambia** (pedal, bordón, *drone*) | Una nota grave sostenida mientras los acordes cambian encima | Dvořák, Grieg, Boccherini, Beethoven, Chaikovski, Sibelius, Debussy, Scarlatti, Jóhannsson, Guðnadóttir, Newman |
| **Voces interiores que bajan por semitonos** | Por dentro del acorde, algo «se derrite» poco a poco | Chopin, Rajmáninov, Grieg, Franck, Barry (el sonido Bond), Korngold, Piazzolla (en el bajo) |
| **Repetición inmediata o eco** | Decir cada frase dos veces, a menudo la segunda más suave | Scarlatti, Soler, Boccherini, Grieg, Vivaldi, Schubert |
| **Célula u ostinato obsesivo** | Una figura corta que no para | Beethoven, Schubert, Schumann, Ravel, Falla, Sibelius, Herrmann, Zimmer, Desplat, Goldsmith |
| **Modos «antiguos» o populares** | Escalas distintas de la mayor y la menor clásicas, con sabor antiguo, folclórico o exótico | Fauré, Debussy, Ravel, Grieg, Dvořák, Bartók, Falla, Albéniz, Satie, Horner, Shore, Rózsa, Hisaishi |
| **Luz y sombra (mayor y menor)** | La misma frase, primero alegre y luego triste, o al revés | Schubert, Mozart, Dvořák, Granados, Elgar, Rota |
| **Saltos de tonalidad por terceras** | Un cambio de «escenario» sin preparación, a menudo con una nota común | Schubert, Beethoven, Liszt, Williams, Herrmann, Elfman |
| **Tensiones encadenadas** (retardos) | Una nota que se queda «colgada» y luego se resuelve, una tras otra | Corelli, Pergolesi, Bach, Yared, Barber, Morricone |
| **La guitarra imitada** | Acordes rasgueados, notas pegadas, cuerdas al aire | Scarlatti, Soler, Boccherini, Albéniz, Falla, Ravel (lo español) |
| **Danzas estilizadas** | Ritmos de baile que dan carácter | Casi todos: allemande y sarabanda (Bach), minué (Boccherini), mazurca (Chopin), furiant (Dvořák), jota (Granados), tango (Piazzolla), vals (Chaikovski, Rota, Elfman) |
| **El acorde menor con 7.ª mayor** | Un acorde triste con una nota que chirría dulcemente | Herrmann, Barry, Iglesias |

### 4.2 Delatores de una imitación

Las fichas **no tienen un apartado dedicado a los «delatores»**. `utilidad-adn.md` propone
añadirlo, alimentado por las pruebas a ciegas. Lo que sí recogen es esto:

**1. Lo que sería copia (§9 de cada ficha).** Son las firmas famosas que, reproducidas, delatarían
plagio o caricatura. Por ejemplo:

- **Bach**: el arpegio del Preludio de la Suite 1 para violonchelo, el *Air* o el motivo B-A-C-H.
- **Beethoven**: el motivo de la 5.ª Sinfonía o *Para Elisa*.
- **Dvořák**: el tema del corno inglés de la Sinfonía «del Nuevo Mundo» o la *Humoresque*.
- **Fauré**: *Après un rêve*, la *Sicilienne* o la *Pavane*.
- **Satie**: la *Gymnopédie* n.º 1.
- **Williams**: la quinta ascendente con tresillo de *Star Wars*, el semitono de *Tiburón* o la
  marcha imperial.
- **Morricone**: el aullido de *El bueno, el feo y el malo*.

Muchas fichas añaden una **regla de combinación**:

- Williams: no juntar más de dos de sus rasgos en un mismo tema.
- Morricone: no usar más de uno de sus timbres-emblema.
- Zimmer: su bucle de cuatro acordes «por sí solo no delata»; lo que delata es combinarlo a la vez
  con el ostinato 3+3+2 y los metales graves.

Y casi todas aclaran que los recursos (la escala de cinco notas, el pedal, el ritmo lombardo, el
arpegio continuo) son «patrimonio común»: se pueden usar con otras notas, otro ritmo y otro tono.

**2. El «estilo medio» que no es nadie** (`README.md`). Mezclar todos los rasgos del catálogo
delata la imitación. Hay que elegir un procedimiento central.

**3. Los delatores medidos en nuestras propias imitaciones** (`huella-del-metodo.md`). Tras la escucha
a ciegas, el usuario dijo que la Romanza (Dvořák) y el Largo (Vivaldi) «eran parecidos en la forma
en que estaban hechos» y que les «faltaba algo original». El Arioso (Bach) «cambiaba más» y pasó por
auténtico. Al medir las tres imitaciones contra 19 obras reales salió una **huella común**: los
rasgos que delatan que la obra la ha hecho nuestro compositor, imite a quien imite.

| Delator | Qué pasa | En nuestras obras | En los maestros |
|---|---|---|---|
| Demasiados saltos de tercera en la melodía | La melodía recorre las notas del acorde: se compuso el acorde primero | 26–31 % | 12–16 % |
| Demasiados «toques expresivos» | Cada compás lleva su suspiro o su disonancia | 4,2–6,1 apoyaturas cada 8 compases | 2,0–2,8 |
| Muy poca repetición | Se inventa una célula nueva en cada compás | 9–24 % de células de 4 notas que reaparecen | 33–55 % |
| Un bajo que salta | El bajo va de fundamental en fundamental (I–V–I) y casi no camina | 3,6–13,6 % de pasos por grado en la Romanza y el Largo (el Arioso, rehecho desde el bajo: 39 %) | 15–21 % |
| Exceso de puntillo | Un tic rítmico | ≈ 17 % de notas con puntillo en la Romanza y el Largo | ≈ 11 % |

La conclusión menos intuitiva es que **los maestros repiten más que nosotros**. En Dvořák reaparece
el 55 % de las células de 4 notas. Lo que el oyente percibe como «cambiar» no es inventar material
nuevo sin parar, sino llevar **una célula obstinada** a sitios nuevos: otro grado, otro registro,
otra armonía. En palabras de la nota: «Inventar sin parar suena a lista. Desarrollar una célula
suena a pensamiento».

El remedio que propone la nota, ya convertido en norma medible para el modo modelo:

- primero el esqueleto de notas largas y el bajo, con el bajo moviéndose por grados en un 20–40 %
  de sus pasos;
- una célula que reaparezca en al menos el 35 % de las células de 4 notas;
- terceras ≤ 20 %, apoyaturas ≤ 2,5 cada 8 compases y puntillo ≤ 12 %;
- comprobar con `huella.py` que la obra nueva no repite la huella de las anteriores.

**4. El esqueleto copiado de un solo modelo** (`utilidad-adn.md`). La primera Romanza tenía medidas
«perfectas» (distancia de estilo 0,03 frente a Dvořák, sin copia y sin errores), pero calcaba el
esqueleto de una sola obra, que al oído sonaba a cliché («el Canon de Pachelbel»). Los jueces la
detectaron en el 80 % de los pares. Lo que leyeron como Dvořák auténtico era lo común a muchas
obras: cromatismo por semitono en el bajo, acordes disminuidos, bordaduras cromáticas, un bajo con
vida propia y adornos irregulares.

---

### 4.3 Lo que han enseñado los jueces del falsificador (H8)

En el falsificador, varios expertos ciegos comparan un fragmento auténtico con una imitación nuestra y dicen cuál es cuál. Estas son las señales que repiten, ronda tras ronda. Los detalles están en `obras/*/falsificador/ronda-*.md`.

| | Suena auténtico | Delata la imitación |
|---|---|---|
| **Vivaldi (largo)** | Economía de recursos. Retardos 7–6 sobre un bajo que baja (lamento). Un motor de corcheas constante en el bajo. Cadencia con anticipación. Figuras propias del instrumento. Eco literal | Un catálogo de recursos, uno por compás. La melodía que dobla el bajo a la octava. Células mecánicas. El registro que se hunde al final. Un ritmo del bajo distinto en cada compás |
| **Dvořák (romanza)** | Un tema con identidad (color popular, pentatónica como condimento). Bajo funcional con inversiones. Voces interiores cromáticas sobre un pedal que tiene función. El tema que pasa al tenor con una línea nueva encima. Octavas quebradas en el piano. Repetición sin complejos | Una lista de acordes románticos repartidos en 24 compases. Un bajo-metrónomo (la tónica en 1 y 3 durante muchos compases). Arpegios de relleno que hacen de melodía. La pentatónica y el ♭VII aplicados «como sistema». Tonalidades yuxtapuestas en bloques. Un mismo ritmo o salto de octava convertido en tic |

La lección general es que **ni la corrección ni el vocabulario delatan: lo que delata es la falta de identidad y de economía.** Un rasgo de estilo es un condimento. Si se convierte en el plato, el juez lo reconoce como pastiche.

## 5. Glosario

Intervalos: «3.ª», «5.ª», «7.ª»… indican la distancia entre dos notas contando ambas. De *do* a *mi*
hay una 3.ª (do-re-mi); de *do* a *sol*, una 5.ª; de *do* al *do* siguiente, una octava (8.ª).

| Término | Qué quiere decir |
|---|---|
| **Acciaccatura** | Nota de adorno pegada a otra, a un paso de distancia, que suena casi a la vez; en Scarlatti y Albéniz imita el rasgueo de la guitarra. |
| **Acorde** | Tres o más notas que suenan juntas. **Tríada**: el acorde básico de tres notas. **Mayor** suena luminoso; **menor**, triste o serio. |
| **Acorde disminuido (7.ª disminuida)** | Acorde muy tenso e inestable, de suspense o de dramatismo. |
| **Aksak** | Ritmo «cojo» de las danzas búlgaras: compases de 5, 7 o 9 tiempos agrupados en 2 y 3 (2+2+3). |
| **Ámbito** | La distancia entre la nota más grave y la más aguda de una melodía. |
| **Apoyatura** | Una nota que «se apoya» fuera del acorde en el tiempo fuerte y luego se resuelve a la nota buena: un suspiro. |
| **Arpegio** | Las notas de un acorde tocadas una tras otra en vez de juntas. **Bajo de Alberti**: un arpegio típico del Clasicismo (grave-agudo-medio-agudo). |
| **Bajo andante** (*walking bass*) | Un bajo que camina en notas regulares, paso a paso, siempre hacia algún sitio. |
| **Bajo continuo, bajo cifrado** | En el Barroco, el bajo con números que indican los acordes; el teclado los improvisa encima. |
| **Bajo obstinado** (*ground*) | Un bajo corto que se repite una y otra vez mientras la melodía cambia encima. |
| **Bordadura** | Salir de una nota a la vecina y volver. |
| **Bordón** | Nota grave tenida de fondo, como la de la gaita; a menudo una «quinta vacía» (dos notas sin la tercera, de sonido abierto). |
| **Bucle armónico** | Unos pocos acordes repetidos en círculo, sin cerrar. |
| **Cadencia** | El final de una frase, la «puntuación» de la música: punto y aparte, coma o pregunta. **Cadencia andaluza**: cuatro acordes que bajan, típicos del flamenco. **Cadencia de Hollywood**: un final heroico que llega a casa desde dos acordes «prestados». **Cadencia rota**: el final esperado que se desvía a otro acorde. |
| **Cadenza** | Pasaje virtuoso y libre del solista, sin compás estricto. |
| **Célula** | Grupo de 2 a 5 notas que funciona como ladrillo de la obra. |
| **Cifrado (I, IV, V, bVI…)** | Números romanos para los acordes según su escalón en la escala: I es «casa» (tónica), V la tensión que pide volver (dominante), IV un alejamiento suave. Mayúscula indica acorde mayor; minúscula, menor; «b» quiere decir rebajado. |
| **Clímax, punto culminante** | El momento de máxima intensidad de la obra. |
| **Cluster** | Varias notas vecinas tocadas a la vez: un «racimo» áspero. |
| **Coda** | La sección final, tras lo principal. |
| **Contrapunto** | Varias melodías independientes que suenan a la vez y encajan. **Imitación**: una voz repite lo que acaba de decir otra. **Canon**: imitación estricta. **Fuga**: forma basada en la imitación de un tema por todas las voces. |
| **Cromatismo** | Moverse por semitonos, usando las notas «de fuera» de la escala; da color, tensión o tristeza. **Diatónico**: lo contrario, usar solo las notas de la escala. |
| **Disonancia / consonancia** | Notas que chocan y piden resolverse, frente a notas que reposan. |
| **Drone** | Nota o acorde tenido durante mucho tiempo, como fondo inmóvil. |
| **Eco *f/p*** | Repetir una idea fuerte (*forte*) y luego suave (*piano*). *pp*: muy suave; *ff*: muy fuerte; *sf*: acento súbito. |
| **Esquemas galantes** | Fórmulas de bajo y melodía del siglo XVIII con nombre propio (Romanesca, Prinner, Monte…), con las que se armaban las frases. |
| **Fioritura** | Cascada de notas rápidas de adorno, típica de Chopin. |
| **Forma cíclica** | Un tema que vuelve, transformado, en todos los movimientos de una obra (Franck). |
| **Forma sonata** | La forma clásica en tres partes: exposición de temas, desarrollo y vuelta (reexposición). **Binaria**: dos mitades. **ABA / da capo**: una sección, otra distinta y la vuelta de la primera. **Ritornello**: un estribillo del conjunto que vuelve entre las intervenciones del solista. **Rondó** o *rondeau*: estribillo con coplas. |
| **Fortspinnung** | «Hilado»: en el Barroco, una idea inicial que se prolonga repitiéndola a distintas alturas hasta la cadencia. |
| **Glissando, portamento** | Deslizarse de una nota a otra pasando por todas las alturas intermedias. |
| **Grado conjunto** | Moverse a la nota vecina, paso a paso, sin saltar. |
| **Hemiolia** | El compás de tres parece convertirse en uno de dos durante un momento: un «tambaleo» rítmico, típico de Händel y Brahms. |
| **Leitmotiv** | Un tema asociado a un personaje o idea, que vuelve transformado. |
| **Lombardo** | Ritmo de «chasquido»: nota corta acentuada seguida de una larga. |
| **Mediante cromática** | Cambio de acorde por terceras que no pertenece a la tonalidad: produce asombro, magia o extrañeza. |
| **Melodía compuesta** | Una sola línea que salta entre registros y deja oír dos o tres voces a la vez (Bach para violonchelo solo). |
| ***Mickey-mousing*** | En cine, música que imita literalmente cada movimiento de la imagen. |
| **Modo** | Escala con su propio color. **Dórico**: menor con un punto de luz. **Frigio**: el sabor flamenco o andaluz. **Lidio**: mayor con una nota elevada, de vuelo o de ensueño. **Mixolidio**: mayor con un aire popular o antiguo. **Eólico**: el menor natural, sin tensión hacia casa. |
| **Modulación** | Cambiar de tonalidad, de «casa», dentro de la obra. |
| **Motivo** | La idea musical más pequeña reconocible. |
| **Nota común** | Nota que comparten dos acordes y que puede quedarse sonando mientras el resto cambia. |
| **Ostinato** | Figura (rítmica o melódica) que se repite insistentemente. |
| **Pedal** | Nota tenida, normalmente en el bajo, mientras los acordes cambian encima. |
| **Pentatónica** | Escala de cinco notas, sin semitonos, que suena a canción popular u oriental (como las teclas negras del piano). |
| ***Planing*** (acordes paralelos) | Un mismo tipo de acorde que se desplaza en bloque siguiendo a la melodía, sin función (Debussy). |
| **Registro** | Zona de alturas: grave, medio o agudo. |
| **Retardo** | Una nota del acorde anterior que se queda «colgada» sobre el acorde nuevo, chirría un momento y luego baja a su sitio. |
| **Ritmo armónico** | Cada cuánto cambian los acordes. |
| ***Rubato*** | Tempo flexible: la melodía se retrasa o se adelanta con expresión. |
| **Scherzo** | Movimiento rápido, ligero y a menudo humorístico. |
| **Secuencia** | Repetir una figura varias veces, cada vez un escalón más arriba o más abajo. |
| **Semitono** | La distancia más pequeña entre dos notas del piano (de una tecla a la de al lado). **Tono**: dos semitonos. **Escala de tonos enteros**: sin semitonos, suena flotante y sin centro. |
| **Sensible** | La nota justo debajo de la tónica, que «tira» hacia ella; sin ella, la música suena antigua o modal. |
| **Síncopa** | Acento en un tiempo débil o a contratiempo, que contradice el compás. |
| ***Staccato*, *legato*, *pizzicato*, trémolo** | Notas cortas y separadas; notas ligadas; cuerdas pellizcadas con el dedo; repetición rapidísima de una nota. |
| **Tercera de Picardía** | Terminar en mayor una pieza en menor. |
| **Textura** | Cómo se reparten los papeles: melodía con acompañamiento, varias voces independientes, acordes en bloque… |
| **Tintinnabuli** | Técnica de Pärt: una voz por grados y otra que solo toca las notas de un acorde fijo, «como campanas». |
| **Tónica, dominante** | La nota o el acorde «casa» (I) y el de máxima tensión hacia casa (V). |
| **Trino** | Alternancia rapidísima de dos notas vecinas, como adorno. |
| **Unísono, octavas** | Varios instrumentos tocando la misma melodía a la misma altura, o separados por octavas. |
| **Voz interior** | Una línea por dentro de los acordes, ni la melodía de arriba ni el bajo. |
| **3-3-2** | Agrupar los 8 tiempos cortos de un compás en 3+3+2: el pulso del tango y de muchos ostinatos de cine. |

---

## 6. Limitaciones

### 6.1 Lo que las propias fichas marcan como dudoso u orientativo

**Avisos generales:**

- El `README.md` advierte que **algunas afirmaciones biográficas vienen de una sola fuente**, y que
  las fichas lo indican donde es así.
- **Casi todas las fichas de cine** (Barry, Desplat, Elfman, Goldsmith, Göransson, Guðnadóttir,
  Herrmann, Hisaishi, Horner, Iglesias, Jóhannsson, Korngold, Mancini, Morricone, Newman, Portman,
  Richter, Rota, Rózsa, Shore, Steiner, Williams, Yared, Zimmer) cierran igual: lo no citado procede
  del conocimiento general del repertorio y es **orientativo**. Williams añade: «no [es] dato
  verificado compás a compás».
- En **Goldsmith**, la ficha advierte que la búsqueda de fuentes no confirmó lo que dice de los
  acordes de cuartas, los compases irregulares y las progresiones tipo.
- `utilidad-adn.md` pide **contrastar con partitura** las afirmaciones que salen de fuentes
  secundarias o de memoria antes de usarlas como regla, «sobre todo las de cine».

**Dudas concretas:**

| Ficha | Lo dudoso |
|---|---|
| Bartók | El «sistema de ejes» de Lendvai y su teoría de la sección áurea son herramientas de análisis **discutidas** (Howat demostró errores de cálculo): úsense como hipótesis, no como reglas. |
| Mozart | La carta de Rochlitz (la idea de que componía la obra entera de cabeza, de una vez) es **una falsificación**: no debe usarse como fuente. |
| Saint-Saëns | La frase del manzano que da manzanas está «muy citada», pero es **de fuente primaria incierta**. |
| Brahms | Que destruyó unos veinte cuartetos antes del op. 51 es un «se dice». |
| Gluck | El prefacio de *Alceste* lo firmó Gluck, pero lo redactó **probablemente** Calzabigi. |
| Soler | Que estudió con Scarlatti es **probable** (lo sugiere el estilo), pero Soler no lo nombra como maestro. El famoso *Fandango* es de **autoría discutida**. |
| Pergolesi | Muchas obras se le atribuyeron falsamente tras su muerte: los *Concertini armonici* son de Wassenaer, varias sonatas en trío son dudosas y «Se tu m'ami» es de Parisotti. |
| Händel | Algunas sonatas para violín del op. 1 son **de autoría dudosa**. |
| Purcell, Haydn | La *Trumpet Tune* atribuida a Purcell es de Clarke; la serenata del cuarteto op. 3 n.º 5 atribuida a Haydn es de Hoffstetter. |
| Corelli | La autenticidad de los adornos de la edición Roger de 1710 la discute Zaslaw (1996). |
| Beethoven | La división en tres periodos es **aproximada** (viene de Fétis y Lenz). |
| Debussy | Sus progresiones van en un cifrado **aproximado**, porque su armonía no encaja en la clásica. |
| Shostakóvich | El *Moderato* para violonchelo y piano es de **fecha incierta**. |
| Steiner | Se le **atribuye** el desarrollo del *click track*, aunque ya existían métodos comparables. |
| Rota, Korngold, Hisaishi | Rota improvisando para Fellini, Korngold componiendo mientras veía la película o los «álbumes de imagen» de Ghibli son anécdotas repetidas: «trátese como conocimiento general». |
| Shore | El número de leitmotivs de *El señor de los anillos* varía según la fuente: más de 50 o unos 90. |
| Guðnadóttir | Hay **versiones distintas** sobre en qué central nuclear grabó *Chernóbil*. |
| Zimmer | Atribuye a Nolan la idea de la escala de Shepard. |

### 6.2 Lo que falta

- **No hay apartado de delatores.** Las fichas dicen qué hace reconocible a un autor y qué no copiar,
  pero no qué delataría a un imitador. `utilidad-adn.md` propone añadirlo con lo que salga de las
  rondas a ciegas.
- **Muchos rasgos todavía no se miden.** Las «medidas esperables» son orientaciones (alta,
  media-alta, 2–4…), no valores calibrados. `utilidad-adn.md` propone dar a cada rasgo medible su
  propia medida en `perfil_estilo.py`, para que la distancia mida el idioma y no solo la
  estadística general.
- **Medir bien no garantiza sonar auténtico.** La Romanza v1 tenía una distancia de estilo de 0,03 y
  aun así la detectaron en el 80 % de los casos. Las medidas son una brújula; el juez es el oído.
- **El cine no se puede medir.** No hay partituras libres de las bandas sonoras, así que esas fichas
  solo describen. Además, hoy ninguna fase de la skill las aplica.
- **Las obras protegidas solo aparecen como técnica.** En el siglo XX y en el cine no hay temas que
  estudiar dentro de la biblioteca, solo descripciones.
- **La biblioteca no explica el «enganche».** Describe el estilo, no por qué una melodía se queda en
  la cabeza. `melodias-que-enganchan.md` constata que el sistema mide si una melodía es correcta y si
  se parece en estilo, no si es memorable. Propone medirlo aparte (`enganche.py`), generar muchas
  más melodías candidatas, probar «la melodía sola» y hacer un pequeño kit de escucha («¿se te
  queda?», del 1 al 5).
- **Claude no oye.** Todo lo que dicen las fichas sobre «cómo suena» viene de la literatura y del
  análisis. Las valoraciones de escucha del usuario son el juez final.
- **Cobertura.** Algunos autores aparecen como influencia en las fichas de cine (Wagner, Mahler,
  Holst, Stravinsky, Copland, en la de Williams) pero no tienen ficha propia. Las únicas
  compositoras de la biblioteca están en el cine (Portman y Guðnadóttir).
- **Corpus pequeño.** Las comparaciones de `huella-del-metodo.md` se hicieron con 19 obras reales y
  tres imitaciones: son una primera medida, no una ley.
