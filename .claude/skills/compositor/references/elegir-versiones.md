# Elegir entre versiones, no pulir

Cuándo leerlo: **F5** (el tema y su ancla, §8), **F6** (las particellas enteras, §7, y el clímax), **F7** (las
frases clave de cada sección) y **F9–F10** (cada revisión). Las reglas que aplica son las `eleg.*` del canon
(`reglas.toml`).

**Lo que más pesa es elegir a gran escala** (§7): entre 2–3 particellas enteras con mapas distintos de
repetición, de asimetrías y de qué capa cambia en cada regreso. Ahí el evaluador y J2 coinciden. En las
decisiones locales (tema, costura, clímax), el evaluador no distingue y decide J2 (`docs/investigacion/metodo-2-1.md`
§6; `obras/2026-12-15-scherzo-del-reloj/evaluacion.md`, punto 3). Los candidatos locales, dentro de una forma ya
fijada, no arreglan la forma: el Scherzo los eligió bien y la obra siguió del lado del menor.

Por qué: pulir una versión la acerca a nuestra rúbrica, no al maestro (`memoria`: el juez circular). Lo que sí
separa al maestro de sus dos rivales se ve al **comparar dos versiones del mismo pasaje**. Cada herramienta ve un
lado de la banda:
- `herramientas/evaluador.py` es fiable contra el pastiche de LLM: 20 de 20 pares;
- el juez J2 es fiable contra el compositor menor: 71 % sin reconocimiento.

Ninguna sirve para puntuar una obra entera: solo para escoger.

## 1. Dónde poner el esfuerzo (lo que se oye)

El oyente oye primero, y casi solo, esto. Aquí van los candidatos y las comparaciones:
1. **El tema, reconocible en dos segundos**: su célula y su primera frase (`enganche.md` §1).
2. **Sus regresos**: qué vuelve igual y qué cambia, en un solo sitio (`forma.md` §6).
3. **Las costuras**: la puerta antes de cada regreso y la retransición (`gramatica.md` §5–§8).
4. **El comienzo y el final**: los dos primeros compases y los cuatro últimos.
5. **El clímax**: cómo se gana la cima (`melodia-y-motivo.md` §3).

Lo sutil va al final, si queda tiempo: voces interiores, la ortografía de los cromatismos, el matiz de un regulador.
No se gasta una ronda de candidatos en un compás que el oyente no va a recordar.

## 2. Candidatos para las frases clave

Para cada frase clave (tema, respuesta o consecuente, clímax y costura del regreso), escribe **de 3 a 5
candidatos**, cada uno con su dúo (`dos-voces.md`). No son variantes de detalle: cambia el enfoque. El tema pasa
además por el ancla (§8).
- **El clímax: 2–3 candidatos** (`eleg.candidatos`, `clim.caracter`) con la textura de verdad, desde la subida hasta la descarga. Difieren
  en cómo se densifica (más voces, el registro abierto, el tema en el bajo, los dos temas a la vez). Todos conservan
  la figura del carácter: en un vals, el bajo en el 1 y el acorde en el 2–3 (`obra-completa.md` §9). Decide J2
  en los dos órdenes. El evaluador no los separa: dio Δ 0,00 en los tres clímax del Scherzo.
- Para el tema: girar en torno a una nota frente a subir por grados hasta la meta; un salto de maestro frente a
  ninguno; dos miembros cortos emparejados frente a uno largo (`melodia-y-motivo.md` §10).
- Para la costura: puerta fija, deslizamiento por notas comunes o dominante prolongada con la célula.

Pasos:
1. Escribe cada candidato como un `.ly` breve, con el acompañamiento mínimo (dúo + una voz interior), en
   `obras/<obra>/candidatos/<frase>-<letra>.ly`, a partir de la misma plantilla y con el mismo plan.
