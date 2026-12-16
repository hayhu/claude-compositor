# Repetición y cambio frente a los maestros, a tres escalas (16-12-2026)

Pregunta del usuario: «Tengo la sensación de que en algunas frases o pasajes de las grandes obras, manteniendo la
coherencia, los cambios son mayores que en las que componemos. ¿Hemos exagerado en algún momento lo de repetir o
variar poco?»

Es un estudio de solo lectura: no se ha cambiado ninguna obra, regla ni herramienta. Los scripts están en el
*scratchpad* y su código va en el apéndice.

## Respuesta corta

**Sí, en un sitio concreto, y no en general.** En lo lento, el usuario tiene razón en el nivel de la frase y del
regreso. Allí repetimos la melodía de frases enteras más literal que los maestros. Para compensarlo, cambiamos lo de
debajo: el bajo, la armonía y la figura del piano. Los maestros hacen lo contrario. Sostienen el acompañamiento y
dejan que la melodía cambie de verdad a partir del 2.º–4.º compás. La coherencia, en ellos, no viene de copiar la
frase: viene de la célula, que se repite o se secuencia compás a compás, y de un acompañamiento que no cambia.

- **Donde repetimos más:**
  - **La 2.ª frase de la exposición** (a′). En los lentos de violín, la melodía de a′ es literal en un 62–100 %
    (m29 y m30: 100 %, P95). En los maestros lentos, la mediana es 0 %; en los líricos, 25 %.
  - **La configuración del regreso.** «Melodía literal y debajo cambia algo» es lo que hacemos en el 100 % de los
    regresos de m29, m30 y el Nocturno v2. Los maestros lo hacen en el 5–6 %. Su caso típico es la melodía variada
    (73–76 %).
  - **El tamaño del cambio.** Cuando cambiamos un compás de melodía en un tramo que vuelve, lo cambiamos poco: un
    adorno (distancia 0,25–0,38 en m29 y m30, P20). Los maestros lo recomponen (0,55–0,62).
- **Donde no repetimos más:**
  - **Compás a compás.** Variamos igual o más que los maestros. El violín cambia de ritmo en casi cada compás:
    3 % de compases con el ritmo del anterior (P8) y 6,3–6,6 ritmos distintos por cada 8 compases (P83–89).
  - **Lo literal en toda la obra.** Nuestros lentos tienen un 28–51 % de compases literales (P36–75). Los maestros,
    un 37 %.
  - **La textura.** El piano cambia de figura más a menudo que en los maestros, y sobre todo bajo las repeticiones:
    el patrón se conserva en el 0–10 % de los compases repetidos, frente al 60 % de los maestros.
- **Lo rápido va al revés.** El Rondó, la Tarantela, la Humoresque y el Vals v4 cambian casi todo en los regresos:
  3,5–4,0 capas por regreso (P92–98) y melodía literal en un 7–29 % (P6–19).
- **La regla que empuja a repetir de más** es `rep.regreso-literal`, con su cifra «≥ 1 regreso literal de
  ≥ 8 compases». Solo la cumplen el 45 % de los maestros lentos y el 36 % de los líricos (33 % sin las
  repeticiones con signo). En m30, a′ se dejó literal para cumplirla. Con ella empujan la última frase de
  `rep.inmediata` («si todo repite, cambia la textura») y P5 («melodía literal, bajo nuevo»).

## 1. Material y método

**Obras medidas.**
- **Maestros:** los 75 lentos y los 93 rápidos de la calibración por carácter (`salida/_calibracion-caracter.json`,
  `repertorio/corpus.toml`, con el carácter por el tempo de referencia).
- **Líricos:** de los lentos, un subconjunto de 36, lo más cercano a nuestros nocturnos y romanzas. Son Dvořák,
  Schumann, Mendelssohn, Grieg, Chaikovski, Chopin, Brahms, Field y Schubert, más los op. 13/2 y op. 79/2 de
  Beethoven. Quedan fuera las variaciones, las marchas y la danza húngara.
- **Menores:** las 51 piezas `pedagogico-menor` de `corpus-pedagogico.toml`. Son de todo carácter, sobre todo
  moderado, así que sirven solo como referencia.
- **Nuestras:**
  - en lento, los lentos del examen m24, m27, m29 y m30, de violonchelo (vc) y de violín (vn), y el Nocturno de las
    dos orillas v1 y v2;
  - en rápido, el Vals del último baile v4, el Rondó brillante, la Tarantela y la Humoresque.
- No se han abierto las referencias del examen ni `evaluacion/`.

**Lectura.** Se reutiliza `Pieza` de `docs/investigacion/metodo-2-1/capas_m21.py`, que lee los eventos, el bajo, la
armonía y la textura. Se cambian tres cosas:
- **La melodía es siempre el pentagrama del solista**, el de la ficha `melodia` o, en las nuestras, el violín o el
  violonchelo. `capas_m21` elegía el «portador» más activo, y en lo lento se quedaba con la figuración de la m.d.
  Es la misma convención que `anatomia.py`: si el piano canta el tema, ese compás no cuenta como melodía.
- **El bajo es el estructural:** la nota más grave al empezar cada medio compás (o compás), sin mirar las
  duraciones de la figuración.
- **La armonía** son las clases de altura de cada medio compás sin la melodía. Es la misma si el índice de Jaccard
  es ≥ 0,6.

**Clase de un compás de melodía frente a otro**, como `analisis_economia.clasificar`:
- *literal*: mismas alturas y ritmo; también cuenta a la octava;
- *transportado*: mismos intervalos y ritmo;
- *variado*: mismo ritmo y contorno, o alturas parecidas (SequenceMatcher ≥ 0,75 con ≥ 3 notas);
- *ritmo*: solo el ritmo;
- *nuevo*: lo demás.

Los tres primeros tipos son «reconocibles». La **distancia** de un cambio es 1 − el parecido de las alturas: 0 es
igual y 1 es todo distinto.

**Las escalas.**

| Escala | Qué se compara |
|---|---|
| 1. Compás | cada compás con el anterior: ritmo, alturas, registro; ritmos y compases distintos por cada 8 |
| 2a. Exposición | los 8 compases que siguen al tema frente a sus 8 primeros (y lo mismo con 4 + 4) |
| 2b. Repetición inmediata | un bloque de 8 o 4 compases cuya cabeza y la mitad de sus compases reconocen el bloque anterior |
| 3a. Regresos | tramos de ≥ 4 compases reconocibles a ≥ 12 compases de su original |
| 3b. Regreso del tema | 8 compases desde cada vuelta de la cabeza del tema (sus dos primeros compases reconocibles), frente a los 8 del tema |
| Textura | el patrón de ataques del acompañamiento (todo lo que no es melodía), compás a compás |

En cada repetición o regreso se mide qué parte de sus compases conserva cada capa: melodía literal, bajo, armonía,
patrón y acompañamiento nota a nota. Una capa **cambia** si conserva menos de la mitad. El registro cambia si la
melodía se mueve ≥ 7 semitonos.

**Percentil.** «P84» quiere decir que el 84 % de los maestros del mismo carácter tienen un valor menor. Tanto P90
como P10 son extremos.

**Repeticiones con signo.** El corpus las tiene desplegadas, así que suenan como copias. Se aíslan como «copias
totales»: bloques iguales en todas las capas justo detrás de su original. En lo lento pesan poco:
- son el 6 % de las repeticiones inmediatas (21 de 343) y 3 de 181 regresos;
- solo el 25 % de los maestros lentos tiene alguna;
- quitarlas baja la mediana de compases literales del 37 al 33 %.

No cambian ninguna conclusión.

## 2. Dentro de la frase: compás a compás

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % de compases con el mismo ritmo que el anterior | 6 · 19 · 50 | 22 | 8 (P15) | 14 (P33) | 18 (P49) | 16 (P40) | 0 (P3) | 3 (P7) | 3 (P8) | 3 (P8) | 28 (P68) | 19 (P51) |
| % con el ritmo de 1 o 2 c. antes | 12 · 32 · 65 | 38 | 38 (P59) | 32 (P51) | 37 (P57) | 32 (P47) | 24 (P28) | 21 (P23) | 13 (P11) | 10 (P8) | 52 (P77) | 53 (P77) |
| % que repite o varía el compás anterior (eco, secuencia) | 0 · 11 · 26 | 13 | 3 (P15) | 3 (P15) | 5 (P27) | 5 (P27) | 0 (P6) | 0 (P6) | 3 (P19) | 3 (P19) | 13 (P55) | 15 (P59) |
| Distancia de ritmo al compás anterior | 0,30 · 0,54 · 0,71 | 0,51 | 0,53 (P45) | 0,45 (P29) | 0,54 (P48) | 0,56 (P52) | 0,72 (P91) | 0,77 (P97) | 0,72 (P92) | 0,71 (P91) | 0,44 (P27) | 0,51 (P41) |
| Distancia de alturas al compás anterior | 0,61 · 0,73 · 0,80 | 0,71 | 0,81 (P93) | 0,81 (P93) | 0,71 (P39) | 0,70 (P39) | 0,81 (P93) | 0,79 (P87) | 0,71 (P39) | 0,72 (P40) | 0,75 (P63) | 0,73 (P47) |
| Ritmos distintos por 8 c. | 3,26 · 5,05 · 6,61 | 4,64 | 4,20 (P31) | 4,55 (P36) | 5,00 (P49) | 5,21 (P53) | 5,50 (P65) | 5,86 (P76) | 6,28 (P83) | 6,56 (P89) | 3,92 (P25) | 3,85 (P21) |
| Compases distintos por 8 c. | 6,51 · 7,57 · 8,00 | 7,21 | 7,65 (P63) | 7,65 (P63) | 8,00 (P91) | 8,00 (P91) | 7,50 (P46) | 7,64 (P61) | 8,00 (P91) | 8,00 (P91) | 7,44 (P44) | 7,57 (P52) |

