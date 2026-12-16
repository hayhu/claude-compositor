# Anatomía de las obras redondas: el corpus y los temas célebres (14-12-2026)

Pregunta del usuario: ¿qué hace que una obra clásica conocida sea «completa, redonda» y no solo
«música que parece que está bien»? Esta parte mira el corpus del proyecto (`repertorio/corpus/`,
las dos piezas de Fauré y el Arioso de `repertorio/`) y los 48 temas de `repertorio/temas/`. Otro
análisis, en paralelo, mira los libros Suzuki.

## Respuesta corta

Las obras redondas del corpus no tienen menos ideas que las nuestras en proporción de compases, ni
temas más vistosos. Se distinguen por cuatro cosas medibles:

1. **El tema vuelve como él mismo.** En 11 de las 13 obras clásicas y románticas de la muestra, al
   menos un regreso del tema es literal durante 4 compases o más: el 18 % de la obra, de mediana.
   En nuestras cuatro obras de H9, entre el 0 y el 2 %. En las nuestras, cada regreso está
   reharmonizado, ornamentado, en otro instrumento o en otra tonalidad.
2. **Hay pocas secciones, y cada idea dura.** Las del corpus tienen 1,6 secciones por minuto y
   1,2 ideas nuevas por minuto. Cada idea nueva suena unos 51 s antes de la siguiente. Las nuestras
   tienen 3,2 secciones y 2,5 ideas nuevas por minuto, unos 24 s por idea.
3. **Se repite mucho y se varía con medida.** En el corpus, el 35 % de los compases de la melodía
   repite literalmente uno anterior, y el 33 % es variación. En las nuestras, el 11 % y el 48 %:
   no variamos poco, variamos demasiado.
4. **El tramo del 60 al 80 % es terreno conocido.** Allí el corpus tiene un 11 % de compases
   nuevos (0–37 %; el máximo es el desarrollo del fragmento del op. 30 n.º 2), y nosotros entre el
   17 y el 44 %. Es justo donde colocamos el clímax,
   construido con material nuevo.

La hipótesis de partida se confirma en lo esencial: demasiadas secciones, poca repetición y
demasiada elaboración. El matiz es que el exceso no está en el número de ideas, sino en que
nada vuelve igual. Salen además cuatro claves que no esperábamos:
- la cima del corpus se repite;
- los temas se exponen en unidades cuadradas;
- el piano es fórmula sostenida o socio, nunca un acompañamiento que cambia cada compás y medio;
- la fama de un tema no está en su forma global.

## 1. Material y método

**Obras analizadas a fondo (15).**
- Dvořák, op. 75 n.º 1–4.
- Fauré, *Berceuse* op. 16 y *Sicilienne* op. 78.
- Bach, Arioso (arreglo de Franko).
- Vivaldi, Largo de RV 356 (arreglo de Nachéz).
- Dvořák, Lento del op. 96.
- Mozart, *Rondo alla turca*.
- Beethoven, op. 79, III; op. 30 n.º 2, IV (fragmento c. 1–165); op. 69, Scherzo (hasta el
  segundo trío); *Patética*, III.
- Mendelssohn, op. 16 n.º 2.

**En la tabla, sin análisis detallado:** Rieding, op. 10 n.º 2, la *Kreutzer* (solo la exposición),
la Ungarische Melodie, «Cara sposa» y el Air.

**Nuestras obras.** Las cuatro de H9: el Rondó, la Tarantela, la Humoresque y la Csárdás.
Antes: el Arioso en re, el Largo en do y la Romanza en sol.

**Cómo se mide.** Los scripts están en `docs/investigacion/anatomia-corpus/` (ver § 10). Leen los
eventos que da LilyPond, con `perfil_estilo._eventos` y `construir_partes`.
- **Se mide lo que se oye.** Las repeticiones con signo del corpus están desplegadas
  (`\desplegar` de `corpus.ily`), y los números de compás son los de la música desplegada.
- **Melodía:** la nota más aguda del instrumento solista (violín o violonchelo) en los dúos, y de
  la mano derecha en el piano solo. Es la misma regla para el corpus y para nuestras obras: si el
  piano toma el tema y la cuerda hace un contracanto, ese compás cuenta como nuevo en las dos.
- **Clase de cada compás de la melodía:**
  - *literal*: las mismas alturas y el mismo ritmo que un compás anterior;
  - *transportada*: los mismos intervalos y el mismo ritmo;
  - *variada*: el mismo ritmo y contorno, o las alturas parecidas en un 75 % o más;
  - *nueva*: lo demás, incluidos los compases que solo repiten el ritmo.
- **Retornos:** tiradas de 4 compases o más iguales a una tirada anterior, con el mismo
  desfase:
  - *ret. lit.*: literales;
  - *ret. var.*: literales, transportados o variados;
  - *ret. cualq. voz*: el material vuelve en cualquier pentagrama.
- **Tema:** los 8 primeros compases con melodía.
  - *% tema*: la parte de la obra que ocupan el tema y sus regresos.
  - *% tema lit.*: la parte de esos regresos que es literal.
- **Célula:** la figura de cada pulso, con su ritmo y sus intervalos. *% pulsos célula rep.* es la
  parte de los pulsos cuya figura ya había sonado.
- **Acompañamiento:** el patrón de ataques de cada compás en los pentagramas sin melodía.
  - *c./cambio*: cuántos compases dura de media el patrón antes de cambiar;
  - *fig. 80 %*: cuántos patrones hacen falta para cubrir el 80 % de los compases.
- **Clímax:** el máximo de una suma (registro de la melodía, ataques por compás y dinámica) en una
  ventana de 4 compases, en % de la obra. La *cima* es la nota más aguda de la melodía: se dan
  cuántas veces se ataca y dónde suena por primera vez.
- **Secciones:** las formales, con el grano de nuestros planes:
  - cuentan el tema, la transición, el episodio, la retransición, el desarrollo y la coda;
  - las subsecciones del mismo tipo seguidas se juntan (A1 + A2 = A), y una repetición con signo
    no cuenta como sección.
  - En el corpus, el mapa es mío: sale de los retornos medidos y de leer la partitura. En las
    nuestras, sale del plan.
- **Tonalidades:** un análisis Krumhansl–Kessler en ventanas de 6 compases sirve de guía. El plan
  tonal que se da es el leído, porque el algoritmo confunde a menudo las relativas.
- **Frases:** se leen en la partitura, para el corpus, y en el plan, para las nuestras. La
  segmentación automática que probé no era fiable.

## 2. Las obras, una a una

Notación de los mapas: sección, compases y % de la obra. Los porcentajes de la economía son
compases de la melodía (lit./var./nuevo), y el clímax se da en % de la duración.

### Dvořák, op. 75 n.º 1, *Cavatina* (Si♭, 3,2 min, 80 c.)
- **Forma:** binaria redondeada con las dos mitades repetidas, escritas.
  - ‖: A 1–16 :‖ (40 % con la repetición).
  - ‖: B 33–45 · A′ 46–52 :‖ (50 %); B tiene el 16 %, y A′ es la vuelta del tema en Si♭.
  - Coda 72–80 (11 %).
  - El clímax (c. 55, 68 %) es la **repetición** del pasaje culminante de B. La cima, Si♭5, suena
    en el c. 33 (41 %) y otra vez en el 53.
- **Economía:** 4 secciones (1,2 por minuto). 50 % literal, 26 % variado y 24 % nuevo. El 44 % de
  la obra es retorno literal, y el tema ocupa el 47 %.
- **Frase:** A es de 8 + 8; B, de 13 + 7 (la extensión está en B, no en el tema).
- **Tonalidad:** Si♭, con sol menor, re menor y Fa de paso dentro de B. Vuelve a Si♭ en el c. 46
  (58 %) y ya no sale.
