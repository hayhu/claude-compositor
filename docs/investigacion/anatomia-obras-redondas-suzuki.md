# Anatomía de las obras «redondas»: los libros Suzuki de violonchelo (14-12-2026)

**Pregunta del usuario.** ¿Qué hace que una obra clásica conocida sea «completa, redonda», y no solo
«música que parece que está bien»?

**Esta parte del estudio** cubre los libros Suzuki de violonchelo, volúmenes 3 a 9
(`repertorio/fuentes/suzuki/Libros Cello/`). Las otras fuentes (violín, música de cámara) van en
estudios aparte.

**Hipótesis de partida, para comprobar:** nuestras obras tienen demasiadas secciones e ideas, poca
repetición y demasiada elaboración, y las piezas queridas son más económicas.

**Veredicto, con las cifras de abajo:**
- **Se confirma con fuerza en la repetición literal.** En la mediana de las piezas Suzuki, la mitad de
  lo que se oye es repetición nota por nota de algo ya oído. En las nuestras es el 2–14 %.
- **Se confirma en el tempo, en la frase y en el final:**
  - las piezas Suzuki tienen un solo tempo; las nuestras, de 2 a 5 zonas de tempo;
  - en las Suzuki, el 92 % de las frases son de 4 u 8 compases; en las nuestras, la mitad son irregulares;
  - las codas Suzuki son cortas y no traen nada nuevo.
- **Se confirma a medias en las secciones:**
  - a escala grande (A–B–A), las nuestras cambian de sección el doble de a menudo (cada 25–40 s frente a
    56 s de mediana);
  - pero un rondó de verdad (Bréval) también cambia de material cada 20–30 s. Lo que lo hace
    redondo es que **el estribillo vuelve idéntico**, no que tenga menos secciones.
- **Se confirma poco en el número de ideas:** 1,3–2,1 ideas por minuto en las nuestras, frente a 1,1 de
  mediana (0,4–1,9) en las Suzuki.
- **La diferencia de fondo es otra.** Nuestras obras ahorran en el material abstracto: todo sale de una
  célula. Pero gastan en la superficie: cada vuelta llega reharmonizada, cambiada de instrumento o
  adornada. Las piezas Suzuki hacen lo contrario: pocas cosas, y cada una se oye **igual** varias veces.

---

## 1. Método

**Fuente.** Las ediciones escaneadas (PDF sin capa de texto) se pasaron a imagen y se leyeron página a
página. Son la parte de violonchelo de los volúmenes 3, 4 y 6–9, y el libro de acompañamiento de piano del
volumen 5. Los volúmenes 4, 6, 7 y 8 traen también la reducción de piano al final.
- No se copia ningún pasaje.
- Las alturas que se citan son aproximadas («≈») porque salen de la lectura de la partitura y no de una
  transcripción.
- Los MP3 de la carpeta solo se usaron para medir la duración (`ffprobe`). Claude no los oye.

**Medidas de las piezas Suzuki.** Se hicieron a mano, por frases, sobre la forma **tal como se oye**: con
las repeticiones de `||: :||` y los *Da capo* desarrollados.

| Medida | Qué cuenta |
|---|---|
| **Literal** | Compases oídos que repiten nota por nota algo ya oído (también la vuelta tras una barra de repetición o un *D.C.*) |
| **Variada** | La idea es reconocible pero ha cambiado: secuencia, final de frase distinto, otra octava, adornos |
| **Nueva** | El resto |
| **Ya oído** | Literal + variada |
| **Ideas** | Temas o figuras con frase propia que el oyente percibe como distintos |
| **Bloques** | Secciones formales a la escala A–B–A (tema, episodio, trío, coda). Las transiciones de menos de 8 compases se suman a la sección siguiente |
| **Clímax %** | Posición del punto culminante principal sobre los compases escritos |

Duraciones:
- de los MP3 cuando los hay (Berceuse, Humoresque, Chanson triste, Largo de Vivaldi, El cisne, Élégie);
- si no, estimadas por el tempo y marcadas «est.».

**Medidas de nuestras obras.** Se calcularon con un script sobre `salida/<obra>/<obra>.eventos.tsv`, más
el `plan.toml`:
- ámbito, intervalos y figuras: de la línea melódica (la nota más aguda de cada ataque);
- **repetición literal en bloque**: compases que forman parte de un tramo de **2 o más compases seguidos**
  idéntico (alturas y ritmo) a un tramo anterior, en la melodía o en la mano derecha del piano (para
  contar el tema cuando lo lleva el piano);
- aparte se cuentan los tramos repetidos a la octava y los transportados con el mismo ritmo.

Además, para comparar con el mismo criterio, se estimó a mano la parte «variada» de nuestras obras a partir
del plan. Una vuelta reharmonizada o en otro instrumento cuenta como variada.

**Límites:**
- Las cifras de las piezas Suzuki son estimaciones de lectura (±5–10 puntos).
- Las nuestras, en cambio, están medidas.
- La diferencia en la repetición literal (50 % frente a 2–14 %) es mucho mayor que ese error.

---

## 2. Inventario de los volúmenes 3 a 9

| Vol. | Pieza | Autor | Carácter |
|---|---|---|---|
| 3 | Berceuse (*Wiegenlied*) | F. Schubert | canción de cuna, 4/4, Moderato; 20 c. |
| 3 | Gavotte | J.-B. Lully | danza galante, Allegretto |
| 3 | Minuet | L. Boccherini | minueto de salón con trío, *Moderato e grazioso* |
| 3 | Scherzo | C. Webster | perpetuo en semicorcheas, Presto, con un *Meno mosso* central |
| 3 | Minuet in G | L. van Beethoven | minueto con trío, Allegretto |
| 3 | Gavotte in C minor | J. S. Bach | gavota barroca en semicorcheas, Andante |
| 3 | Minuet No. 3 | J. S. Bach | minueto con trío (*Tempo I* al final) |
| 3 | Humoresque | A. Dvořák | pieza de salón *Poco lento e grazioso*, 2/4, con un centro en menor |
| 3 | La Cinquantaine («Air in the olden style») | G. Marie | aire de salón «a la antigua», Andantino, con trío en mayor |
| 3 | Allegro moderato | J. S. Bach | movimiento barroco en corcheas |
| 3 | (tonalización) Moon over the Ruined Castle | R. Taki | canción japonesa, ejercicio de posiciones |
| 4 | Sonata en do mayor op. 40 n.º 1: Allegro y Rondo grazioso | J.-B. Bréval | sonata clásica francesa; el rondó en 6/8 |
| 4 | Sonata en mi menor op. 1 n.º 2: Adagio y Allegro | B. Marcello | sonata barroca |
| 4 | Minuetos 1 y 2 de la Suite BWV 1007 | J. S. Bach | minuetos para violonchelo solo |
| 4 | Chanson triste op. 40 n.º 2 (tonalización) | P. I. Chaikovski | canción lírica en sol menor, *Allegro non troppo* (canta lenta) |
| 4 | Estudio, escalas, clave de tenor | S. Suzuki | ejercicios |
| 5 | Sonata n.º 5 en mi menor (Largo, Allegro, Largo, Allegro) | A. Vivaldi | sonata da chiesa barroca |
| 5 | Danse rustique op. 20 n.º 5 | W. H. Squire | danza de salón rápida en fa, Allegro |
| 5 | Concierto n.º 4, 3.er mov. | G. Goltermann | finale romántico de concierto, Allegro molto |
| 5 | Arioso (Cantata BWV 156) | J. S. Bach | aria lenta, Adagio |
| 6 | The Swan (*Le Cygne*) | C. Saint-Saëns | canción lenta, *Andantino grazioso*, 6/4 |
| 6 | Allegro del Concierto op. 3 n.º 9 | A. Vivaldi | ritornello barroco en re |
| 6 | Tarantella op. 23 | W. H. Squire | danza virtuosa en re menor, 6/8, con un trío en mayor y una coda Presto |
| 6 | Rondo del Concierto n.º 2 en re | J.-B. Bréval | rondó clásico, Allegretto |
| 6 | Allegro del Concierto para dos violonchelos RV 531 | A. Vivaldi | ritornello barroco en sol menor |
| 7 | Largo y Allegro de la Sonata en sol menor | H. Eccles | sonata barroca |
| 7 | Bourrées I y II de la Suite BWV 1009 | J. S. Bach | danza para violonchelo solo |
| 7 | Gavotte op. 23 n.º 2 | D. Popper | gavota de concierto, «Lively», con trío *Mosso* |
| 7 | Sicilienne | M. T. von Paradis (arr. Dushkin) | siciliana lenta, 6/8, Andantino |
| 8 | Sonata en sol mayor (Allegro, Grave, Vivace) | G. B. Sammartini | sonata del primer clasicismo |
| 8 | Allegro appassionato op. 43 | C. Saint-Saëns | pieza de concierto romántica, 2/4 |
| 8 | Élégie op. 24 | G. Fauré | elegía, *Molto adagio*, do menor |
| 8 | Scherzo op. 12 | D. van Goens | perpetuo virtuoso, *Vivace molto*, con un *Cantando* central |
| 9 | Concierto en do mayor Hob. VIIb:1 (Moderato, Adagio, Allegro molto) | J. Haydn | concierto clásico (más tonalización y estudios) |