- **Aquí no repetimos más que los maestros.** El violonchelo está en la mediana. El violín cambia de ritmo en casi
  cada compás: P83–97 en la distancia y en los ritmos por 8. Se comprobó con los maestros del mismo compás (23 en
  4/4): sigue en P74–87.
- **Lo que falta es el eco corto.** En el maestro, el 11–13 % de los compases repite o varía el anterior: la idea
  básica que se repite, o una secuencia. En m24–m30, el 0–5 %. Cada compás de m29 y m30 es distinto de todos los
  demás de su ventana: 8 de 8 (P91).
- **Los Nocturnos** son la excepción por el otro lado: repiten el ritmo a uno o dos compases (53 %, P77), aunque
  dentro de la banda.

## 3. Entre frases

### 3.1 La exposición: la 2.ª frase frente a la 1.ª (8 + 8)

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % de melodía literal | 0 · 0 · 88 | 25 | 75 (P81) | 75 (P81) | 50 (P76) | 50 (P76) | 75 (P81) | 62 (P78) | 100 (P95) | 100 (P95) | 50 (P76) | 50 (P76) |
| % de melodía nueva | 0 · 80 · 100 | 50 | 12 (P15) | 12 (P15) | 50 (P33) | 50 (P33) | 12 (P15) | 25 (P23) | 0 (P6) | 0 (P6) | 25 (P23) | 25 (P23) |
| % de bajo igual | 0 · 12 · 100 | 25 | 88 (P82) | 88 (P82) | 50 (P72) | 50 (P72) | 0 (P18) | 62 (P75) | 88 (P82) | 88 (P82) | 12 (P44) | 12 (P44) |
| % de patrón de acompañamiento igual | 0 · 38 · 100 | 50 | 100 (P91) | 0 (P19) | 0 (P19) | 0 (P19) | 12 (P39) | 0 (P19) | 0 (P19) | 0 (P19) | 100 (P91) | 62 (P63) |

- **Es el hallazgo más claro.** En los maestros, la 2.ª frase de 8 compases es sobre todo melodía nueva: mediana
  del 80 %, y del 50 % en los líricos.
- **El 4 + 4 no lo cambia.** Tomando la más literal de las dos escalas (4 + 4 u 8 + 8), la mediana de los líricos
  es 50 %. Solo el 36 % repite ≥ 75 % de su 2.ª frase, y ahí entran las repeticiones con signo (Schumann op. 28/2,
  c. 9–16).
- **El violonchelo de m29 y m30 está en la norma del período paralelo**: 50 % literal, con la cabeza igual
  (c. 11–14 = c. 3–6) y la continuación nueva.
- **El violín de m24–m30 es el caso extremo:** 62–100 % literal. En m29 y m30, los c. 9–16 repiten los c. 1–8
  nota por nota, con el mismo bajo y la misma armonía (88 %). Solo cambia la figura del piano, de corcheas a
  tresillos.

### 3.2 La repetición inmediata (donde la hay)

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % de la obra en repetición inmediata | 0 · 19 · 59 | 36 | 48 (P77) | 48 (P77) | 18 (P46) | 18 (P46) | 47 (P75) | 47 (P75) | 24 (P55) | 24 (P55) | 25 (P59) | 18 (P47) |
| % de melodía literal | 0 · 47 · 75 | 50 | 45 (P50) | 45 (P50) | 67 (P84) | 67 (P84) | 50 (P58) | 38 (P43) | 100 (P97) | 100 (P97) | 40 (P43) | 44 (P49) |
| % de bajo igual | 12 · 44 · 88 | 44 | 30 (P33) | 30 (P33) | 50 (P59) | 50 (P59) | 0 (P3) | 31 (P34) | 88 (P90) | 88 (P90) | 0 (P3) | 0 (P3) |
| % de armonía igual | 16 · 57 · 85 | 55 | 45 (P29) | 35 (P22) | 25 (P14) | 25 (P14) | 6 (P7) | 12 (P10) | 88 (P91) | 88 (P91) | 0 (P3) | 8 (P9) |
| % de patrón igual | 16 · 63 · 100 | 60 | 55 (P45) | 10 (P10) | 0 (P3) | 0 (P3) | 38 (P24) | 0 (P3) | 0 (P3) | 0 (P3) | 69 (P55) | 42 (P29) |
| Capas que cambian | 0 · 1,78 · 3,00 | 1,95 | 3,00 (P88) | 3,25 (P92) | 2,00 (P56) | 2,00 (P56) | 3,00 (P88) | 3,33 (P93) | 1,00 (P33) | 1,00 (P33) | 3,00 (P88) | 3,00 (P88) |
| Distancia del compás de melodía que cambia | 0,37 · 0,68 · 0,87 | 0,68 | 0,71 (P55) | 0,71 (P55) | 0,59 (P40) | 0,59 (P40) | 0,81 (P75) | 0,69 (P55) | — | — | 0,77 (P67) | 0,59 (P40) |

- **El maestro repite la frase y cambia la melodía:** la mitad de sus compases (47–50 % literal), y la cambia de
  verdad (0,68). Debajo conserva el patrón (60–63 %) y casi la mitad del bajo.
- **Nosotros cambiamos lo de debajo.** El patrón se conserva en el 0–10 % desde m27, y la armonía en el 0–45 %. En
  m24, m27 y los Nocturnos, eso son 3 capas por repetición (P88–93).
- **m29 y m30 (violín) están en el otro extremo:** la melodía, el bajo y la armonía repiten al 88–100 %, y cambia
  solo el patrón (1 capa).

## 4. Entre secciones: los regresos

### 4.1 Tramos que vuelven (≥ 4 c., a ≥ 12 c. de su original)

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % de la obra en regresos | 0 · 18 · 47 | 23 | 33 (P73) | 31 (P67) | 11 (P37) | 11 (P37) | 26 (P60) | 26 (P60) | 21 (P51) | 15 (P40) | 22 (P52) | 15 (P43) |
| % de melodía literal | 4 · 59 · 91 | 62 | 71 (P68) | 62 (P53) | 80 (P76) | 80 (P76) | 67 (P60) | 56 (P45) | 100 (P95) | 80 (P76) | 64 (P56) | 90 (P89) |
| Distancia del compás de melodía que cambia | 0,19 · 0,62 · 0,92 | 0,55 | 0,60 (P47) | 0,58 (P45) | 0,25 (P20) | 0,38 (P24) | 0,87 (P80) | 0,33 (P20) | — | 0,29 (P20) | 0,69 (P65) | 0,60 (P47) |
| % de bajo igual | 20 · 65 · 98 | 65 | 21 (P11) | 0 (P3) | 60 (P48) | 20 (P11) | 0 (P3) | 0 (P3) | 0 (P3) | 0 (P3) | 0 (P3) | 0 (P3) |
| % de armonía igual | 25 · 82 · 100 | 67 | 43 (P18) | 31 (P17) | 80 (P48) | 40 (P17) | 0 (P3) | 0 (P3) | 29 (P17) | 20 (P9) | 50 (P22) | 80 (P48) |
| % de patrón igual | 20 · 81 · 100 | 82 | 71 (P39) | 15 (P9) | 0 (P2) | 60 (P33) | 0 (P2) | 0 (P2) | 0 (P2) | 0 (P2) | 29 (P19) | 10 (P6) |
| Capas que cambian | 0 · 1,50 · 3,00 | 1,00 | 2,00 (P59) | 3,50 (P96) | 1,00 (P38) | 2,00 (P59) | 3,00 (P85) | 3,00 (P85) | 3,00 (P85) | 3,00 (P85) | 3,00 (P85) | 2,00 (P59) |

### 4.2 Qué capa cambia: la configuración del regreso

Las repeticiones y los regresos de todas las obras de cada grupo se cuentan juntos. Cada celda es el % de ellos.

| Configuración | Maestros lentos | Líricos | Menores | Nuestras lentas | m29, m30, Noct. v2 |
|---|---:|---:|---:|---:|---:|
| **Regresos** (n) | 165 | 87 | 97 | 13 | 5 |
| Melodía no literal (< 80 % de compases literales) | 73 | 76 | 72 | 46 | **0** |
| Melodía literal y debajo cambia algo | 6 | 5 | 8 | 54 | **100** |
| Melodía que cambia sobre bajo y patrón quietos | 24 | 20 | 34 | 0 | **0** |
| Cambia el bajo | 51 | 57 | 46 | 92 | 80 |
| Cambia el patrón | 38 | 41 | 8 | 77 | 80 |
| **Repeticiones inmediatas** (n) | 322 | 174 | 234 | 23 | 6 |
| Melodía no literal | 89 | 90 | 86 | 83 | 67 |
| Melodía literal y debajo cambia algo | 5 | 6 | 5 | 13 | 33 |
| Melodía que cambia sobre bajo y patrón quietos | 32 | 30 | 43 | 0 | 0 |