- **Melodía:** ámbito de 24 semitonos y 0,9 grados conjuntos por salto (canto con saltos de 6.ª).
- **Ritmo:** 7 figuras; ningún ritmo de compás pasa del 21 %.
- **Acompañamiento:** **una sola figura** (síncopas de corchea) que dura de media 40 compases.
  Es «fórmula» en el 99 % de los compases (`calibracion-h9.md`).
- **Comienzo y final:** entra con el tema en el c. 1, sin introducción, y cierra en pp.
- **Por qué es redonda.** Se oye todo dos veces: el oyente aprende A y B en la primera vuelta y
  los reconoce en la segunda. La única vuelta del tema que importa (A′) es breve y está en su
  sitio. El piano no distrae: es un pulso que no cambia. La coda solo apaga.

### Dvořák, op. 75 n.º 2, *Capriccio* (re menor, 2,5 min, 77 c.)
- **Forma:** rondó breve.
  - A 1–16 (21 %), y A otra vez 17–24 (10 %).
  - B 25–32 (10 %, la menor) y A 33–42 (13 %).
  - C 43–58 (21 %, Do) y A 59–64 (8 %).
  - Coda 65–77 (17 %).
  - Clímax en el c. 31 (39 %), que cierra B en ff; la cima es el último gesto (c. 74).
- **Economía:** 6 secciones (2,4 por minuto), pero solo 4 ideas nuevas (1,6 por minuto). 41 %
  literal; el tema ocupa el 35 %, y sus regresos son literales en un 78 %. Es el caso más claro de
  estribillo que vuelve igual: **cuatro veces en 2,5 min**.
- **Frase:** A es 4 + 4 (la segunda frase es literal) + 8 de continuación.
- **Tonalidad:** re menor, la menor, re menor, Do y re menor: 3 tonalidades.
- **Acompañamiento:** 3 compases por cambio de figura.
- **Comienzo y final:** empieza en ff con el tema; acaba en pp.
- **Por qué es redonda.** El estribillo es corto (4 compases que se repiten) y vuelve casi igual
  cada vez. Los episodios contrastan de verdad: modo, tonalidad y carácter. Como el estribillo es
  fijo, el oyente siempre sabe dónde está.

### Dvořák, op. 75 n.º 3 (Si♭, 2,0 min, 47 c.)
- **Forma:**
  - A 1–16 (34 %): a, Si♭; a′, a Fa.
  - B 17–31 (32 %): la cabeza en secuencia, en si♭ menor y luego en si menor.
  - A′ 32–43 (26 %, literal).
  - Coda 44–47 (9 %).
  - El clímax y la cima (Fa♯6) están en el c. 31 (65 %), al final de B, justo antes del regreso.
- **Economía:** 4 secciones (2,0 por minuto). B no trae tema nuevo: es la cabeza de A en otras
  tonalidades. El ritmo de compás más común cubre el 46 % de los compases.
- **Acompañamiento:** 15,7 compases por cambio de figura.
- **Por qué es redonda.** Tiene una sola idea, y el centro la lleva lejos (a si menor, a un
  semitono de la tónica) para que el regreso literal suene a llegada a casa. El clímax es el
  umbral del regreso, no un episodio aparte.

### Dvořák, op. 75 n.º 4, *Elegía* (sol menor, 9/8, 4,0 min, 40 c.)
- **Forma:** A 1–18 (45 %), B 19–33 (38 %, Si♭) y A′ con coda 34–40 (18 %). Clímax en el c. 24
  (58 %); la cima, Do6, en el 22.
- **Economía:** 3 secciones (0,8 por minuto). Solo el 15 % es literal, pero el ritmo del c. 1
  vuelve en el 42 % de los compases: la economía es rítmica.
- **Por qué es redonda.** Es la excepción a la repetición literal: no se repite ni un bloque de 4
  compases. Se sostiene por la lentitud (80 s por sección), por una célula rítmica obstinada y por
  un solo contraste, en el relativo mayor. Acaba en ppp.

### Fauré, *Berceuse* op. 16 (Re, 3,8 min, 111 c.)
- **Forma:**
  - Introducción 1–2 (2 %), con la figura mecida del piano.
  - A 3–22 (18 %).
  - B 23–61 (35 %).
  - A′ 62–81 (18 %), **literal los 20 compases**.
  - Coda 82–111 (27 %).
  - Hay una sola f en toda la obra (c. 24, 22 %). La cima, Fa♯6, suena una vez, en B (c. 47, 42 %).
- **Economía:** 5 secciones (1,3 por minuto). 34 % literal y 41 % variado.
- **Frase:** el tema es 4 + 4 (la segunda frase, literal), con una extensión de 9 + 3.
- **Acompañamiento:** la misma figura mecida casi toda la obra (3,8 compases por cambio).
- **Por qué es redonda.** El tema se dice dos veces nada más empezar. El centro se aleja sin
  traer otro personaje, y A′ vuelve **idéntico**. La coda es larga (27 %) y no trae nada nuevo:
  deshace el tema sobre la tónica.

### Fauré, *Sicilienne* op. 78 (sol menor, 3,4 min, 86 c.)
- **Forma:**
  - A 1–40 (47 %): a 1–16, b 17–32 (el pasaje f) y a 33–40, literal.
  - B 41–61 (24 %, Mi♭).
  - A′ 62–76 (17 %): b, literal, y luego a, literal.
  - Coda 77–86 (12 %).
  - El clímax (c. 66, 76 %) es el pasaje f de b, **que ya había sonado** (c. 26–32).
- **Economía:** 48 % literal. El tema ocupa el 33 % de la obra, y sus regresos son literales en un
  94 %.
- **Melodía:** la cima, Si♭4, es la nota alta del propio tema y suena 10 veces; la primera, en el
  2 % de la obra.
- **Por qué es redonda.** Es una canción de ritornelo: a, b y a dentro de A; un solo contraste en
  Mi♭; y la vuelta literal de b y a. El momento más fuerte no es único: es una parte del tema que
  vuelve.

### Bach, Arioso (arreglo de Franko) (Sol, 2,5 min, 20 c.)
- **Forma:** un solo arco: introducción 1, A 2–8 (35 %, Sol → Re), B 9–12 (20 %, la menor / mi
  menor) y A′ 13–20 (40 %). El clímax y la cima, Do5, están en el c. 9 (41 %), el único ataque.
- **Economía:** no se repite ni un compás (95 % nuevo). La economía está en el acompañamiento:
  una sola figura de corcheas que dura de media 10 compases. Hay 1,2 secciones por minuto.
- **Por qué es redonda.** Es otro régimen, la *Fortspinnung* barroca:
  - un solo afecto y una sola figura de acompañamiento;
  - un arco melódico largo con una sola cima;
  - la ida a la dominante y la vuelta.

  No necesita retornos porque es corta y continua.

### Vivaldi, Largo de RV 356 (arreglo de Nachéz) (re menor, 1,3 min, 14 c.)
- **Forma:** un solo tramo, en re menor el 100 % del tiempo. El ámbito es de 13 semitonos, con
  7,2 grados conjuntos por salto.
- **Por qué es redonda.** Es la mínima expresión de la unidad: una tonalidad, un ámbito de una
  octava, una textura y 80 s de un solo gesto.

### Dvořák, op. 96, II, Lento (re menor, 5,2 min, 97 c.)
- **Forma:** introducción 1–2, A 3–19 (20 %), B 20–42 (24 %), A′ 43–61 (20 %), B′ 62–81 (21 %) y
  coda 82–97 (16 %).
- **Economía:** 5 secciones (1,0 por minuto). 26 % literal. El material vuelve en cualquier voz en
  el 43 % de la obra: el tema pasa del violín 1 al violonchelo.