2. Descarta los que no pasen `analizar.py` con 0 errores, o que fallen la lista de `dos-voces.md` §8.
3. **El evaluador**, por pares con el actual favorito:
   ```powershell
   python herramientas/evaluador.py obras/<obra>/candidatos/tema-a.ly --frente-a obras/<obra>/candidatos/tema-b.ly --plan obras/<obra>/plan.toml
   ```
   - Δ «todas» ≥ 2: «clara». Gana A si es positiva.
   - 0,75–2: «leve».
   - Menos de 0,75: «empate en la práctica».

   Lee también la familia que más cambia (bajo, melodía, armonía, textura, forma) y el rasgo fuera de banda.
   **Aviso:** entre candidatos locales, el evaluador casi nunca separa: dio Δ 0,00 en los tres
   clímax del Scherzo y empates en la costura y en la puerta. Úsalo para descartar el candidato que cae del lado
   del LLM, no para elegir.
4. **El juez J2** decide las elecciones locales: siempre que el evaluador empata o da «leve» (lo normal), y
   siempre que los candidatos difieren en sencillez (repetir, bajo quieto) más que en «sucesos». Es el lado del
   compositor menor, y ahí el evaluador acierta la mitad de las veces. §4 explica cómo.
5. Elige. Anota en `artefactos/tematico.md` (o en `revisiones.md`) los candidatos, el Δ del evaluador, el
   veredicto de J2 y por qué. Cada juicio de J2, además, al registro común (§4, paso 4).

## 3. Cómo leer el evaluador

```powershell
python herramientas/evaluador.py <obra.ly> --plan <plan.toml>             # diagnóstico de una versión
python herramientas/evaluador.py <A.ly> --frente-a <B.ly> --plan <plan.toml>   # A frente a B
```
Opciones sin plan: `--tonalidad`, `--pulso`, `--melodia`, `--bajo`; con `--json`, la salida en JSON.

- Da una z por familia: 0 es el maestro típico. Por debajo de −0,5, dice hacia qué lado se sale, **menor** o
  **LLM**.
- Da también los rasgos fuera de la banda de los maestros, por tramos de 16–32 compases.
- Las segundas vueltas literales inmediatas se pliegan: una repetición escrita no cuenta como sobrerrepetición.

**Es un diagnóstico, no un objetivo:**
- **No ordena obras distintas.** Su nota no predice la escucha del usuario en las obras rápidas: el rondó, que el
  usuario prefiere, puntúa peor. **Sí sirve entre particellas de la misma obra** (mismo material, mapas
  distintos): ahí su familia «forma» coincidió con J2 (§7).
- **Fallos conocidos:**
  - quitar la complementariedad entre la melodía y el acompañamiento le sube la nota;
  - no ve la cima ganada, la rearmonización ni la repetición variada.

  Eso lo juzgan J2 y el crítico.
- **No persigas su z.** Cambiar notas para subirla es pulir contra una medida. Úsalo para escoger entre versiones
  escritas por razones musicales.

El informe de la obra entera (`python herramientas/evaluador.py <ly> --plan <plan> > salida/<slug>/evaluador.txt`) va
al crítico en F9 como un dato más (`critico-musical.md`).

## 4. El juez J2 (a ciegas, en los dos órdenes)

Instrucciones: `docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`. Contienen:
- ejemplos resueltos de los dos lados;
- una ficha y el canto mental;
- **la pregunta de capas obligatoria** antes del veredicto.

Cómo se monta:
1. Escribe **cada** versión con `python herramientas/partitura_texto.py <ly>` **sin `--plan`, siempre**, en una
   carpeta temporal sin pistas, como `A-completa.md` y `B-completa.md`. La reducción a melodía y bajo (`A.md`,
   `B.md`) es opcional. Quita el título, el tempo con nombre y los nombres de fichero. Si una versión es más larga,
   recorta las dos al mismo cierre de frase. Las dos se generan igual: si una lleva plan y la otra no, el juez lo
   nota.