**Es el centro de la respuesta.** El regreso del maestro lento es una melodía que se reconoce pero cambia. Uno de
cada cuatro lo hace sobre el mismo bajo y la misma figura. «Melodía literal con capas nuevas debajo» es raro en él
(5–6 %). Lo hacen nuestros regresos de m29, m30 y el Nocturno v2, todos.

### 4.3 El regreso del tema, medido en 8 compases desde la cabeza

La tabla 4.1 solo ve el tramo que coincide; donde el maestro se aparta, el tramo se corta. Aquí se miran siempre los
8 compases que siguen a la cabeza.

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % literal en 8 c. | 25 · 56 · 100 | 50 | 44 (P39) | 44 (P39) | 31 (P22) | 25 (P14) | 44 (P39) | 50 (P46) | 88 (P76) | 50 (P46) | 56 (P50) | 56 (P50) |
| % literal en los c. 1–4 | 30 · 75 · 100 | 67 | 62 (P42) | 62 (P42) | 50 (P27) | 38 (P14) | 62 (P42) | 75 (P55) | 100 (P82) | 75 (P55) | 75 (P55) | 75 (P55) |
| % literal en los c. 5–8 | 0 · 38 · 100 | 38 | 25 (P32) | 25 (P32) | 12 (P27) | 12 (P27) | 25 (P32) | 25 (P32) | 75 (P73) | 25 (P32) | 38 (P47) | 38 (P47) |
| % de patrón igual | 1 · 69 · 100 | 75 | 62 (P41) | 12 (P16) | 19 (P19) | 25 (P22) | 38 (P31) | 0 (P5) | 0 (P5) | 0 (P5) | 25 (P22) | 6 (P14) |

- **El plan del maestro:** la cabeza literal (75 % en los c. 1–4) y la continuación transformada (38 % en los
  c. 5–8), sobre el acompañamiento del tema (69–75 %).
- **El violonchelo de m29 y m30 ya hace lo primero:** la continuación sube al clímax. No hace lo segundo: el
  acompañamiento cambia.
- **El violín de m29 era el caso extremo:** 88 % literal, también en los c. 5–8. m30 lo baja al 50 %, la mediana.
- **Sesgo del analizador.** `analisis_economia.Economia.tema` solo cuenta el tramo que coincide. Por eso los
  maestros lentos dan una mediana del 100 % de regresos «literales» (`calibracion-economia-tablas.md`, `t_lit`).
  Medido en 8 compases desde la cabeza:
  - el 56–61 % de los regresos del tema tiene ≥ la mitad de sus compases literales;
  - solo el 28–34 % tiene ≥ 80 %;
  - la mitad de los maestros lentos (37 de 75) ni siquiera tiene un regreso de la cabeza que se pueda medir así.

### 4.4 Lo literal en toda la obra (`rep.proporciones`, `rep.regreso-literal`)

| Medida | Maestros lentos P10 · P25 · P50 · P75 · P90 | Líricos P50 | Nuestras lentas |
|---|---|---|---|
| % de compases literales (a cualquier compás anterior) | 9 · 16 · 37 · 51 · 61 | 38 | 28–51 (P36–75) |
| Ídem, sin las copias totales (signo) | 6 · 14 · 33 · 46 · 54 | 38 | igual (no tenemos) |
| Tirada literal más larga (c.) | 0 · 0 · 7 · 13,5 · 29 | 5 | 4–8 |
| Piezas con una tirada literal ≥ 8 c. | 45 % (36 % sin signo) | 36 % (33 %) | 5 de 10 |
| Piezas con una tirada literal ≥ 4 c. | 71 % (67 %) | 75 % (72 %) | 10 de 10 |

En el total no repetimos más que el maestro. La diferencia está en **dónde** va lo literal:
- **en el maestro**, en el eco corto, en las cadencias y en la cabeza;
- **en nosotros**, en frases enteras de 8 compases.

## 5. Textura

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m24 vn | m27 vn | m29 vn | m30 vn | Noct. v1 | Noct. v2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compases seguidos con el mismo patrón (media) | 1,04 · 1,27 · 2,61 | 1,43 | 2,21 (P79) | 1,35 (P55) | 1,16 (P36) | 1,19 (P41) | 1,55 (P67) | 1,10 (P20) | 1,06 (P15) | 1,06 (P15) | 1,91 (P73) | 1,17 (P39) |
| % de compases con el patrón del anterior | 3 · 21 · 62 | 30 | 55 (P79) | 26 (P55) | 14 (P36) | 16 (P41) | 35 (P67) | 9 (P20) | 6 (P15) | 6 (P15) | 48 (P73) | 15 (P39) |
| Patrones distintos por 8 c. | 2,31 · 5,20 · 7,42 | 4,79 | 3,61 (P25) | 5,56 (P53) | 6,16 (P67) | 5,95 (P65) | 5,21 (P51) | 6,93 (P84) | 7,00 (P86) | 7,00 (P86) | 3,90 (P32) | 5,59 (P55) |

- **La medida es estricta:** cualquier ataque distinto cambia el patrón. Por eso el maestro también cambia a menudo
  (mediana: 1,3 compases seguidos).
- **Aun así, m27–m30 están del lado del cambio**, sobre todo el violín (P15–20).
- **m24 y el Nocturno v1 sostenían la figura** (P73–79). Desde m27, la textura es lo que cambiamos para no copiar.

## 6. Lectura de cuatro maestros frente a m29

Se leyeron con `partitura_texto.py` y con una vista compacta (melodía, bajo y patrón por compás; `compacto.py`, en el
apéndice).

**Schumann, Romanza op. 28/2.**
- **El tema (c. 1–8)** se hace con una idea de dos compases: el c. 3 es el c. 1 una 3.ª más arriba, variado, y el c. 4
  repite el c. 2. Siguen cuatro compases en otra célula, que se sostiene en los c. 5–7 con alturas que se mueven, y la cadencia.
- **Los c. 9–16** copian los c. 1–8 en todas las capas: es probablemente la repetición con signo de la fuente.
- **El regreso (c. 26)** trae la cabeza literal cuatro compases. Los dos primeros van sobre otro bajo: Do♯, la
  dominante, en lugar de Fa♯. Desde el c. 30, la continuación es nueva: sube al La4, que es la cima, y la figura
  del acompañamiento cambia.
- **La coda (c. 39–42)** trae la cabeza en aumentación.
- **Lo que hace:** repite mucho a escala corta, con la idea y su eco. En el regreso cambia mucho, pero solo después
  de la cabeza.

**Mendelssohn, *Gondellied* op. 19/6.**
- **El acompañamiento:** la figura de barcarola de la m.i. es casi el único patrón de toda la pieza.
- **El tema (c. 7–10):** en la 2.ª frase, el c. 12 repite el c. 8 y el c. 13 varía el c. 9. Desde el c. 14, la
  melodía es nueva y sube al La5 (c. 15). Del regreso, solo vuelve la cabeza; la continuación es un 60–70 % nueva.
- **El centro (c. 17–33)** vive de ecos de compás: los c. 19 = 20 y 26 = 27, las secuencias de los c. 21–23 y los
  c. 30–31, que repiten los c. 26–27.
- **El regreso (c. 34–39):** la cabeza literal un compás y medio, con el mismo ritmo. Pero en los c. 36 y 38 las
  alturas saltan dos octavas, hasta el Re6. Es un cambio grande, que no rompe nada porque el ritmo y la barcarola
  siguen.
- **La coda (c. 40–42)** cita la introducción casi literal.

**Dvořák, Romántica op. 75/4.**
- **La célula rítmica** (la figura con puntillo y su anacrusa) está en casi todos los compases. Las alturas se
  mueven mucho: «ritmo fijo, altura móvil».
- **La 2.ª frase (c. 9–14)** repite el c. 1 salvo el final. Los c. 10–13 son nuevos: una secuencia ascendente en la
  misma célula, sobre un bajo que baja (Mi♭1, Re1). El c. 14 repite la cadencia del c. 8. De 6 compases, se
  conservan la cabeza y la cadencia.
- **Lo literal que hay** es de material nuevo (los c. 27–29 = c. 21–23) y de las cadencias (el c. 31 = c. 8). El
  tema no vuelve en bloque.
- **La coda (c. 34–40)** es nueva, con la cima en Si♭5.

**Chopin, Nocturno op. 27/2.**
- **El acompañamiento:** la m.i. tiene un solo patrón en 75 de 77 compases.
- **El tema (c. 2–9)** no se repite: sigue una continuación larga y cada vez más adornada (c. 10–25).
- **Primer regreso (c. 26):** los c. 26–29 son los c. 2–5 literales, cuatro compases. Después vienen un cambio de
  ritmo (c. 30), dos compases adornados y una extensión nueva que sube al Mi6–Fa♯6 (c. 33–34).