- **Acompañamiento:** ostinato, con 10,8 compases por cambio.
- **Por qué es redonda.** Las secciones duran más de un minuto. El acompañamiento es fijo y el
  tema cambia de voz, no de forma.

### Mozart, *Rondo alla turca* (la menor → La, 3,4 min, 216 c. desplegados)
- **Forma:**
  - A 1–48 (22 %): ‖: a :‖ ‖: b a′ :‖, en la menor.
  - B 49–64 (7 %): el estribillo «jenízaro» en La, ‖: 8 :‖.
  - C 65–111 (22 %, fa♯ menor y La).
  - B 112–127 (7 %).
  - A 128–175 (22 %), **literal**.
  - B y coda 176–216 (19 %). La cima, Mi6, está en la coda (c. 191, 89 %).
- **Economía:** 6 secciones (1,8 por minuto). **69 % literal**; el 60 % de la obra es retorno
  literal de 4 compases o más, y el 88 % de los pulsos repite una figura ya oída. Cuatro figuras
  de la mano izquierda cubren el 80 % de los compases.
- **Frase:** de 8 compases (4 + 4) de principio a fin.
- **Tonalidad:** la menor, La y fa♯ menor: 3 tonalidades.
- **Comienzo y final:** entra con la anacrusa del tema y acaba en ff, en La.
- **Por qué es redonda.** Todo se dice dos veces (los signos de repetición), y todo vuelve: A
  entero, B tres veces. La novedad está repartida en bloques largos. El clímax es la coda, que no
  trae tema: es el color «turco» del estribillo llevado al máximo.

### Beethoven, op. 79, III, Vivace (Sol, 1,9 min, 133 c.)
- **Forma:** rondó.
  - A 1–32 (24 %, con las repeticiones) y B 33–50 (14 %, mi menor y Si).
  - A 51–65 (11 %) y C 66–86 (16 %, Do).
  - A 87–107 (16 %) y coda 108–133 (20 %), hecha con trozos del estribillo transportados.
  - Clímax en el c. 80 (59 %, en C); la cima, Sol6, en el último A (c. 101).
- **Economía:** 6 secciones en 1,9 min (3,1 por minuto, el máximo del corpus), pero dos son el
  estribillo, literal (sus regresos lo son en un 74 %). 47 % literal.
- **Frase:** de 8 compases (4 + 4).
- **Comienzo y final:** entra con el estribillo; la coda lo liquida y acaba en p.
- **Por qué es redonda.** Va deprisa sin perder al oyente porque el estribillo es fijo: 8
  compases que vuelven iguales. La coda no trae nada: despide el estribillo a trozos.

### Beethoven, op. 30 n.º 2, IV, Allegro (do menor; fragmento de 165 c. y 2,7 min)
- **Forma:** rondó-sonata, cortado.
  - A 1–17 (10 %) y transición 18–27 (6 %).
  - B 28–68 (25 %, La♭ → Si♭) y cierre 69–82 (8 %, Mi♭).
  - Retransición 83–92 (6 %) y A 93–109 (10 %, **literal**).
  - Desarrollo 110–165 (34 %; sigue más allá del fragmento).
- **Economía:** en el fragmento, es la obra del corpus que más se parece a las nuestras:
  - 17 % literal y 45 % nuevo;
  - 5,5 % de retorno literal;
  - 40 figuras de acompañamiento.
- **Lo que la separa:**
  - el estribillo vuelve literal (c. 93–109);
  - el piano es **socio**: imita, contesta o lleva el tema en el 41 % de los compases, frente al
    5–9 % de nuestras obras rápidas (`calibracion-h9.md`, «Piano socio»).
- **Por qué es redonda.** La unidad está en el motivo, que es el mismo de principio a fin, y en el
  diálogo. El fragmento acaba antes de la reexposición, así que la obra entera es más económica de
  lo que mide aquí. El crítico le dio un 4,5.

### Beethoven, op. 69, II, Scherzo (la menor; hasta el segundo trío, 3,0 min, 305 c.)
- **Forma:**
  - Scherzo 1–109 (36 %): el tema, 8 compases en el piano y 8 en el violonchelo, transportados.
  - Trío 110–197 (29 %, La).
  - Scherzo 198–305 (35 %), **literal entero**.
  - Clímax en el c. 151 (49 %, el trío); la cima, Mi5, se ataca 4 veces.
- **Economía:** 3 secciones (1,0 por minuto). 68 % literal. Hay 4,7 ritmos de compás distintos
  por cada 100 compases: es el más uniforme de todos.
- **Por qué es redonda.** Una célula sincopada lo es todo. El trío es el único contraste, y el
  scherzo se oye entero dos veces.

### Mendelssohn, Scherzo op. 16 n.º 2 (mi menor, 2,6 min, 108 c.)
- **Forma:** A 1–45 (42 %), B 46–60 (14 %, la menor → Si), A′ 61–96 (33 %, una reexposición
  transportada) y coda 97–108 (11 %, Mi).
- **Economía:** **solo el 9 % es literal**, el 48 % es variado y el 0 % es retorno literal. Pero el
  83 % de los pulsos repite una figura ya oída, y el ritmo de compás más común cubre el 39 %.
- **Por qué es redonda.** Es el contraejemplo de la repetición literal. La unidad la da un
  *moto perpetuo* de una sola figura, y el regreso de A′ es reconocible aunque esté transportado.
  Es lo más parecido a nuestra manera de variar, pero con una sola figura en vez de muchas.

### Beethoven, *Patética*, III, Rondo (do menor, 3,9 min, 210 c.)
- **Forma:** rondó.
  - A 1–17 (8 %), transición 18–24 (3 %) y B 25–61 (18 %, Mi♭).
  - A 62–78 (8 %, literal) y C 79–116 (18 %, La♭, contrapuntístico); retransición 117–120.
  - A 121–134 (7 %) y B′ 135–170 (17 %, en Do).
  - A 171–177 (3 %) y coda 178–210 (16 %), con el falso estribillo en La♭ y la escala final ff.
  - Clímax en la coda (c. 185, 88 %); la cima, Fa6, suena 17 veces desde B (17 %).
- **Economía:** 10 secciones (2,6 por minuto), pero cuatro son el estribillo, literal en un 86 %,
  y una es la reexposición de B. Las ideas nuevas son 6 en 3,9 min (1,5 por minuto).
- **Frase:** el estribillo es 4 + 4 + 9 (la extensión va en la cadencia).
- **Por qué es redonda.** Tiene muchas secciones, pero pocas son nuevas. Cada regreso del
  estribillo es una llegada, y la coda guarda la única sorpresa grande (La♭) para el final.

## 3. Tabla de medidas

Las 15 primeras filas son las obras analizadas; las 6 siguientes, el resto del corpus. Después
vienen nuestras cuatro obras de H9 y las tres anteriores. En las obras con signos de repetición,
los compases son los desplegados.