El volumen 9 recomienda como complemento el Scherzo de Van Goens, la *Rapsodia húngara* de Popper y el
*Kol Nidrei* de Bruch, que no vienen en el libro.

---

## 3. Las 14 piezas analizadas

La muestra combina:
- **lentas y cantables:** Berceuse, Chanson triste, El cisne, Élégie, Sicilienne;
- **sonatas barrocas lentas:** Vivaldi, Eccles;
- **danzas y piezas de salón:** Minueto de Boccherini, Humoresque, La Cinquantaine, Gavotte de Popper;
- **un rondó clásico:** Bréval;
- **danzas y piezas de concierto virtuosas:** Tarantella de Squire, Allegro appassionato de Saint-Saëns.

### 3.1 Berceuse — Schubert (vol. 3)

Sol mayor, 4/4, Moderato. Escritos 20 c.; oídos 36 c.; ≈ 99 s.
- **Forma:** a (1–4), a′ (5–8), b (9–12, mf), a′ (13–16 = 5–8 literal), todo repetido, y una codetta de 4 c.
  (17–20) sobre notas tenidas, pp.
- **Proporciones:** 16 c. de canción ×2 (89 %) y codetta del 11 %.
- **Economía:** 2 ideas.
  - Oído: literal 56 %, variada 11 %, nueva 33 %.
- **Frase:** 4 + 4 + 4 + 4, todas cuadradas.
- **Plan tonal:** 1 tonalidad (b se apoya en la dominante).
- **Melodía:**
  - ámbito ≈ re3–mi4 (una 9.ª), en el registro medio-tenor;
  - cima en la frase b, en el centro de la pieza (≈ 45–60 %);
  - grados ≈ 60 %, notas repetidas ≈ 15 %.
- **Ritmo:** 4–5 figuras: blanca, negra, corchea, negra con puntillo; domina el par «blanca–blanca» y el
  giro de corcheas.
- **Empieza** con el tema en el c. 1. **Termina** con una nota tenida sobre la tónica.
- **Por qué es redonda:**
  - Es una sola idea dicha cuatro veces (AABA), con una sola desviación de 4 compases.
  - Al repetirse entera, el oyente ya la conoce la segunda vez.
  - La codetta no añade material: solo detiene el movimiento.

### 3.2 Minueto — Boccherini (vol. 3)

Re mayor, 3/4, *Moderato e grazioso*. Escritos 44 c.; oídos ≈ 108 c. (repeticiones + *D.C. al Fine*);
≈ 180 s (est.).
- **Forma:**
  - minueto: A (1–8, repetido) y B (9–12, pedal de dominante, + 13–20 = vuelta literal de 1–8), repetido;
  - trío en sol mayor: a (21–28, repetido) y b (29–36, notas repetidas en staccato) + a′ (37–44),
    repetido;
  - *D.C.* del minueto.
- **Economía:** 4 ideas.
  - Oído: literal 69 %, variada 7 %, nueva 23 %.
- **Frase:** 8 = 4 + 4; B = 4 + 8; todo múltiplo de 4.
- **Plan tonal:** 2 tonalidades (I y IV en el trío).
- **Melodía:**
  - ámbito ≈ re2–re4;
  - mucha nota repetida en el trío (≈ 20 %), grados ≈ 50 %.
- **Ritmo:** 5–6 figuras; la célula de grupeto en fusas + corchea con puntillo identifica el tema.
- **Empieza** con el tema en anacrusa (c. 1). **Termina** con el final del minueto (*Fine*), sin coda.
- **Por qué es redonda:**
  - Es la forma ternaria de danza llevada al extremo: un tema de 8 compases que suena 6 veces.
  - El contraste (trío) es de tonalidad vecina y del mismo tempo.
  - La sorpresa es mínima. La satisfacción viene del regreso.

### 3.3 Humoresque — Dvořák (vol. 3)

Re mayor (original en sol bemol), 2/4, *Poco lento e grazioso*. Escritos 56 c.; oídos 64 c.; ≈ 171 s.
- **Forma (oída):**

| Sección | Compases | Material |
|---|---|---|
| A | 1–8, repetido | a 4 + a′ 4 |
| B | 9–16 | b 4 + b′ 4 |
| A | 17–24 | a, y a″ que gira al menor |
| C | 25–40 | re menor, f: c 4 + c′ 4 + d 4 + d′ 4, *largamente*, calderón en el agudo |
| A | 41–48 | = 17–24 |
| B | 49–56 | = 9–16, pp |

- **Proporciones:** C = 25 % del tiempo.
- **Clímax:** c. 39–40, la nota más aguda (≈ si♭4, en 7.ª posición) con calderón: **72 %** (73 % de lo oído).
- **Economía:** 3 ideas (a, b, c).
  - Oído: literal 47 %, variada 28 %, nueva 25 %.
- **Frase:** 4 + 4 sin excepción (100 %).
- **Plan tonal:** 2 (Re, re menor, con un toque del relativo Fa en d).
- **Melodía:**
  - ámbito ≈ sol2–si♭4; registro dominante re3–re4;
  - la cima suena una sola vez;
  - grados ≈ 55 %, saltos ≈ 40 % (terceras del puntillo).
- **Ritmo:** ≈ 6 figuras; el puntillo de semicorchea con silencio domina la mitad de los compases de A.
- **Tempo:** uno solo, con *rit.* / *a tempo* en las cesuras.
- **Empieza** con el tema en el c. 1, p *leggiero*. **Termina** con la frase b, pp, con calderón. No hay
  coda: el final es una frase ya oída.