- **Segundo regreso (c. 46):** tres compases literales. En el c. 49 cambia una sola nota, Si en lugar de La, y con
  ella el giro armónico. Los c. 50–52 son una fioritura nueva hasta el Si6. Los c. 54–57 traen el material de los
  c. 14–17, adornado de otra manera.
- **Lo que hace:** la superficie del acompañamiento quieta y la melodía que florece cada vez más lejos.

**m29, lento de violonchelo.**
- **El tema (c. 3–10)** y su consecuente (c. 11–18): la cabeza literal cuatro compases (c. 11–14 = c. 3–6) y la
  continuación nueva. Es la norma del maestro.
- **El acompañamiento** cambia de patrón en casi cada compás: 25 patrones en 44 compases. El maestro lo sostiene.
- **El regreso (c. 29–40)** varía la cabeza sobre un pedal de La. Sigue la melodía literal cinco compases
  (c. 31–35 = c. 3–7), con otro bajo y otra figura, y luego una subida y una cadencia nuevas.
- **Al revés que Chopin:** la melodía se queda y cambia lo de debajo.

**m29, lento de violín.**
- **La melodía de a suena tres veces casi igual:** c. 1–7, c. 9–15 y c. 25–31. Es justo lo que G1 castigó como
  «tres copias literales» (`examen/obras/m30/lento-violin/notas.md`).
- **Lo que cambia entre una y otra** es la figura del piano (de corcheas a tresillos) y, en el regreso, el bajo
  (0 % igual).
- **Dentro de la frase,** en cambio, cada compás tiene otro ritmo (c. 5–8).

**Lo común a los cuatro maestros:**
1. la coherencia está en la célula, que suena en casi todos los compases y se repite o se secuencia de un compás al
   siguiente, y en un acompañamiento que no cambia;
2. eso les deja cambiar mucho la melodía desde el 2.º–4.º compás de la 2.ª frase o del regreso: nueva meta, salto de
   registro, secuencia, fioritura.

Nosotros invertimos las escalas: novedad en cada compás y frases enteras que vuelven literales.

## 7. Lo rápido, en breve

| Medida | Maestros rápidos P10 · P50 · P90 | Vals v4 | Rondó | Tarantela | Humoresque |
|---|---|---|---|---|---|
| % con el ritmo de 1 o 2 c. antes | 23 · 49 · 71 | 63 (P81) | 44 (P39) | 49 (P48) | 35 (P25) |
| % que repite o varía el compás anterior | 5 · 18 · 35 | 34 (P87) | 11 (P32) | 17 (P48) | 13 (P39) |
| Regresos: % de melodía literal | 25 · 60 · 91 | 29 (P19) | 14 (P7) | 7 (P6) | 25 (P11) |
| Regresos: % de patrón igual | 33 · 81 · 96 | 0 (P1) | 3 (P1) | 0 (P1) | 12 (P3) |
| Regresos: capas que cambian | 0 · 1,86 · 3,25 | 4,00 (P98) | 4,00 (P98) | 3,80 (P97) | 2,50 (P72) |
| Regreso del tema: % de melodía nueva | 0 · 20 · 50 | 50 (P91) | 67 (P100) | 56 (P96) | — |
| % de compases literales en la obra | 30 · 55 · 72 | 38 (P24) | 18 (P3) | 29 (P10) | 13 (P3) |

- **En lo rápido no repetimos de más: es al revés.** Cambiamos todas las capas en los regresos y hay pocos compases
  literales. Las tres obras de H9 son anteriores al método 2.
- **El Vals v4** repite más a escala de compás, con el ritmo de blanca y negra (P81–87). En los regresos cambia todo
  (P98).

## 8. Conclusiones

### Dónde repetimos más que los maestros

1. **La 2.ª frase de la exposición, en el violín:** 62–100 % de melodía literal, frente al 0–25 % de mediana (m29 y
   m30, P95).
2. **El regreso con la melodía literal y capas nuevas debajo:** lo hacen m29, m30 y el Nocturno v2 en el 100 % de sus
   regresos; los maestros, en el 5–6 %. Es el «regreso pegado» de G1 (C6) y la «repetición literal» de G1 (C8).
3. **El cambio pequeño:** en los tramos que vuelven, la distancia del compás que cambia es 0,25–0,38 en m29 y m30
   (P20–24). Es un adorno, donde el maestro recompone (0,55–0,62).

### Dónde no

1. **Compás a compás** variamos igual (violonchelo) o más (violín, P83–97). Nos falta el eco corto: 0–5 % de
   compases que repiten o varían el anterior, frente al 11–13 %.
2. **En lo literal total** estamos en la banda (P36–75).
3. **En la textura** cambiamos más, no menos, sobre todo bajo las repeticiones (patrón igual P0–10).
4. **En lo rápido** cambiamos de más en los regresos (P92–98).

### Las reglas que empujan a repetir de más

| Regla | Cifra del método | El corpus (esta medida) |
|---|---|---|
| `rep.regreso-literal` | «≥ 1 regreso literal de ≥ 8 compases» | lo tienen el 45 % de los maestros lentos (36 % sin las copias con signo) y el 36 % de los líricos (33 %). Con ≥ 4 c., el 71–75 %. En lo rápido, ≥ 8 c. sí es la norma (76–81 %) |
| `rep.regreso-literal` | «≥ 50 % de los regresos del tema literales» | con «literal» = la mitad de sus compases, es la norma (56–61 % de los regresos; 68 % de las piezas). Con ≥ 80 %, solo el 28–34 % |
| `rep.inmediata` | «el bloque vuelve con su bajo y su armonía y cambia una sola cosa… si melodía, bajo y armonía repiten, el acompañamiento cambia de textura» | el maestro cambia la melodía en el 89–90 % de sus repeticiones (en la mitad de los compases y a fondo: 0,68) y conserva el patrón (60–63 %). «Melodía literal y cambia lo de debajo»: 5–6 % |
| `rep.regreso` + `bajo.regreso` + P5 | «la melodía se reconoce y debajo cambia al menos una capa, el bajo primero»; «melodía literal, bajo nuevo» | con esta medida (el bajo estructural por medio compás), el bajo cambia en el 51–57 % de los regresos del maestro, no en el 75 %. La melodía no es literal en el 73–76 % |
| `forma.tema-pronto` | «el tema se expone dos veces antes del contraste» | con las tres de arriba, da un a′ literal de 8 compases. En los líricos, la 2.ª frase es nueva en un 50 % de mediana |

**Lo que no empuja.** `rep.proporciones` (25–50 % literal) está bien calibrada: los maestros lentos tienen un
33–37 %. `mel.motivo` y `tex.figura` no nos hacen repetir de más con esta medida; se cumplen menos de lo que piden.

**Un hecho registrado.** Las notas de m30 lo dicen: a′ (c. 9–16) se dejó literal en 8 compases para cumplir
`rep.regreso-literal`, porque a″ ya no lo era (`examen/obras/m30/lento-violin/notas.md`, «Licencia nueva»).

**El origen.** La anatomía del corpus (`anatomia-obras-redondas-corpus.md`) contaba regresos literales de ≥ 4 c. El
umbral de 8 c. es de `calibracion-h9.md`, y allí ya fallaba solo en 6 de 16 obras reales. Por eso el analizador solo
avisa si falla junto con «el tema ocupa < 20 %». El canon, en cambio, lo escribe como requisito para todo carácter.

### Qué se podría probar (propuestas, sin aplicar)

1. **`rep.regreso-literal` por carácter.**
   - En lo lento: «la cabeza literal, de 2 a 4 compases, en el primer regreso», que es lo que hace el 71–75 % de los
     maestros (tirada ≥ 4).
   - Quitar «≥ 1 regreso literal de ≥ 8 c.», que solo cumple un tercio de los líricos. Mantenerlo en lo rápido.
2. **Invertir la capa que cambia en lo lento** (`rep.inmediata`, `rep.regreso`, P5):
   - **la norma:** la cabeza literal y la continuación recompuesta (nueva meta, secuencia, salto de registro), sobre
     el acompañamiento sostenido;
   - **la excepción:** la melodía literal entera con capas nuevas debajo.
   - **Cifras de partida:**
     - c. 1–4 del regreso, ~75 % literal; c. 5–8, ~40 %;
     - distancia del compás que cambia ≥ 0,6;
     - patrón igual ≥ 60 %.
3. **El eco corto dentro de la frase:**
   - la idea básica repetida o secuenciada al compás siguiente (11–13 % de compases que repiten o varían el
     anterior);
   - en el violín, menos ritmos por cada 8 compases (maestros 4,6–5,1; nuestro violín 5,5–6,6).

   Es lo que da coherencia y deja libre el cambio grande arriba.
4. **Medidas informativas en el analizador** (no avisos):
   - el % literal de la 2.ª frase;
   - el regreso del tema en 8 compases (literal en los c. 1–4 y 5–8, y la distancia del cambio);
   - la configuración del regreso;
   - y corregir el sesgo de `Economia.tema`, que solo cuenta el tramo que coincide.

   **Aplicada el 16-12-2026:** `herramientas/analisis_repeticion.py` (tabla «Repetición frente a los maestros» del
   informe, sin avisos, con percentiles), `calibrar_repeticion.py` y el regreso de `Economia.tema` medido en 8
   compases; ver [`calibracion-repeticion.md`](calibracion-repeticion.md).
