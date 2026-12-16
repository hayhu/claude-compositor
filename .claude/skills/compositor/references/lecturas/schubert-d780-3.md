# Schubert: Momento musical op. 94 n.º 3 (D 780)

> Fuente: `repertorio/corpus/schubert-d780-3.ly` · corpus: `schubert-d780-3` · leída el 14-12-2026

## 1. Identidad

- **Autor y obra**: Franz Schubert, *Moments musicaux* op. 94, n.º 3, en fa menor. La fuente (Mutopia,
  sobre la edición Sauer & Leidersdorf de 1827) lo subtitula «Air russe» y lo fecha en 1823.
- **Plantilla**: piano solo.
- **Carácter**: danza rústica breve, seca y acentuada: picados, acentos y notas de adorno en cada
  compás fuerte. Ningún momento lírico.
- **Tempo y compás**: *Allegro moderato*, 2/4. La negra = 80 de la fuente está oculta
  (`MetronomeMark.transparent`): es el tempo del MIDI del copista, no un metrónomo de Schubert.
- **Duración**: 78 compases en el texto, unos 2 minutos a ♩ = 80.
- **Repeticiones**: la fuente no tiene signos de repetición; escribe dos veces seguidas cada bloque de
  8 compases (3–10 = 11–18, 19–26 = 27–34, 35–42 = 43–50), separados por doble barra. Si en el original
  son repeticiones, la edición tiene 54 compases. Cito los compases del texto (78), y las repeticiones
  literales no cuentan como regresos.
- **Dinámica**: no hay ninguna indicación hasta el *f* de c. 35. Los compases 1–34 no tienen matiz
  escrito, así que su nivel no se ve en la partitura.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| Intro | 1–2 | inicio | fa m | El bordón de la mano izquierda solo: fa3 y la quinta do4–fa4 en corcheas |
| A | 3–10 | inicio, apretado (1) | fa m | El tema: frase-oración de 2 + 2 + 4, con cadencia perfecta en c. 9–10 |
| A (rep.) | 11–18 | repetición literal | fa m | — |
| B | 19–26 | medio, apretado (2) | La♭ | El esqueleto de A en el relativo, sobre pedal de la♭; cadencia en c. 25–26 |
| B (rep.) | 27–34 | repetición literal | La♭ | — |
| C | 35–42 | medio, suelto (3) | V de fa → La♭ | 4 c. en *f* sobre pedal de do (dominante de fa); 4 c. en *p* que se tuercen y cadencian en La♭ |
| C (rep.) | 43–50 | repetición literal | → La♭ | — |
| A | 51–58 | regreso, apretado (1) | fa m | El tema en *pp*, literal; el bajo de la cadencia sube una octava |
| Coda 1 | 59–64 | final, clímax (3) | fa m | La continuación del tema (c. 7–10) un grado más arriba, sobre bajo cromático; eco *ppp* |
| Coda 2 | 65–78 | final, suelto (2) | Fa | La cabeza del tema en mayor, sobre pedal de dominante y luego de tónica |

Es un ternario pequeño con coda grande. Sin las repeticiones: A (8), B + C (16), A (8), coda (20).
La tónica, menor o mayor, ocupa 46 de los 78 compases (59 %); La♭ casi todo el resto. **Por qué así**:
en una danza de 2 minutos no hay sitio para viajar. Schubert usa una sola tonalidad vecina, el
relativo, y guarda el único cambio de color fuerte, fa menor → Fa mayor, para el último 18 %.

## 3. El tema

- **Frase**: 8 compases (3–10), una oración: idea de 2 compases (3–4), su repetición con otra llegada
  (5–6) y una continuación de 4 que cadencia (7–10).
- **Dos clases de compás**: el compás de **adorno**, que se mueve (c. 3: la♭4–la♭4–si♭4–la♭4–sol4 en
  corchea, dos semicorcheas y dos corcheas, con un si♭ de adorno antes del primer la♭), y el compás de
  **par acentuado**: dos acordes en negra con acento (c. 4: [la♭4 do5] dos veces, cada uno con una
  apoyatura doble la♭–si♭). El tema alterna los dos: adorno, par, adorno, par. Todo lo que
  se recuerda está en esta alternancia, el hipo de la nota de adorno y el golpe de los dos acordes.
  El texto omite las apoyaturas; están en el `.ly`.