| Obra | min | c. | secc. | secc./min | ideas nuevas/min | s por idea nueva | % lit. | % var. | % nuevo | % ret. lit. ≥ 4 c. | % ret. var. ≥ 4 c. | % ret. cualq. voz | % tema | % tema lit. | % pulsos célula rep. | % nuevo en el 60–80 % | ámbito | ataques de la cima | cima 1.ª (%) | clímax (%) | grados/saltos | c./cambio acomp. | fig. acomp. 80 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dvořák op. 75/1 | 3,2 | 80 | 4 | 1,2 | 0,9 | 64 | 50 | 26 | 24 | 44 | 61 | 51 | 48 | 53 | 68 | 12 | 24 | 2 | 41 | 68 | 0,9 | 40 | 13 |
| Dvořák op. 75/2 | 2,5 | 77 | 6 | 2,4 | 1,6 | 37 | 41 | 34 | 25 | 33 | 51 | 31 | 35 | 78 | 66 | 7 | 43 | 1 | 95 | 39 | 0,9 | 3,0 | 11 |
| Dvořák op. 75/3 | 2,0 | 47 | 4 | 2,0 | 1,5 | 40 | 35 | 35 | 30 | 9 | 38 | 57 | 40 | 71 | 71 | 22 | 32 | 1 | 65 | 64 | 1,8 | 15,7 | 5 |
| Dvořák op. 75/4 | 4,0 | 40 | 3 | 0,8 | 0,5 | 120 | 15 | 33 | 53 | 0 | 10 | 0 | 20 | 0 | 67 | 0 | 27 | 2 | 54 | 58 | 2,1 | 4,0 | 12 |
| Fauré, *Berceuse* | 3,8 | 111 | 5 | 1,3 | 1,0 | 57 | 34 | 41 | 24 | 18 | 38 | 37 | 22 | 50 | 73 | 9 | 33 | 1 | 42 | 15 | 1,0 | 3,8 | 7 |
| Fauré, *Sicilienne* | 3,4 | 86 | 5 | 1,4 | 1,2 | 52 | 48 | 22 | 30 | 26 | 37 | 22 | 33 | 94 | 66 | 6 | 32 | 10 | 2 | 76 | 1,0 | 1,4 | 15 |
| Bach, Arioso | 2,5 | 20 | 3 | 1,2 | 0,8 | 75 | 0 | 5 | 95 | 0 | 0 | 0 | 40 | — | 24 | 100 | 29 | 1 | 41 | 40 | 1,6 | 10 | 8 |
| Vivaldi, RV 356 (Nachéz) | 1,3 | 14 | 1 | 0,8 | 0,8 | 80 | 0 | 36 | 64 | 0 | 0 | 0 | 57 | — | 30 | 33 | 13 | 4 | 14 | 64 | 7,2 | 1,8 | 7 |
| Dvořák op. 96, Lento | 5,2 | 97 | 5 | 1,0 | 0,6 | 104 | 26 | 27 | 48 | 8 | 31 | 43 | 26 | 0 | 42 | 11 | 55 | 1 | 56 | 37 | 0,6 | 10,8 | 21 |
| Mozart, *alla turca* | 3,4 | 216 | 6 | 1,8 | 1,2 | 51 | 69 | 15 | 16 | 60 | 75 | 65 | 21 | 71 | 88 | 0 | 24 | 4 | 89 | 43 | 3,1 | 2,8 | 4 |
| Beethoven op. 79, III | 1,9 | 133 | 6 | 3,1 | 2,1 | 29 | 47 | 32 | 21 | 32 | 60 | 24 | 26 | 74 | 88 | 11 | 36 | 2 | 76 | 59 | 1,5 | 2,0 | 7 |
| Beethoven op. 30/2, IV (frag.) | 2,7 | 165 | 7 | 2,6 | 2,3 | 27 | 17 | 38 | 45 | 6 | 13 | 16 | 5* | —* | 60 | 37 | 37 | 1 | 95 | 95 | 1,8 | 1,8 | 40 |
| Beethoven op. 69, Scherzo | 3,0 | 305 | 3 | 1,0 | 0,7 | 92 | 68 | 25 | 7 | 37 | 49 | 39 | 3* | —* | 75 | 0 | 36 | 4 | 28 | 49 | 4,3 | 2,9 | 13 |
| Mendelssohn op. 16/2 | 2,6 | 108 | 4 | 1,6 | 1,2 | 51 | 9 | 48 | 42 | 0 | 22 | 9 | 22 | 0 | 83 | 23 | 43 | 7 | 49 | 50 | 0,7 | 1,6 | 30 |
| Beethoven, *Patética*, III | 3,9 | 210 | 10 | 2,6 | 1,5 | 39 | 24 | 42 | 35 | 16 | 45 | 21 | 14 | 86 | 62 | 19 | 46 | 17 | 17 | 88 | 1,8 | 1,9 | 21 |
| Rieding op. 35, III | 3,1 | 92 | 7 | 2,3 | — | — | 35 | 13 | 52 | 22 | 22 | 22 | 30 | 100 | 81 | 53 | 25 | 18 | 8 | 75 | 3,1 | 1,7 | 24 |
| Beethoven op. 10/2, III | 4,0 | 300 | 4 | 1,0 | — | — | 60 | 29 | 10 | 55 | 80 | 64 | 21 | 28 | 88 | 0 | 38 | 26 | 5 | 50 | 1,0 | 3,7 | 6 |
| Beethoven, *Kreutzer* (expos.) | 2,1 | 174 | 5 | 2,4 | — | — | 25 | 50 | 25 | 5 | 22 | 35 | 9 | 0 | 80 | 28 | 31 | 3 | 18 | 33 | 1,8 | 2,8 | 17 |
| Schubert, Ungarische Melodie | 2,7 | 103 | 5 | 1,9 | — | — | 18 | 54 | 27 | 7 | 52 | 67 | 16 | 0 | 70 | 10 | 27 | 1 | 40 | 6 | 0,7 | 51,5 | 2 |
| Händel, «Cara sposa» | 4,7 | 90 | 4 | 0,9 | — | — | 12 | 45 | 42 | 0 | 4 | 24 | 20 | 100 | 54 | 12 | 17 | 5 | 20 | 94 | 1,8 | 1,9 | 28 |
| Bach, Air | 2,1 | 19 | 2 | 0,9 | — | — | 5 | 5 | 90 | 0 | 0 | 0 | 42 | — | 15 | 100 | 15 | 1 | 87 | 53 | 2,0 | 1,1 | 16 |
| **Rondó brillante** | 2,9 | 183 | 10 | 3,5 | 2,8 | 22 | 14 | 55 | 32 | **0** | 19 | 23 | 16 | 25 | 73 | 17 | 33 | 1 | 61 | 62 | 1,1 | 1,8 | 39 |
| **Tarantela en mi** | 2,6 | 170 | 11 | 4,2 | 3,4 | 17 | 18 | 58 | 24 | **2** | 20 | 18 | 19 | 39 | 69 | 24 | 36 | 1 | 61 | 61 | 1,2 | 1,9 | 21 |
| **Humoresque en fa** | 2,6 | 88 | 7 | 2,7 | 2,3 | 26 | 7 | 42 | 51 | **0** | 5 | 6 | 16 | 0 | 55 | 41 | 39 | 1 | 83 | 58 | 1,7 | 1,4 | 32 |
| **Csárdás** | 2,8 | 129 | 8 | 2,9 | 2,2 | 28 | 8 | 39 | 54 | **0** | 0 | 19 | 6 | 0 | 51 | 44 | 38 | 1 | 74 | 73 | 0,8 | 1,8 | 33 |
| Romanza en sol | 2,0 | 44 | 5 | 2,5 | 2,0 | 31 | 12 | 45 | 43 | 0 | 9 | 34 | 52 | 0 | 60 | 44 | 32 | 1 | 57 | 59 | 1,3 | 1,6 | 10 |
| Arioso en re | 2,9 | 21 | 3 | 1,1 | 0,7 | 86 | 10 | 10 | 81 | 0 | 0 | 0 | 38 | — | 29 | 50 | 29 | 2 | 47 | 52 | 1,5 | 1,4 | 8 |
| Largo en do | 1,7 | 17 | 5 | 2,9 | 2,3 | 26 | 0 | 7 | 93 | 0 | 0 | 0 | 47 | — | 29 | 100 | 32 | 1 | 65 | 65 | 1,1 | 1,9 | 5 |

