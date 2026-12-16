# Caracteres: manual operativo para piezas rápidas y de danza

Cuándo leerlo: F1–F3, si el encargo nombra un carácter (*Humoresque*, tarantela, rondó, scherzo,
danza, moto perpetuo, marcha, capricho); F6–F7, para la escritura; F9, para la crítica.
Completa `forma.md` (§3, formas), `piano.md` (§3, texturas), `cuerdas.md` (§2–3, arco y técnicas),
`enganche.md` y `anticliches.md`; no repite lo que ya dicen.

**Cómo leer las citas.** `[n]` remite a la lista de fuentes del final. `[P]` es un **criterio del
proyecto**, sin fuente externa: deducido de las referencias internas o de las partituras citadas.
Las cifras de metrónomo marcadas `[P]` son orientativas. **«M-108, c. 25»** es el compás 25 de la
edición de Mutopia con id 108, comprobado sobre la partitura. Los fragmentos LilyPond son
**esquemas rítmicos, no citas**: `\fixed c'` para el violín y la mano derecha, y `\fixed c` para el
violonchelo y la mano izquierda (`lilypond-convenciones.md` §4). Todos compilan con LilyPond 2.24.4.

## 0. Lo común: cómo no sonar a organillo

El «organillo» es una pauta mecánica que nunca se rompe. Los modelos de este manual la rompen
siempre con algún recurso concreto.

| Rasgo de organillo | Lo que hacen los modelos |
|---|---|
| Acompañamiento idéntico en todos los compases | Chopin, mazurca op. 6/1: bajo en el 1.º, acorde en el 2.º y **nada en el 3.º** (cc. 1–3); en los cc. 4–7 la figura ya es otra (M-1687) |
| Pulso inalterable de principio a fin | Beethoven, final de la *Kreutzer*: dos episodios en 2/4 dentro del 6/8 (hacia los cc. 120–140 y 405–425) y paradas *Adagio* antes del último *Presto* (M-923, hacia los cc. 485–500) |
| Una sola articulación | Wieniawski alterna grupos de corcheas con acordes sueltos y fragmentos en *staccato* [10] |
| Estribillo idéntico en todas sus capas | La melodía vuelve literal y cambia una capa: el acompañamiento, el instrumento o el final (`forma.md` §6, `obra-completa.md` §4). El *alla turca* compensa un estribillo breve (8 compases) con episodios largos y una coda de 31 compases (M-108, cc. 97–127). |
| Solo tónica y dominante, en frases de 4 + 4 | Ritmo armónico que se acelera hacia la cadencia y frases irregulares (`forma.md` §7) [P] |
| Dinámica y agógica planas | *Rubato* y dinámica de *pp* a *ff* en Monti [31]; *rubato* escrito en Chopin (M-1687, c. 9) |
| Final por agotamiento | Coda o *stretta* («pasaje más rápido al final de un movimiento») [48] |

**El «chunda-chunda» bien hecho** [P], desarrollando `piano.md` §3:
1. El bajo es una **línea**: alterna fundamental y 5.ª, usa inversiones y une los acordes con notas
   de paso en el último tiempo de cada frase.
2. Los acordes, cortos (*staccato*), en registro medio y **por debajo de la melodía**; se enlazan
   por notas comunes, sin saltar en bloque.
3. La figura se interrumpe en las cadencias: con una hemiolia, un silencio, el bajo solo o un acorde
   tenido.
4. Al menos un cambio de figura por sección (`anticliches.md`, textura).
5. Pedal corto, solo en el bajo del 1.er tiempo; nunca a través de los acordes en *staccato*.

**Techos y suelos de lo rápido** (scherzo, minueto, rondó; medidos en 22 maestros rápidos frente a 20 menores,
`docs/investigacion/metodo-2-1.md` §3–§4): la densidad de la misma unidad (`rep.densidad`; el rondó admite una
vuelta más), los regresos con una capa cambiada (`rep.regreso`, `rep.sin-cambio`), las unidades no múltiplo de 4
(`forma.asimetria`), los suelos de vocabulario (`sup.suelos-rapido`) y la capa más rápida que el pulso
(`sup.capa-rapida`). Las cifras están en el canon (`references/reglas.toml`) y en el paquete `paquetes/rapido.md`.

Los suelos de vocabulario son del conjunto de lo rápido (el estudio no los separa por tipo). Las danzas lentas y
las piezas líricas no están medidas. En lo rápido, la sorpresa es formal (`enganche.md` §6). Lo lento se lee aparte:
el contraste de B, el sitio del clímax, el color y la voz interior del piano (`escalas.md`, «Por carácter: lo lento»;
`piano.md` §8).

## 1. Humoresque (Dvořák, op. 101 n.º 7)

| Dato | Valor |
|---|---|
| Modelo | *Humoresque* n.º 7 en sol♭ mayor, *Poco lento e grazioso*, agosto de 1894, para piano [1][3] |
| Compás y metrónomo | 2/4 [4]; una transcripción la da a ♩ = 48 y dura 2:45 [4] |
| Forma | Ternaria. Sección central en modo menor [4], con un «brusco cambio de estado de ánimo» [5] |
| Ritmo | El «característico ritmo mecido» del tema; un esbozo muestra que Dvořák lo añadió en la versión final, sobre el perfil melódico ya escrito [2] |
| Duración en compases | 3 min × 48 ÷ 2 ≈ **72 compases** (`forma.md` §4) [P] |
| Tonalidades | Para la cuerda conviene subirla medio tono, a sol mayor; los arreglos de piano y de viola ya lo hacen [3][1] [P] |

