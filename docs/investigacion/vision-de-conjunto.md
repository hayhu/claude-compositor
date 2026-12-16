# Visión de conjunto: lo que dice todo lo analizado junto

Revisión global del 14-12-2026, por petición del usuario: «cada cierto tiempo, elévate y mira el todo, no solo los micro aspectos». Es la primera; se repite tras cada tanda de investigación (ver al final).

Estudios que reúne:
- los siete del oficio de la obra completa;
- 186 obras de corpus y 73 fichas profundas;
- el banco de discriminación (experimentos 1–3);
- frases y sentido;
- el discriminador de superficie;
- los avisos de economía y de piano socio.

## 1. Un solo defecto, a todas las escalas

Lo que cada estudio encontró por separado es el mismo rasgo, visto a escalas distintas:

| Escala | Lo nuestro | Lo del maestro | Fuente |
|---|---|---|---|
| Obra | 3,2 secciones por minuto; 2,2–3,4 ideas por minuto | 1,6 secciones; 1,2 ideas | anatomía del corpus y de Suzuki |
| Sección | el tema nunca vuelve igual (0–2 %) | vuelve literal (18 %, ≥ 8 c.) | anatomía y `[regreso literal]` |
| Frase | todas «de manual», claras e iguales de apretadas | más ambiguas, con funciones variadas (suspira, se despide) | frases y sentido |
| Melodía | cambia de figura cada compás; un arco por compás | repite la célula; gana la cima por grados durante varios compases | discriminador, exp. 3 |
| Nota | salta a la nota expresiva y la rellena; sorpresa repartida | nota repetida; casi todo previsible y la sorpresa colocada | discriminador, expectativa |
| Acompañamiento | cambia de figura cada 1,8 c. | la sostiene 2,9 c., o dialoga | anatomía y `[piano socio]` |
| Tempo | 2 a 5 zonas, 43 marcas en la Csárdás | un tempo base | Suzuki y `[tempo]` |

**El principio que lo une todo: el maestro hace pocas cosas, las sostiene y coloca el cambio.** Nosotros cambiamos algo en cada unidad, a cada escala.

Es un principio de escala invariante. Una regla sola para cada nivel no lo arregla: hay que componer decidiendo **qué no cambia**.

## 2. La causa probable está en el generador

El gusto del modelo de lenguaje premia la novedad en cada paso:
- la decodificación evita repetirse;
- el ajuste por preferencias premia la variedad y lo «elaborado».

Por eso el compositor varía, el juez LLM premia la variación (0 de 24 frente al pastiche) y los dos son circulares. El sesgo no está en nuestras reglas, que solo lo reforzaban: está en el modelo.

Consecuencias:
1. Ningún juez que comparta el gusto del generador sirve de árbitro. Sirven los evaluadores **anclados en datos de obras reales**: el discriminador estadístico, los avisos calibrados y el juez de autenticidad con ejemplos resueltos.
2. Pedirle al compositor que «repita más» no basta: el sesgo vuelve en cada compás. Hace falta una estructura que lo impida desde arriba. Por ejemplo:
   - un **mapa de repetición** prestado de una obra real;
   - un plan que diga, por frase, **qué capa cambia y cuáles no**;
   - **generar varias versiones y elegir** con un evaluador externo.

## 3. El esfuerzo está mal repartido

La psicología de la escucha dice lo que se percibe de verdad:
- los temas que vuelven;
- cada enlace entre secciones;
- el comienzo y el final;
- la cima;
- el arco de dinámica y registro.

El plan tonal lejano y las derivaciones sutiles de la célula apenas se oyen.

Nosotros hemos invertido sobre todo en lo que menos se oye (derivación motívica, promesas armónicas finas, contrastes de sección) y poco en lo que más se oye: la identidad del tema, sus regresos y las costuras.

**Regla de reparto:** primero el tema, que se reconozca en dos segundos, y sus regresos; después las costuras y el final; lo sutil, al final.

## 4. La evaluación: qué ha funcionado y qué no

| Evaluador | Lesiones globales | Maestro frente a pastiche | Antes y después de una revisión |
|---|---|---|---|
| Juez LLM de calidad (con rúbrica, ingenuo, con tratado o lector) | 23 de 24 | 0 de 24 | inestable |
| Juez LLM por frases | — | 0 de 6 | — |
| Juez LLM de **autenticidad** | — | 4 de 7 | — |
| Juez LLM con **ejemplos resueltos** (+ ficha) | — | 6 de 8 | — |
| **Discriminador estadístico** de superficie | — | 29 de 29 (validándose) | por medir |
| Avisos calibrados (economía, piano, global) | sí | — | — |