2. **Comprueba que el kit es ciego de verdad** (`eleg.kit-ciego`) antes de lanzar a nadie. Esta búsqueda tiene que
   salir vacía:
   ```powershell
   Select-String -Path <kit>\*\*.md -Pattern 'plan:','## Secci','Armon','<título>','<slug>','Scherzo','Trío','Rondó','Allegro'
   ```
   Con `--plan`, el texto lleva los títulos de sección (`## Sección A1`) y el cifrado del plan en cada compás. En el
   kit de la v3 del Scherzo frente al Rondó, con etiquetas, el Rondó ganó en los dos órdenes; sin ellas, fue un
   empate (`docs/investigacion/metodo-2-1.md` §7). Mira también que las cabeceras de los dos textos sean iguales.
   **Las carpetas también delatan: nombres anónimos, siempre.** El juez ve la ruta del fichero que lee. Las carpetas
   del kit se llaman `p01/o1`, `p01/o2`, `p02/o1`… (par y orden), como en el ancla; **nunca** el nombre de la obra,
   de la versión ni del rival, ni siquiera abreviado. La clave (qué pieza es A y cuál B en cada carpeta) se guarda
   fuera de la carpeta del juez, en la carpeta de la obra. En la v4 del Vals, una carpeta llamada
   `frente-brahms-op39-15` hizo que los dos jueces reconocieran a Brahms: esos juicios se perdieron.
3. Lanza **un subagente nuevo por juicio** (general-purpose) con las instrucciones: uno con el orden A/B y otro con
   el orden invertido (`eleg.j2`). No les pases tu razonamiento ni el plan.
4. **Anota cada juicio en el registro común en cuanto lo leas. Es obligatorio** (`eleg.registro`): un juicio que no
   está en el registro no existe para la escala.
   ```powershell
   python -m herramientas.juicios anotar --kit <obra>/<kit> --juez J2 --familia claude --modelo claude-opus-5-5 --pregunta mejor --nivel obra|particella|tema|climax|pasaje|costura --orden 1 --a <id> --b <id> --respuesta <ruta>/respuesta.md
   ```
   - **Ids de pieza**: lo nuestro, `<obra>@<versión>[:<parte>]` (`vals@v4`, `nocturno@v2r1:climax-x`); las obras
     reales, `real:<id>` (`real:schumann-op28-2`). `--a` y `--b` son las piezas tal como las vio el juez en ese
     orden; `--orden` 1 o 2.
   - `--nivel` dice qué se compara: la obra, la particella, el tema (ancla), el clímax, un pasaje (compuerta de
     revisión) o una costura.
   - Validez (`eleg.validez`): el juicio que nombra bien una obra real se descarta; el que atribuye un nombre de obra
     a una pieza que no lo es queda en el registro, pero `--estricto` lo deja fuera. La confianza ≤ 2 cuenta como
     «no sabe».
   - Al cerrar la obra, `python -m herramientas.juicios validar`.
5. **El panel decide** (`eleg.panel`; `docs/investigacion/panel-jueces.md`, `docs/investigacion/escala-y-ruido.md`).
   Es para decisiones **baratas y reversibles**: qué particella, qué clímax, qué costura, qué candidato.
   1. **Decide J2** si gana la misma versión en los dos órdenes. En el banco FLIP/STAY acierta 39 de 40 FLIP y 12
      de 12 STAY, y su confianza está calibrada (4–5: 88 % coherente con su par; 1–3: 71 %).
   2. **Un 1–1 es un empate, no un fallo** (`eleg.empate`). Uno de cada cinco pares de J2 cambia al invertir el
      orden. El 1–1 se anota como «no se distinguen» y **no se desempata con un tercer juicio del mismo juez**,
      menos aún con una respuesta de confianza 3 o menos (en el Nocturno v1, la respuesta-3 rompió empates que la
      escala no da por rotos).
   3. **El juez de audio** (`herramientas/juez_audio.py`, otra familia de modelo) desempata **solo si oye una
      diferencia** (`eleg.juez-audio`): necesita 3 de 4 juicios a favor de la misma versión. Un «iguales» suyo no
      informa: en el banco solo ve el 34 % de los cambios. Solo vale si las versiones difieren en forma, regresos,
      contraste o clímax, y con la **misma producción** en las dos (prefiere lo que va sin sala). No oye el bajo
      ni el acompañamiento.
   4. **El evaluador no vota** si las versiones difieren en el clímax, los regresos o el bajo: ahí se invierte. Al
      aplanar el clímax o hacer literales los regresos, sube; en lo rápido, sube también al clavar el bajo. En lo
      demás es diagnóstico.
   5. **Si sigue empatado,** gana la que cumple los techos y los suelos (`rep.densidad`, `rep.regreso`,
      `sup.suelos-rapido`). Si los cumplen las dos, la más sencilla. Se anota que fue un empate.

   **Límites de J2**, de `panel-jueces.md` §7:
   - **Una clase de cambio cada vez.** J2 decide bien cuando las versiones difieren en una sola cosa. Si difieren en
     varias, monta versiones intermedias o compara por partes.
   - **Iguala antes la grafía**: ortografía, enarmonía y ligaduras. Un juez usó la grafía como argumento.
   - **El acompañamiento es su clase más débil.** Si las versiones solo difieren ahí y J2 empata, pasa directamente
     al paso 5.5, con menos notas en la capa que cambia.

   **Todo juez nuevo pasa antes por el banco** (`eleg.banco`, `herramientas/banco_flip_stay.py`): tiene que acertar
   los FLIP y dar «iguales» en los STAY. Codex (GPT) no lo pasó: elegía la pieza que leía primero en el 83 % de los
   juicios.