**Firma rítmica** (esquema; la melodía real no se cita):
```lilypond
\fixed c' { \time 2/4 e'8.( d'16) c'8.( d'16) | e'8.( g'16) f'4 | e'8.( d'16) c'8.( a16) | b4.-- r8 | }
\fixed c  { \clef bass \time 2/4 c8 <e g c'>-. g,8 <e g c'>-. | f,8 <f a c'>-. c8 <f a c'>-. | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | Puntillos ligados de dos en dos o en *portato*, en la cuerda La o Re (violín) o en la La (violonchelo), *dolce*. La sección menor, más cantabile y con arcos largos [P] |
| Piano | Bajo y acorde en corcheas, ligero. En la sección menor, más denso (acordes tenidos, voces interiores) para marcar el contraste [P] |
| Armonía | Diatónica, con dominantes secundarias [P]. El cambio al modo menor es el gesto formal principal [4][5] |
| Tensión | No hay *stretta*: la tensión está en la sección menor. La vuelta de A, más breve, y una coda en *pp* [P] |
| Errores | Puntillo «de marcha» (seco y exacto): aquí es mecido y con *rubato*. Sin sección contrastante, la pieza no se sostiene [P] |
| Humor | Viene del contraste entre la gracia de A y la sinceridad de la sección menor, no de chistes [P] |
| Modelos | Dvořák, op. 101 n.º 7: arreglos de época de Wilhelmj (violín) y de Piatyhorowicz y Mulert (violín o violonchelo) [1b]. **No está en Mutopia.** El arreglo de Kreisler no es de dominio público (Kreisler murió en 1962) |

## 2. Tarantela y saltarello

| Dato | Valor |
|---|---|
| Compás | Tarantela: normalmente 6/8, a veces 12/8 o 4/4 [6]. Saltarello: compás ternario rápido, de paso «saltado» [7] |
| Tempo | Rápido [6]; *Presto* en Chopin [8] y en Wieniawski [10]. ♩. = 132–144 [P]; no más rápido (`tempo.techo`) |
| Origen del *accelerando* | En la danza, el bailarín y el percusionista compiten tocando más rápido o bailando más tiempo [6] |
| Modo | Menor en Wieniawski (sol menor [9]), Saint-Saëns (la menor [14]) y el saltarello de Mendelssohn (la menor, «en el menor homónimo de principio a fin» [15]). **Mayor** en Chopin (la♭ [8]) y en Beethoven (la, *Kreutzer* [16]). Un recurso útil es el contraste menor → mayor homónimo [P]: el *Maggiore* de Wieniawski está en sol mayor [10] |
| Forma | Rondó ABACA + coda (Wieniawski [11]); ABA (Saint-Saëns [14]); moto perpetuo (Chopin [8]) |
| Duración | Chopin, ≈ 3 min [8]; Saint-Saëns, ≈ 6 min [14]. 3 min a ♩. = 144 en 6/8 → 3 × 144 ÷ 2 ≈ **216 compases** [P] |

**Firma rítmica.** La figura negra-corchea en *staccato* abre el tema del final de la *Kreutzer*,
tras un acorde *ff* del piano con calderón (M-923, cc. 1–3); después, el moto perpetuo de corcheas:
```lilypond
\fixed c' { \time 6/8 e'4-. e'8-. e'4-. f'8-. | e'8-. c'-. a-. e'-. c'-. a-. | gis8-. b-. e'-. gis'-. e'-. b-. | }
\fixed c  { \clef bass \time 6/8 a,8-. <c e a>-. q-. e,8-. <b, e gis>-. q-. | a,8-. r8 <c e a>-. e,8-. r8 <b, e gis>-. | a,4. e,4. | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | *Spiccato* en el centro del arco: el arco «parece rebotar ligeramente» y su velocidad depende del tempo y del punto del arco [49]. En *f*, *martelé* (ataque mordido con un silencio entre notas; no admite velocidades extremas [50]). Wieniawski: una cadencia de 8 compases «en un solo arco» y armónicos en el *Maggiore* [10]. Grupos de corcheas alternados con acordes [10] |
| Piano | Bajo en las partes 1 y 4 y acordes en las corcheas débiles. Varía la figura: en el c. 2 del esquema, silencio en lugar del acorde; reparte los motivos entre la cuerda y el piano (`piano.md` §6) [P] |
| Armonía | i–V con ritmo armónico de un acorde por compás o por medio compás. El *Maggiore* es la sección contrastante (Wieniawski: sol mayor y re mayor [10]) [P] |
| Tensión | *Accelerando* final o *stretta* [48]. Frenar antes de acelerar: en la *Kreutzer*, paradas *Adagio* y *Tempo I* (M-923, hacia los cc. 485–500). La coda de Wieniawski, con acordes [10] |
| Errores | 6/8 de corcheas iguales sin articulación, ni contraste ni respiración (el organillo puro); *spiccato* en *f* o en notas largas. Los maestros intercalan una sección *cantabile* (Wieniawski: *Cantabile* en re mayor [10]) [P] |
| Modelos | **Popper**, *Tarantella* op. 33 (violonchelo y piano; Rahter, h. 1880; sol mayor según los catálogos; arreglo para violín de Hubay) [12][13]. **Wieniawski**, op. 16 (1855; Kistner 1856; Henle HN 553) [9][10]. **Chopin**, op. 43 (1841) [8]. **Saint-Saëns**, op. 6 (1857; flauta, clarinete y orquesta o piano) [14]. **Mendelssohn**, Sinfonía n.º 4, final *Saltarello* [15]. **Beethoven**, Sonata op. 47, III, *Presto* en 6/8, «tarantela virtuosa y exuberante» [16]. En Mutopia, solo la *Kreutzer*: M-923 |

## 3. Rondó

| Dato | Valor |
|---|---|
| Formas | ABACA (cinco partes), ABACABA (siete partes) y rondó-sonata [17] |
| Tonalidades de los episodios (siete partes) | En mayor: B en V; C en vi, IV o el menor homónimo. En menor: B en III o V; C en VI o IV [17] |
| Uso | Su apogeo, a finales del siglo XVIII; sobre todo como movimiento de conciertos y serenatas [17] |
| Tempo | Final clásico, *Allegro* o *Presto* en 2/4 o 6/8, ♩ = 120–144 [P] (`tempo.techo`). *Alla turca*: *Allegretto* en 2/4 [18] |
| Proporciones | *Alla turca* (A–B–C–B–A–B + coda [18]): A 24, B 8, C 24, B 8, A 24, B 8 y coda 31 = 127 compases (M-108; B en los cc. 25, 57 y 89). La coda ocupa ≈ 24 % [P, contado sobre M-108] |

**Rondó *alla turca*.** La menor, 1783. El estribillo B, en La mayor, imita la banda de jenízaros
«de forma caricaturesca» [18]. En la mano izquierda, el bajo «de tambor» con apoyaturas
arpegiadas (M-108, cc. 25–32 y coda):
```lilypond
\fixed c { \clef bass \time 2/4 \grace { a,16 cis e } a8-> a-. a-. a-. | }
```

***Rondo capriccioso*.** Saint-Saëns, op. 28, la menor, 1863, para Sarasate: *Andante malinconico*
que pasa a *animato* en el c. 18. Nació como final del primer concierto para violín, y Bizet hizo la
versión para violín y piano [19].

**Rondó final clásico.** Beethoven, Concierto para violín: *Rondo. Allegro* en re mayor, tema de
«trompa de caza», episodio en sol menor, cadencia y enlace sin pausa con el movimiento lento [20].
Haydn, Trío Hob. XV:25: *Rondo all'Ongarese*, *Presto*, con melodías de *verbunkos* (1795) [21].

| Aspecto | Qué hacer |
|---|---|
| Estribillo | Un tema de 8–16 compases, cuadrado, cerrado y fácil de recordar. Vuelve con la melodía literal o casi y una capa nueva cada vez, y cada vuelta es más corta (`forma.md` §6; `obra-completa.md` §4 y §6). |
| Episodios | Contraste real de tonalidad (tabla de [17]) y de textura. El central (C) es el más lejano: el episodio en menor del concierto de Beethoven [20], el fa♯ menor del *alla turca* [18] |
| Cuerda | En el estribillo, *spiccato* y articulación clara. En los episodios, *cantabile*. En el *capriccioso*, virtuosismo dosificado por episodios [P] |
| Piano | Diálogo: el piano toma el estribillo una vez (`piano.md` §6) [P] |
| Tensión | Retransición sobre V antes de cada estribillo (`forma.md` §5); cadencia del solista antes de la coda [20]; coda con el material del estribillo comprimido [P] |
| Errores | Estribillo idéntico en todas sus capas tres veces, o tan variado que no se reconoce; episodios que solo cambian de tonalidad; coda de dos acordes [P]; coda con tonalidad o tempos nuevos (`obra-completa.md` §10) |
| Mutopia | Mozart K. 331, III (M-108). Beethoven: op. 13, III (M-296); *Rondo a capriccio* op. 129 (M-498); Concierto op. 61, III (M-1165); Cuarteto op. 18/4, IV, rondó [P] (M-793). Mozart, Cuarteto con piano K. 478 (M-499) |

## 4. Scherzo

| Dato | Valor |
|---|---|
| Origen | Mantiene el compás ternario y la forma del minueto, pero «considerablemente más rápido». Haydn lo introduce en los cuartetos op. 33 (1781); Beethoven lo intensifica [22] |
| Forma | Binaria redondeada con trío contrastante, ABA; también ABABA [22]. En la sonata op. 69 de Beethoven, el scherzo suena tres veces y el trío dos [25] |
| Tempo | Clásico: 3/4 a un pulso por compás, ♩. = 80–100 [P]. Mendelssohn: *Presto* en 4/4 (op. 16/2, M-1653); *Allegro leggierissimo* (Octeto) [23] |
| Proporciones | Beethoven op. 69: scherzo, cc. 1–109; trío, desde el c. 110 (M-684) |
| Romántico | Chopin: scherzi oscuros y de gran escala, que «apenas parecen bromas» [22]. Mendelssohn: el ligero, de elfos. El del Octeto (1825, sol menor) se inspira en el «Sueño de la noche de Walpurgis» del *Fausto* [23]; el del *Sueño de una noche de verano*, con «vientos parloteantes y cuerdas danzantes» [24] |

**Firmas.** Beethoven op. 69: síncopas ligadas sobre la barra (M-684, cc. 1–8) [25]. Mendelssohn
op. 16/2: notas repetidas en *staccato*, *p*, en el agudo (M-1653, cc. 1–4):
```lilypond
\fixed c' { \time 3/4 r4 e'2~ | e'4 d'-. c'-. | b4-. r4 r4 | }
\fixed c' { \time 2/4 b'16-. b'-. b'8-. r4 | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | *Spiccato* *pp*, *leggiero*; *pizz.* en los finales de frase [P]. En el trío, *dolce*: en op. 69, el violonchelo en dobles cuerdas sobre un pedal de la en el bajo del piano (M-684, cc. 110–125) |
| Piano | Acordes cortos en las partes débiles y síncopas. En el estilo de Mendelssohn, la mano derecha en *staccato* rápido y la izquierda en notas sueltas [P] |
| Armonía | Ritmo armónico de un acorde por compás o por dos; secuencias rápidas. El trío, en el homónimo o en la subdominante: el scherzo de op. 69 está en la menor y su trío, en La mayor [25] |
| Tensión | Síncopas y acentos a contratiempo [25]; hemiolias; codas que recuperan el trío o liquidan el motivo. Mendelssohn retoma el scherzo en el final del Octeto [23] |
| Errores | *Forte* continuo (el scherzo ligero vive en *pp*); trío sin contraste de textura; frases sin sorpresa métrica [P] |
| Mutopia | Beethoven, op. 69, *Scherzo* para violonchelo y piano (M-684). Mendelssohn, op. 16/2 (M-1653) y Octeto op. 20 (M-612) |

## 5. Danzas

### 5.1 Mazurca

| Dato | Valor |
|---|---|
| Compás y acento | 3/4, normalmente vivo; acentos fuertes «colocados sin sistema» en el 2.º o el 3.er tiempo [26] |
| Tipos | *Mazur* (acentos irregulares), *kujawiak* (lento y melancólico) y *oberek* (rápido) [26] |
| Ritmos | Tresillo, trino, pareja de corchea con puntillo o de corcheas antes de dos negras [26] |
| Metrónomo | Chopin, op. 6/1: ♩ = 132 (edición Schirmer de 1894, M-1687) |
| Forma | Ternaria o encadenada, de 16 + 16 compases con sección contrastante (op. 6/1: *ff* en el c. 17, M-1687) [P] |

```lilypond
\fixed c' { \time 3/4 \partial 4 \tuplet 3/2 { e'8( f' e') } | d'8. e'16 f'4-> a'4 | g'2-> r4 | }
\fixed c  { \clef bass \time 3/4 \partial 4 r4 | f,4 <c f a>4 r4 | c,4 r4 <bes, e g>4-> | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | Puntillos con un arco cada uno, acento con el arco en el 2.º o el 3.er tiempo y adornos (tresillos, trinos) [26]. El título de *Dudziarz* («el gaitero», Wieniawski op. 19/2) [40] sugiere un bordón de quinta al aire [P] |
| Piano | Bajo en el 1.º, acorde en el 2.º y silencio en el 3.º (M-1687, cc. 1–3). Varía el tiempo acentuado entre frases (esquema, c. 2) |
| Armonía | Pedales de tónica y quintas vacías; cromatismo en las voces interiores (Chopin las enriqueció con contrapunto y cromatismo [26]) |
| Tensión | *Rubato* (M-1687, c. 9); sección *ff* contrastante; coda que se apaga [P] |
| Errores | Acento siempre en el mismo tiempo (vals disfrazado); tempo metronómico sin *rubato* [P] |
| Modelos | Chopin, 58 mazurcas (1824–1849) [26]. Wieniawski, op. 19 (*Obertass*, *Dudziarz*) [40]. Popper, op. 11 n.º 3 en sol menor [13]. Mutopia: Chopin op. 6/1 (M-1687) y op. 33/1 (M-1682) |

### 5.2 Vals de concierto

| Dato | Valor |
|---|---|
| Compás y tempo | 3/4 [27]; el vals vienés, a unos 58–60 compases por minuto [28]. En el vals de concierto para violín, más lento y con *rubato* [P] |
| Forma (cadena vienesa) | *El Danubio azul*: introducción, cinco valses con secciones A y B unidos por *intradas*, y coda que recuerda valses anteriores [29] |
| Proporciones | Para 3–4 min: introducción breve, 2–3 valses de 16 + 16 compases en tonalidades vecinas y coda que recuerda el primero [P, a partir de 29] |

```lilypond
\fixed c { \clef bass \time 3/4 c4 <e g c'>-. q-. | g,4 <f g b>-. r4 | c4 g,8 <e g c'>-. q4-. | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | Melodía con anacrusa y notas largas que crucen la barra; *portamento* moderado en el culminante (`cuerdas.md` §3) [P] |
| Piano | El esquema varía el chunda-chunda: el 3.er tiempo calla y la corchea anticipa el acorde. Contracantos de la mano izquierda en el pulgar (§0) [P] |
| Armonía | Cada vals de la cadena en una tonalidad vecina (en *El Danubio azul*: Re, Si♭, Sol, Fa, La [29]) |
| Errores | Un solo vals repetido; chunda-chunda idéntico en todos los compases [P] |
| Mutopia | Chopin, op. 64/1 (M-483) y op. 69/2 (M-511); Brahms, op. 39, n.º 10 (M-2164) y n.º 15 (M-794) |

### 5.3 Csárdás y danza húngara

| Dato | Valor |
|---|---|
| Estructura | Empieza lento (*lassú*) y termina muy rápido (*friss*) [30]. En el *verbunkos*: *lassú* «con un característico ritmo con puntillo» y *friss* «con pasajes virtuosos de notas rápidas» [33] |
| Compás | 2/4 o 4/4 [30] |
| Monti (1904) | Siete secciones de tempo: *Andante–Largo*, *Allegro vivo*, *Molto meno*, *Meno, quasi lento* (armónicos artificiales), *Allegro vivace*, *Allegretto* y *Molto più vivo*. Re menor → re mayor → re menor → re mayor; *rubato*; de *pp* a *ff*; ≈ 4,5 min [31]. Monti (1868–1922); Ricordi, 1910 [32] |
| Escala | Menor húngara: 1 2 ♭3 ♯4 5 ♭6 7, con dos segundas aumentadas [35] |

```lilypond
\fixed c' { \time 4/4 a16( b8.) c'8.( d'16) e'4.-> r8 | }               % lassú: puntillos y ritmo lombardo
\fixed c' { \time 2/4 a16-. b-. c'-. d'-. e'-. d'-. c'-. b-. | gis16-. a-. b-. c'-. d'-. c'-. b-. gis-. | }  % friss
\fixed c  { \clef bass \time 2/4 d,8-. <f a d'>-. a,,8-. <f a d'>-. | e,8-. <e gis d'>-. b,,8-. <e gis d'>-. | }
\fixed c' { e'2 <e' a'\harmonic>2 }   % armónico artificial: dedo apoyado a la 4.ª; suena dos octavas por encima
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | *Lassú*: cuerda Sol, *portamento*, *rubato*. *Friss*: *spiccato* y *sautillé* en semicorcheas. Sarasate (*Zigeunerweisen*, 1878): *spiccato*, *ricochet*, dobles cuerdas, armónicos artificiales y *pizzicato* de mano izquierda [36]. El MIDI no reproduce los armónicos: es efecto de partitura |
| Piano | *Lassú*: acordes arpegiados, trémolos y «cimbalom». *Friss*: bajo y acorde en corcheas, con acentos en el 2.º tiempo y paradas antes de cada cambio de tempo [P] |
| Armonía | Menor con ♯4 (escala húngara [35]); i–iv–V; pasar al mayor homónimo en el *friss* (Monti [31]) |
| Tensión | Aceleración por bloques de tempo (Monti, siete [31]); *Molto più vivo* final [31] |
| Errores | Escala húngara en cada compás (caricatura); *lassú* sin *rubato*; *friss* sin frenazos [P] |
| Modelos | Monti [31]; Brahms, *Danzas húngaras* (piano a cuatro manos; libros de 1869 y 1880; n.º 1 en sol menor, *Allegro molto*; n.º 5 en fa♯ menor, *Allegro – Vivace*, sobre un csárdás de Kéler; arreglos para violín de Paul Klengel) [34]; Sarasate, op. 20 [36]; Popper, *Rapsodia húngara* op. 68 (violonchelo) [13]. Mutopia: solo Schubert, *Ungarische Melodie* D. 817, para piano (M-758) |