**Patrón: lo que funciona compara con obras reales.** Los ejemplos resueltos, el corpus y la autenticidad funcionan; la opinión de calidad no.

Para cada escala debería haber un evaluador de este tipo. Hoy tenemos:
- forma: economía y global;
- textura: piano socio;
- melodía: superficie.

**Faltan**:
- **la armonía**: ¿se distingue la armonía del maestro de la del pastiche? En el discriminador se excluyó a propósito, porque el pastiche se escribió con el cifrado del maestro;
- **el ritmo y el metro**: disonancia métrica, hemiolia y la variedad de duraciones del maestro frente al puntillo repetido;
- **la conducción del bajo y de las voces interiores** frente a la melodía;
- **la dinámica y la agógica**, es decir, cómo se interpreta la frase.

## 5. Lo que todavía no hemos tenido en cuenta

1. **La interpretación, guiada por la frase.**
   - La investigación sobre la frase (Todd, Repp) dice que el arco de dinámica y de tempo de cada frase es lo que el oyente vive como expresión.
   - Hoy `interpretar.py` aplica reglas generales, y una buena frase mal interpretada suena «de organillo».
   - Ya sabemos segmentar frases (F1 = 0,70). Podemos dar a cada frase su arco: *crescendo* hacia la meta, *ritardando* al cerrar y una respiración antes de la siguiente.
   - Es una palanca grande y barata que no depende de componer mejor.
2. **La identidad o «nombre» del tema.** Los evaluadores premian parecerse al maestro, y eso puede empujar hacia lo genérico. Hace falta un contrapeso de originalidad que diga si el tema tiene algo propio y reconocible. Hay piezas: `no_copia.py`, `huella`, y el «nombre» de la lectura nota a nota.
3. **Buscar con muchos candidatos.** Un LLM escribe diez temas o diez versiones de una frase en segundos. Nunca hemos explotado eso con un evaluador fiable. Con el evaluador compuesto, componer se vuelve una búsqueda: generar mucho y elegir con datos, a cada escala (plan, tema, frase y pasaje).
4. **Las relaciones entre capas.** Casi todo lo medido mira una capa por separado. Lo que hace al maestro suele estar en cómo se combinan: la melodía repite mientras la armonía cambia (rearmonizar), la armonía calla mientras la melodía corre, el piano se mueve cuando la cuerda sostiene. Falta un análisis de **complementariedad entre capas**.
5. **El carácter como identidad.** Una tarantela, un vals o una romanza tienen tópicos (ritmo, figura, registro y articulación) que se reconocen en un compás. Las plantillas de género dan la forma, pero no medimos si el carácter se reconoce.
6. **El sesgo del corpus.** Pesa mucho el piano solo (95 de 186). Nuestro objetivo es la cuerda con piano, y la cámara romántica que más se parece a lo que gusta al usuario (Fauré, Elgar, Kreisler, Popper) no está. Fuente: OpenScore (CC0, MusicXML), que se convierte con el `musicxml2ly` de LilyPond.
7. **Los errores del corpus.** Hay repeticiones sin desplegar, *da capo* que faltan y MIDI a ♩ = 60. Ensucian las medidas de repetición, justo la más importante.

## 6. Preguntas abiertas de conjunto

- ¿Lo que mide el discriminador es «superficie de compositor» o solo «superficie no-LLM»? Para saberlo, harían falta pastiches humanos mediocres, como ejercicios de estudiantes o compositores menores. Rieding es un caso: repite mucho y aun así es menor.
- ¿Qué separa a un maestro de un compositor menor que también repite? Probablemente la calidad de lo que se repite, que es el «nombre» del tema.
- ¿Hay un principio de economía también en la armonía, como el ritmo armónico sostenido o la dominante guardada?

## 7. Próximos pasos que salen de esta visión

Por orden:
1. Cerrar la validación del discriminador y montar el evaluador compuesto, que ya está en marcha.
2. Discriminadores que faltan:
   - **la armonía y la complementariedad entre capas**;
   - **el ritmo y el metro**.
3. **Interpretación por frases** en `interpretar.py`.
4. Corregir el corpus y traer la cámara romántica de OpenScore.
5. Solo entonces, integrar en el método lo que haya resistido. El cambio de fondo es «decidir qué no cambia» y buscar con muchos candidatos y un evaluador externo.

## Cadencia de esta revisión

Tras cada tanda de investigación o cada 3–4 informes, se relee este documento y se pone al día:
- ¿qué principio de conjunto confirma o desmiente lo nuevo?
- ¿qué escala sigue sin evaluador?
- ¿en qué se está invirtiendo esfuerzo que el oyente no percibe?