5. **La prueba: m31 = m29**, en los dos lentos, con solo tres cambios:
   - a′ con la continuación nueva sobre la misma figura;
   - a″ con la cabeza literal y la continuación recompuesta;
   - la figura del piano de a, sostenida en a′ y a″.

   Se juzga en el examen fijo frente a m29 y m30, con G1. Ninguna de estas reglas entra sin pasar el examen.
   Conviene un control que cambie solo la textura, para separar los dos efectos.

## 9. Límites

- **La melodía es el solista.** Si el piano canta el tema, ese compás no cuenta, en las dos partes.
- **En las piezas de piano solo,** la melodía es la nota más alta de la m.d. Las introducciones de acordes cuentan
  como melodía: en Mendelssohn op. 19/6, la exposición empieza en el c. 3.
- **Las escalas 2b y 3a solo ven lo que se parece.** Los regresos muy adornados (Chopin) quedan fuera, y eso hace
  parecer más literales a los maestros. La escala 3b corrige ese sesgo, pero solo encuentra regresos en 37 de los 75
  maestros lentos.
- **Hay pocas repeticiones y regresos nuestros:** 13 regresos y 23 repeticiones en 10 obras lentas. Las cifras por
  obra son de 1–2 casos.
- **El compás varía en el corpus** (de 3/8 a 4/4). En el 4/4 (23 maestros) y el 6/8 (28), las conclusiones de la
  escala 1 se mantienen: violín P74–87 en la variedad de ritmo.
- **La textura se mide por patrón de ataques,** sin alturas ni número de voces.

## Apéndice: código