### 5.4 Polonesa

| Dato | Valor |
|---|---|
| Compás y tempo | 3/4, de «marcha moderada» [37][38]; ♩ = 84–100 [P] |
| Figura | Corchea acentuada, dos semicorcheas y cuatro corcheas. El compás de cierre: corchea, dos semicorcheas, negra, corchea y silencio de corchea [37] |
| Modelos | Chopin, *Introducción y Polonesa brillante* op. 3 (violonchelo y piano, do mayor, 1829–30) [39]; Wieniawski, *Polonesa* op. 4 y op. 21 [40]; Beethoven, Serenata op. 8, *Alla polacca* [38] |

```lilypond
\fixed c' { \time 3/4 a8-> a16 a a8 a a a | a8 a16 a a4 a8 r8 | }
\fixed c  { \clef bass \time 3/4 d8-> <f a>16 q q8 q q q | a,8 <e g cis'>16 q q4 r4 | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | Golpe firme en la cuerda (*détaché* y *martelé*), acordes de 3–4 notas en las cadencias y adornos brillantes [P] |
| Piano | La figura en la mano izquierda o en acordes de ambas manos; la cadencia cae en el 2.º tiempo, según la figura de cierre [37] [P] |
| Errores | Ritmo «de bolero» sin el cierre característico; tempo rápido (la polonesa es solemne) [P] |
| Mutopia | Solo polonesas barrocas de Bach (BWV Anh. 117a, 117b, 119 y 128: M-1013, M-1015, M-1016 y M-1615). Ninguna romántica |

### 5.5 Gavota y bourrée

| Dato | Gavota | Bourrée |
|---|---|---|
| Compás | 4/4 o 2/2 [41] | Binario [42] |
| Anacrusa | Medio compás [41]; Gossec empieza en el tiempo fuerte [41] | Una negra [42] |
| Tempo | Moderado [41] | «Algo más rápida» que la gavota; carácter de «contento y agrado» (Mattheson, 1739) [42] |
| Forma | Binaria; con *musette* (pedal de gaita) da A–B–A [41]; *gavotte en rondeau* (Bach, BWV 1006) [41] | Binaria, en pareja (I–II) en las suites de Bach [42] |

```lilypond
\fixed c' { \time 2/2 \partial 2 g4( a) | b2 d'4( c') | b2 }                 % gavota
\fixed c' { \time 2/2 \partial 4 d'4 | g'4-. g'-. a'8( g') fis'( e') | d'2 r4 }   % bourrée
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | *Détaché* ligero en la mitad superior del arco; dobles cuerdas con cuerda al aire en la *musette* (`cuerdas.md` §4) [P] |
| Piano | Imitación: en Martini, el piano retoma la cabeza del violín medio compás después y una octava más grave (M-1785, cc. 1–2); bajo caminante en negras [P] |
| Errores | Gavota que empieza en el tiempo fuerte sin quererlo: pierde la anacrusa de medio compás [41] y suena a marcha [P]; *musette* sin pedal [P] |
| Modelos | Popper, *Gavota* op. 23 n.º 2 en re mayor [13]; Gossec, *Gavota* en re [41]. Mutopia: Martini, *Gavotte* para violín y piano (M-1785); Bach, BWV 1006 (M-1471) y BWV 1012, gavotas I y II (M-1506 y M-1507); bourrées en las suites BWV 1009 (M-890) y 1010 (M-518), *Tempo di Borea* en BWV 1002 (M-180) y suites inglesas (M-85, 86, 82, 83) |