6. **Afirmar que una obra gana a otra** (a su versión anterior, a otra obra nuestra o a una obra real) no es una
   decisión del panel: es un **veredicto**, y va por la escala (`eleg.veredicto`):
   ```powershell
   python -m herramientas.escala_bt frente <id1> <id2> --nivel obra --estricto
   ```
   - «Mejor» solo si el intervalo al 95 % de la diferencia excluye el 0. Si el veredicto cambia con el prior
     (τ = 1 o 3), sale marcado **«frágil»**: se dice así.
   - **Con 2 juicios por par, ningún veredicto de obra entera es firme.** Un «2–0» de J2 es una señal, no una
     prueba. Para P = 0,75 hacen falta unos 17 juicios independientes (para P = 0,9, unos 9); independientes quiere
     decir otras instrucciones, otros jueces, otra familia de modelo, más que repetir J2.
   - Lo que se escribe en la evaluación, el catálogo o la hoja de ruta es la salida de la escala (diferencia,
     intervalo, «frágil» si lo es), no el recuento.

**El sesgo del juez LLM.** Prefiere el movimiento: con dos voces solas, eligió el dúo del pastiche en 9 de 12
juicios. Por eso J2 lee la partitura completa y contesta la pregunta de capas. Con la pregunta «¿cuál es mejor?»
sin ejemplos, premia al pastiche (0 de 24 en «sin alma»). Nunca uses un juez ingenuo para escoger.

## 5. La compuerta de revisión (F10)

Toda revisión después de la crítica pasa por esta compuerta (`docs/calibracion-discriminacion/resultados.md` §6;
`memoria`: el oído lector):
1. **Diff acotado**: la revisión ataca uno o dos defectos con nombre. Si cambia más de un tercio de los compases,
   el juez ya no puede arbitrar: se trata como una obra nueva.
2. **Tres comparaciones a ciegas** de la versión nueva (N) frente a la vieja (V):
   - N/V en orden A/B;
   - el orden inverso;
   - una tercera con jueces nuevos.

   Cada una es un J2 sobre el fragmento que cambia, con su contexto, hasta el cierre de frase. Kit con carpetas anónimas y
   cada juicio al registro con `--nivel pasaje` (§4).
3. **Decisión:**
   - **Se acepta N** si gana 3 de 3. También con 2 de 3, si las dos tienen confianza ≥ 3 y vienen de órdenes
     distintos. En los dos casos, el rasgo que decide tiene que nombrar el defecto atacado.
   - **Se rechaza N** (vuelve V) si V gana 2 de 3 con confianza ≥ 3 en órdenes distintos.
   - **En otro caso es un empate.** N se queda solo si el analizador mejora en el aviso atacado y no empeora en
     ninguno, y si el evaluador no la saca de la banda.