- **Por qué es redonda:**
  - Dos frases de 8 compases (a, b) se oyen tres veces cada una, siempre iguales.
  - El único contraste (C) es el mismo tempo en el modo menor.
  - El clímax está justo antes del último regreso. Al volver A, el oyente «llega a casa» con algo
    que reconoce de inmediato.

### 3.4 La Cinquantaine — G. Marie (vol. 3)

La menor → La mayor, ¢, Andantino. Escritos 76 c.; oídos ≈ 153 c.; ≈ 220 s (est.).
- **Forma:**
  - **A**, en la menor:
    - a (1–8), a (9–16, = 1–6 literal + otro final);
    - entre barras de repetición: b (17–24, mf, agudo), b′ (25–32) y a (33–40 = 9–16).
  - **Trío**, en la mayor:
    - e (41–44, f, notas largas acentuadas) y f (45–51, *sotto voce*, notas repetidas en staccato);
    - e y f otra vez (52–63);
    - entre barras de repetición: g + f (64–76).
  - ***D.C. al Fine*:** se vuelve a tocar A.
- **Economía:** 4–5 ideas.
  - Oído: literal ≈ 71 %, variada ≈ 8 %, nueva ≈ 21 %.
- **Frase:** 8 = 4 + 4 en todo.
- **Plan tonal:** 2 (paso a la tónica mayor).
- **Melodía:**
  - ámbito ≈ mi3–la4, siempre en la cuerda La, en 3.ª–4.ª posición: registro tenor;
  - notas repetidas ≈ 30 % (el tema empieza con un salto y tres notas iguales).
- **Ritmo:** 5 figuras; el trío juega con negras repetidas.
- **Por qué es redonda:**
  - Hay dos tonalidades (menor y mayor), y casi todo se oye dos o tres veces.
  - El trío no se aleja: misma tónica, otro modo.
  - El *Da capo* garantiza que termine con lo primero que se oyó.

### 3.5 Rondo grazioso de la Sonata en do op. 40 n.º 1 — Bréval (vol. 4)

Do mayor, 6/8. Escritos y oídos 125 c.; ≈ 180 s (est.). Es el modelo más cercano a nuestro Rondó.
- **Forma (ABACA):**

| Sección | Compases | Material |
|---|---|---|
| A, estribillo | 1–15 | 4 + 4 + 7: la cadencia se alarga con un eco f/p y acordes |
| B, en Sol | 16–38 | tema cantable 16–26; figuración de semicorcheas 27–31, repetida literal en 33–37 |
| Transición | 39–50 | secuencia de un motivo corto, cromatismo, *rit.* |
| A | 51–65 | idéntico a 1–15 |
| C, en la menor → fa / re menor | 66–110 | melodía en blancas con puntillo (66–79), episodio con si♭ (80–90), figuración de semicorcheas parecida a la de B (91–100), retransición con *rit.* (101–110) |
| A | 111–125 | idéntico a 1–15 |

- **Proporciones:** el estribillo ocupa 45/125 = **36 %**. Las tres veces es idéntico. El episodio C
  (36 %) es el más largo.
- **Clímax:** el f del episodio C (c. 88–90): ≈ 71 %.
- **Economía:** 5 ideas.
  - Oído: literal ≈ 35 %, variada ≈ 16 %, nueva ≈ 49 %.
- **Frase:**
  - el estribillo, 4 + 4 + 7;
  - los episodios, en unidades de 4 con prolongaciones cadenciales;
  - ≈ 75 % cuadradas.
- **Plan tonal:** 4 (Do, Sol, la, Fa/re) con regreso a Do.
- **Melodía:**
  - ámbito ≈ do2–re4; casi todo entre mi3 y re4;
  - grados ≈ 60 %;
  - la apoyatura breve sobre la nota repetida es la firma del estribillo.
- **Tempo:** uno; solo *rit.* / *a tempo* antes de cada vuelta.
- **Empieza** con el tema en anacrusa. **Termina** con el estribillo y tres acordes.
- **Por qué es redonda:**
  - Por la escala fina (cada cambio de material) tiene tantos bloques como nuestro Rondó: unos 10, cada
    20–30 s.
  - Pero el estribillo vuelve **nota por nota** y en el mismo registro las tres veces.
  - Los episodios están hechos de secuencias sencillas que se repiten.
  - El oyente siempre sabe dónde está.

### 3.6 Chanson triste — Chaikovski (vol. 4)

Sol menor, 4/4, *Allegro non troppo* (canta despacio: ≈ 2,9 s por compás). Escritos y oídos 68 c.; ≈ 196 s.
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| A | 1–20 | a 1–8 (4 + 4, semicadencia) + a′ 9–20 (= 1–4 literal + 4 de subida mf + 4 de cadencia) |
| B | 21–40 | b 4 + b′ 4 + f en 29–32 + secuencia 33–36 + segunda cima 37 + *poco rit.* y nota larga en la dominante |
| A | 41–60 | idéntico a 1–20 |
| Coda | 61–68 | la cabeza de a (notas repetidas), pp → ppp |

- **Proporciones:** 29 / 29 / 29 / 12 %.
- **Clímax:** c. 31 (46 %) y su eco en el c. 37 (54 %).
- **Economía:** **2 ideas**, las dos hechas de **negras repetidas**.
  - Oído: literal ≈ 35 %, variada ≈ 21 %, nueva ≈ 44 %.
- **Frase:** todo en unidades de 4 (100 %).
- **Plan tonal:** 3 (sol menor, Si♭, do / Mi♭) y regreso.
- **Melodía:**
  - ámbito ≈ una 10.ª, en clave de tenor (≈ re3–sol4);
  - notas repetidas ≈ 35 %, grados ≈ 50 %, saltos ≈ 15 %.
- **Ritmo:** 4 figuras (redonda, blanca, negra, corchea); la célula «cuatro negras iguales» abre casi la
  mitad de los compases.
- **Tempo:** uno.
- **Empieza** con el tema en el c. 1. **Termina** con una coda de 8 compases (12 %) sobre la célula del tema.
- **Por qué es redonda:**
  - Dos ideas mínimas: una nota que se repite y un giro.
  - La reexposición es la primera parte entera, sin tocar.
  - La coda deshace el tema hasta el silencio.
  - Es una canción ABA que no pretende más.

### 3.7 Sonata n.º 5 en mi menor, I. Largo — Vivaldi (vol. 5)

Mi menor, 4/4, Largo, *con molto sentimento*. Escritos 16 c.; oídos 32 c.; ≈ 156 s.
- **Forma:** binaria, ||: 1–5 :||: 6–16 :||.
  - La 1.ª parte cadencia en la dominante.
  - La 2.ª parte pasa por sol mayor y la menor y vuelve a mi menor en el c. 13.
- **Clímax:** f en los c. 14–16 (≈ 90 %).
- **Economía:** **1 idea** (notas repetidas con mordente), más *Fortspinnung* en secuencias.
  - Oído: literal 50 % (las repeticiones), variada ≈ 16 %, nueva ≈ 34 %.
- **Frase:** 5 y 11 compases, irregulares, como corresponde a la *Fortspinnung* barroca.
- **Plan tonal:** 3–4 (mi, si, Sol, la).
- **Melodía:**
  - en clave de tenor: registro ≈ la3–la4;
  - notas repetidas ≈ 35 %, grados ≈ 45 %.