\* En el op. 30 n.º 2 y en el op. 69, el tema lo expone el piano. La medida del tema, hecha sobre
la cuerda, no lo ve. Lo leído en la partitura es otra cosa:
- el estribillo del op. 30 n.º 2 vuelve literal en los c. 93–109;
- el scherzo del op. 69 vuelve entero y literal (c. 198–305).

En las obras barrocas, «% tema lit.» no se aplica (—): no hay regreso del tema.

## 4. Patrones comunes

Para las medianas y los rangos, las 13 obras clásicas y románticas de las 15 (sin el Arioso ni el
Vivaldi, que son de otro régimen; ver más abajo). Las seis rápidas son *alla turca*, op. 79,
op. 30 n.º 2, op. 69, Mendelssohn y *Patética*; las siete lentas, las de Dvořák y Fauré.

| Medida | Corpus (13) | Corpus rápido (6) | Corpus lento (7) | Nuestras H9 (4) | Nuestras anteriores (3) |
|---|---|---|---|---|---|
| secciones por minuto | 1,6 (0,8–3,1) | 2,2 (1,0–3,1) | 1,3 (0,8–2,4) | **3,2 (2,7–4,2)** | 2,5 (1,1–2,9) |
| ideas nuevas por minuto | 1,2 (0,5–2,3) | 1,4 (0,7–2,3) | 1,0 (0,5–1,6) | **2,5 (2,2–3,4)** | 2,0 (0,7–2,3) |
| segundos por idea nueva | 51 (27–120) | 45 (27–92) | 57 (37–120) | **24 (17–28)** | 31 (26–86) |
| % compases literales | 35 (9–69) | 36 (9–69) | 35 (15–50) | **11 (7–18)** | 10 (0–12) |
| % compases variados | 33 (15–48) | 35 (15–48) | 33 (22–41) | **48 (39–58)** | 10 (7–45) |
| % compases nuevos | 30 (7–53) | 28 (7–45) | 30 (24–53) | 41 (24–54) | 81 (43–93) |
| % retorno literal ≥ 4 c. | 18 (0–60) | 24 (0–60) | 18 (0–44) | **0 (0–2)** | 0 |
| % retorno variado ≥ 4 c. | 38 (10–75) | 47 (13–75) | 38 (10–61) | **12 (0–20)** | 0 (0–9) |
| % del tema literal en sus regresos (donde se mide) | 71 (0–94) | 72 (0–86) | 53 (0–94) | **13 (0–39)** | 0 |
| % pulsos con la célula repetida | 68 (42–88) | 79 (60–88) | 67 (42–73) | 62 (51–73) | 29 (29–60) |
| % compases nuevos en el 60–80 % | 11 (0–37) | 15 (0–37) | 9 (0–22) | **33 (17–44)** | 44–100 |
| ataques de la cima | 2 (1–17) | 4 (1–17) | 1 (1–10) | **1 (siempre)** | 1 (1–2) |
| 1.ª aparición de la cima (%) | 54 (2–95) | 63 (17–95) | 54 (2–95) | 68 (61–83) | 57 (47–65) |
| clímax (%) | 58 (15–95) | 55 (43–95) | 58 (15–76) | 62 (58–73) | 59 (52–65) |
| compases por cambio de la figura del piano | 2,9 (1,4–40) | 2,0 (1,6–2,9) | 4,0 (1,4–40) | **1,8 (1,4–1,9)** | 1,6 (1,4–1,9) |
| figuras de acompañamiento para el 80 % | 13 (4–40) | 17 (4–40) | 12 (5–21) | **32,5 (21–39)** | 8 (5–10) |
| ámbito de la melodía (semitonos) | 36 (24–55) | 37 (24–46) | 32 (24–55) | 37 (33–39) | 32 (29–32) |
| grados conjuntos por salto | 1,5 (0,6–4,3) | 1,8 (0,7–4,3) | 1,0 (0,6–2,1) | 1,1 (0,8–1,7) | 1,3 (1,1–1,5) |
| figuras rítmicas (≥ 3 % de las notas) | 4 (3–7) | 3,5 (3–5) | 5 (3–7) | 3,5 (3–5) | 4 |
| % de compases con el ritmo más común | 23 (13–46) | 24 (13–39) | 23 (17–46) | 29 (21–39) | 13 (10–26) |

En la fila del tema literal, «donde se mide» deja fuera el op. 30 n.º 2 y el op. 69, en los que el
tema lo expone el piano.

### Lo que comparten las obras redondas

1. **Un tema que vuelve como él mismo.** En 11 de 13 hay al menos un bloque de 4 compases o más
   que vuelve literal: el 18 % de la obra, de mediana. Los regresos del tema son literales en un
   71 % (mediana de las 11 obras en que se mide).
   - Las dos excepciones tienen otra cosa que las ata: Mendelssohn, un *moto perpetuo*; el op. 75
     n.º 4, una célula rítmica obstinada y 80 s por sección.
   - La variación del regreso, cuando la hay, toca una sola cosa: el acompañamiento en el op. 75
     n.º 1; la tonalidad en Mendelssohn; el instrumento en el op. 96.
2. **Pocas ideas, y largas.** Una idea nueva cada 51 s de mediana: 45 s en lo rápido, 57 s en lo
   lento. Las secciones por minuto suben hasta 3,1 solo si buena parte de ellas son el estribillo,
   que vuelve igual (op. 79, *Patética*).
3. **Se repite en el acto.** En 4 de las 15 obras (y en el op. 10 n.º 2, fuera de las 15) hay un
   bloque de 8 compases o más que se repite seguido, literal: con signo de repetición o escrito.
   - Repetición escrita: el op. 75 n.º 1.
   - Signos de repetición: la *alla turca*, el op. 79 y el op. 69 (y el op. 10 n.º 2).
   - Y, en las de Fauré y el op. 75 n.º 2, el tema se repite literal nada más presentarse (4 + 4).
4. **El tramo del 60 al 80 % es reexposición.** Allí solo un 11 % de los compases es nuevo (0–37 %;
   el 37 % es el desarrollo del fragmento del op. 30 n.º 2). Si hay clímax en ese tramo, se hace
   con material conocido: el B repetido del op. 75 n.º 1 o el b de la *Sicilienne*.
5. **El tema se expone en unidades cuadradas.** En las 13 obras, el tema principal es de 4 + 4 o
   de 8 + 8, a menudo con la segunda frase literal. La irregularidad va en las transiciones, en
   las extensiones cadenciales (el estribillo de la *Patética*, de 4 + 4 + 9) y en las codas.
6. **El piano es fórmula o socio.**
   - En lo lento, una figura que dura: 4 compases de mediana, y 10–40 en el op. 75 n.º 1, el
     op. 96 y el Arioso. Dvořák es «fórmula» en el 69–99 % de los compases.
   - En lo rápido, el piano cambia cada 2 compases porque dialoga: es «socio» en el 25–41 % de
     los compases de Beethoven (`calibracion-h9.md`).
7. **La cima no es un acontecimiento único.** La nota más alta suena 2 veces de mediana, y en 8 de
   las 13 más de una. Suele ser la cima del propio tema y vuelve con él: la *Sicilienne* la
   repite 10 veces; la *Patética*, 17; Mendelssohn, 7. Cuando es única, es lenta y lírica (Fauré,
   op. 75 n.º 2 y 3).
8. **El plan tonal es corto.** Hay de 2 a 4 tonalidades establecidas en lo lento (una sola en el
   Vivaldi) y de 3 a 5 en lo rápido, y siempre se vuelve a la tónica para el último regreso. Las codas no modulan, salvo
   un desvío que vuelve en el acto (el La♭ de la *Patética*).