---

# Segunda revisión (14-12-2026, tras seis informes)

Informes que reúne:
- `discriminador-superficie.md` §8–14 (validación, Goodhart, lesiones, `superficie.py`);
- `teoria-melodia.md`;
- `melodias-nota-a-nota.md` y su §7;
- `discriminador-armonia-capas.md`;
- `bueno-frente-a-simple.md`.

## 1. El principio de la primera revisión era la mitad de la verdad

La primera revisión decía: «el maestro hace pocas cosas, las sostiene y coloca el cambio; nosotros lo cambiamos todo». Contra la máquina se confirma en tres escalas: la melodía, la armonía y la red de repeticiones. Pero **frente a un compositor humano menor se invierte**:

| Rasgo | LLM | Maestro | Menor (Burgmüller, Czerny, Clementi…) |
|---|---|---|---|
| Repetición de la célula y del compás | casi nunca | a menudo, y **variada** en el sitio justo | **siempre, literal o transportada** |
| Previsibilidad nota a nota | sorpresa repartida | casi todo previsible y sorpresa colocada | todo previsible |
| Bajo | camina por inversiones de manual | **línea propia**: se queda cuando hay que sostener y se mueve con el canto | quieto: I–V7 y bajo de Alberti |
| Acompañamiento cuando la melodía repite | rearmoniza siempre | repite el bloque | repite el bloque |
| Vocabulario armónico | correcto, variado | más rico que el menor | I, IV, V |
| Relleno (arpegio, bordadura) | arpegia cada compás | arpegio con oficio y una vez | bordaduras y figuración de estudio |

**El maestro no está en un extremo, sino en una banda intermedia.**
- Repite más que la máquina y menos que el pedagogo.
- Su bajo se mueve menos que el del LLM y más que el del menor.
- Su armonía es más rica que la del menor y más estable que la del LLM.

Por eso el discriminador de superficie, entrenado solo contra el LLM, acierta 29 de 29 contra la máquina y **se invierte** contra el humano: 9 de 32. Mide «no suena a LLM», no la calidad. También explica dos cosas que ya habíamos visto:
- una melodía de juguete que repite una célula saca **más** nota que los maestros;
- el juez premia «la audacia de repetir tal cual» en un minueto de Petzold.

**El principio corregido:** *el maestro repite el bloque y sostiene lo que se reconoce, mientras cada capa conserva una línea con dirección; la variación es poca, se coloca y es la justa*. La «economía» buena no es la mínima: es la del **centro de la banda**.

## 2. Qué significa para el evaluador

1. **Los evaluadores lineales entrenados contra un solo enemigo no sirven como medida de calidad.** Señalan una dirección, «más repetición», que pasado el punto óptimo es la del mediocre: Goodhart en estado puro.
2. **Hace falta un evaluador de banda.** Debe medir la distancia a la distribución del maestro, por los dos lados, y entrenarse contra **dos negativos**: el pastiche LLM y el menor humano. Ya tenemos los tres grupos: 186 maestros, 50 pastiches con sus pares y 51 menores.
3. **El juez LLM es el único que conserva señal en los dos frentes**, aunque modesta: 65–75 % contra el menor y 36 de 36 contra el LLM. Le falla la **sencillez justa**: prefiere los «sucesos» del menor al tema llano de Mozart o de Schumann. Sus ejemplos resueltos solo enseñan «atrévete a repetir». Hay que añadirle ejemplos de los dos lados.
4. **Para nuestro problema concreto**, el sesgo LLM, los rasgos anti-LLM siguen siendo un buen diagnóstico, con **techo**: subir hasta la banda del maestro y no pasarla.

## 3. Lo que se cae y lo que queda en pie

- **Se cae la «nota decisiva» como teoría.** Los jueces defienden la red de repeticiones, no la nota suelta; la memoria corrige hacia lo esperado.
- **Se caen las fuerzas de Larson y Hindemith como discriminadores**, aunque sirven para describir.
- **Queda en pie la prolongación de pocas notas estables**, en la línea de Schenker y Zuckerkandl. Sobrevive al control y a la validación, y probablemente explica la nota repetida, la repetición y el «esqueleto».
- **Quedan en pie dos clases de salto.**
  - El del manual: 3.ª o 4.ª en el tiempo fuerte, con relleno, como el del pastiche y como el que enseña nuestra guía.
  - El del maestro: 5.ª u 8.ª, fuera del pulso, que vuelve al centro.