## 6. Moto perpetuo

| Dato | Valor |
|---|---|
| Definición | «Figuración rápida y mantenida, normalmente de notas de igual valor»; a menudo un bis virtuoso que acelera en cada repetición [43] |
| Modelos | Paganini, *Moto perpetuo* op. 11; Novácek, *Perpetuum mobile* (1895, violín y orquesta; Novácek, 1866–1900) [43][44]; Paganini, Capricho n.º 16, «entero *perpetuum mobile*» [43]; final de la Sonata n.º 2 de Chopin [43]. Popper, *Elfentanz* op. 39 (violonchelo; Rahter, 1881) [13][54] |
| Tempo | Semicorcheas a ♩ = 126–144 [P] (`tempo.techo`); ≈ 2–3 min [P] |

```lilypond
\fixed c' { \time 2/4 a16 c' e' a' e' c' a c' | b16 d' gis' b' gis' d' b d' | }
```

| Aspecto | Qué hacer |
|---|---|
| Cuerda | *Spiccato* o *sautillé* [49]; cruces de cuerda (Capricho n.º 2: *détaché* con cruces de cuerdas no adyacentes) [45]; *bariolage* (`cuerdas.md` §5). La línea esconde una melodía en las notas acentuadas [P] |
| Piano | Acordes cortos en las partes, nunca semicorcheas que compitan con las de la cuerda; el piano marca la armonía y el fraseo [P] |
| Armonía | Ritmo armónico regular que se acelera hacia la cadencia; secuencias de 2–3 eslabones (`anticliches.md`); modulaciones para renovar [43] [P] |
| Tensión | Subida de registro y dinámica, cambio de figura (de arpegio a escala) y final en el agudo [P] |
| Errores | Notas sin dirección melódica (el «ejercicio»); ninguna respiración en 2 min; repetición sin cambio de armonía [P] |
| Mutopia | Paganini, caprichos 1, 2, 3, 23 y 24 (M-995, 996, 1459, 1999 y 2000); Chopin, op. 35, IV (M-1727) |