- **Ritmo:** 6 figuras; domina la corchea.
- **Empieza** con el tema en anacrusa. **Termina** con la cadencia de la 2.ª parte, con *rit.* la 2.ª vez.
- **Por qué es redonda:**
  - Es una sola célula, la nota que insiste, desplegada en dos arcos.
  - Cada arco se oye dos veces.
  - El lento **canta en el agudo del violonchelo**, no en el grave.

### 3.8 El cisne — Saint-Saëns (vol. 6)

Sol mayor, 6/4, *Andantino grazioso*. Escritos y oídos 27 c.; ≈ 170 s.
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| Introducción | 1 | el piano |
| A | 2–9 | a, 2–5: arpegio que baja + escala que sube a una nota larga aguda; a′, 6–9: = 2 + giro a si menor |
| B | 10–17 | 2 + 2 + 2 + 2: secuencias de la caída desde el agudo, mf → p |
| A′ | 18–21 | = 2–5 literal, que llega a la nota larga del c. 21, mf |
| Coda | 22–27 | bajada, *ritard., lento*, y la tónica aguda tenida, pp |

- **Proporciones:** 4 / 30 / 30 / 15 / 22 %.
- **Clímax:** la nota larga del c. 21, mf: **78 %**. La nota más aguda (≈ re5) es de paso en B.
- **Economía:** 1–2 ideas.
  - Oído: literal ≈ 15 %, variada ≈ 41 %, nueva ≈ 44 %.
  - Es poca repetición literal, pero **una sola figura de piano** (arpegios de semicorchea) suena de
    principio a fin.
- **Frase:** 4 + 4 | 2 + 2 + 2 + 2 | 4 + 6: la prolongación está en la coda.
- **Plan tonal:** 3 (Sol, si, mi / Re) y regreso.
- **Melodía:**
  - ámbito ≈ fa♯3–re5;
  - todo en clave de tenor, cuerdas La y Re;
  - grados ≈ 55 %, saltos ≈ 45 % (la caída en arpegio), sin notas repetidas.
- **Ritmo:** 5 figuras; el valor largo (blanca con puntillo, redonda con puntillo) ocupa la mitad del tiempo.
- **Tempo:** uno; solo *ritard.* / *lento* al final.
- **Empieza** con el tema tras un compás de piano. **Termina** con la coda (22 %), que no trae ideas
  nuevas y acaba en el agudo, pp.
- **Por qué es redonda:**
  - Una sola idea, una sola textura y un solo tempo.
  - El tema vuelve igual en el 67 % de la pieza, para llevar al único clímax.
  - El violonchelo canta en el registro tenor de principio a fin.
  - Es la prueba de que se puede variar poco y sin embargo no repetir mucho literalmente: basta con no
    añadir nada.

### 3.9 Élégie — Fauré (vol. 8)

Do menor, 4/4, *Molto adagio*. Escritos y oídos 53 c.; ≈ 367 s (MP3).
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| Introducción | 1 | el piano, acordes que palpitan |
| A | 2–22 | a 2–5 (lamento que baja, f); a 6–9 (= 2–5 literal, pp, eco); b 10–17 (sube, cresc., ff en el c. 16, en clave de tenor); a 18–21 (= 2–5, ppp) + 22 |
| B | 23–38 | corcheas en el grave, pp, en la♭ / re♭ (23–29); melodía *espressivo* con tresillos (30–33); carrera f / ff con fusas (34–38) |
| A′ | 39–46 | el tema **una octava arriba, ff** (clímax), que se derrumba hasta el do grave |
| Coda | 47–53 | fragmento del canto de B, pp → ppp, que acaba en el do grave |

- **Proporciones:** 2 / 40 / 30 / 15 / 13 %.
- **Clímax:** c. 39, ≈ **74 %**.
- **Economía:** 3–4 ideas.
  - Oído: literal 15 %, variada 25 %, nueva 60 %.
- **Frase:** 4 + 4, 4 + 4, 4 + 1; B, irregular.
- **Plan tonal:** 3 (do, La♭ / Re♭, do).
- **Melodía:**
  - ámbito ≈ do2–do5, tres octavas;
  - el tema vive en el registro medio (do3–mi♭4); el clímax, en el agudo; el final, en el grave;
  - grados ≈ 70 %.
- **Ritmo:** 7 figuras (con tresillos y fusas en B).
- **Tempo:** uno; solo *poco rit.*
- **Empieza** con el tema en el c. 2. **Termina** con una coda corta que recuerda B.
- **Por qué es redonda:**
  - Hay más desarrollo que en las demás, pero el tema se dice dos veces seguidas al empezar.
  - El tema vuelve una tercera vez antes del contraste.
  - El clímax es **el tema mismo**, en otro registro, no material nuevo.
  - El oyente reconoce el clímax como la culminación de lo que ya conoce.

### 3.10 Tarantella op. 23 — Squire (vol. 6)

Re menor → Re mayor → re menor, 6/8, *Allegro con spirito*, coda Presto. Escritos 236 c. (8 de piano solo);
oídos ≈ 268 c.; ≈ 225 s (est.).
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| Introducción de piano | 1–8 | |
| A, re menor | 9–72 | a 9–16 (escala en corcheas); a′ 17–24 (= 9–13 + subida cromática); b 24–31 (arpegio); b′ 32–41 (ff, el mismo b en dobles cuerdas); c 41–48 y c 49–56 (literal); d 56–60 (pedal de re con bordadura); escala 60–64; d 64–68; cierre 68–72 |
| B, Re mayor | 73–149 | f 73–80 (notas largas, mp); f′ 81–88 (f); f 89–96 (pp, staccato); f′ 97–104; g 105–120 y f 121–136, **repetido**; transición 138–149 |
| A | 150–212 | **idéntica a 9–72**, 63 compases |
| Coda | 213–236 | acordes dobles 213–220 y **Presto** 221–236 con la cabeza del tema a, ff → fff |

- **Proporciones (oídas):** introducción 3 %, A 24 %, B 42 %, A 24 %, coda 9 %.
- **Clímax:** al final (fff, 100 %); antes, ff en el c. 32 (14 %).
- **Economía:** 6–7 ideas, pero en 4 minutos.
  - Oído: literal ≈ 51 %, variada ≈ 12 %, nueva ≈ 36 %.
- **Frase:** 8 = 4 + 4 en casi todo (≈ 95 %).
- **Plan tonal:** 2 (tónica menor y mayor), con un paso breve por Fa.
- **Melodía:**
  - ámbito ≈ re2–re5;
  - grados ≈ 65 % (la escala de corcheas).
- **Ritmo:** 4 figuras; la corchea continua domina (≈ 70 %).
- **Tempo:** uno, y el Presto solo en los últimos 16 compases (6 %).
- **Empieza** con 8 compases de piano que fijan el paso (3 %); luego el tema. **Termina** con una coda
  sobre el tema a, acelerada.
- **Por qué es redonda:**
  - Es la forma más simple posible (A B A + coda) con la reexposición **sin un solo cambio**.
  - El contraste es el modo mayor de la misma tónica.
  - La aceleración se guarda para el final.
  - Pese a sus 7 ideas, la mitad de lo que se oye es repetición literal.

### 3.11 Gavotte op. 23 n.º 2 — Popper (vol. 7)