- **Quedan en pie los miembros de Reicha:** unos 3 compases, emparejados.
- **Queda en pie la textura compacta:** el bajo cerca de la voz siguiente.
- **Se matiza la rearmonización.** El maestro repite el acompañamiento con la melodía, sobre todo en piano solo y cuarteto; en el repertorio de solista con piano, no tanto.

## 4. La capa que sale como decisiva: el bajo

El bajo aparece en tres estudios, cada uno desde un ángulo:

| Estudio | Lo que dice del bajo del maestro |
|---|---|
| Contra el LLM, armonía y capas | se queda: repite nota y hace pedales; no camina por inversiones |
| Contra el menor | se mueve con el canto (`mov_directo`, el mejor rasgo solo: 25/32) |
| Lesiones | ponerlo siempre en fundamental hace caer al maestro |

Juntos describen un **bajo con línea propia**: sostiene cuando la frase se sostiene y se mueve con dirección cuando la frase avanza. No camina por caminar, como el LLM, ni está clavado, como el menor.

Es la capa que menos hemos cuidado: la skill la deriva de la armonía en F4 y casi no la compone. **Melodía y bajo nacen juntos**, como dice `obra-completa.md`, y deja de ser una frase del tratado para ser el hallazgo con más datos detrás.

## 5. Lo que falta, puesto al día

| Escala | Contra el LLM | Contra el menor |
|---|---|---|
| Melodía | superficie, 29/29 y 12/12 | **se invierte** |
| Armonía y capas | 29/30 | por medir: vocabulario y bajo con línea, 22/29 y 25/32 en bruto |
| Forma y economía | avisos calibrados | azar, 10/22 |
| Frase | segmentación con F1 de 0,70 | — |
| Ritmo y metro | **falta**: los quintillos engañan al modelo | **falta** |
| Interpretación | **falta** | — |
| «Sencillez justa» | — | **nadie la ve**, ni el juez |

## 6. Próximos pasos

1. **Evaluador de banda en tres grupos** (maestro, menor, LLM), con rasgos de melodía, armonía, capas y forma, y validado con obras que no vio. Es el evaluador compuesto v2. El juez se completa con ejemplos de los dos lados.
2. **Corregir el corpus antes**: repeticiones sin desplegar, *da capo* y MIDI a ♩ = 60. La repetición es ahora el rasgo central y esos errores la falsean.
3. **El bajo como línea:** medir y enseñar a componerlo junto con la melodía.
4. **La sencillez justa:** ¿qué tiene el tema llano de Mozart K. 379 o la canción de Schumann que no tenga el menor? Hay que leerlo y medirlo; es la pregunta más difícil que queda.
5. Ritmo y metro; interpretación por frases; cámara romántica de OpenScore para cuerda y piano.

---

# Tercera revisión (15-12-2026, tras cuatro informes más)

Informes que reúne:
- `sencillez-justa.md`;
- `correccion-corpus.md`;
- `bajo-como-linea.md`;
- `evaluador-banda.md`.

## 1. La banda se confirma, y tiene un nombre

Con el corpus corregido, las dos mitades de la banda se refuerzan: el maestro repite más que el LLM y el menor, todavía más.

La sencillez justa lo resume: **el maestro llano tiene la superficie quieta y la estructura activa; el menor, al revés; el LLM, todo activo.** Es la misma idea de la primera revisión, «el maestro sostiene lo que se reconoce y coloca el cambio», precisada: lo que se sostiene es la superficie, y lo que se mueve es la estructura.

## 2. Dónde está la calidad, y dónde están los jueces

| Frente a | Separa | No separa | Juez LLM |
|---|---|---|---|
| LLM | superficie, capas y bajo (0,93–0,96) | — | 9/9 y 36/36 |
| Menor | capas (0,84) y bajo (0,73) | superficie y forma (0,51–0,53) | 71 % |

- **Contra el menor, la calidad está debajo de la melodía:** en el bajo y en cómo se reparten las capas.
- **El juez LLM tiene el sesgo del movimiento.** Con dos voces solas prefiere el dúo del LLM en 9 de 12. Con la partitura completa, el sesgo no se ve.
- **No hay un juez único fiable en los dos frentes.** La combinación es: el modelo de banda para el lado de la máquina; el juez J2, con ejemplos de los dos lados, para el lado de lo simple; y los dos de acuerdo para «mejor de verdad».

## 3. Nuestras obras, en la banda

- Solo el Arioso queda dentro, y por arriba (z = +3,4).
- **Las rápidas** (Tarantela y Rondó) se salen hacia el LLM en el bajo y en las capas: un bajo inquieto y capas que cambian.
- **Las lentas** se salen hacia el menor en el bajo: un bajo clavado.