9. **Comienzo y final.**
   - Las 15 entran con el tema en el compás 1 o tras una introducción de 1–2 compases de
     acompañamiento (*Berceuse*, op. 96, Arioso).
   - Las siete lentas románticas acaban en pp o ppp; los arreglos barrocos (Franko, Nachéz), en f.
     Las rápidas acaban en ff (*alla turca*, *Patética*) o en p (op. 79, Mendelssohn).
   - Las codas ocupan el 9–27 % (mediana, 16 %) y casi no traen material nuevo: liquidan el tema
     (op. 79), lo apagan sobre la tónica (*Berceuse*) o repiten la cadencia.

### Dos regímenes de redondez

- **Clásico y romántico** (rondó, ternaria, binaria, scherzo): la redondez es la **vuelta
  reconocible**. El oyente aprende algo y lo vuelve a encontrar.
- **Barroco de un solo afecto** (Arioso, Air, Largo de Vivaldi): no hay vueltas, porque la obra es
  un solo arco de 1–2,5 min. La redondez es **una sola figura de acompañamiento** (Arioso: 10
  compases por cambio), una sola tonalidad o la ida a la dominante y la vuelta, y una sola cima.

Nuestro Arioso en re está en el segundo régimen, con 1,1 secciones por minuto como el de Bach. Es
el que pasó por auténtico a ciegas (`docs/evaluacion-h8.md`). El Largo en do (2,9 secciones por
minuto, frente a 0,8 en Vivaldi) y la Romanza en sol (2,5, frente a 0,8–2,4 en Dvořák) son los dos
que se detectaron en el kit h8. Son tres casos, pero apuntan en la misma dirección.

## 5. Los temas célebres: lo global

Los dos estudios previos midieron rasgos locales: la repetición de *m-types*, la culminación, el
contorno, las sorpresas y la entropía (`memorabilidad-temas.md`). Ninguno separaba los temas
célebres de los de control. Aquí se mide lo global, con `temas_global.py` (23 célebres, 24 de
control; la *alla turca* no se pudo medir):
- **estructura:** período (la cabeza vuelve a la mitad o al cuarto) u oración (la cabeza se
  repite en los c. 3–4);
- **la cabeza:** cuántas veces vuelve su unidad de 2 compases, y en cuántos compases vuelve el
  ritmo del c. 1;
- **la mitad:** el grado de la nota larga de la mitad, abierta o cerrada, y su duración;
- **el final:** el grado de la última nota;
- **la cima y la nota más grave:** dónde están;
- **las mitades:** la diferencia de altura media entre las dos;
- **las alturas:** cuántas clases de altura distintas hay;
- **la densidad:** si la segunda mitad acelera (más notas por compás).

| Rasgo | Célebres (mediana) | Control | Nuestros temas (7) | AUC célebre > control | p |
|---|---:|---:|---:|---:|---:|
| la cabeza (2 c.) vuelve dentro del tema | 1 | 0 | 0 | 0,57 | 0,44 |
| % de compases con el ritmo del c. 1 | 14 | 14 | 33 | 0,50 | 0,98 |
| ritmos de compás distintos (% de compases) | 50 | 63 | 50 | 0,42 | 0,37 |
| nota larga de la mitad (× la duración mediana) | 2,0 | 2,0 | 2,5 | 0,49 | 0,89 |
| la cima, en % del tema | 50 | 41 | 77 | 0,55 | 0,60 |
| ataques de la cima | 1 | 1 | 2 | 0,58 | 0,37 |
| la nota más grave, en % del tema | 48 | 50 | 53 | 0,48 | 0,82 |
| 2.ª mitad − 1.ª (semitonos) | −0,2 | 0,2 | 1,8 | 0,49 | 0,90 |
| clases de altura distintas | 7 | 7 | 8 | 0,48 | 0,79 |
| ámbito (semitonos) | 14 | 17 | 19 | 0,42 | 0,33 |
| densidad de la 2.ª mitad / 1.ª | 1,00 | 0,92 | 1,04 | 0,63 | 0,12 |

Más proporciones, en célebres, control y nuestros temas:
- **estructura:** período, 9 de 23, 8 de 24 y 3 de 7; oración, 3, 3 y 1;
- **mitad abierta** (la nota larga no es 1̂): 74 %, 79 % y 57 %;
- **el final en 1̂:** 39 %, 38 % y **0 %**.

**Lo que dice.**
1. **Tampoco lo global separa la fama.** Ningún rasgo pasa de un AUC de 0,63, ni baja de p = 0,12.
   La estructura de pregunta y respuesta, la vuelta de la cabeza, la mitad abierta y la posición
   de la cima son igual de frecuentes en los célebres que en los de control. Es la misma
   conclusión que `memorabilidad-temas.md`, ahora en lo global: **la fama no está en la forma del
   tema**.
2. **Lo que comparten ambos grupos**, y que sirve de rango normal:
   - en tres de cada cuatro, la nota larga de la mitad queda abierta (2̂, 5̂ o 7̂);
   - la cima cae hacia la mitad (41–50 %);
   - 7 clases de altura;
   - un ámbito de 14–17 semitonos (P90: 22).
3. **Nuestros temas tienen dos anomalías**, en el sentido del § 9 de `memorabilidad-temas.md`
   (fuera del rango no es malo, pero merece otra mirada):
   - **Cromatismo:** la Humoresque usa 11 clases de altura en 8 compases, y el Rondó y la
     Tarantela, 10 en 16. Entre los 47 temas de autor, solo 5 llegan a 10, y ninguno a 11.
   - **Ámbito:** el Rondó abarca 25 semitonos en 16 compases, y la Tarantela, 27. El P90 de los
     temas de autor es de 22.
   - Además, **ninguno de nuestros temas cierra la melodía en 1̂** (0 de 7, frente al 39 %). Es
     deliberado, una «línea de fondo abierta», pero va siempre en la misma dirección.
4. **La consecuencia para la pregunta del usuario.** Si un tema célebre no se distingue por su
   forma, lo que lo vuelve inolvidable es lo que la obra hace con él. En la muestra, los temas
   que se oyen como «el tema de la obra» son los que más vuelven literales:
   - el estribillo del op. 75 n.º 2 suena 4 veces en 2,5 min;
   - el de la *Patética*, 4 veces;
   - el de la *alla turca*, 3 veces, y cada vez con su repetición.

   Es una inferencia, porque aquí no se mide el recuerdo. Pero es coherente con el único dato de
   escucha que tenemos: «En vela», la obra con más repetición literal, es la que se le quedó al
   usuario.

## 6. Contraste con nuestras obras

### Dónde se apartan de los patrones

| Patrón del corpus | Rondó | Tarantela | Humoresque | Csárdás | ¿Se aparta? |
|---|---|---|---|---|---|
| Algún regreso literal de ≥ 4 c. (corpus, mediana 18 %; 11 de 13) | 0 % | 2 % | 0 % | 0 % | **sí, las cuatro** |
| Regresos del tema literales en ≥ 50 % (corpus, mediana 71 %) | 25 % | 39 % | 0 % | 0 % | **sí, las cuatro** |
| ≤ 2 ideas nuevas por minuto (corpus, mediana 1,2; máx. 2,3) | 2,8 | 3,4 | 2,3 | 2,2 | **sí, las cuatro** |
| ≥ 40 s por idea nueva (corpus, mediana 51) | 22 s | 17 s | 26 s | 28 s | **sí, las cuatro** |
| ≤ 20 % de compases nuevos en el 60–80 % (corpus, mediana 11 %) | 17 % | 24 % | 41 % | 44 % | tres de cuatro |
| % variado ≤ 40 (corpus, mediana 33; máx. 48) | 55 | 58 | 42 | 39 | tres de cuatro |
| Piano: figura de ≥ 2,5 c. o socio ≥ 25 % | 1,8 c.; socio 9 % | 1,9 c.; 5 % | 1,4 c.; 21 % | 1,8 c.; — | **sí** |
| Tema expuesto en 4 + 4 / 8 + 8 (todas las del corpus) | 8 + 12 | 7 + 13 | 4 + 8 | 3 + 3 + 2 | **sí, las cuatro** |
| La cima vuelve (corpus, mediana 2 ataques) | 1 | 1 | 1 | 1 | sí (es nuestra regla) |
| Célula repetida en ≥ 65 % de los pulsos (corpus, mediana 68 %) | 73 % | 69 % | 55 % | 51 % | dos de cuatro |
| Ámbito, figuras rítmicas, clímax hacia el 60 % | dentro | dentro | dentro | dentro | no |