4. **Control de lesiones**: si la revisión toca el regreso o la cima, compara también N con una versión sin el
   regreso y sin la cima (`herramientas/degradar.py --tipo sin-retorno | sin-cima`). Si el juez no prefiere N a su
   lesión, la revisión no ha hecho lo que decía.

Un juicio vale si p ≥ 0,67 y la estabilidad de orden es ≥ 75 %. Con menos, no hay veredicto.

## 6. Qué no hacer

- Pulir la misma versión en cinco rondas. Dos versiones distintas y escoger valen más que cinco retoques.
- Elegir por la nota del evaluador entre obras enteras, o entre versiones que difieren en sencillez sin pasar por
  J2.
- Pedir al crítico F9 que elija entre candidatos: el crítico ve la obra entera y no compara a ciegas.
- Pedir escuchas al usuario para validar. La escucha es el juez final de la obra, no la herramienta de cada paso.
- Gastar las rondas de candidatos en decisiones locales con la forma ya fijada. Primero, §7.
- Elegir el tema solo frente a sus hermanos. Sin el ancla (§8), el mejor de tres fórmulas sigue siendo una fórmula.

## 7. Elegir a gran escala: particellas enteras (F6, `proc.particellas`)

Es la elección que más pesa de la obra, y la única en la que las dos herramientas están de acuerdo. En el Scherzo
del reloj (`docs/investigacion/metodo-2-1.md` §6), tres particellas con el mismo material:

| Par | J2, orden 1 (confianza) | J2, orden 2 | Resultado |
|---|---|---|---|
| a (el mapa de la v2) frente a b (el del andamio) | b (4) | b (3) | b en los dos órdenes |
| a frente a c (b con más capas cambiadas) | c (3) | c (4) | c en los dos órdenes |
| b frente a c | c (3) | c (3) | c en los dos órdenes |

Evaluador, obra completa (z de «todas» y de «forma»): a −2,63 y −1,02 (menor); b −2,17 y +0,46; c −2,04 y +0,69
(en banda). J2 dio c > b > a, sin reconocimiento, y el evaluador también. Los seis jueces dijeron lo mismo
de a: «cuatro arranques idénticos sobre el mismo bajo»; lo que decidió fue que cada vuelta cambiara una capa.

Cómo se hace:
1. **Mismo material, mapas distintos.** Con el tema, el dúo y las costuras ya escritos (F4–F5), escribe 2–3
   particellas enteras, coda incluida, en `particella-<letra>.ly`. Cada una cambia, de forma deliberada:
   - **el mapa de repetición**: qué bloques vuelven y cuántas veces (la densidad de `obra-completa.md` §4);
   - **las asimetrías**: dónde se alarga, se comprime o se atasca una unidad (`forma.md` §7);
   - **qué capa cambia en cada regreso**: el bajo, la textura, la armonía, el portador o el registro.

   No son variantes de detalle. Una de las tres puede ser el mapa del andamio de F1, leído con sus capas
   (`capas_m21.py matriz|bloques` del estudio). Una regla práctica: a, el mapa más simple que cumple el plan; b, el
   del andamio; c, b con más capas cambiadas en los regresos.
2. **Comprueba cada una** con `analizar.py` (0 errores) y cuenta sus techos y suelos: densidad, regresos con capa
   cambiada, unidades no múltiplo de 4.
3. **Evaluador por pares** (`--frente-a`), mirando la familia «forma», como diagnóstico, y **J2 en los dos órdenes**
   con el texto de las particellas sin `--plan` (§4), cada juicio al registro con `--nivel particella`. Gana la que
   gana en J2 en los dos órdenes. Si J2 empata, sigue el panel (§4, paso 5): como las particellas difieren en los
   regresos, el evaluador no vota; el juez de audio, si oye la diferencia; y si no, techos, suelos y sencillez.
4. Anota la elección en `plan.toml` (el mapa, en `cambia` de cada sección) y en una nota de `tematico.md` o de
   `revisiones.md`: las particellas, los veredictos y por qué. La elegida pasa a `particella.ly`, y sobre ella se
   hacen las pasadas v2 y v3 (`obra-completa.md` §14).