Ese diagnóstico es la tesis de la banda aplicada a nosotros: no tenemos un defecto, tenemos **dos, según el carácter**. La solución es un bajo con línea propia, que sostenga y avance cuando toca.

En las rápidas, el modelo **contradice el oído del usuario**: pone la Humoresque por encima del Rondó, y el usuario los oye al revés. El oído juzga la obra entera (carácter, energía, forma y sonido) y el modelo, fragmentos de textura. Es un límite conocido: el modelo no mide el carácter ni la forma global. **No se usa para ordenar obras enteras, solo para elegir entre versiones de un mismo pasaje.**

## 4. Qué cambia en el rumbo

La fase de investigación ha dado lo que buscaba:
- un evaluador que funciona en el frente que importa para nosotros, el sesgo de la máquina;
- un juez para el otro frente;
- y un diagnóstico claro, el bajo y la repetición de bloque.

Más estudios sueltos tendrían rendimiento decreciente hasta que el método se pruebe componiendo. **El siguiente paso es integrar lo que ha resistido y componer con ello**, midiendo cada versión con los evaluadores, sin el oído del usuario.

**Lo que se integra** (ha resistido a validación y pruebas adversarias):
1. **Dúo primero:** melodía y bajo como contrapunto de dos voces, antes de la armonía, con banda (suelo y techo) en el bajo: repetir nota, oblicuo, directo y grados. Más cerca del maestro en 6 de 6.
2. **Repetición en bloque:** cuando la melodía repite, repite también el acompañamiento; el cambio se coloca en un solo sitio.
3. **Prolongar pocas notas estables;** los miembros de Reicha, cortos y emparejados.
4. **El salto del maestro:** amplio, fuera del pulso y de vuelta al centro. Hay que corregir `melodia-y-motivo.md`, que enseña el salto del pastiche.
5. **Estructura activa bajo superficie quieta:** el bajo y el acorde cambian por pulso dentro de la banda.
6. **Cuidar lo que se oye:** el tema, sus regresos, las costuras, el comienzo y el final.
7. **Elegir entre versiones:** generar 3–5 candidatos por frase o pasaje y elegir con `evaluador.py --frente-a`, más J2 en los dos órdenes.
8. Los umbrales del analizador ya recalibrados con el corpus corregido.

**Lo que no se integra todavía:** las notas decisivas, que se cayeron; Larson y Hindemith como reglas; el juez solo para el bajo.

**Siguen abiertos:**
- un evaluador de ritmo y metro;
- la interpretación por frases;
- el carácter y la forma de la obra entera en el evaluador;
- la cámara romántica de cuerda y piano en el corpus.

---

# Cuarta revisión (15-12-2026, tras dos obras con el método nuevo)

Informes que reúne:
- `metodo-2-1.md`;
- `evaluador-banda.md` §9, la v2.1 por carácter;
- `evaluador-obra.md`;
- las obras del método 2 y 2.1: el Scherzo del reloj (v2 y v3) y el Vals del último baile.

## 1. La curva

| Obra | Evaluador frente al Rondó | J2 frente al Rondó | Crítico (Rondó 3,6) |
|---|---|---|---|
| Scherzo v2 (método 2) | pierde | pierde 0–2 | 3,0 |
| Scherzo v3 (2.1 parcial) | mejora a la v2 | pierde 1–3 | 3,0 |
| **Vals (método 2.1)** | **empate** (Δ −0,64) | **empate 1–1** | **3,5** |

El método avanza y cada paso se mide sin el usuario. Los evaluadores **coinciden con el gusto del usuario** donde se ha podido comprobar: el Rondó es lo mejor de lo anterior, y las dos revisiones que el usuario validó escuchando suben en el evaluador. Eso nos da confianza para seguir sin él.

## 2. Lo que la investigación de estos días ha cerrado

- **Elegir a escala grande funciona; elegir en lo local, no.** Las particellas enteras las ordenan igual J2 y el evaluador, y en las dos obras ganó la particella elegida.
- **La banda se puede pasar por los dos lados**, y el Scherzo lo demostró. El principio que no se malinterpreta es **«identidad reconocible, capas que cambian debajo»**.
- **El carácter no necesita bandas propias:** el compositor explica 20 veces más que el carácter.
- **La forma de la obra entera aún no se puede evaluar sola.** El maestro cambia unas 2 capas por regreso y el menor 0,3. Pero **las obras que gustan al usuario cambian 4–5**: el oyente prefiere más variedad en los regresos que la norma del maestro. Es una tensión abierta. El método pone un **suelo** (≥ 1 capa) y **ningún techo**.

## 3. El cuello de botella se ha movido