En el *scratchpad* de la sesión (`<scratchpad>\`):
- `repeticion.py`: las medidas (`python -I repeticion.py medir` → `repeticion.json`, unos 10 s con los eventos en
  caché);
- `tabla.py`: los percentiles y las tablas;
- `compacto.py`: la vista compás a compás de la § 6.

Dependen de `docs/investigacion/metodo-2-1/capas_m21.py` (`Pieza`).


### `repeticion.py`

```python
"""Repetición y cambio a tres escalas (compás, frase, regreso) y textura: nuestras obras frente a los maestros.

    python -I repeticion.py medir            # todo → repeticion.json (junto a este script)
    python -I repeticion.py tabla            # percentiles de nuestras obras en la distribución de los maestros

Reutiliza `Pieza` de docs/investigacion/metodo-2-1/capas_m21.py (lectura de eventos, bajo, armonía, textura), con
una diferencia: la melodía es SIEMPRE el pentagrama del solista (la ficha `melodia`; en las nuestras, el violín o el
violonchelo), no el «portador» que capas_m21 elige por actividad (en lo lento elegía la figuración de la m.d.).

Clase de un compás de la melodía frente a otro (como analisis_economia.clasificar):
  lit  mismas alturas y ritmo · tra  mismos intervalos y ritmo · var  mismo ritmo y contorno, o alturas parecidas
  (SequenceMatcher ≥ 0,75, ≥ 3 notas) · rit  solo el ritmo · nue  lo demás.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
import tomllib
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path

RAIZ = Path("<repo>")
sys.path.insert(0, str(RAIZ / "docs/investigacion/metodo-2-1"))
sys.path.insert(0, str(RAIZ))
AQUI = Path(__file__).resolve().parent

NUESTRAS = {
    # id: (ly, melodía, pulso, carácter)
    **{f"{m}-{e}": (f"examen/obras/{m}/{e}/{e}.ly", ["cello" if e == "lento-chelo" else "violin"],
                    "4." if e == "lento-chelo" else "4", "lento")
       for m in ("m24", "m27", "m29", "m30") for e in ("lento-chelo", "lento-violin")},
    "nocturno-v1": ("obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas.ly", ["cello"], "4.", "lento"),
    "nocturno-v2": ("obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas-v2.ly", ["cello"], "4.", "lento"),
    "vals-v4": ("obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.ly", ["violin"], "4", "rapido"),
    "rondo": ("obras/2026-12-14-rondo-brillante/rondo-brillante.ly", ["violin"], "4", "rapido"),
    "tarantela": ("obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly", ["violin"], "4.", "rapido"),
    "humoresque": ("obras/2026-12-14-humoresque-en-fa/humoresque-en-fa.ly", ["cello"], "4", "rapido"),
}


# ------------------------------------------------------------------------------------------------ clases
def _rit(m):
    return tuple((a, b) for a, b, _ in m)


def _alt(m):
    return tuple(x for _, _, x in m)


def _cont(m):
    a = _alt(m)
    return tuple((y > x) - (y < x) for x, y in zip(a, a[1:]))


def ratio(a, b):
    if not a and not b:
        return 1.0
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def clase(m1, m2):
    """Clase de m1 frente a m2 (líneas [(pos, dur, midi)])."""
    if not m1 or not m2:
        return None
    r1, r2 = _rit(m1), _rit(m2)
    a1, a2 = _alt(m1), _alt(m2)
    if r1 == r2:
        if a1 == a2:
            return "lit"
        d = a1[0] - a2[0]
        if all(x - y == d for x, y in zip(a1, a2)):
            return "oct" if d % 12 == 0 else "tra"
        if _cont(m1) == _cont(m2):
            return "var"
    if len(a1) >= 3 and abs(len(a1) - len(a2)) <= max(len(a1), len(a2)) * 0.6 and ratio(a1, a2) >= 0.75:
        return "var"
    if r1 == r2:
        return "rit"
    return "nue"


RECONOCIBLE = {"lit", "oct", "tra", "var"}


# ------------------------------------------------------------------------------------------------ pieza
def cargar(pid: str, ly: str, mel: list[str], bajo: list[str], pulso: str):
    from capas_m21 import Pieza
    p = Pieza(str(RAIZ / ly), mel=mel, bajo=bajo, pulso=pulso)
    p.id = pid
    # la melodía: el solista, siempre (el primero de sus pentagramas con notas en el compás)
    p.portador = {c: next((m for m in mel if p.por_c[c].get(m)), None) for c in p.compases}
    return p


def unidades(p, c):
    """Unidades armónicas del compás: dos mitades si tiene un número par de pulsos ≥ 4; si no, el compás entero
    (como analisis_oficio.unidades)."""
    t0, lc = p.inicio[c], p.largo[c]
    k = max(1, int(round(lc / p.pulso)))
    if k >= 4 and k % 2 == 0:
        return [(t0, t0 + lc / 2), (t0 + lc / 2, t0 + lc)]
    return [(t0, t0 + lc)]


def _notas_unidad(p, c, pents):
    i = p.compases.index(c)
    ns = [n for k, ps in p.por_c[c].items() if k in pents for n in ps]
    if i:
        cp = p.compases[i - 1]
        ns += [n for k, ps in p.por_c[cp].items() if k in pents for n in ps if n.fin > p.inicio[c] + 1e-6]
    return ns


def bajo_pulso(p, c, bajo_p, mel, tr=0):
    """El bajo estructural: la nota más grave que se ataca o suena al empezar cada unidad (medio compás o compás),
    sin mirar la figuración (duraciones y silencios del arpegio)."""
    ns = _notas_unidad(p, c, set(bajo_p)) or _notas_unidad(p, c, {k for k in p.por_c[c] if k not in mel})
    out = []
    for u0, u1 in unidades(p, c):
        son = [n.midi for n in ns if n.t < u1 - 1e-6 and n.fin > u0 + 1e-6 and (n.t >= u0 - 1e-6 or n.fin > u0 + 1e-6)]
        out.append(min(son) + tr if son else None)
    return tuple(out)


def armonia_acomp(p, c, mel, tr=0):
    """Clases de altura de cada unidad (medio compás o compás), sin la melodía."""
    ns = _notas_unidad(p, c, {k for k in p.por_c[c] if k not in mel})
    return tuple(frozenset((n.midi + tr) % 12 for n in ns if n.t < u1 - 1e-6 and n.fin > u0 + 1e-6)
                 for u0, u1 in unidades(p, c))


def misma_armonia(a, b):
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if not x and not y:
            continue
        if not x or not y or len(x & y) / len(x | y) < 0.6:
            return False
    return True


def acomp_exacto(p, c, mel):
    from capas_m21 import q
    return tuple(sorted((k, q(n.pos), q(n.dur), n.midi) for k, ps in p.por_c[c].items() if k not in mel for n in ps))


def media(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return statistics.mean(xs) if xs else None


def medir(args):
    pid, ly, mel, bajo, pulso, car, grupo = args
    try:
        p = cargar(pid, ly, mel, bajo, pulso)
    except BaseException as e:  # noqa: BLE001
        return {"id": pid, "error": f"{type(e).__name__} {e}"}
    cs = p.compases
    n = len(cs)
    M = {c: p.mel(c) for c in cs}
    B = {c: tuple((a, m) for a, _, m in p.bajo(c)) for c in cs}
    BP = {c: bajo_pulso(p, c, bajo, mel) for c in cs}
    H = {c: armonia_acomp(p, c, mel) for c in cs}
    T = {c: p.textura(c) for c in cs}
    X = {c: acomp_exacto(p, c, mel) for c in cs}
    idx = {c: i for i, c in enumerate(cs)}
    con_mel = [c for c in cs if M[c]]
    largo = statistics.median(p.largo[c] for c in cs)

    # ---------------------------------------------------------------- 1. compás a compás
    pares = [(cs[i - 1], cs[i]) for i in range(1, n) if M[cs[i]] and M[cs[i - 1]]]
    cl1 = [clase(M[b], M[a]) for a, b in pares]
    esc1 = {}
    if pares:
        esc1["lit"] = sum(k == "lit" for k in cl1) / len(pares)
        esc1["mismo_ritmo"] = sum(_rit(M[a]) == _rit(M[b]) for a, b in pares) / len(pares)
        esc1["mismo_ritmo_1o2"] = sum(_rit(M[b]) == _rit(M[a]) or (idx[b] >= 2 and _rit(M[b]) == _rit(M[cs[idx[b] - 2]]))
                                      for a, b in pares) / len(pares)
        esc1["reconocible"] = sum(k in RECONOCIBLE for k in cl1) / len(pares)
        esc1["d_alturas"] = statistics.mean(1 - ratio(_alt(M[a]), _alt(M[b])) for a, b in pares)
        esc1["d_ritmo"] = statistics.mean(1 - ratio(_rit(M[a]), _rit(M[b])) for a, b in pares)
        esc1["d_registro"] = statistics.mean(abs(statistics.mean(_alt(M[a])) - statistics.mean(_alt(M[b])))
                                             for a, b in pares)
        esc1["d_ataques"] = statistics.mean(abs(len(M[a]) - len(M[b])) / max(len(M[a]), len(M[b])) for a, b in pares)
    vent_r, vent_c = [], []
    for i in range(0, max(1, n - 8 + 1), 2):
        w = [c for c in cs[i:i + 8] if M[c]]
        if len(w) >= 6:
            vent_r.append(len({_rit(M[c]) for c in w}) * 8 / len(w))
            vent_c.append(len({(_rit(M[c]), _alt(M[c])) for c in w}) * 8 / len(w))
    esc1["ritmos_por_8"] = media(vent_r)
    esc1["compases_por_8"] = media(vent_c)

    # ---------------------------------------------------------------- 2. entre frases (repetición inmediata)
    def bloque(s, L):
        """Bloque de L compases desde el índice s frente al anterior (s − L): ¿es repetición inmediata?"""
        if s - L < 0 or s + L > n:
            return None
        xs, ys = cs[s:s + L], cs[s - L:s]
        if xs[-1] - xs[0] != L - 1 or ys[-1] - ys[0] != L - 1 or ys[-1] != xs[0] - 1:
            return None
        cl = [clase(M[x], M[y]) for x, y in zip(xs, ys)]
        llenos = [k for k in cl if k is not None]
        if len(llenos) < max(2, L // 2):
            return None
        cabeza = next(k for k in cl if k is not None)
        if cabeza not in RECONOCIBLE or sum(k in RECONOCIBLE for k in llenos) / len(llenos) < 0.5:
            return None
        return xs, ys, cl

    cubiertos, frases = set(), []
    for L in (8, 4):
        s = L
        while s + L <= n:
            if any(c in cubiertos for c in cs[s:s + L]):
                s += 1
                continue
            r = bloque(s, L)
            if r:
                xs, ys, cl = r
                cubiertos |= set(xs)
                frases.append(comparar(p, M, B, BP, H, T, X, xs, ys, cl, mel))
                s += L
            else:
                s += 1
    esc2 = resumen_bloques(frases, n)
    esc2_sin = resumen_bloques([f for f in frases if not f["copia_total"]], n)

    # ---------------------------------------------------------------- 3. regresos (≥ 12 c. de distancia)
    cand = []
    for d in range(12, n):
        ok = [None] * n
        for i in range(d, n):
            c, o = cs[i], cs[i - d]
            k = clase(M[c], M[o])
            ok[i] = k
        i = d
        while i < n:
            if ok[i] not in RECONOCIBLE:
                i += 1
                continue
            j, fallos, ult = i, 0, i
            while j < n:
                if ok[j] in RECONOCIBLE:
                    ult = j
                    fallos = 0
                elif ok[j] is None and M[cs[j]] == [] and M[cs[j - d]] == []:
                    pass
                else:
                    fallos += 1
                    if fallos > 1:
                        break
                j += 1
            L = ult - i + 1
            if L >= 4 and d >= L and cs[ult] - cs[i] == L - 1:
                cand.append((L, -d, i))
            i = ult + 1
    cand.sort(reverse=True)
    usados, regresos = set(), []
    for L, md, i in cand:
        rng = set(range(i, i + L))
        if rng & usados:
            continue
        usados |= rng
        xs, ys = cs[i:i + L], cs[i + md:i + md + L]
        cl = [clase(M[x], M[y]) for x, y in zip(xs, ys)]
        r = comparar(p, M, B, BP, H, T, X, xs, ys, cl, mel)
        r["distancia"] = -md
        r["adyacente"] = (-md) == L
        regresos.append(r)
    esc3 = resumen_regresos(regresos, n)
    esc3_sin = resumen_regresos([r for r in regresos if not (r["copia_total"] and r["adyacente"])], n)

    # ---------------------------------------------------------------- 2b. la exposición: 2.ª frase frente a la 1.ª
    def capa_compases(xs, ys):
        cl = [clase(M[x], M[y]) for x, y in zip(xs, ys)]
        r = comparar(p, M, B, BP, H, T, X, xs, ys, cl, mel)
        ll = [k for k in cl if k is not None]
        r["mel_nueva"] = sum(k in ("rit", "nue") for k in ll) / max(1, len(ll))
        mitad = len(xs) // 2
        a1 = [k for k in cl[:mitad] if k is not None]
        a2 = [k for k in cl[mitad:] if k is not None]
        r["lit_1a_mitad"] = sum(k in ("lit", "oct") for k in a1) / len(a1) if a1 else None
        r["lit_2a_mitad"] = sum(k in ("lit", "oct") for k in a2) / len(a2) if a2 else None
        return r

    t0 = next((i for i, c in enumerate(cs) if M[c]), None)
    expo = {}
    for L in (4, 8):
        if t0 is not None and t0 + 2 * L <= n and cs[t0 + 2 * L - 1] - cs[t0] == 2 * L - 1:
            expo[L] = capa_compases(cs[t0 + L:t0 + 2 * L], cs[t0:t0 + L])

    # ---------------------------------------------------------------- 3b. regresos del tema (por la cabeza)
    tema = []
    if t0 is not None and t0 + 8 <= n and cs[t0 + 7] - cs[t0] == 7:
        i = t0 + 12
        while i + 8 <= n:
            if (cs[i + 7] - cs[i] == 7 and clase(M[cs[i]], M[cs[t0]]) in RECONOCIBLE
                    and clase(M[cs[i + 1]], M[cs[t0 + 1]]) in RECONOCIBLE):
                r = capa_compases(cs[i:i + 8], cs[t0:t0 + 8])
                r["distancia"] = i - t0
                tema.append(r)
                i += 8
            else:
                i += 1

    # ---------------------------------------------------------------- 4. lo literal en toda la obra (rep.proporciones,
    # rep.regreso-literal), con y sin los bloques copiados en todas las capas justo detrás de su original (la
    # repetición con signo desplegada, o escrita igual)
    def litk(c):
        m_ = M[c]
        if not m_:
            return None
        a0 = m_[0][2]
        return (_rit(m_), tuple(x - a0 for x in _alt(m_)), a0 % 12)
    K = [litk(c) for c in cs]
    tiradas = []
    for d in range(4, n):
        i = d
        while i < n:
            if K[i] is None or K[i] != K[i - d] or cs[i] - cs[i - d] != d:
                i += 1
                continue
            j = i
            while j < n and K[j] is not None and K[j] == K[j - d] and cs[j] - cs[j - d] == d:
                j += 1
            L = j - i
            if L >= 4 and L <= d:
                copia = all(X[cs[k]] == X[cs[k - d]] for k in range(i, j))
                tiradas.append({"c": cs[i], "de": cs[i - d], "L": L, "d": d, "signo": copia and d == L})
            i = j
    signo = set()
    for t in tiradas:
        if t["signo"]:
            signo |= set(range(t["c"], t["c"] + t["L"]))
    vistos, lit_c, lit_c_sin = set(), 0, 0
    for c, k in zip(cs, K):
        if k is None:
            continue
        if k in vistos:
            lit_c += 1
            if c not in signo:
                lit_c_sin += 1
        vistos.add(k)
    nm = max(1, len(con_mel))
    nm_sin = max(1, len([c for c in con_mel if c not in signo]))
    literal = {"lit_pct": lit_c / nm, "lit_pct_sin_signo": lit_c_sin / nm_sin,
               "tirada": max((t["L"] for t in tiradas), default=0),
               "tirada_sin_signo": max((t["L"] for t in tiradas if not t["signo"]), default=0),
               "signo_pct": len(signo) / max(1, n)}

    # ---------------------------------------------------------------- textura
    tir, cur = [], 0
    previa = None
    for c in cs:
        t = T[c]
        if not any(x[1] for x in t):
            if cur:
                tir.append(cur)
            cur, previa = 0, None
            continue
        if t == previa:
            cur += 1
        else:
            if cur:
                tir.append(cur)
            cur = 1
        previa = t
    if cur:
        tir.append(cur)
    con_t = [c for c in cs if any(x[1] for x in T[c])]
    textura = {
        "tirada_media": statistics.mean(tir) if tir else None,
        "tirada_ponderada": (sum(x * x for x in tir) / sum(tir)) if tir else None,   # tirada media de un compás
        "igual_anterior": (sum(1 for a, b in zip(cs, cs[1:]) if T[a] == T[b] and b in con_t) / max(1, len(con_t))),
        "patrones_por_8": media([len({T[c] for c in cs[i:i + 8]}) for i in range(0, max(1, n - 7), 2)]),
        "tirada_max": max(tir) if tir else 0,
    }
    return {"id": pid, "grupo": grupo, "car": car, "compases": n, "con_melodia": len(con_mel), "largo": largo,
            "esc1": esc1, "esc2": esc2, "esc2_sin_copias": esc2_sin, "esc3": esc3, "esc3_sin_signo": esc3_sin,
            "textura": textura, "literal": literal,
            "expo": {str(L): {k: v for k, v in r.items() if k != "capas_d"} for L, r in expo.items()},
            "tema": [{k: v for k, v in r.items() if k != "capas_d"} for r in tema],
            "frases": [{k: v for k, v in f.items() if k in ("c", "de", "L", "mel_lit", "mel_rec", "bajo", "bajo_pulso", "armonia",
                                                             "textura", "acomp", "capas", "copia_total")}
                       for f in frases],
            "regresos": [{k: v for k, v in r.items() if k in ("c", "de", "L", "distancia", "mel_lit", "mel_rec",
                                                               "bajo", "bajo_pulso", "armonia", "textura", "registro", "capas",
                                                               "copia_total", "adyacente")} for r in regresos]}


def comparar(p, M, B, BP, H, T, X, xs, ys, cl, mel):
    L = len(xs)
    llenos = [k for k in cl if k is not None]
    # transporte: el de la primera clase lit/tra
    tr = 0
    for x, y, k in zip(xs, ys, cl):
        if k in ("tra", "oct"):
            tr = M[x][0][2] - M[y][0][2]
            break
    bajo = sum(B[x] == tuple((a, m + tr) for a, m in B[y]) for x, y in zip(xs, ys)) / L
    bp = sum(BP[x] == tuple(None if m is None else m + tr for m in BP[y]) for x, y in zip(xs, ys)) / L
    arm = sum(misma_armonia(H[x], armonia_acomp(p, y, mel, tr % 12)) for x, y in zip(xs, ys)) / L
    tex = sum(T[x] == T[y] for x, y in zip(xs, ys)) / L
    exacto = sum(X[x] == X[y] for x, y in zip(xs, ys)) / L
    mel_lit = sum(k in ("lit", "oct") for k in llenos) / max(1, len(llenos))
    mel_rec = sum(k in RECONOCIBLE for k in llenos) / max(1, len(llenos))
    mx = [statistics.mean(_alt(M[x])) for x in xs if M[x]]
    my = [statistics.mean(_alt(M[y])) for y in ys if M[y]]
    registro = abs(statistics.mean(mx) - statistics.mean(my)) if mx and my else 0.0
    # cuánto cambia la melodía donde cambia
    dif = [1 - ratio(_alt(M[x]), _alt(M[y])) for x, y, k in zip(xs, ys, cl) if k not in (None, "lit", "oct")
           and M[x] and M[y]]
    capas = {"melodia": mel_lit < 0.5, "bajo": bp < 0.5, "armonia": arm < 0.5, "textura": tex < 0.5,
             "registro": registro >= 7}
    return {"c": xs[0], "de": ys[0], "L": L, "mel_lit": mel_lit, "mel_rec": mel_rec, "bajo": bajo, "bajo_pulso": bp, "armonia": arm,
            "textura": tex, "acomp": exacto, "registro": registro, "dif_mel": media(dif),
            "capas": sum(capas.values()), "capas_d": capas,
            "copia_total": mel_lit == 1 and exacto == 1}


def resumen_bloques(fr, n):
    if not fr:
        return {"cubierto": 0.0, "n": 0}
    w = [f["L"] for f in fr]
    def pm(k):
        return sum(f[k] * f["L"] for f in fr) / sum(w)
    difs = [f["dif_mel"] for f in fr if f["dif_mel"] is not None]
    return {"cubierto": sum(w) / n, "n": len(fr), "mel_lit": pm("mel_lit"), "bajo": pm("bajo"), "bajo_pulso": pm("bajo_pulso"),
            "armonia": pm("armonia"), "textura": pm("textura"), "acomp": pm("acomp"),
            "copia_total": sum(f["copia_total"] for f in fr) / len(fr),
            "capas": statistics.mean(f["capas"] for f in fr),
            "dif_mel": media(difs)}


def resumen_regresos(rs, n):
    if not rs:
        return {"cubierto": 0.0, "n": 0}
    w = sum(r["L"] for r in rs)
    def pm(k):
        return sum(r[k] * r["L"] for r in rs) / w
    return {"cubierto": w / n, "n": len(rs), "mel_lit": pm("mel_lit"),
            "literales": sum(r["mel_lit"] >= 0.8 for r in rs) / len(rs),
            "bajo": pm("bajo"), "bajo_pulso": pm("bajo_pulso"), "armonia": pm("armonia"), "textura": pm("textura"),
            "acomp": pm("acomp"), "capas": statistics.mean(r["capas"] for r in rs),
            "sin_cambio": sum(r["copia_total"] for r in rs) / len(rs),
            "dif_mel": media([r["dif_mel"] for r in rs if r["dif_mel"] is not None]),
            "capa_cambia": {k: sum(r["capas_d"][k] for r in rs) / len(rs)
                            for k in ("melodia", "bajo", "armonia", "textura", "registro")}}


# ------------------------------------------------------------------------------------------------ banco
def banco():
    cal = json.loads((RAIZ / "salida/_calibracion-caracter.json").read_text(encoding="utf-8"))
    car = {x["id"]: (x["car"], x["familia"]) for x in cal}
    corpus = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]}
    tareas = []
    for pid, (c, fam) in car.items():
        p = corpus[pid]
        tareas.append((pid, p["ly"], p["melodia"], p.get("bajo", ["piano-izq"]), p.get("pulso", "4"), c,
                       f"maestro-{fam}"))
    for p in tomllib.loads((RAIZ / "repertorio/corpus-pedagogico.toml").read_text(encoding="utf-8"))["pieza"]:
        g = "menor" if "pedagogico-menor" in p["grupos"] else "ped-maestro"
        if p.get("melodia") and p.get("bajo") and set(p["melodia"]) & set(p["bajo"]):
            continue
        tareas.append((p["id"], p["ly"], p["melodia"], p.get("bajo", ["piano-izq"]), p.get("pulso", "4"),
                       p.get("caracter"), g))
    for pid, (ly, mel, pulso, c) in NUESTRAS.items():
        tareas.append((pid, ly, mel, ["piano-izq"], pulso, c, "nuestra"))
    return tareas


def main(argv):
    if argv[0] == "medir":
        tareas = banco()
        if len(argv) > 1:
            tareas = [t for t in tareas if t[0] in argv[1:]]
        res = []
        with ProcessPoolExecutor(max_workers=6) as ex:
            for r in ex.map(medir, tareas):
                res.append(r)
                print(r["id"], r.get("error", ""), flush=True)
        dest = AQUI / ("repeticion.json" if len(argv) == 1 else "repeticion-prueba.json")
        dest.write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### `tabla.py`

```python
"""Percentiles de nuestras obras en la distribución de los maestros del mismo carácter (repeticion.json).

    python tabla.py            # tablas en Markdown
"""
import json
import statistics
import sys
import tomllib
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
D = json.loads((AQUI / "repeticion.json").read_text(encoding="utf-8"))
CORPUS = {p["id"]: p for p in tomllib.loads(Path("<repo>/repertorio/corpus.toml")
                                            .read_text(encoding="utf-8"))["pieza"]}
ROMANTICOS = ("Dvořák", "Schumann", "Mendelssohn", "Grieg", "Chaikovski", "Chopin", "Brahms", "Field", "Schubert")


def lirico(r):
    """Maestros lentos líricos del xix (lo más cercano a nuestros nocturnos y romanzas): románticos y los dos lentos
    cantables de Beethoven; sin variaciones, marchas ni danzas húngaras."""
    p = CORPUS.get(r["id"], {})
    if p.get("tipo") in ("variaciones", "marcha", "danza-hungara"):
        return False
    return any(x in p.get("compositor", "") for x in ROMANTICOS) or r["id"] in ("beethoven-op13-2", "beethoven-op79-2")


def m(r):
    """Medidas planas de una pieza."""
    out = {}
    for k, v in r["esc1"].items():
        out["1." + k] = v
    for k in ("cubierto", "mel_lit", "bajo_pulso", "armonia", "textura", "acomp", "capas", "dif_mel", "copia_total"):
        out["2." + k] = r["esc2"].get(k)
    for k in ("cubierto", "mel_lit", "literales", "bajo_pulso", "armonia", "textura", "capas", "dif_mel", "sin_cambio"):
        out["3." + k] = r["esc3"].get(k)
    e = r["expo"].get("8")
    for k in ("mel_lit", "mel_nueva", "bajo_pulso", "armonia", "textura", "capas", "dif_mel"):
        out["E." + k] = e.get(k) if e else None
    t = r["tema"]
    for k in ("mel_lit", "mel_nueva", "bajo_pulso", "armonia", "textura", "capas", "dif_mel", "lit_1a_mitad",
              "lit_2a_mitad"):
        xs = [x[k] for x in t if x.get(k) is not None]
        out["R." + k] = statistics.mean(xs) if xs else None
    out["R.n"] = len(t)
    for k, v in r["textura"].items():
        out["T." + k] = v
    return out


METRICAS = [
    ("1.mismo_ritmo", "Compás: mismo ritmo que el anterior", 100),
    ("1.mismo_ritmo_1o2", "Compás: mismo ritmo que 1 o 2 c. antes", 100),
    ("1.reconocible", "Compás: repite o varía el anterior", 100),
    ("1.d_alturas", "Compás: distancia de alturas al anterior (0–1)", 1),
    ("1.d_ritmo", "Compás: distancia de ritmo al anterior (0–1)", 1),
    ("1.d_registro", "Compás: salto de registro medio (st)", 1),
    ("1.ritmos_por_8", "Compás: ritmos distintos por 8 c.", 1),
    ("1.compases_por_8", "Compás: compases distintos por 8 c.", 1),
    ("E.mel_lit", "Exposición 8+8: melodía literal en la 2.ª frase", 100),
    ("E.mel_nueva", "Exposición 8+8: melodía nueva en la 2.ª frase", 100),
    ("E.bajo_pulso", "Exposición 8+8: bajo igual", 100),
    ("E.armonia", "Exposición 8+8: armonía igual", 100),
    ("E.textura", "Exposición 8+8: patrón de acompañamiento igual", 100),
    ("2.cubierto", "Rep. inmediata: % de la obra", 100),
    ("2.mel_lit", "Rep. inmediata: melodía literal", 100),
    ("2.bajo_pulso", "Rep. inmediata: bajo igual", 100),
    ("2.armonia", "Rep. inmediata: armonía igual", 100),
    ("2.textura", "Rep. inmediata: patrón igual", 100),
    ("2.acomp", "Rep. inmediata: acompañamiento nota a nota igual", 100),
    ("2.capas", "Rep. inmediata: capas que cambian", 1),
    ("2.dif_mel", "Rep. inmediata: cuánto cambia el compás de melodía que cambia", 1),
    ("3.cubierto", "Regresos (≥ 12 c.): % de la obra", 100),
    ("3.mel_lit", "Regresos: melodía literal", 100),
    ("3.bajo_pulso", "Regresos: bajo igual", 100),
    ("3.armonia", "Regresos: armonía igual", 100),
    ("3.textura", "Regresos: patrón igual", 100),
    ("3.capas", "Regresos: capas que cambian", 1),
    ("3.dif_mel", "Regresos: cuánto cambia el compás que cambia", 1),
    ("R.n", "Regresos del tema (por la cabeza): cuántos", 1),
    ("R.mel_lit", "Regreso del tema: melodía literal (8 c.)", 100),
    ("R.lit_1a_mitad", "Regreso del tema: literal en los c. 1–4", 100),
    ("R.lit_2a_mitad", "Regreso del tema: literal en los c. 5–8", 100),
    ("R.mel_nueva", "Regreso del tema: melodía nueva", 100),
    ("R.dif_mel", "Regreso del tema: cuánto cambia el compás que cambia", 1),
    ("R.bajo_pulso", "Regreso del tema: bajo igual", 100),
    ("R.armonia", "Regreso del tema: armonía igual", 100),
    ("R.textura", "Regreso del tema: patrón igual", 100),
    ("T.tirada_media", "Textura: compases seguidos con el mismo patrón", 1),
    ("T.igual_anterior", "Textura: compases con el patrón del anterior", 100),
    ("T.patrones_por_8", "Textura: patrones distintos por 8 c.", 1),
]


def pct(xs, v):
    xs = [x for x in xs if x is not None]
    if v is None or not xs:
        return None
    return 100 * (sum(x < v for x in xs) + sum(x == v for x in xs) / 2) / len(xs)


def q(xs, p):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = (len(xs) - 1) * p
    f = int(k)
    return xs[f] + (xs[min(f + 1, len(xs) - 1)] - xs[f]) * (k - f)


def fmt(x, esc):
    if x is None:
        return "—"
    return f"{x * esc:.0f}" if esc == 100 else f"{x:.2f}".replace(".", ",")


def tabla(ref, ref_nombre, nuestras, cortos, otros=()):
    M = {r["id"]: m(r) for r in D}
    print(f"\n| Medida | {ref_nombre} P10 · P50 · P90 | " + " | ".join(f"{n} P50" for n, _ in otros) + (" | " if otros else "")
          + " | ".join(cortos) + " |")
    print("|---|---|" + "---|" * (len(otros) + len(nuestras)))
    for k, nombre, e in METRICAS:
        xs = [M[r["id"]][k] for r in ref]
        celdas = []
        for nid in nuestras:
            v = M[nid][k]
            p = pct(xs, v)
            celdas.append(f"{fmt(v, e)} (P{p:.0f})" if p is not None else "—")
        oc = [fmt(q([M[r["id"]][k] for r in g], .5), e) for _, g in otros]
        print(f"| {nombre} | {fmt(q(xs, .1), e)} · {fmt(q(xs, .5), e)} · {fmt(q(xs, .9), e)} | "
              + " | ".join(oc) + (" | " if oc else "") + " | ".join(celdas) + " |")


def grupo(g, car=None):
    return [r for r in D if r.get("grupo", "").startswith(g) and (car is None or r.get("car") == car)]


if __name__ == "__main__":
    lentos = [f"{x}-lento-{e}" for e in ("chelo", "violin") for x in ("m24", "m27", "m29", "m30")] + \
             ["nocturno-v1", "nocturno-v2"]
    cortos = [f"{x} {e[:2]}" for e in ("vc", "vn") for x in ("m24", "m27", "m29", "m30")] + ["Noct. v1", "Noct. v2"]
    mae = grupo("maestro", "lento")
    lir = [r for r in mae if lirico(r)]
    print(f"Maestros lentos: {len(mae)}; líricos: {len(lir)} ({', '.join(r['id'] for r in lir)})")
    men = grupo("menor")
    print("\n## Lentos frente a todos los maestros lentos")
    tabla(mae, "Maestros lentos", lentos, cortos, (("Líricos", lir), ("Menores", men)))
    print("\n## Lentos frente a los maestros líricos")
    tabla(lir, "Líricos", lentos, cortos)
    print("\n## Rápidos frente a los maestros rápidos")
    tabla(grupo("maestro", "rapido"), "Maestros rápidos", ["vals-v4", "rondo", "tarantela", "humoresque"],
          ["Vals v4", "Rondó", "Tarantela", "Humoresque"], (("Menores", men),))
    for car in ("lento", "rapido"):
        ms = grupo("maestro", car)
        fr = [f for r in ms for f in r["frases"]]
        rg = [x for r in ms for x in r["regresos"]]
        print(f"\n{car}: maestros con repetición inmediata {sum(bool(r['frases']) for r in ms)}/{len(ms)}; "
              f"frases {len(fr)}, copias totales {sum(f['copia_total'] for f in fr)}; "
              f"regresos {len(rg)}, adyacentes y copia total {sum(x['copia_total'] and x['adyacente'] for x in rg)}; "
              f"con regreso del tema por la cabeza {sum(bool(r['tema']) for r in ms)}")
```

### `compacto.py`

```python
"""Vista compacta compás a compás: melodía (alturas y duraciones en negras), bajo por unidad, patrón de acompañamiento
(con un número por patrón distinto) y la clase del compás frente al anterior y frente al compás homólogo de la
primera frase.

    python -I compacto.py <id|nuestra> [desde] [hasta]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
import repeticion as R  # noqa: E402

NOMBRES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def nom(m):
    return f"{NOMBRES[m % 12]}{m // 12 - 1}"


def dur(x):
    v = x / 12  # Q = 48 por redonda: 12 = negra
    return f"{v:g}"


def main(pid, desde=None, hasta=None):
    t = next(x for x in R.banco() if x[0] == pid)
    _, ly, mel, bajo, pulso, car, grupo = t
    p = R.cargar(pid, ly, mel, bajo, pulso)
    pats = {}
    prev = None
    for c in p.compases:
        if (desde and c < desde) or (hasta and c > hasta):
            prev = c
            continue
        m = p.mel(c)
        tx = p.textura(c)
        k = pats.setdefault(tx, len(pats) + 1)
        bp = R.bajo_pulso(p, c, bajo, mel)
        cl = R.clase(m, p.mel(prev)) if prev is not None else None
        linea = " ".join(f"{nom(a)}:{dur(d)}" for _, d, a in m) or "—"
        print(f"c.{c:<3} [{cl or '-':>3}] pat{k:<3} bajo {'/'.join(nom(b) if b else '-' for b in bp):<12} | {linea}")
        prev = c


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], int(a[1]) if len(a) > 1 else None, int(a[2]) if len(a) > 2 else None)
```