**Lo que la particella no arregla: el vocabulario.** La c ganó la forma, pero su superficie y su bajo siguieron del
lado del menor (2,88 ritmos de bajo por 16 c.; 0,74 de cambio de armonía; todo en negras). Los suelos
(`sup.suelos-rapido`) se escriben en F6–F7; no salen solos de un buen mapa.

## 8. El ancla del tema (F5, `eleg.ancla`)

**Por qué.** Los candidatos de un tema salen de la misma mano. En el Vals del último baile, los tres llevaban la
misma fórmula (el giro y el salto de 6.ª a la blanca). J2 eligió el mejor de los tres, y la obra perdió después con
un vals real. Comparados con dos temas reales del mismo carácter, **los tres candidatos y el tema final perdieron
los 10 juicios válidos** (`docs/investigacion/ancla-tema.md`). Ganar a los hermanos no dice si el tema vale; el
ancla, sí.

**1. Elige 2–3 temas reales**, primero en `repertorio/corpus-anclas.toml` (temas de cámara y de danza traídos para esto) y después en `repertorio/corpus.toml` o `corpus-pedagogico.toml`; en los temas lentos, 3 reales o 16 compases:
- **del mismo carácter**: el mismo `tipo` o el más cercano (un vals: vals, mazurca, ländler), el mismo compás y el
  mismo modo, y un tempo a ±25 %;
- **fuera de la prueba apartada** (`docs/investigacion/evaluador-banda/datos/particion.json`): ninguna pieza de
  `prueba` ni de `fuga_de_compositor`, y ninguna de un compositor de `compositores_enteros`. La lista solo se usa
  para excluir;
- **que el juez no reconozca**:
  - no el andamio de F1;
  - ninguna de `repertorio/temas/temas.toml` (los célebres);
  - ninguna de los ejemplos que lee J2;
  - ninguna ya reconocida o tomada por otra obra en juicios anteriores (en el Vals: Chopin, op. 69 n.º 2 y op. 6 n.º 1; la op. 33 n.º 1, tomada por otra obra 4 veces, tampoco).

  Si el corpus no tiene 2 del carácter, dilo en `tematico.md` y usa el más cercano. Traer piezas nuevas es
  descargar: pide permiso al usuario (Mutopia ya está autorizada, con la tubería `repertorio/corpus/anclas.py`).

**En lo lento.** El Nocturno de las dos orillas (fa♯ menor, 6/8, barcarola) tuvo que descartar 5 de 12
juicios: con la tonalidad, el compás y la figura del andamio, los jueces nombraban el *Gondellied* op. 30 n.º 6 ante
cualquier candidato. El corpus solo tenía un real lento, menor y compuesto fuera de la prueba.
- **Nunca la tonalidad del andamio.** Si el candidato está en la tonalidad del andamio de F1, el ancla se monta en
  otra: los dos lados se transportan a ella. Tampoco se monta con la figura de acompañamiento del andamio: el montaje
  reduce a melodía, bajo y armonía.
- **Los reales lentos**, en `repertorio/corpus-anclas.toml` (grupo `anclas-lento`):

  | Compás | Reales |
  |---|---|
  | 6/8 y 12/8 | Mozart, K. 428, II (6/8, la♭); Mozart, K. 498, I (6/8, mi♭; el violín en lugar del clarinete); Schubert, D 774 (6/8, la♭ menor, barcarola); Schubert, D 120 (6/8, fa); Schubert, D 162 (12/8, sol♭); Bach, BWV 1031, II (6/8, sol menor, siciliano) |
  | Lentos cantabile de cámara | Mozart, K. 458, III (Adagio, mi♭); Haydn, op. 76 n.º 4, II (Adagio, 3/4, mi♭); Haydn, op. 76 n.º 5, II (Largo cantabile e mesto, 2/2, fa♯) |

  En los lieder (D 774, D 120, D 162), la voz va como melodía, sin la letra. Ninguno está en la prueba apartada ni en
  `temas.toml`. Antes de montar, comprueba que ninguno sea el andamio de la obra y que no se haya reconocido en
  juicios anteriores.