Hasta ahora el problema era la forma: lo cambiamos todo o lo repetimos todo. Con el método 2.1, la forma queda en banda; el Vals gana al Rondó en capas y forma. **Lo que queda está en la gramática local y en el tema**:

1. **La fórmula del tema vuelve.** El tema del Vals es «giro y salto de 6.ª a la blanca, transportado»: el salto de manual que el método ya prohíbe. Los candidatos se comparan solo entre sí, y los tres salen de la misma mano. **Falta un ancla:** comparar cada candidato con temas reales del mismo carácter.
2. **No hay gramática armónica ni cadencial:**
   - las seis cadencias llegan por Cad64–V7;
   - el A1 es diatónico;
   - no hay apoyaturas en el tiempo fuerte.

   Ningún aviso mide la variedad de las fórmulas de cadencia, la tasa de apoyaturas ni el cromatismo de un estilo.
3. **Las reglas se leen fila a fila.** La matriz de contraste convertida en catálogo hace que el piano cambie de papel cada 1,6 compases, cuando en las obras reales lo hace cada 2,9. Ya pasó con «repetir el bloque» en el Scherzo. Cada regla debe decir **a qué escala se aplica**: por regreso, por sección o por compás.
4. **El clímax se planea, pero no se escribe en la textura:** en la apoteosis, el vals se pierde en bloques.

## 4. Siguiente

1. **Avisos de gramática local,** calibrados con el corpus por estilo: variedad de las fórmulas de cadencia, apoyaturas en tiempo fuerte, vocabulario cromático, persistencia de la figura del piano y la fórmula del salto de 6.ª.
2. **Ancla del tema en F5:** J2 frente a temas reales del mismo carácter, no solo entre candidatos; y un aviso de la fórmula del salto de manual en el tema.
3. **La escala de cada regla,** escrita explícitamente en la skill.
4. **Vals v3** con todo esto, medido igual que la v2.

---

# Quinta revisión (15-12-2026, noche): las tres capas de lo que se oye

Informes que reúne:
- `ancla-tema.md` (§7, el control);
- `calibracion-gramatica.md` y `calibracion-forma.md`;
- las obras: Vals v3 y v4;
- `interpretacion-y-sonido.md` (§10);
- `jueces-audio.md`, `audiobox.md` y `panel-jueces.md`.

Se suma una escucha del usuario: el Vals v2 le suena mejor que el Rondó y la Csárdás, y de la v3 dice «no está mal».

## 1. La curva, por fin hacia arriba

| Obra | J2 frente al Rondó | Frente a un vals real | Crítico |
|---|---|---|---|
| Scherzo v2 | 0–2 | — | 3,0 |
| Scherzo v3 | 1–3 | — | 3,0 |
| Vals v2 | 1–1 | pierde 0–2 (Brahms op. 39/10) | 3,5 |
| Vals v3 | 1–1 | gana 2/2 (op. 39/15) | 3,4 |
| **Vals v4** | **2–0** | **gana 2/2** | **3,6** |

Cada paso responde a un defecto **medido en el corpus y convertido en regla**, no a un retoque de la obra:
1. el tema, anclado frente a temas reales;
2. la gramática local: el salto de manual, el piano que cambia de figura;
3. **materiales, no secciones**: lo que separa al maestro no es cuántas secciones tiene, sino cuánto **vuelve**.

El usuario confirmó al oído la dirección (v2) sin que se lo pidiéramos.

## 2. Lo que se oye tiene tres capas, y hasta hoy solo medíamos una

1. **La composición** (la partitura). Tiene método, avisos calibrados y jueces.
2. **La interpretación** (el MIDI que «toca»). Hasta hoy era genérica. Ahora sigue la forma:
   - respiraciones por niveles, con ρ entre el nivel y el alargamiento de 0,71–0,95;
   - valores dentro de lo publicado (Todd, Penel y Drake);
   - un perfil por carácter.
3. **El sonido** (bancos, sala y mezcla). Hay una cadena que el usuario prefirió, pero **ningún medidor automático lo ordena como él**:
   - Audiobox prefiere lo seco;
   - Antigravity, lo que va sin sala.

   Para el sonido, el oído del usuario sigue siendo la única referencia. Los medidores solo sirven como alarma de defectos gruesos.

## 3. Los jueces, medidos por fin con respuesta conocida