- **La repetición sube la llegada**: c. 5 es c. 3 con el final en [sol4 do5]; c. 6 es el par
  acentuado, pero sobre [la♭4 fa5], una sexta. El mismo gesto llega más arriba. **Por qué**: en una
  idea tan corta, cambiar la nota de llegada basta para que la repetición sea una pregunta y su
  respuesta, y no un eco.
- **La continuación (c. 7–8)**: la voz de arriba se queda en fa5 (fa–fa–sol♭–fa–fa) y por debajo una
  voz interior va de la♭4 a la♮4 mientras el bajo baja de re♭3 a do3. El acorde resultante es una
  séptima de dominante de si♭ menor. En c. 8 la melodía salta de fa5 a si♭5 en semicorchea, calla una
  semicorchea y cae a [la♭4 fa5]. **Por qué**: la continuación no trae melodía nueva: fija una nota
  arriba y cambia la armonía por dentro (gramática §11). El movimiento a si♭ menor es el único
  acontecimiento armónico del tema, y la coda lo va a agrandar.
- **Cima**: si♭5 en c. 8, una semicorchea seguida de silencio. Es un golpe, no una nota cantada.
  Ámbito de la melodía en A: sol4–si♭5. Ninguna nota de la obra pasa del si♭5.
- **Cadencia (c. 9–10)**: un giro en terceras paralelas en semicorcheas ([la♭–do] [sol–si♭] [fa–la♭]
  [sol–si♭]) y do5–re♭5–do5–mi5 sobre el 6/4 cadencial; el bajo baja de golpe a do2 y cierra en fa2.
- **Bajo**: es un bordón. Fa3 en el tiempo y la quinta do4–fa4 a contratiempo, en corcheas, durante
  c. 1–6; en las segundas mitades de c. 3 y c. 5 la quinta se vuelve do4–mi4. Solo se mueve en la
  continuación (re♭3–do3–si♭2–fa2) y cae dos octavas para la cadencia (do2).

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| A | 51–58 | literal en la melodía, variado en el registro | *pp*. Un regulador *<* en c. 55. En c. 56–58 el bajo de la cadencia queda una octava arriba: fa3 [la♭3 do4 fa4] en lugar de fa2 [do3 fa3], do3 en lugar de do2. El regreso es más suave y más ligero que el original, y la cadencia más débil: la llegada fuerte se guarda para la coda |
| Continuación | 59–62 | transportada y reharmonizada | c. 7–10 un grado arriba (sol5–sol5–la♭5–sol5 sobre lo que era fa5–fa5–sol♭5–fa5). El bajo ya no es re♭–do–si♭ sino si♭2–si♮2–do3: una subida cromática. La cima si♭5 dura ahora una corchea, con un regulador *>* que nace en ella, sobre si♮2 |
| Continuación | 63–64 | literal, en eco | c. 59–60 en *ppp* |
| Cabeza del tema | 65–72 | variada, una capa (el modo) | La célula de c. 3 en Fa mayor: do5–do5–re5–do5, con re♮. Tres veces seguidas sobre pedal de do (65–67) y luego bajando por el acorde de Fa |
| Cabeza del tema | 73–76 | literal con color | c. 69–72 con un mi♭4 acentuado en la voz interior (c. 73), un fa♯3 en el bordón (c. 73) y un re♭3 (c. 75) |

Las tres repeticiones literales (11–18, 27–34, 43–50) son de las de signo: no varían nada. El único
regreso compuesto es el de c. 51, y llega en *pp*. **Por qué funciona**: en una danza que se repite
casi entera, el sentido del regreso lo da el matiz. Tras el *f* de C, el tema vuelve más bajo y más
ligero, y la coda, no el regreso, es la que se queda con la fuerza.

## 5. Costuras

- **c. 2 → 3**: dos compases de bordón solo y la melodía entra en el tiempo, sin anacrusa, con la
  nota de adorno. El oyente ya tiene el pulso y el color de gaita cuando llega la tonada.
- **c. 18 → 19**: la cadencia en fa menor deja [la♭4 do5 fa5]; B empieza con do5, la nota de en medio
  de ese acorde, y el bordón salta a la♭3 (en clave de sol en la fuente). Fa menor y La♭ comparten
  la♭ y do: no hay modulación, hay un cambio de bajo. El hilo es el compás de par acentuado, que abre
  B (c. 19: do5–do5).
- **c. 34 → 35**: de [la♭4 do5 mi♭5] a [sol4 si♭4 do5 mi5], en *f*. El do se queda, la♭ baja a sol,
  mi♭ sube a mi♮: un semitono en dos voces lleva de La♭ a la dominante de fa. Es el primer matiz
  escrito de la obra.