Las frases de nuestros temas salen de los planes:
- **Rondó:** A1 de 8 + 12, B de 4 + 5, C de 5 + 7, C2 de 5 + 3.
- **Tarantela:** un tema de 7 + 13.
- **Romanza:** A de 4 + 5.

### La hipótesis, frente a los datos

- **«Demasiadas secciones»: sí.** Tenemos 3,2 secciones por minuto, frente a 1,6, y 2,5 ideas
  nuevas por minuto, frente a 1,2. Lo que dijo el crítico del Rondó («once secciones en 2:40; los
  episodios no tienen tiempo de asentarse») se mide: 22 s por idea nueva, frente a 45 s en el
  corpus rápido.
- **«Demasiadas ideas»: a medias.** El porcentaje de compases nuevos (41 %, frente a 30 %) se
  solapa con el del corpus. El Rondó, en concreto, deriva casi todo de una célula (el 73 % de los
  pulsos la repiten, más que en el corpus). El problema no es la cantidad de material: es que
  **cada aparición es otra variante**.
- **«Poca repetición»: sí, y es lo que más separa.** El retorno literal de 4 compases o más es del
  0–2 % en las cuatro obras de H9, frente al 18 % de mediana del corpus (0–60 %). Todos nuestros
  regresos están reharmonizados, ornamentados, en otro instrumento o en otra tonalidad. Por eso el
  tema solo ocupa un 6–19 % de la obra, frente a un 22 %.
- **«Demasiada elaboración»: sí.**
  - El 48 % de nuestros compases es variado, frente al 33 %.
  - El piano cambia de figura cada 1,8 compases, frente a 2,9 de mediana y 4,0 en lo lento.
  - Necesitamos 21–39 figuras para cubrir el 80 % de los compases, frente a 13.
  - El piano no es ni fórmula sostenida (Dvořák) ni socio (Beethoven). Es un acompañamiento que
    cambia sin dialogar.

### Lo que no esperábamos

1. **El contraejemplo existe, y enseña.** Mendelssohn (9 % literal, 0 % de retorno literal, 48 %
   variado) está en nuestras cifras de variación. Funciona porque toda la obra es **una sola
   figura**: el 83 % de los pulsos la repite, y su ritmo de compás cubre el 39 %. Lo que se puede
   hacer, entonces, es variar mucho con un solo motor, o repetir literal con varias ideas. Nosotros
   variamos mucho con varias ideas.
2. **El op. 30 n.º 2 de Beethoven** (4,5 con el crítico) se parece a nuestras obras en el
   fragmento del kit: 17 % literal, 45 % nuevo, 40 figuras de acompañamiento. Lo separan dos
   cosas: el estribillo vuelve literal (c. 93–109) y el piano es socio (41 %, frente al 5–9 %).
   La repetición literal no basta para la nota del crítico: Rieding repite mucho (35 % literal y
   el tema 100 % literal) y saca un 3,5, porque repite fórmulas y su piano hace «oom-pah». **Es
   necesaria, no suficiente.**
3. **Reservamos la cima, y el corpus no.** Nuestra regla de la cima reservada da siempre un único
   ataque, entre el 57 % y el 83 %. El corpus la repite (mediana 2, hasta 17) y la presenta por
   primera vez hacia el 54 %. En la *Sicilienne* o la *Patética*, la cima es del tema y vuelve con
   él. La cima única es una firma nuestra.
4. **Las frases cuadradas del tema son del corpus.** El aviso `[forma]` de `analisis_oficio.py`
   avisa de las frases cuadradas en toda la obra, y está bien así. Pero lo hemos llevado al tema:
   lo exponemos de 8 + 12 o de 7 + 13, cuando el corpus lo expone de 4 + 4 y deja la asimetría
   para después.
5. **Las repeticiones con signo.** Cinco obras del corpus (4 de las 15 y el op. 10 n.º 2) repiten
   un bloque de 8 compases o más en el acto. Nuestras convenciones prohíben `\repeat`, con razón técnica, pero no prohíben
   escribir la repetición. Nunca la escribimos.
6. **Con el gusto del usuario cuadra** (son cuatro obras, sin estadística). Por orden de
   preferencia: el Rondó y la Tarantela, por delante de la Humoresque y la Csárdás, que gustó
   menos que el Rondó. Las dos preferidas son las que más se repiten y menos novedad traen al
   tramo del 60–80 %:

   | Obra | % retorno variado | % pulsos con la célula repetida | % nuevo en el 60–80 % |
   |---|---:|---:|---:|
   | Rondó | 19 | 73 | 17 |
   | Tarantela | 20 | 69 | 24 |
   | Humoresque | 5 | 55 | 41 |
   | Csárdás | 0 | 51 | 44 |

## 7. Reglas

Cada regla da su medida, el valor del corpus y el de nuestras obras de H9.

1. **Regreso reconocible.** En toda forma con regreso (ABA, rondó, sonatina, scherzo), al menos
   un regreso del tema principal es literal durante 8 compases o más: las mismas alturas y el
   mismo ritmo, en el instrumento que lo expuso y en la tónica. El acompañamiento puede cambiar.
   - Medida: % de retorno literal ≥ 4 c. ≥ 10.
   - Corpus: mediana 18, en 11 de 13. Nuestras: 0–2.
2. **Un tema que se oye.** El tema y sus regresos ocupan un 20 % de la obra o más, y en un rondó
   el estribillo suena tres veces o más. De sus regresos, al menos la mitad de los compases son
   literales.
   - Corpus: 22 % y 71 %. Nuestras: 6–19 % y 0–39 %.
3. **Pocas ideas nuevas.** Como mucho, 2 ideas nuevas por minuto, y que cada una dure 40 s o más
   antes de la siguiente. Las secciones que son regresos no cuentan.
   - Corpus: 1,2 por minuto y 51 s. Nuestras: 2,2–3,4 y 17–28 s.
4. **Repetir más que variar.** Entre el 25 y el 50 % de los compases de la melodía repiten literal
   uno anterior, y como mucho el 40 % es variación.
   - Corpus: 35 % y 33 %. Nuestras: 7–18 % y 39–58 %.
5. **Variar una sola cosa cada vez.** Un regreso cambia el acompañamiento, la tonalidad o el
   instrumento, pero no los tres a la vez, ni además la melodía. Se mide por regreso: si el 70 %
   de sus compases está fuera de la clase literal o transportada, ha cambiado demasiado.
6. **El tramo del 60 al 80 % es terreno conocido.** Como mucho, un 20 % de compases nuevos en él.
   El clímax, si cae ahí, se hace con material ya oído.
   - Corpus: 11 % (0–37). Nuestras: 17–44 %.
7. **El tema, en unidades cuadradas.** La primera exposición del tema es de 4 + 4 o de 8 + 8, con
   la segunda frase igual o casi. Las extensiones, elisiones y cadencias evitadas van después: en
   la transición, en la vuelta y en la coda.