El banco FLIP/STAY cambia lo que sabíamos de nuestros jueces:
- **El evaluador de banda se invierte** precisamente en lo que el método persigue. Sube al aplanar el clímax, al hacer literales los regresos y, en lo rápido, al clavar el bajo. Además solo medía un tercio del Vals. Fue útil para separarnos del pastiche, pero **nunca debió desempatar entre versiones**. Ya no vota ahí.
- **J2 (Claude, con ejemplos y pregunta de capas)** es el mejor juez: 10/10 FLIP y 4/4 STAY, aunque solo en una obra. Se está ampliando.
- **El juez de audio (Antigravity, Gemini)** oye regresos, contraste y clímax, sobre todo en lo lento. No oye el bajo ni el acompañamiento.
- **Codex (GPT)** no sirve: elige la pieza que lee primero en el 83 % de los juicios.

**Lección general.** Un juez se valida con un banco de cambios controlados antes de usarlo, no por su parecido con nuestra intuición. Ya es regla del método.

## 4. Riesgos que veo desde arriba

- **J2 es a la vez el juez principal y de la misma familia que el compositor.** El juez circular solo se ha roto en parte: el audio es de otra familia, pero solo desempata. Mientras no haya otro juez simbólico independiente que pase el banco, **la escucha del usuario sigue siendo el control externo**.
- **Una sola obra por iteración.** Las cuatro versiones del Vals mejoran el método, pero el método se ha afinado con un vals. Hay que probarlo en **otro carácter**, lento y cantabile, antes de dar las reglas por generales.
- **Superficie del tema.** El A del Vals sigue en blanca–negra. El ancla lo aceptó, así que el ancla mide el «nombre» del tema pero no la variedad rítmica dentro de él.

## 5. Siguiente

1. **Obra nueva de otro carácter** (lento cantabile, violonchelo y piano), con el método completo: ancla, materiales, gramática, panel e interpretación. Es la prueba de generalidad.
2. **J2 en el banco con más obras** (en curso). Si falla en alguna clase de cambio, la regla del panel se ajusta.
3. **El ritmo dentro del tema:** un aviso o una regla, calibrada, para la variedad de figuras en la melodía principal.
4. Con dos obras seguidas que ganen a obras reales con el panel: la **obra mayor**, un movimiento de sonata o un rondó de 5–6 minutos.

# Sexta revisión (16-12-2026): el juez de fuera cambió el rumbo

Tras el examen fijo con G1 (Gemini) y seis versiones del método en los dos lentos (m24–m29). Detalle en
`docs/investigacion/examen-m24-linea-base.md`; los jueces, en `juez-claude-valido.md` y `juez-gemini/`.

## 1. Lo que creíamos y no era

- **J2 y el crítico compartían nuestro gusto.** Con G1, los lentos m24 quedaban por debajo incluso de los menores,
  donde J2 los ponía a la altura de los maestros (ρ = −0,94 entre los dos jueces por encargo). Ningún juez Claude lanzado
  desde el proyecto sirve para la escala (S1 heredaba `CLAUDE.md`); Opus aislado con ejemplos sí, como segundo juez
  frente a los maestros, no entre versiones.
- **Escribir para el analizador empobrece** (m25): quitar los errores de escritura a base de quitar material dejó la
  obra peor que m24 (0–2 en el violín).
- **«Ganar a una obra real» no es la meta** (criterio del usuario): la medida es la distancia en la escala, versión a
  versión; un juicio ganado a un maestro se revisa con sospecha.

## 2. La curva (escala G1 frente a los maestros, 0 = maestro)

| | m24 | m26 | m27 | m28 | **m29** |
|---|---:|---:|---:|---:|---:|
| lento-chelo | −3,2 | −2,2 | −1,1 | −3,2 | **−1,4** |
| lento-violin | −3,1 | −2,5 | −2,0 | −2,6 | **−1,1** |
| Cómo se hizo | método 2.4 | m24 + 2 rondas de G1 | m26 + textura en la repetición | **de cero**, método + G1 | **de cero**, + P1–P5 |

Cada paso ganó a su anterior en los dos órdenes, con confianza 5: 12 de 12 juicios directos. Ninguno pasa por separado la
regla del IC 95 % (5–11 juicios por obra), pero la cadena es coherente.

## 3. Tres palancas que han funcionado

1. **Un crítico que no es de la familia del compositor** (G1 en F9, frente a obras del corpus fuera del examen): nombra
   defectos con compás y nota, acierta ~4 de 5 y no se mueve de «gana la real» (sirve para encontrar, no para medir).
2. **Lo que G1 repite, llevado a la concepción** (P1–P5, `references/concepcion.md`): la primera versión sube al nivel
   de la versión pulida. Es la respuesta a «¿mejora iterando o sabe hacerlo de base?»: lo aprendido iterando pasa a la
   base cuando se convierte en técnica de F4–F6, no en aviso de F8.
3. **Separar repetir de copiar**: la melodía, el bajo y la armonía se repiten; la textura no (`rep.inmediata`).