Re mayor, C, «Lively»; trío *Mosso* en re menor. Escritos 104 c.; oídos ≈ 199 c. (repetición +
*D.C. al Fine*); ≈ 4–5 min (est.).
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| A | 1–32 | a 1–8 (4 + 4); entre barras de repetición, b 9–23 (mordentes, ff, corcheas que corren) y a 24–31 |
| C | 33–46 | secuencias cromáticas y ecos en armónicos |
| a | 47–54 | literal, ff |
| a′ | 55–66 | variada, con calderón *lunga* |
| Cierre | 67–72 | acordes *saltato*, *pizz.*; *Fine* |
| Trío | 73–104 | t 73–76; t 77–80 (literal, p); dobles cuerdas 81–88; t 89–96; cierre 97–104 |
| *D.C.* | | se vuelve a tocar desde el principio hasta el *Fine* (1–72) |

- **Clímax:** el cierre ff antes del *Fine* (≈ 65 % de lo escrito).
- **Economía:** 5 ideas.
  - Oído: literal ≈ 66 %, variada ≈ 8 %, nueva ≈ 26 %.
- **Frase:** ≈ 90 % de 4 u 8 compases.
- **Plan tonal:** 3 (Re, La, re menor).
- **Melodía:**
  - ámbito ≈ re2 hasta armónicos de ≈ la5: es una pieza de exhibición;
  - notas repetidas en staccato ≈ 25 %.
- **Tempo:** dos (el trío *Mosso*).
- **Empieza** con el tema en anacrusa. **Termina** con el cierre de la gavota tras el *D.C.*
- **Por qué es redonda:**
  - El tema de 8 compases suena unas seis veces.
  - El trío es otra danza en la misma tónica.
  - El *Da capo* cierra el círculo.
  - La brillantez está en la técnica (armónicos, *saltato*), no en multiplicar las secciones.

### 3.12 Sicilienne — Paradis / Dushkin (vol. 7)

Mi♭ mayor, 6/8, Andantino. Escritos 31 c.; oídos ≈ 53 c.; ≈ 150 s (est.).
- **Forma:**

| Sección | Compases | Material |
|---|---|---|
| A | 1–11, repetido | a 4 + a′ 6, con cadencia en do menor (con si♮) |
| B | 12–24/25, repetido | c 12–13 = 14–15; secuencia de semicorcheas que baja tres veces (16–19); subida al la♭ agudo, f (22); cadencia |
| A′ | 26–31 | 1–3 literal + cadencia con *rit.*, pp |

- **Clímax:** c. 22: ≈ **71 %**.
- **Economía:** **2 ideas**.
  - Oído: literal ≈ 57 %, variada ≈ 17 %, nueva ≈ 26 %.
- **Frase:** 4 + 6 | 4 + 4 + 5 | 4 + 2: las prolongaciones siempre van al final de la frase.
- **Plan tonal:** 3 (Mi♭, do, La♭ / fa) y regreso.
- **Melodía:**
  - ámbito ≈ si♭2–la♭4; registro dominante sol3–mi♭4;
  - grados ≈ 60 %.
- **Ritmo:** 5 figuras; la célula de siciliana (corchea con puntillo, semicorchea, corchea) está en
  ≈ 60 % de los compases.
- **Tempo:** uno.
- **Empieza** con el tema en anacrusa. **Termina** con A′ abreviada: el tema y la cadencia, sin coda aparte.
- **Por qué es redonda:**
  - Es una binaria redondeada con las dos mitades repetidas.
  - Una célula rítmica la recorre entera.
  - El final es el principio.

### 3.13 Sonata en sol menor, Largo — Eccles (vol. 7)

Sol menor, C, Largo. Escritos 15 c.; oídos ≈ 30 c.; ≈ 140 s (est.).
- **Forma:** binaria repetida.
  - 1–6/7: entra con una nota larga aguda y semicorcheas que bajan; cadencia en la dominante.
  - 8–15/16: pasa por el relativo Si♭; la cima f en los c. 13–14; cadencia en sol menor.
- **Clímax:** ≈ 87 %.
- **Economía:** 1 idea.
  - Oído: literal 50 %, variada ≈ 13 %, nueva ≈ 37 %.
- **Frase:** 6 y 8, *Fortspinnung*.
- **Plan tonal:** 3 (sol, re, Si♭).
- **Melodía:** todo en clave de tenor (≈ fa♯3–do5).
- **Tempo:** uno.
- **Empieza** con la idea entera en el c. 1. **Termina** con la cadencia y un calderón.
- **Por qué es redonda:** una idea, dos arcos, cada uno dos veces, y el lento en el agudo cantable.

### 3.14 Allegro appassionato op. 43 — Saint-Saëns (vol. 8)

Si menor, 2/4, Allegro. Escritos y oídos ≈ 215 c.; ≈ 210 s (est.).
- **Forma (rondó de concierto):**

| Sección | Compases | Material |
|---|---|---|
| Introducción | 1–4 | el piano |
| A | 5–36 | el tema (corcheas picadas repetidas + bajada de semicorcheas, 5–8 = 9–12 en otro registro); expansión cantable 13–20; secuencias de tresillos 21–36 |
| C | 37–72 | acorde ff + línea de semicorcheas en clave de tenor (37–44 = 45–52 literal); escalas que suben, pp (61–65 = 67–71) |
| B | 73–86 | *più lento*, tresillos cantables |
| A | 87–116 | sempre p: el tema literal y su continuación |
| C′ | 117–156 | = 37–52 transportado, arpegios f |
| A | 157–183 | el tema f + las escalas, *leggiero* |
| Coda | 184–215 | *poco meno mosso*, *dolce* en tresillos, crescendo hasta ff y acordes |

- **Proporciones:** el tema **vuelve tres veces** (c. 5, 87, 157).
- **Clímax:** al final (ff, ≈ 96–100 %).
- **Economía:** 6 ideas.
  - Oído: literal ≈ 32 %, variada ≈ 19 %, nueva ≈ 50 %.
- **Frase:** ≈ 75 % en unidades de 4.
- **Plan tonal:** 4–5 (si, Re, Do / la, La…) y regreso.
- **Melodía:**
  - ámbito ≈ do2–si4;
  - notas repetidas ≈ 25 % en el tema.
- **Tempo:** tres zonas (Allegro, *più lento* de 14 c., *poco meno mosso* en la coda).
- **Por qué es redonda:**
  - De las 14 es la más parecida a nuestras obras: muchas secciones, ideas y tonalidades.
  - Aun así, el tema vuelve **tres veces igual** y los episodios se repiten por dentro (cada bloque
    de 8 compases se dice dos veces).
  - El único cambio de tempo dura 14 compases.

---

## 4. Tabla de medidas

### 4.1 Forma, economía y tiempo