8. **Repetir en el acto.** En danzas, rondós y scherzos, el primer período (8–16 compases) se
   repite literal en seguida, escrito si hace falta, porque no usamos `\repeat`. En lo lírico, la
   segunda frase del tema repite la primera.
   - Corpus: 4 de 15 con un bloque repetido (y el op. 10 n.º 2); Fauré y el op. 75 n.º 2, con la
     2.ª frase literal. Nuestras: ninguna.
9. **El piano se queda o dialoga.** Su figura dura 2,5 compases o más de media antes de cambiar,
   con 15 figuras como mucho para el 80 % de los compases. Si cambia más a menudo, que sea porque
   dialoga: socio en el 25 % de los compases o más, el aviso `[piano socio]`.
   - Corpus: 2,9 compases y 13 figuras. Nuestras: 1,8 compases y 21–39 figuras.
10. **Un motor, si se varía mucho.** Si el regreso no es literal (estilo Mendelssohn), una sola
    figura tiene que repetirse en el 75 % de los pulsos o más.
    - Mendelssohn: 83 %. Humoresque y Csárdás: 51–55 %.
11. **La cima puede volver.** Si la nota más alta es la cima del tema, vuelve con el tema: el
    corpus la ataca 2 veces de mediana. Reservar una cima más alta para un único clímax es una
    opción, no una ley.
12. **Temas dentro del rango.** El tema principal tiene como mucho 9 clases de altura en 8–16
    compases y un ámbito de 22 semitonos o menos (el P90 de los 47 temas de autor). Si pasa, que
    sea a propósito.

## 8. Avisos que se podrían añadir al analizador (propuesta; no implementados)

Hay tres medidas que separan bien las obras reales de las nuestras. Las tres saldrían en
`analisis_global.py`, como avisos y no como errores, igual que el resto:

1. **`[regreso literal]`** (regla 1).
   - **Con plan:** las secciones de regreso son las que repiten la letra de una anterior (A2, A3,
     A′, T1r). En cada una se compara compás a compás la melodía del instrumento de la sección
     original con la de esa sección, dejando pasar el cambio de octava. Avisa si ningún regreso
     tiene 8 compases seguidos iguales en alturas y ritmo.
   - **Sin plan:** avisa si el % de retorno literal ≥ 4 c. queda por debajo de 5 y la forma no es
     de un solo tramo.
   - **Separación:** daría aviso en las 4 obras de H9 y en la Romanza. En el corpus, solo en
     Mendelssohn y en el op. 75 n.º 4, que se salvan por las reglas 10 y 3.
   - El aviso debería nombrar el regreso más cercano a literal y lo que cambia en él.
2. **`[ideas por minuto]`** (regla 3).
   - **Cuenta:** las secciones del plan que no son regreso, tras juntar las subsecciones seguidas
     del mismo tipo, divididas por `duracion_min`.
   - **Umbral:** avisa por encima de 2,0 ideas nuevas por minuto, **solo si además falla
     `[regreso literal]`**. Las dos obras del corpus que pasan de 2,0 (el op. 79, con 2,1, y el
     fragmento del op. 30 n.º 2, con 2,3) son rápidas y tienen el estribillo literal, así que
     callarían. Un umbral solo, sin esa condición, tendría que subir a 2,3 y dejaría fuera la
     Humoresque (2,3) y la Csárdás (2,2).
   - **Separación:** con la condición, daría aviso en las 4 obras de H9 (2,2–3,4) y en el Largo en
     do (2,3). En el corpus, en ninguna.
   - **Con más detalle:** los segundos por idea nueva; el corpus no baja de 27, y nuestras obras de
     H9 están entre 17 y 28.
3. **`[reexposición nueva]`** (regla 6).
   - **Cuenta:** el % de compases de clase «nueva» (incluidos los que solo repiten el ritmo) entre
     el 60 y el 80 % de la obra.
   - **Umbral:** avisa por encima de 25.
   - **Separación:** daría aviso en la Humoresque, la Csárdás y la Romanza. En el corpus, solo en
     el fragmento del op. 30 n.º 2, que en ese punto está en pleno desarrollo.

La clase de compás que necesitan las tres (literal, transportada, variada o nueva) está en
`anatomia.py`, y se puede trasladar tal cual.

El acompañamiento inquieto (regla 9) no separa limpio por sí solo: la *Sicilienne*, el Vivaldi y
el op. 30 n.º 2 también cambian a menudo. Por eso conviene dejarlo como parte del aviso
`[piano socio]` que ya existe, no como un aviso nuevo.

## 9. Límites

- **La muestra.**
  - Son 13 obras clásicas y románticas, más 2 barrocas.
  - Tres obras rápidas son fragmentos: el op. 30 n.º 2, el op. 69 y la *Kreutzer*.
  - Hay pocas obras de salón, que es nuestro estilo: no hay Squire ni Popper en formato
    codificado (`corpus-rapido.md`).
- **Lo literal se mide en la melodía del solista.**
  - Un tema que expone el piano no se ve: por eso el op. 30 n.º 2 y el op. 69 llevan asterisco.
  - La columna «ret. cualq. voz» lo corrige en parte.
  - Una melodía con anacrusa que cruza la barra se mide igual en todas las obras, pero puede
    rebajar la repetición en las que se desplazan medio compás.
- **Las secciones del corpus las he contado yo**, con el mismo grano que nuestros planes. El
  conteo de los planes puede ser más fino: el plan del Rondó tiene 11 secciones, y aquí, juntando
  las seguidas del mismo tipo, salen 10.
- **El análisis tonal automático (Krumhansl–Kessler) no es fiable** con las relativas. Los planes
  tonales del § 2 se leyeron en la partitura.
- **Las repeticiones con signo pesan.** Inflan la repetición literal de la *alla turca*, el op. 79,
  el op. 69 y el op. 10 n.º 2, pero es lo que oye el oyente. Sin ellas, las cuatro seguirían por
  encima de nuestras obras: tienen regresos del estribillo literales fuera de las repeticiones.
- **Los temas:** 47 temas no detectan efectos pequeños (ver `memorabilidad-temas.md`, § 8). Que
  no salga nada no prueba que no haya nada.
- **Lo del gusto del usuario** son cuatro obras ordenadas. Es una pista, no una correlación.
- **La Csárdás se estaba revisando mientras tanto.** Se midió la versión del 14-12-2026, que tiene
  129 compases (el catálogo dice 133). Si cambia, hay que volver a medirla.

## 10. Reproducir

Los scripts y los datos están en `docs/investigacion/anatomia-corpus/`. Se ejecutan desde la raíz
del repositorio:

```powershell
python docs/investigacion/anatomia-corpus/anatomia.py medir            # medidas.json (todas las obras)
python docs/investigacion/anatomia-corpus/anatomia.py extra            # extra.json (retornos variados, célula)
python docs/investigacion/anatomia-corpus/anatomia.py tema             # tema.json (el tema en la obra)
python docs/investigacion/anatomia-corpus/anatomia.py resumen <id>     # mapa de retornos y tonalidades
python docs/investigacion/anatomia-corpus/anatomia.py mapa <id>        # compás a compás
python docs/investigacion/anatomia-corpus/final.py                     # % nuevo por quintos
python docs/investigacion/anatomia-corpus/temas_global.py              # rasgos globales de los 48 temas
python docs/investigacion/anatomia-corpus/tabla.py tabla|resumen       # tablas de los § 3 y 4
```

Los identificadores son los de `repertorio/corpus.toml`, más `faure-berceuse`, `faure-sicilienne`
y los slugs de nuestras obras.

Las columnas de secciones, ideas nuevas por minuto y segundos por idea nueva salen del mapa formal
de cada obra (§ 2 y planes), no de un script. Esos mapas están en `tabla.py`, en el diccionario
`SEC`.