- **c. 38 → 39**: la dominante se abandona. El bajo cae de do3 a la♭2 y sube por semitonos
  (la♭2–la♮2–si♭2) bajo un *p* con regulador; el acorde de c. 39, la♮–do–sol♭, es una séptima
  disminuida incompleta que va a si♭ menor y de ahí, por re♭ y mi♭, a La♭ (c. 42).
- **c. 50 → 51**: el gran regreso llega **sin dominante**. La cadencia de La♭ deja [do4 la♭4] sobre
  la♭2; el tema entra en *pp* con la♭4, la nota de arriba de ese acorde, y el bordón vuelve a fa3.
  La dominante de fa ya sonó en C (c. 35–38) y no resolvió; ahora la tónica llega por notas comunes.
- **c. 58 → 59**: la coda empieza donde A acabaría. El acorde de tónica de c. 58 es la bisagra; en
  c. 59 el bajo va a si♭2 y la melodía retoma la continuación un grado arriba.
- **c. 64 → 65**: del *ppp* sobre si♮ a [la4 do5] sobre do3: el la♭ del 6/4 de fa menor se vuelve
  la♮. Una nota cambia el modo de toda la coda (gramática §2).

## 6. Tensión y cima

- **Dos picos separados**: el de dinámica es C (c. 35–38 y 43–46, al 45 % y al 55 %): *f*, acordes de
  cuatro notas acentuados sobre la dominante y una bajada la♭5–sol5–fa5–mi♭5–re♭5. No pasa del la♭5.
  El de tensión armónica y registro es la coda 1 (c. 59–60, al 76–77 %): dos séptimas disminuidas
  seguidas (mi–sol–si♭–re♭ sobre si♭; si–re–fa–la♭ sobre si♮), con el si♭5 de la cima como
  apoyatura larga contra el si♮ del bajo, y reguladores *<* *>*. No lleva *f*.
- **Ejes**: en C, dinámica y densidad; en la coda, armonía (dos séptimas disminuidas completas sobre
  un bajo que sube por semitonos, si♭–si♮–do, con el único si♮ de la obra) y duración de la cima (la
  semicorchea de c. 8 pasa a corchea apoyada, con regulador). La subida cromática ya se había oído en
  pequeño en los compases *p* de C (la♭2–la♮2–si♭2, c. 39–40, con una disminuida incompleta): la coda
  la repite más arriba y completa. **Por qué**: el *f* sobre la dominante es el gesto de la danza; el
  clímax de verdad tiene que ser otra cosa, y Schubert lo hace con armonía y en voz baja (gramática
  §17).
- **La cima vuelve con su material**: si♭5 suena solo en la continuación del tema y en su versión
  transportada (c. 8, 16, 56, 60, 64). B y C se quedan en la♭5.
- **Colocación**: el clímax es material conocido (c. 7–8) un grado arriba, al 76 %: gramática §15
  casi al pie de la letra.

## 7. Final

- **Coda larga**: 20 compases (c. 59–78), el 26 % del texto. Con las repeticiones quitadas sería el
  37 % de la danza: la obra es casi un preludio de 34 compases y una coda.
- **La cadencia de c. 61–62** es la única fuerte en fa menor tras el regreso: 6/4–5/3 sobre do3 con
  do5–re♭5–do5–mi5, el giro de c. 9. Su eco *ppp* (c. 63–64) no cadencia: se queda en si♮ y cambia de
  modo.
- **Fa mayor (c. 65–78, 18 %)**: la cabeza del tema en mayor, tres veces sobre el pedal de do
  (c. 65–67). Es la dominante que C dejó sin resolver, por fin resuelta (c. 68). Después la célula baja
  por el acorde de Fa: do5 (c. 69), si♭4 sobre la séptima (c. 70–71), [la3 fa4] (c. 72). El registro
  se hunde en vez de subir.
- **El menor dentro del mayor**: en la segunda vuelta (c. 73–76) entran mi♭4 acentuado en la voz
  interior, fa♯3 en el bordón y re♭3 en c. 75. Son séptimas disminuidas sobre el pedal de tónica: el
  modo menor vuelve como color sobre la tónica mayor (gramática §14).
- **Cierre**: [la3 fa4] sobre [fa2 do3 fa3], con calderón, tras *ppp* y dos *dim.* (c. 65, 69). Rima
  con c. 1–2 (el bordón fa–do–fa) y con la célula del tema; lo único nuevo es el modo.