## 7. Marcha y capricho

| | Marcha | Capricho |
|---|---|---|
| Definición | 4/4, 2/2, 6/8 o 2/4; ≈ 120 pulsos/min; secciones de 16 o 32 compases; trío, a menudo en la subdominante (en menor, en la relativa mayor) [46] | Forma libre, carácter vivo [47]; «rápido, intenso y a menudo virtuoso» [47] |
| Firma | Puntillos y acentos en el tiempo fuerte (esquema abajo) [P] | Libre: las ideas cambian por episodios [P] |
| Modelos | Mutopia: Chaikovski, op. 39/5 (M-1806); Grieg, *Troldtog* op. 54/3 (M-2014) | Paganini, *24 caprichos* (1802–1817) [45]; Mendelssohn, *Rondo capriccioso* [47]; Saint-Saëns, op. 28 [19] |

```lilypond
\fixed c' { \time 2/4 c'8. c'16 e'8. g'16 | c''4-> r4 | }
\fixed c  { \clef bass \time 2/4 c4-> <e g>8-. q-. | g,4-> <d f g>8-. q-. | }
```

Errores [P]: en la marcha, un trío sin cambio de color ni de textura; en el capricho, la libertad
como excusa para no tener un tema que vuelva.

## 8. Cómo elegir y planificar