| Pieza | Carácter | c. escritos / oídos | Dur. (s) | Bloques A-B-A | s / bloque | Ideas | Ideas / min | Literal % | Variada % | Nueva % | Ya oído % | Tema principal % del tiempo | Frases 4/8 % | Tonal. | Clímax % | Zonas de tempo | Coda % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Berceuse (Schubert) | cuna | 20 / 36 | 99 | 2 | 50 | 2 | 1,2 | 56 | 11 | 33 | 67 | 89 | 100 | 1 | ≈ 50 | 1 | 11 |
| Minueto (Boccherini) | danza | 44 / 108 | ≈ 180 | 3 | 60 | 4 | 1,3 | 69 | 7 | 23 | 76 | 56 | 100 | 2 | (trío) | 1 | 0 |
| Humoresque (Dvořák) | salón lento | 56 / 64 | 171 | 3 | 57 | 3 | 1,1 | 47 | 28 | 25 | 75 | 50 | 100 | 2 | 72 | 1 | 0 |
| La Cinquantaine (Marie) | salón | 76 / 153 | ≈ 220 | 3 | 73 | 4 | 1,1 | 71 | 8 | 21 | 79 | 68 | 100 | 2 | ≈ 35 | 1 | 0 |
| Rondo grazioso (Bréval) | rondó | 125 / 125 | ≈ 180 | 5 | 36 | 5 | 1,7 | 35 | 16 | 49 | 51 | 36 | 75 | 4 | 71 | 1 | 2 |
| Chanson triste (Chaikovski) | canción | 68 / 68 | 196 | 4 | 49 | 2 | 0,6 | 35 | 21 | 44 | 56 | 59 | 100 | 3 | 46 | 1 | 12 |
| Largo (Vivaldi) | barroco lento | 16 / 32 | 156 | 2 | 78 | 1 | 0,4 | 50 | 16 | 34 | 66 | 100 | 0 | 3–4 | ≈ 90 | 1 | 0 |
| El cisne (Saint-Saëns) | canción | 27 / 27 | 170 | 4 | 43 | 2 | 0,7 | 15 | 41 | 44 | 56 | 48 | 80 | 3 | 78 | 1 | 22 |
| Élégie (Fauré) | elegía | 53 / 53 | 367 | 4 | 92 | 4 | 0,7 | 15 | 25 | 60 | 40 | 40 | 60 | 3 | 74 | 1 | 13 |
| Tarantella (Squire) | danza virtuosa | 236 / 268 | ≈ 225 | 4 | 56 | 7 | 1,9 | 51 | 12 | 36 | 63 | 47 | 95 | 2 | 100 | 2 (Presto final, 6 %) | 9 |
| Gavotte (Popper) | danza de concierto | 104 / 199 | ≈ 270 | 3 | 90 | 5 | 1,1 | 66 | 8 | 26 | 74 | ≈ 45 | 90 | 3 | ≈ 65 | 2 (trío) | 3 |
| Sicilienne (Paradis) | siciliana | 31 / 53 | ≈ 150 | 3 | 50 | 2 | 0,8 | 57 | 17 | 26 | 74 | 49 | 50 | 3 | 71 | 1 | 0 |
| Largo (Eccles) | barroco lento | 15 / 30 | ≈ 140 | 2 | 70 | 1 | 0,4 | 50 | 13 | 37 | 63 | 100 | 0 | 3 | ≈ 87 | 1 | 0 |
| Allegro appassionato (Saint-Saëns) | concierto | 215 / 215 | ≈ 210 | 7 | 30 | 6 | 1,7 | 32 | 19 | 50 | 51 | ≈ 25 | 75 | 4–5 | 100 | 3 | 15 |
| **Mediana** | | | | **3–4** | **56** | **3,5** | **1,1** | **50** | **16** | **35** | **65** | **≈ 49** | **92** (sin las barrocas) | **3** | **72** | **1** | **2,5** (12,5 en las que tienen coda) |
| Rango | | | | 2–7 | 30–92 | 1–7 | 0,4–1,9 | 15–71 | 7–41 | 21–60 | 40–79 | 25–100 | 50–100 | 1–5 | 35–100 | 1–3 | 0–22 |

### 4.2 Melodía, ritmo y registro

Estimaciones de lectura.

| Pieza | Ámbito ≈ | Registro dominante | Clave | Grados / saltos / repetidas ≈ % | Figuras | Célula dominante (≈ % de compases) | Empieza el tema |
|---|---|---|---|---|---|---|---|
| Berceuse | re3–mi4 (9.ª) | medio-tenor | fa | 60 / 25 / 15 | 4–5 | blanca–blanca (50) | c. 1 |
| Minueto | re2–re4 | medio | fa | 50 / 30 / 20 | 6 | grupeto + puntillo (40) | c. 1 (anacrusa) |
| Humoresque | sol2–si♭4 | re3–re4 | fa | 55 / 40 / 5 | 6 | puntillo con silencio (50) | c. 1 |
| La Cinquantaine | mi3–la4 | tenor (cuerda La) | fa | 45 / 25 / 30 | 5 | salto + 3 notas iguales (40) | c. 1 |
| Rondo (Bréval) | do2–re4 | mi3–re4 | fa | 60 / 30 / 10 | 6 | apoyatura sobre nota repetida (35) | c. 1 |
| Chanson triste | re3–sol4 | tenor | tenor | 50 / 15 / 35 | 4 | 4 negras iguales (45) | c. 1 |
| Largo (Vivaldi) | la3–la4 | tenor | tenor | 45 / 20 / 35 | 6 | notas repetidas + mordente (50) | c. 1 |
| El cisne | fa♯3–re5 | tenor | tenor | 55 / 45 / 0 | 5 | valor largo + 3 negras (50) | c. 2 (1 c. de piano) |
| Élégie | do2–do5 | do3–mi♭4 (tema) | fa / tenor | 70 / 25 / 5 | 7 | negra–negra–corcheas (40) | c. 2 (1 c. de piano) |
| Tarantella | re2–re5 | re3–re4 | fa / sol | 65 / 30 / 5 | 4 | 6 corcheas (60) | c. 9 (8 c. de piano, 3 %) |
| Gavotte (Popper) | re2–la5 (armónicos) | medio | fa / tenor / sol | 45 / 30 / 25 | 5 | negra + 4 corcheas picadas (45) | c. 1 (anacrusa) |
| Sicilienne | si♭2–la♭4 | sol3–mi♭4 | fa / tenor | 60 / 35 / 5 | 5 | siciliana (60) | c. 1 (anacrusa) |
| Largo (Eccles) | fa♯3–do5 | tenor | tenor | 65 / 30 / 5 | 6 | nota larga + semicorcheas (50) | c. 1 |
| Allegro appass. | do2–si4 | medio-tenor | fa / tenor | 50 / 25 / 25 | 6 | corcheas picadas repetidas (35) | c. 5 (4 c. de piano) |
| **Mediana** | **≈ 2 octavas** (lentas: ≈ 1 octava y media) | **tenor en las lentas** | | **55 / 30 / 10** | **5,5** | **≈ 45** | **c. 1** |

---

## 5. Patrones comunes de las piezas redondas

1. **Lo que vuelve, vuelve igual.**
   - La mediana de repetición literal oída es el **50 %** (15–71 %).
   - En 12 de 14 piezas el tema principal vuelve **nota por nota** al menos una vez, con un mínimo de 8
     compases. Las otras dos (El cisne y Élégie) lo repiten literal en la exposición y lo devuelven con
     cambios mínimos.
   - Lo «ya oído» (literal + variado) es el **65 %** de mediana (40–79 %).
2. **El tema se dice dos veces seguidas antes de cualquier contraste:** las 14 piezas.
   - En 12 de ellas, dentro de la primera sección (a + a′, o con barra de repetición).
   - En los dos largos barrocos (Vivaldi, Eccles), gracias a la barra de repetición.
3. **El tema principal ocupa la mitad del tiempo:** mediana ≈ **49 %** (25–100 %).
4. **Pocas ideas:** mediana **3,5** por pieza y **1,1 por minuto** (0,4–1,9).
   - Las lentas: 1–4 ideas (mediana 2).
   - Las danzas virtuosas llegan a 6–7, pero en 4 minutos y con la mitad de repetición literal.
5. **Pocas secciones grandes y largas:**
   - mediana **3–4 bloques** A-B-A y **56 s por bloque** (30–92);
   - las danzas y rondós: 30–60 s;
   - las lentas: 43–92 s.