**2. Monta fragmentos comparables.**
- Los 16 compases del tema, el período sin la prueba de potencial, de cada candidato y de cada real.
- El real, transportado a la tonalidad del candidato y a un registro parecido.
- Todo de `partitura_texto.py` **sin `--plan`**, sin título ni metrónomo, con los compases renumerados.
- Monta con `docs/investigacion/ancla-tema/montar_ancla2.py`: reduce los dos lados a melodía, bajo y armonía por pulso, con los mismos compases, tono y registro, y sin etiquetas (la instrumentación distinta delataba). Numera los pares al azar y guarda la clave
  fuera de la carpeta del juez.
- Carpetas `p01/o1`, `p01/o2`… y la clave fuera (§4, paso 2); antes de lanzar, la búsqueda de etiquetas.

**3. J2 en los dos órdenes**, un subagente nuevo por juicio, con las instrucciones de §4. El encargo añade: «juzga
el tema (la melodía con su bajo y su armonía) y la música que promete, no la riqueza del acompañamiento». Con 3
candidatos y 2 reales son 12 juicios. Cada uno, al registro con `--nivel tema` (`--a <obra>@<versión>:tema-a`,
`--b real:<id>`).

**4. Validez.**
- **Se descarta el juicio en que el juez nombra una obra concreta** para cualquiera de las dos piezas, acierte o
  no (en el registro, `--estricto` los deja fuera). Decir solo un estilo («suena a mazurca de Chopin») no lo descarta.
- En el Vals, los 3 juicios en que el juez tomó un candidato por una obra célebre (*Mascarada* dos veces,
  Chaikovski una) eligieron ese candidato. Cuando lo cree célebre, ya no juzga el tema.
- Si un real se reconoce en los dos órdenes, se sustituye.
- Si un candidato se toma por una obra concreta, es un **parecido** (`proc.no-copiar`): se cambia su ritmo o
  su intervalo característico antes de seguir.

**5. Decisión.**
- Si un par se queda sin juicios válidos, se repite con otro real.
- **Puntuación** de cada candidato: juicios ganados entre juicios válidos, sumando todos sus reales. Ganar un par en los dos órdenes es el pase claro; un par partido por el orden es empate (medio punto, pase con aviso).
- Un candidato **pierde con un real** si el real gana todos los juicios válidos del par, y hay al menos uno.
- **El que pierde con todos los reales no se elige**, aunque gane a sus hermanos.
- Entre los que quedan, **elige por la puntuación**; J2 entre hermanos (§2) y el potencial (`melodia-y-motivo.md` §11) solo desempatan.
- **Si no queda ninguno**, escribe 2–3 candidatos nuevos con otro enfoque. Parte de lo que los jueces nombran a favor
  de los reales, sin copiar sus notas. En el Vals fue una capa que avanza bajo la célula que insiste, la cima
  guardada y repetida, y la repetición que se desvía por debajo.
- **Como mucho, dos tandas.** Si ninguno pasa, elige el que menos pierde: menos juicios válidos en contra y con
  menos confianza. Anota «ancla no superada» en `tematico.md` y en las notas del plan.
- Anota en `tematico.md` los reales, por qué se eligieron, la tabla de juicios (con los descartados) y la decisión.

**Control (`docs/investigacion/ancla-tema.md` §7).** Con el montaje en igualdad, el ancla deja pasar y gradúa,
con grano grueso: el tema del Rondó gana 4 de 4 juicios válidos a reales de cámara, la Tarantela 2 de 4, el Arioso
1 de 3 y el control de la línea base H0, 0 de 2. Real contra real, el lado de la prueba gana el 35 %. Hay sesgo
de orden (A gana 23 de 40): por eso, siempre los dos órdenes.

Fuentes: `docs/investigacion/evaluador-banda.md` (§1–§4, la validación y sus límites),
`docs/calibracion-discriminacion/resultados.md` (§5–§6, la compuerta), `docs/investigacion/sencillez-justa.md` (los
ejemplos de los dos lados), `docs/investigacion/vision-de-conjunto.md` (tercera revisión, §4.7; cuarta, §3.1) y `docs/investigacion/ancla-tema.md` (§8).