### 8.1 Violín o violonchelo

| Carácter | Violín | Violonchelo |
|---|---|---|
| *Humoresque* | Sí: arreglos de época [1b][3] | Sí: el editor original ya publicó uno [3] |
| Tarantela | Sí (Wieniawski [9]) | Sí (Popper [12]); el *spiccato* rápido es más pesado en las cuerdas graves: subir a la cuerda La [P] |
| Rondó | Sí (Saint-Saëns [19], Beethoven [20]) | Sí; sin modelos para dúo en Mutopia [P] |
| Scherzo | Sí | Sí (Beethoven op. 69 [25]) |
| Mazurca y polonesa | Sí (Wieniawski [40]) | Sí (Popper [13]; Chopin op. 3 [39]) |
| Csárdás | Sí, el repertorio natural (Monti [31], Sarasate [36]) | Sí (Popper op. 68 [13]); armónicos más fáciles (`cuerdas.md` §3) [P] |
| Moto perpetuo | Sí (Paganini, Novácek [43]) | Sí (*Elfentanz* [13]); tempo algo menor [P] |
| Gavota y bourrée | Sí (Martini, M-1785) | Sí (Bach, BWV 1009–1012; Popper [13]) |

### 8.2 Duraciones (2–4 minutos)

Compases = minutos × tempo ÷ pulsos por compás (`forma.md` §4). Los tempos son los de cada sección
anterior; los marcados `[P]`, orientativos.

| Carácter | Tempo de cálculo | 2 min | 3 min | 4 min |
|---|---|---|---|---|
| *Humoresque* (2/4) | ♩ = 48 [4] | 48 | 72 | 96 |
| Tarantela (6/8) | ♩. = 144 [P] | 144 | 216 | 288 |
| Rondó (2/4) | ♩ = 132 [P] | 132 | 198 | 264 |
| Scherzo (3/4, a uno) | ♩. = 90 [P] | 180 | 270 | 360 |
| Mazurca (3/4) | ♩ = 132 (M-1687) | 88 | 132 | 176 |
| Vals vienés (3/4) | 59 compases/min [28] | 118 | 177 | 236 |
| Csárdás (2/4; *lassú* ♩ = 56 y *friss* ♩ = 144) [P] | mitad del tiempo en cada uno | 100 | 150 | 200 |
| Moto perpetuo (2/4, semicorcheas) | ♩ = 138 [P] | 138 | 207 | 276 |
| Marcha (2/4) | ♩ = 120 [46] | 120 | 180 | 240 |

Los caracteres rápidos llevan **muchos más compases** que los lentos: hay que planificar más material
(episodios, variaciones), no estirar el mismo [P].

### 8.3 Qué da «entidad de obra»

| Criterio | Comprobación en el plan (F3) |
|---|---|
| Contraste de secciones | Al menos una sección en otro modo o tonalidad **y** con otra textura y otro golpe de arco (*Humoresque*: el menor [4]; tarantela: *Maggiore* y *Cantabile* [10]; scherzo: trío [22]) |
| Desarrollo | El material de A vuelve: literal en el estribillo, con un cambio colocado; fragmentado en la retransición y comprimido en la coda (`forma.md` §6) [P]. |
| Virtuosismo dosificado | Un recurso nuevo por sección, no todos a la vez [P]. Monti concentra los armónicos en *Meno, quasi lento* [31]; Wieniawski, la cadencia de un solo arco en el *Maggiore* [10] |
| Agógica planificada | Paradas antes de la *stretta* (M-923), bloques de tempo (Monti [31]) y *rubato* en los caracteres líricos |
| Coda | Real: *stretta* [48], recuerdo del estribillo o *accelerando*. La del *alla turca* ocupa una cuarta parte de la pieza (M-108) |
| Papel del piano | Diálogo y relevo (`piano.md` §6), no un acompañamiento de organillo (§0) [P] |