6. **Un solo tempo:** 11 de 14 tienen una única zona de tempo (solo *rit.* / *a tempo* en las cesuras).
   - Cuando hay otra, es corta: el trío de Popper, el *più lento* de 14 compases de Saint-Saëns o el
     Presto final de Squire (6 %).
7. **Frases cuadradas:** en las piezas clásicas y románticas, mediana **92 %** de frases de 4 u 8 compases.
   - Las prolongaciones (Bréval, El cisne, Sicilienne) se ponen **al final** de la frase o de la pieza,
     nunca al principio.
   - Solo el barroco (Vivaldi, Eccles) usa frases irregulares de *Fortspinnung*.
8. **Plan tonal corto y cercano:** mediana **3 tonalidades** (1–5).
   - El contraste suele ser **el otro modo de la misma tónica** (Humoresque, La Cinquantaine, Tarantella,
     Popper) o la tonalidad vecina (IV, V, relativo).
   - Ninguna usa mediantes cromáticas ni tonalidades lejanas.
9. **Un clímax, tarde:**
   - mediana **72 %**;
   - las canciones, 71–78 %;
   - las piezas de exhibición, al final (100 %);
   - el clímax es casi siempre **el tema o su cabeza en otro registro** (Élégie, El cisne, Humoresque),
     no material nuevo.
10. **El lento canta en el registro tenor:**
    - las 7 piezas lentas sitúan la melodía entre ≈ la3 y la4 (clave de tenor en 6 de 7);
    - el grave se reserva para el bajo, la cadencia o el final (Élégie);
    - **ninguna empieza el canto lento en la cuerda Do o Sol.**
11. **Melodía conjunta, con notas repetidas:**
    - grados ≈ 55 %, saltos ≈ 30 %, repetidas ≈ 10 % de mediana;
    - en 6 de 14 temas la nota repetida es la firma (Chanson triste, Vivaldi, La Cinquantaine,
      Boccherini, Popper, Saint-Saëns).
12. **Ritmo con célula:**
    - mediana 5–6 figuras;
    - una célula rítmica ocupa ≈ 45 % de los compases melódicos.
13. **Entra en materia y cierra con el tema:**
    - el tema empieza en el c. 1 (o tras 1 compás de piano) en 12 de 14 piezas; la introducción más larga
      es de 8 compases (3 %);
    - en 13 de 14, lo último que se oye es el tema o su frase hermana;
    - la coda, si la hay (6 de 14; otras 2 cierran con 2–3 % de acordes), dura **9–22 %**
     (mediana 12,5 %) y no trae material nuevo.

**La clave en una frase.** Una obra redonda presenta muy pocas cosas, cada una con forma de frase
cuadrada, y las vuelve a decir **iguales** las veces suficientes para que el oyente las espere. El
contraste se queda cerca (otro modo, otra tonalidad vecina, el mismo tempo). El clímax es el tema
llevado al extremo, tarde. El final es el principio.

---

## 6. Contraste con nuestras obras

### 6.1 Medidas

En nuestras obras:
- «Literal», «8.ª» y «transp.» están medidos con el script.
- «Variada» y «ya oído» están estimados con el mismo criterio que las piezas Suzuki.

| Medida | Suzuki (mediana, rango) | Rondó brillante (vl) | Tarantela en mi (vl) | Humoresque en fa (vc) | Csárdás (vc) |
|---|---|---|---|---|---|
| Compases, duración | — | 183, ≈ 175 s | 170, ≈ 155 s | 88, ≈ 160 s | 129, ≈ 170 s |
| Secciones del plan | — | 11 | 13 | 11 | 10 |
| Bloques A-B-A | 3–4 (2–7) | 7 | 6 | 4 | 5 |
| s / bloque | **56** (30–92) | **25** | **26** | 40 | 34 |
| Ideas (por minuto) | 3,5 (1,1 / min) | 6 (2,1) | 5–6 (2,1) | 3–4 (1,3) | 5–6 (2,0) |
| **Repetición literal en bloque** | **50 %** (15–71) | **14 %** (+5 % a la 8.ª) | **8 %** (+8 % a la 8.ª) | **2 %** (+9 % a la 8.ª) | **5 %** (+3 % a la 8.ª) |
| Transportada con el mismo ritmo | — | 24 % | 24 % | 9 % | 9 % |
| Ya oído (literal + variada), estimado | **65 %** (40–79) | ≈ 50 % | ≈ 45 % | ≈ 41 % | ≈ 41 % |
| Tema principal, % del tiempo | ≈ 49 % | 31 % (el estribillo, nunca igual) | 28 % | 43 % | ≈ 30 % |
| Tema repetido literal en seguida (≥ 4 c.) | 14 / 14 (12 dentro de la 1.ª sección) | no (2 c. a la 8.ª) | no (2 c.) | no | no (2 c.) |
| Regreso literal del tema (≥ 8 c.) | 12 / 14 | no (6 c. en A3) | no | no | no |
| Frases de 4 / 8 c. | ≈ 92 % | ≈ 35 % (8 + 12, 4 + 5, 5 + 7, 5 + 3) | ≈ 35 % (8 + 12, 7 + 13, 4 + 5) | ≈ 40 % (10, 4 + 8, 4 + 5) | ≈ 35 % (6 + 10, 6 + 8) |
| Tonalidades | 3 (1–5), cercanas | 4 (La, Mi, fa♯, Re; coda en Fa = ♭VI) | 5 (mi, Sol, la, Do, Mi) | 2 | 4 (sol, Si♭, Re, Sol) |
| Zonas de tempo | **1** (1–3) | 4 (132, *meno mosso*, cadencia *ad lib.*, *stretta* 144); 11 cambios de metrónomo | 4 (Presto, *Meno mosso*, Adagio, *Più presto*); 16 cambios | 2; 23 cambios (*rit.*) | **5** (69, 112–128, 84, 116–128, 126–136); 43 cambios |
| Clímax % | **72 %** | 61 % | 60 % | 59 % | 72 % |
| Coda (o lo que sigue al último regreso) | 12,5 % (si la hay), sin novedades | 25 % (cadencia + coda en Fa + *stretta*) | 19 % (Adagio + *stretta* + coda) | 14 % | 19 % (coda con *stringendo*) |
| Ámbito de la melodía | ≈ 2 8.as; lentas ≈ 1,5 | la♭3–fa6 (33 st) | si3–si6 (36 st) | re2–fa5 (39 st) | do♯2–mi♭5 (38 st) |
| Grados / saltos ≥ 3 st / repetidas | 55 / 30 / 10 | 44 / 42 / 14 | 50 / 42 / 8 | 59 / 36 / 4 | 40 / 53 / 7 |
| Figuras distintas | 5,5 | 7 | 5 | 7 | 9 |
| Patrón rítmico más frecuente | ≈ 45 % de compases | 21 % | 31 % | 26 % | 36 % |

### 6.2 Dónde se apartan, por orden de peso

1. **Nada vuelve igual (la diferencia mayor).**
   - Repetición literal: 2–14 % frente al 50 %.
   - Las cuatro obras aplican la «variación que desarrolla» a cada regreso. Ejemplos:
     - en el Rondó, el estribillo vuelve en el piano reharmonizado, luego adornado sobre un bajo de
       jenízaros, luego en Fa mayor;
     - en la Humoresque, el tema vuelve en el piano con el violonchelo en *pizz.*;
     - en la Csárdás, el tema del *lassú* vuelve en Re mayor y en aumentación.
   - En las Suzuki, la variación es la excepción. La regla es la vuelta idéntica, que el oyente reconoce
     sin esfuerzo y que le da la sensación de «obra cerrada».
   - Hasta las dos Suzuki con menos repetición literal (El cisne y Élégie, 15 %) repiten el tema nota por
     nota al principio. Además, tienen 1–4 ideas y un solo tempo.