## 4. Riesgos que veo desde arriba

- **Goodhart con G1.** Crítico, fuente de las técnicas y juez de la escala son el mismo modelo. Opus aislado ve la mejora
  de m24 a m26 frente a las reales, pero no la de m28 a m29. Falta un juez de otra familia que confirme P1–P5, o la
  escucha del usuario.
- **Dos encargos, los dos lentos.** Todo lo de esta revisión está probado en lo lento. P1–P5 y el crítico G1 están sin
  probar en el vals, la danza, lo rápido y el neoclásico.
- **El kit del examen tiene pistas** (el solista como «Violín» en las reales de lento-chelo, el tempo exacto en las
  nuestras): hay que normalizarlo al empezar la próxima línea base.
- **La cuota de Gemini** es el cuello de botella: ~16 juicios por versión y par de encargos.

## 5. Siguiente

1. **El regreso** (m30, en curso): lo único que G1 sigue castigando en los dos lentos es la melodía literal del regreso.
   Choca con `rep.regreso-literal`, que salió del corpus; m30 lo mide.
2. **Generalidad:** m29 (método actual) en los cuatro encargos restantes, con el kit normalizado, como nueva línea base.
3. **Fricciones del analizador** que han salido en las notas de los compositores: una licencia silencia todos los avisos
   de su compás; `[repetición rearmonizada]` compara clases de altura y no el cifrado; no ve paralelas separadas por una
   nota de paso; `eleg.registro` choca con la independencia del examen.
4. **Un juez de otra familia** que confirme P1–P5 (o la escucha del usuario de m28 frente a m29, si quiere).

# Séptima revisión (16-12-2026, noche): el cuello de botella es medir, no componer

## 1. Lo que ha cambiado en un día

- **Componer ya es barato; medir no.** En una tarde salieron ocho obras (m30, m31 y cuatro m29 fuera de lo lento); el juez
  válido (G1) da ~90 juicios por semana y la cuota de Gemini (todos sus modelos, un solo saco) está a 0 hasta el 22-12.
  Los modelos de Claude de Antigravity sí tienen cuota, pero son de nuestra familia; Gemini CLI no admite cuentas
  personales (solo clave de AI Studio). El método ya produce más de lo que el juez puede leer.
- **La mejor pista del día no vino de un juez, sino de leer:** el estudio de la repetición frente a 75 maestros
  (`repeticion-frente-a-maestros.md`) explicó por qué m30 ganaba en el violín y no en el chelo, y dio m31. Medir contra
  el corpus no gasta cuota.
- **Sesgo propio que conviene vigilar:** las reglas que corrigieron el pastiche (repetir, regreso literal, bajo nuevo)
  empujaron a cambiar la capa equivocada. Cada corrección del sistema crea su exceso contrario; hay que medirlo pronto.

## 2. Cómo trabajar sin juez (la semana sin Gemini)

1. **Exprimir los juicios que ya tenemos.** 143 juicios de G1 con su «por qué» y 15 críticas con pasajes y compases. Si las
   medidas calibradas (repetición, bajo, forma, oficio, idiolecto) predicen lo que G1 elige —entre versiones nuestras y
   frente a las reales—, la hipótesis de m31 se puede contrastar hoy, sin cuota, y sabremos qué medidas valen de proxy.
2. **Perfil fuera de banda.** Todas las medidas calibradas, juntas, para cada obra nuestra frente a los maestros de su
   carácter: qué dimensiones caen fuera del P10–P90. No es una nota (el evaluador de banda se invierte): es la lista de
   los siguientes estudios como el de la repetición, ordenada por cuánto nos separa.
3. **Predicciones registradas** antes de que vuelva G1: qué ganará en m31 y en los cuatro encargos nuevos, y por qué.
   Al llegar los juicios, medir la calibración propia (¿sabemos qué funciona?).
4. **Presupuesto de G1 para la semana del 22-12:** m31 (16), F9 de los cuatro encargos (8 críticas), examen de los
   cuatro (~32). Unos 56 de ~90: queda margen para un experimento.

## 3. Riesgos

- **Goodhart con G1** sigue abierto: P1–P5 salen de G1 y G1 las premia. La minería del punto 2.1 ayuda (si lo que G1
  premia coincide con lo que separa a los maestros en el corpus, no es solo su gusto).
- **Componer por generador de código** (`componer.py`, `generar.py`, `lyb.py` en varias carpetas): útil para ensamblar,
  peligroso si la música sale de reglas en vez de oído. Vigilarlo en las críticas.
- **Solo lo lento está medido** con varias versiones; lo demás tiene una.