## 8. El acompañamiento

- **Una sola figura en 77 compases**: bajo y quinta en corcheas (fa3–[do4 fa4]), es decir, un
  «oom-pah» del 100 %. `obra-completa.md` §11 lo prohíbe por encima del 10 %. Aquí funciona por cuatro
  razones que se ven en la partitura:
  1. **Es un bordón, no un bajo de acordes**: la nota grave no sigue la armonía; se queda en fa (o en
     la♭, o en do) durante compases enteros.
  2. **La armonía cambia con una sola nota de la quinta**: fa4 → mi4 (c. 3, 5) da la dominante sobre
     el bajo fijo; mi♭4 en c. 7, fa♯3 en c. 73, re♭3 en c. 75 dan el color.
  3. **El registro marca la forma**: fa3 en A, la♭3 en B (sube una sexta, en clave de sol), do3 en C,
     fa3 en el regreso y fa2 en la coda (c. 68–78, el bordón más grave y más largo).
  4. **Se mueve solo en las costuras**: en la continuación (c. 7–9), en los compases *p* de C
  (c. 39–42: la♭2–la2–si♭2–re♭2–mi♭2–la♭2, un bajo por cada medio compás) y en la coda (si♭2–si2–do3).
- **Socio**: nunca. No canta, no imita. La invención está en la mano derecha (adornos, acentos,
  pares) y en el registro de la izquierda. Es la excepción que confirma la regla del §11: el
  acompañamiento mecánico solo vale cuando es un pedal con carácter de género (gaita, musette) y la
  armonía no depende de él.

## 9. Tres trucos de oficio

1. **Dos clases de compás, y el orden como forma.** Todo el material es «adorno» (corcheas y
   semicorcheas) o «par acentuado» (dos acordes en negra). A los alterna empezando por el adorno
   (c. 3–6); B y C empiezan por el par (c. 19, 35); la coda vuelve al orden de A (c. 69–72). Técnica:
   para una danza, dos tipos de compás muy marcados y secciones que se distinguen por cómo los
   ordenan, no por material nuevo.
2. **El bordón que armoniza con una nota.** La mano izquierda fija el bajo y la quinta, y una sola
   voz de la quinta se mueve un semitono para dar la dominante o un color (fa4–mi4, c. 3; fa♯3,
   c. 73). Técnica: un pedal con una voz interior que respira, en vez de acordes que cambian con la
   melodía.
3. **El regreso sin dominante.** La dominante de la tónica suena en C, fuerte, y no resuelve (c. 39
   se va a La♭). El tema vuelve desde el acorde del relativo por sus notas comunes (c. 50–51). Técnica:
   gastar la dominante antes, donde no se espera que resuelva, y volver al tema por deslizamiento;
   el regreso suena a vuelta a casa, no a anuncio (gramática §7).

Un cuarto: **la coda que repite la continuación un grado arriba sobre un bajo cromático** (c. 59–61).
Es la forma más barata de hacer un clímax con el tema: el mismo dibujo, un tono más alto, y el bajo
que sube por semitonos.

## 10. Por qué es redonda

Toda la obra sale de dos compases: el de adorno y el de par acentuado. B y C los reordenan, y la
coda los devuelve en mayor. Hay una sola tonalidad vecina y un solo acontecimiento armónico, el giro
a si♭ menor de c. 7, que la coda agranda en c. 59–60 hasta el clímax. El *f* de la danza y el
clímax están en sitios distintos. El final no trae nada que no estuviera: el bordón de c. 1, la
célula de c. 3, el giro de la cadencia y el menor, ahora como color dentro del mayor.

Es una obra pobre en invención melódica a propósito: su riqueza está en el acento, el registro y el
modo. Como modelo para nosotros enseña la economía y el pedal; no enseña a escribir melodía.

## 11. Preguntas de discriminación

1. **C cadencia en fa menor (V–i en c. 39) en lugar de torcerse hacia La♭.** El *f* sobre la
   dominante resolvería como se espera, la tónica llegaría en c. 39 y el regreso de c. 51 sería una
   segunda llegada a casa: redundante, y precedido de una cadencia en La♭ que ya no tendría sentido.
   Se pierde el regreso por deslizamiento. *Eje: llegadas y costura. Probable.*