En `plan.toml`, cada sección lleva **carácter, golpe de arco y figura de piano**; dos secciones
seguidas no comparten las tres [P].

## 9. Ediciones de Mutopia para el corpus

Todos los compositores murieron hace más de 80 años. Las licencias son de dominio público o
Creative Commons BY / BY-SA (libres; BY-SA exige atribución y compartir igual). URL:
`https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=<id>`. Comprobado el 14-12-2026 [52].

| Carácter | Obra | id | Licencia |
|---|---|---|---|
| Tarantela | Beethoven, op. 47, III *Presto* (violín y piano) | 923 | Dominio público |
| Rondó | Mozart, K. 331, III *alla turca* | 108 | Dominio público |
| Rondó | Beethoven, op. 13, III; op. 129; op. 61, III; op. 18/4, IV | 296, 498, 1165, 793 | Dominio público |
| Rondó | Mozart, K. 478 | 499 | Dominio público |
| Scherzo | Beethoven, op. 69, *Scherzo* (violonchelo y piano) | 684 | Dominio público |
| Scherzo | Mendelssohn, op. 16/2; Octeto op. 20 | 1653; 612 | DP; CC BY-SA 4.0 |
| Mazurca | Chopin, op. 6/1; op. 33/1 | 1687; 1682 | CC BY 3.0 |
| Vals | Chopin, op. 64/1; op. 69/2. Brahms, op. 39/10; op. 39/15 | 483, 511; 2164, 794 | Dominio público |
| Húngara | Schubert, *Ungarische Melodie* D. 817 | 758 | Dominio público |
| Polonesa | Bach, BWV Anh. 117a, 117b, 119 y 128 | 1013, 1015, 1016, 1615 | Dominio público |
| Gavota | Martini, *Gavotte* (violín y piano) | 1785 | CC BY-SA 3.0 |
| Gavota | Bach, BWV 1006; BWV 1012 I y II | 1471; 1506, 1507 | CC BY-SA 3.0 |
| Bourrée | Bach, BWV 1009; 1010; 1002; suites inglesas 1 y 2 | 890; 518; 180; 85, 86, 82, 83 | Dominio público |
| Moto perpetuo y capricho | Paganini, caprichos 1, 2, 3, 23 y 24 | 995, 996, 1459, 1999, 2000 | CC BY-SA 3.0 / 4.0 |
| Moto perpetuo | Chopin, op. 35, IV | 1727 | Dominio público |
| Marcha | Chaikovski, op. 39/5; Grieg, op. 54/3 | 1806; 2014 | Dominio público |

**No están en Mutopia:** la *Humoresque* de Dvořák; las tarantelas de Popper, Wieniawski, Chopin y
Saint-Saëns; el *Rondo capriccioso*; Monti; las *Danzas húngaras* de Brahms; Novácek y el op. 11
de Paganini; Popper (todas sus piezas). Están en IMSLP, en ediciones de dominio público
[1b][12][14][54].

## Fuentes

Las páginas de Wikipedia se consultaron en diciembre de 2026; se cita como autor «Wikipedia».