2. **Demasiadas secciones grandes para la duración.**
   - Cada 25–34 s en el Rondó, la Tarantela y la Csárdás, frente a 56 s de mediana en las Suzuki y 30–36 s
     en los dos rondós Suzuki (Bréval, Saint-Saëns).
   - La crítica del Rondó («once secciones en 2 min 40 s; los episodios no tienen tiempo de asentarse»)
     se confirma, pero con un matiz:
     - el rondó de Bréval también cambia de material cada 20–30 s;
     - lo que asienta sus episodios es que **se repiten por dentro** (figuración 27–31 = 33–37) y que el
       estribillo vuelve idéntico;
     - en el nuestro, cada sección es un proceso: canon, secuencia, liquidación.
3. **Demasiados cambios de tempo.**
   - Las Suzuki tienen una zona de tempo; la Csárdás, cinco, y 43 indicaciones de metrónomo.
   - El usuario se quejó de la Csárdás por el lento grave del principio y por la velocidad excesiva: las
     dos cosas son tempo y registro, no notas.
   - En las Suzuki, la velocidad añadida (el Presto de Squire) dura el 6 % final; en la Csárdás, la
     aceleración recorre toda la segunda mitad.
4. **Frases irregulares.**
   - Las nuestras usan 5, 7, 9, 10, 12 y 13 compases desde la primera exposición, por las «cadencias
     evitadas» y las «expansiones».
   - Las Suzuki dicen primero una frase cuadrada y solo prolongan al final.
5. **Codas con acontecimientos.**
   - Tras el último regreso, nuestras obras añaden del 14 al 25 % con material o tempo nuevos: cadencia
     *ad libitum*, Fa mayor, *stretta*, Adagio con calderón.
   - Las Suzuki cierran con el tema y, como mucho, el 12 % de coda sobre lo ya oído.
6. **Clímax algo temprano.**
   - Tres de nuestros cuatro planes lo ponen en el 59–61 % (la «sección áurea» como norma), antes del
     72 % de mediana. La Csárdás (72 %) está en la mediana.
   - En las piezas de exhibición (Squire, Saint-Saëns), el clímax es el final mismo.
7. **Ámbito y saltos.**
   - Las nuestras recorren 33–39 semitonos y saltan más (36–53 % de saltos, frente a ≈ 30 %).
   - La Humoresque de Dvořák se queda en ≈ 27 semitonos; la nuestra, en 39.
   - El bariolaje y el moto perpetuo explican parte de los saltos.
8. **Lo que no es el problema:**
   - el arranque (nuestras obras entran en materia como las Suzuki);
   - el número de figuras rítmicas (7 frente a 5,5: poca diferencia);
   - el número de tonalidades, salvo la Tarantela (5) y las relaciones lejanas (♭VI, mediantes
     cromáticas).
   - La «economía de ideas» medida en el material abstracto es incluso mejor en las nuestras (todo sale de
     una célula). El problema es la economía de **superficie**.

### 6.3 La preferencia del usuario, en los datos

El Rondó, que es el que más le gusta, es de nuestras obras la que más repite literalmente (14 % + 5 % a la
8.ª) y la que más «ya oído» tiene (≈ 50 %). La Csárdás, que no le gustó, es la que menos repite (5 %) y la
que más cambia de tempo.

Con dos obras juzgadas no es una prueba, pero apunta en la dirección del patrón Suzuki. El Rondó gusta
más porque es el que más se acerca a «lo que vuelve, vuelve igual».

---

## 7. Reglas para componer obras redondas

Son medibles sobre la partitura y la duración.
- Las cifras son la mediana Suzuki o un umbral un poco por debajo, para dejar margen.
- Las reglas 1–3 se pueden comprobar con el script de bloques descrito en el §1.

1. **Regreso literal.**
   - Al menos el **35 %** de los compases oídos debe ser repetición literal en bloques de 2 o más compases
     (objetivo: 50 %).
   - Los regresos a la 8.ª no cuentan como literales.
2. **El tema vuelve idéntico.**
   - El tema principal vuelve al menos una vez **nota por nota**, en el mismo instrumento y registro,
     durante 8 o más compases.
   - Solo se admite cambiar la cadencia final y la dinámica.
3. **El tema se dice dos veces.**
   - La primera frase (4–8 c.) se repite en seguida, literal o con solo la cadencia cambiada, antes de
     cualquier contraste.
   - El tema principal debe ocupar al menos el **40 %** del tiempo.
4. **Pocas ideas.**
   - Como máximo **4 ideas** con frase propia: **≤ 2** en una pieza lenta y **≤ 1,3 ideas por minuto** en
     una rápida.
   - Lo demás se hace repitiendo o secuenciando esas ideas, no con figuras nuevas.
5. **Pocas secciones y largas.**
   - Como máximo **4 bloques** A-B-A en 3 minutos (5 en un rondó).
   - Cada bloque debe durar **≥ 40 s** (≥ 30 s en un rondó o una danza rápida) y repetir por dentro alguno
     de sus tramos de 4–8 compases.
6. **Un solo tempo.**
   - Toda la obra en una zona de tempo; *rit.* / *a tempo* solo en las cesuras.
   - Se admite una zona contrastante (trío, *più lento*) de **≤ 15 %** de la duración, o una aceleración
     final de **≤ 10 %**.
   - No más de 6 indicaciones de metrónomo en la partitura.
7. **Frases cuadradas.**
   - Al menos el **80 %** de las frases, de 4 u 8 compases, salvo en el estilo barroco.
   - Las prolongaciones van solo al final de una sección (1–3 c.), y nunca en la primera exposición del
     tema.
8. **Plan tonal corto.**
   - Como máximo **3 tonalidades**.
   - El contraste principal va en el otro modo de la misma tónica, en la dominante, la subdominante o el
     relativo.
   - El último **30 %** de la obra, en la tónica.
9. **El lento canta en el registro tenor.**
   - La melodía lenta del violonchelo tiene la mediana entre **la3 y re4** y un ámbito de **≤ 1 octava y
     media**.
   - La cuerda Do y la Sol, solo para el bajo, la cadencia o el final, nunca para presentar el tema lento.
   - En la obra entera, ámbito melódico de **≤ 2 octavas y media**.
10. **Un clímax, tarde y con el tema.**
    - El clímax principal cae entre el **70 y el 80 %** (en una pieza de exhibición, en el último 10 %).
    - Debe ser el tema o su cabeza llevados al registro o la dinámica extremos, no material nuevo.
11. **Melodía cantable.**
    - En los temas: **≥ 55 %** de grados conjuntos y **≤ 35 %** de saltos de 3 o más semitonos.
    - Una célula rítmica en **≥ 40 %** de los compases melódicos y **≤ 6** figuras distintas.
12. **Final con el tema y coda corta.**
    - Lo último que se oye antes de la cadencia final es el tema o su frase hermana.
    - La coda dura **≤ 12 %** y no trae material, tonalidad ni tempo nuevos: nada de cadencias *ad
      libitum*, paradas Adagio ni tonalidades nuevas después del último regreso.