2. **La coda 1 (c. 59–62) repite c. 7–10 literal, con el bajo re♭–do–si♭ y fa5 arriba.** Desaparecen
   el si♮, la segunda séptima disminuida y la cima larga: la obra no tendría clímax, solo una
   cadencia más. *Eje: clímax y forma. Seguro: es el único punto alto de la obra.*
3. **El regreso de c. 51 llega en *f*, con el bajo de la cadencia en do2 como en c. 9.** El tema
   volvería con la fuerza de C y la cadencia de c. 57–58 sería tan fuerte como la final; la coda
   sonaría añadida. *Eje: llegadas y dinámica. Probable: se oye como más plano, no como un error.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Schubert | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 1–2 | Dos compases de bordón solo | Empezar con melodía y acompañamiento a la vez | El color de gaita y el pulso se instalan antes que la tonada; la danza se oye antes que la canción |
| 3–6 | El bajo no se mueve; la dominante la da un mi4 dentro de la quinta | Bajo que alterna fa–do cada compás, tónica y dominante | El pedal es el carácter; una nota basta para la armonía y deja todo el interés a los acentos |
| 7–8 | Fa5 fijo arriba, la♮ por dentro, cima de una semicorchea y silencio | Subir por grados a la cima y sostenerla | La continuación cambia la armonía sin melodía nueva; la cima larga se guarda para la coda (c. 60) |
| 19 | B empieza con el par acentuado sobre pedal de la♭ | Una melodía nueva de 8 compases con otra figura | Otra sección con el mismo esqueleto: contraste por orden y registro, no por material |
| 35–39 | La dominante *f* de fa se abandona en *p* hacia La♭ | V–i en fa menor y regreso del tema | El regreso de c. 51 llega por notas comunes, sin anunciarse; la dominante queda pendiente hasta la coda |
| 51–58 | El regreso en *pp*, con la cadencia una octava más alta | El tema igual que al principio, o en *f* | La llegada fuerte se reserva para la coda; el regreso es alivio, no confirmación |
| 59–61 | La continuación un grado arriba sobre bajo si♭–si♮–do | Coda de acordes de tónica o con material nuevo | Clímax hecho con el tema, al 76 %, con el giro cromático de c. 39 agrandado y el único si♮ |
| 65–76 | Fa mayor con la célula del tema y el re♭ y el fa♯ dentro del bordón | Acabar en menor con V–i, o en mayor sin rastro del menor | El final cambia de luz sin olvidar de dónde viene; el menor queda como color |

## 13. Lo que solo se ve leyendo despacio

- **El giro de la cadencia es la cadencia de B.** Las terceras paralelas en semicorchea de c. 9
  ([la♭–do] [sol–si♭] [fa–la♭] [sol–si♭]) vuelven en c. 24 ([mi♭–sol] [re♭–fa] [do–mi] [re♭–fa]), en
  el mismo sitio de la frase (sexto compás). B se reconoce como hija de A sin repetir su melodía.
- **El orden de los compases invierte el sentido.** A pregunta con el adorno y contesta con el par;
  B y C abren con el par. Por eso B y C suenan a respuesta aunque estén en otra tonalidad.
- **Do2 solo una vez.** La nota más grave de la obra suena en la primera cadencia (c. 9, y su
  repetición, c. 17). El regreso la sube a do3 (c. 57) y la coda acaba en fa2. Lo contrario de
  «guardar el suelo» (gramática §18): aquí el suelo se gasta al principio para que el regreso suene
  más ligero.
- **La séptima de dominante de si♭ escondida.** En c. 7 el texto muestra [la4 fa5] y la mano
  izquierda do3 [do4 mi♭4 fa4]: el la♮ interior, el mi♭ del bordón y el fa de arriba forman Fa7. Sin
  leer las tres voces juntas, la continuación parece una nota repetida.
- **La coda baja por el acorde que el tema subía.** El tema subía de [la♭4 do5] (c. 4) a [la♭4 fa5]
  (c. 6); la coda baja de do5 (c. 69) a si♭4 (c. 71) y a [la3 fa4] (c. 72). Es la misma célula, en
  espejo de registro.
- **El sol♭ como única nota frigia.** Sol♭5 es la bordadura de c. 7 (fa–sol♭–fa) y la voz de arriba
  de la séptima disminuida de c. 39 ([sol♭4 do5]). Es el color oscuro de la obra y nunca se tonaliza.
- **Lo que no se ve**: la fuente no da matiz inicial. No se puede saber si c. 3–34 son *p* o *mf*,
  ni cuánto contrasta el *pp* de c. 51 con el comienzo.