1. Wikipedia (2026), «Humoresques (Dvořák)», https://en.wikipedia.org/wiki/Humoresques_(Dvo%C5%99%C3%A1k)
1b. IMSLP (2026), «8 Humoresques, Op.101 (Dvořák)», https://imslp.org/wiki/8_Humoresques,_Op.101_(Dvo%C5%99%C3%A1k,_Anton%C3%ADn)
2. Antonín Dvořák (sitio de la obra, 2026), «Humoresques, Op. 101, B187», https://www.antonin-dvorak.cz/en/work/humoresques-op101-b187/
3. C. Schaper y U. Scheideler (2018), posfacio de la ed. Henle HN 1086, https://www.henle.de/us/Humoresque-G-flat-major-op.-101-no.-7/HN-1086
4. Flutetunes (2026), «Humoresque No. 7», https://www.flutetunes.com/tunes.php?id=303
5. Wikipedia (2026), «Humoresken (Dvořák)», https://de.wikipedia.org/wiki/Humoresken_(Dvo%C5%99%C3%A1k)
6. Wikipedia (2026), «Tarantella», https://en.wikipedia.org/wiki/Tarantella
7. Wikipedia (2026), «Saltarello», https://en.wikipedia.org/wiki/Saltarello
8. Wikipedia (2026), «Tarantelle (Chopin)», https://en.wikipedia.org/wiki/Tarantelle_(Chopin)
9. G. Henle Verlag (2026), «Wieniawski, Scherzo-Tarantella g minor op. 16», HN 553, https://www.henle.de/en/Scherzo-Tarantella-g-minor-op.-16/HN-553
10. Sociedad Musical H. Wieniawski (2026), «Scherzo-Tarantelle Op. 16», https://wieniawski.com/scherzo_tarantella_op_16.html
11. Wikipedia (2026), «Scherzo Tarantelle», https://en.wikipedia.org/wiki/Scherzo_Tarantelle
12. IMSLP (2026), «Tarantella, Op.33 (Popper)», https://imslp.org/wiki/Tarantella,_Op.33_(Popper,_David)
13. Wikipedia (2026), «David Popper», https://en.wikipedia.org/wiki/David_Popper
14. IMSLP (2026), «Tarantelle, Op.6 (Saint-Saëns)», https://imslp.org/wiki/Tarantelle,_Op.6_(Saint-Sa%C3%ABns,_Camille); tonalidad en Hollywood Bowl (2026), https://www.hollywoodbowl.com/musicdb/pieces/6143/tarantelle-in-a-minor-for-flute-clarinet-and-piano-op-6
15. Wikipedia (2026), «Symphony No. 4 (Mendelssohn)», https://en.wikipedia.org/wiki/Symphony_No._4_(Mendelssohn)
16. Wikipedia (2026), «Violin Sonata No. 9 (Beethoven)», https://en.wikipedia.org/wiki/Violin_Sonata_No._9_(Beethoven)
17. Wikipedia (2026), «Rondo», https://en.wikipedia.org/wiki/Rondo
18. Wikipedia (2026), «Piano Sonata No. 11 (Mozart)», https://en.wikipedia.org/wiki/Piano_Sonata_No._11_(Mozart)
19. Wikipedia (2026), «Introduction and Rondo Capriccioso», https://en.wikipedia.org/wiki/Introduction_and_Rondo_Capriccioso
20. Wikipedia (2026), «Violin Concerto (Beethoven)», https://en.wikipedia.org/wiki/Violin_Concerto_(Beethoven)
21. Wikipedia (2026), «Piano Trio No. 39 (Haydn)», https://en.wikipedia.org/wiki/Piano_Trio_No._39_(Haydn)
22. Wikipedia (2026), «Scherzo», https://en.wikipedia.org/wiki/Scherzo
23. Wikipedia (2026), «Octet (Mendelssohn)», https://en.wikipedia.org/wiki/Octet_(Mendelssohn)
24. Wikipedia (2026), «A Midsummer Night's Dream (Mendelssohn)», https://en.wikipedia.org/wiki/A_Midsummer_Night%27s_Dream_(Mendelssohn)
25. Wikipedia (2026), «Cello Sonata No. 3 (Beethoven)», https://en.wikipedia.org/wiki/Cello_Sonata_No._3_(Beethoven)
26. Wikipedia (2026), «Mazurka», https://en.wikipedia.org/wiki/Mazurka
27. Wikipedia (2026), «Waltz», https://en.wikipedia.org/wiki/Waltz
28. Wikipedia (2026), «Viennese waltz», https://en.wikipedia.org/wiki/Viennese_waltz
29. Wikipedia (2026), «The Blue Danube», https://en.wikipedia.org/wiki/The_Blue_Danube
30. Wikipedia (2026), «Csárdás», https://en.wikipedia.org/wiki/Cs%C3%A1rd%C3%A1s
31. Wikipedia (2026), «Csárdás (Monti)», https://en.wikipedia.org/wiki/Cs%C3%A1rd%C3%A1s_(Monti)
32. Wikipedia (2026), «Vittorio Monti», https://en.wikipedia.org/wiki/Vittorio_Monti
33. Wikipedia (2026), «Verbunkos», https://en.wikipedia.org/wiki/Verbunkos
34. Wikipedia (2026), «Hungarian Dances (Brahms)», https://en.wikipedia.org/wiki/Hungarian_Dances_(Brahms)
35. Wikipedia (2026), «Hungarian minor scale», https://en.wikipedia.org/wiki/Hungarian_minor_scale
36. Wikipedia (2026), «Zigeunerweisen», https://en.wikipedia.org/wiki/Zigeunerweisen
37. Wikipedia (2026), «Polonesa», https://es.wikipedia.org/wiki/Polonesa
38. Wikipedia (2026), «Polonaise», https://en.wikipedia.org/wiki/Polonaise
39. Wikipedia (2026), «Introduction and Polonaise brillante (Chopin)», https://en.wikipedia.org/wiki/Introduction_and_Polonaise_brillante_(Chopin)
40. Wikipedia (2026), «Henryk Wieniawski», https://en.wikipedia.org/wiki/Henryk_Wieniawski
41. Wikipedia (2026), «Gavotte», https://en.wikipedia.org/wiki/Gavotte
42. Wikipedia (2026), «Bourrée», https://en.wikipedia.org/wiki/Bourr%C3%A9e
43. Wikipedia (2026), «Perpetuum mobile», https://en.wikipedia.org/wiki/Perpetuum_mobile
44. Wikipedia (2026), «Ottokar Nováček», https://en.wikipedia.org/wiki/Ottokar_Nov%C3%A1%C4%8Dek
45. Wikipedia (2026), «24 Caprices for Solo Violin (Paganini)», https://en.wikipedia.org/wiki/24_Caprices_for_Solo_Violin_(Paganini)
46. Wikipedia (2026), «March (music)», https://en.wikipedia.org/wiki/March_(music)
47. Wikipedia (2026), «Capriccio (music)», https://en.wikipedia.org/wiki/Capriccio_(music)
48. Wikipedia (2026), «Stretto», https://en.wikipedia.org/wiki/Stretto
49. Wikipedia (2026), «Spiccato», https://en.wikipedia.org/wiki/Spiccato
50. Wikipedia (2026), «Martelé (bowstroke)», https://en.wikipedia.org/wiki/Martel%C3%A9_(bowstroke)
51. Wikipedia (2026), «Glossary of musical terminology» (*jeté*, *saltando*), https://en.wikipedia.org/wiki/Glossary_of_musical_terminology
52. Mutopia Project (2026), fichas `piece-info.cgi?id=<id>` de la §9 y partituras PDF consultadas: M-108, M-684, M-923, M-1653, M-1687, M-1785, https://www.mutopiaproject.org/
53. Este repositorio: `forma.md`, `piano.md`, `cuerdas.md`, `enganche.md`, `anticliches.md`.
54. IMSLP (2026), «Elfentanz, Op.39 (Popper)», https://imslp.org/wiki/Elfentanz,_Op.39_(Popper,_David)
