# Hoja de ruta: de compositor correcto a compositor que engancha (14-12-2026)

## Dónde estamos

Las piezas de H8 y lo que se ha medido en H9 dicen lo mismo:
- **El oficio ya se puede vigilar.** Las críticas repetían una y otra vez los mismos defectos: el
  bajo en rejilla, las duplicaciones, las paralelas interiores, la melodía de arpegio. Ahora todos
  son avisos calibrados del analizador.
- **Lo que falta es invención.** El oyente lo ha dicho tres veces:
  - «les faltaba algo original»;
  - «parece siempre lo mismo»;
  - y en el Arioso, que «cambiaba más», lo contrario.
- **La crítica se queda en 3,1.** El crítico no penaliza ya los errores, sino la memorabilidad y la
  originalidad.

Mejorar más el oficio no sube esa nota. Las palancas que siguen atacan la invención. Cada una sale
de cómo aprendieron y trabajaron los compositores reales, o de la investigación sobre cómo se
escucha la música, y cada una se puede medir.

## Palancas, por impacto esperado

### 1. Un oído interno: el modelo de expectativa melódica

**Idea.** Un oyente engancha con una melodía que casi siempre cumple lo que espera y le sorprende
pocas veces, en el momento justo. Es la tesis de D. Huron, *Sweet Anticipation* (2006), y el modelo
IDyOM de M. Pearce, que predice la expectativa de oyentes reales a partir de la información de
cada nota. Claude no oye, pero puede **calcular** esa expectativa.

**Método.**
1. Entrenar un modelo de n-gramas (alturas, intervalos y ritmo) con las melodías del corpus y con
   más melodías de dominio público.
2. Calcular la sorpresa de cada nota, en bits.
3. Comparar la curva de sorpresa de nuestras melodías con la de los maestros: la media, dónde caen
   los picos y cómo se relacionan con la cadencia y con la cima.

**Uso.** Generar muchos temas candidatos y quedarse con los que tienen el perfil de un tema que
engancha: previsibilidad alta, uno o dos picos de sorpresa bien colocados y una vuelta que lo
confirma.

**Validación.** Medirlo con el kit h8b. El modelo debería explicar por qué el usuario recuerda unos
temas y otros no.

**Resultado (14-12-2026).** Hecho: `herramientas/expectativa.py`, revisado por un agente independiente.
- **Es fiable.** Predice cada nota con 2,4 bits, en el rango publicado de IDyOM (2,5–2,9).
- **Diagnostica bien.** Cinco de nuestras seis obras sorprenden más que los maestros, a igual longitud
  (z de +1 a +2,3), y no por el vocabulario, sino porque la melodía se reaprovecha poco a sí misma:
  tiene más IC a corto plazo. La excepción es la Romanza en sol v10, rehecha con «la línea primero».
- **No predice el enganche.** Frente a 22 temas célebres y 24 frases de control
  (`repertorio/temas/`), ninguno de los promedios ni de los 12 rasgos preregistrados
  (`herramientas/memorabilidad.py`) los separa tras la corrección y la réplica.
  Ver `docs/investigacion/memorabilidad-temas.md`.
- **Decisión.** En F5 el modelo diagnostica y no puntúa. El juez del enganche pasa a ser la escucha
  A/B de temas sueltos (palanca 5). Con 30–40 temas valorados se repetirá el estudio con el recuerdo
  del usuario en lugar de la fama.

### 2. Los esquemas de frase de los maestros (esquemas galantes y partimento)

**Idea.** Los compositores del XVIII y del XIX no inventaban cada frase de cero. Combinaban un
repertorio de esquemas: pares de bajo y melodía con nombre, como el Prinner, el Monte, el Fonte, la
Romanesca, el Do-Re-Mi o la Quiescenza (R. Gjerdingen, *Music in the Galant Style*, 2007). Los
aprendían realizando bajos dados en el conservatorio de Nápoles: los *partimenti*.

**Método.**
1. Extraer del corpus los esquemas que usa cada autor, con su frecuencia y su lugar en la frase.
2. Planificar cada frase como una cadena de esquemas antes de escribir notas.

**Por qué.**
- Ataca de raíz el «bajo que no conduce» y el «cifrado realizado» que vieron los jueces.
- Es la gramática auténtica de la época.
- La originalidad sale de cómo se combinan y se rompen los esquemas, no de evitarlos.

### 3. El cuaderno de bocetos (generar mucho, elegir bien)

**Idea.** Beethoven llenaba cuadernos con decenas de versiones de un mismo tema antes de elegir.
Nosotros escribimos 3–5 candidatos.

**Método.**
1. Generar de 30 a 50 variantes de un tema con operadores de transformación: inversión, aumentación,
   desplazamiento métrico, cambio de un intervalo, reharmonización, interpolación.
2. Filtrarlas con el analizador y con el modelo de expectativa (palanca 1).
3. Llevar solo las 3 mejores al crítico y al oyente.

### 4. El desarrollo por variación (*Grundgestalt*)

**Idea.** En Brahms o en Dvořák todo sale de una célula que se transforma sin parar: es la
«variación en desarrollo» de Schoenberg. Nuestras melodías inventan material nuevo: el 12–35 % de
sus células vuelve, frente al 40–91 % del corpus.

**Método.** Un plan de transformaciones de la célula frase a frase, en `plan.toml`, que el
analizador verifica en las notas: qué célula vuelve, dónde y transformada cómo.

### 5. La escucha A/B dirigida

**Idea.** Las escuchas completas dan una nota global y poca información. Es más eficaz preguntar
por pares de clips de 20–30 s que se diferencian en una sola cosa: el clímax agudo o el grave, el
tema repetido igual o variado, el piano o el violín cantando.

**Uso.** En cinco minutos de escucha se aprende un rasgo concreto del gusto del usuario, que pasa a
`memoria/perfil-gusto.md`.

### 6. La interpretación

**Idea.** Todo se escucha con un MIDI plano, y eso penaliza también a los maestros: el usuario le
dio un 2 al Dvořák auténtico.

**Método.**
- Humanizar: rubato al final de las frases, dinámica que respira dentro de la frase, ataques y
  pedal realistas.
- Usar mejores instrumentos virtuales.

**Por qué.** No cambia la composición, pero sí lo que el oyente juzga.

## Plan vivo de mejora (se actualiza tras cada obra y cada escucha)

Última revisión: 14-12-2026, tras los siete estudios de oficio de la obra completa (tratado:
`.claude/skills/compositor/references/obra-completa.md`; síntesis y flujo propuesto:
`docs/investigacion/sintesis-oficio-obra-completa.md`). Este es **el** plan de todo lo que queda
por mejorar, incorporar o tener en cuenta. Cada obra, crítica o escucha añade o cierra filas.
Estado: ✅ hecho · 🔄 en marcha · ⏳ pendiente · ❌ probado y descartado.

### El objetivo: el nivel de las obras reales

El usuario lo fijó el 14-12-2026: **llegar al nivel de las obras reales**. No basta con mejorar
respecto a nuestras obras anteriores; la vara de medir es el repertorio, con obras del mismo
carácter, de la misma duración y con la misma cadena de sonido.

| Prueba | Meta | Hoy |
|---|---|---|
| Crítico, a ciegas, en las 8 dimensiones | ≥ 4 en todas: «se programaría en un recital» (Squire, Popper, Bréval) | Media 3,5–3,6; originalidad, estilo y clímax en 3 |
| El crítico puntúa también la obra real del mismo carácter | Nuestra obra a ≤ 0,3 puntos de la real | ✅ Medido a ciegas (`docs/calibracion-obras-reales/resultados.md`): las nuestras 3,9 ×3; Beethoven 4,0–4,5; Rieding 3,5. **Faltan unos 0,6 puntos**: originalidad 3 frente a 5, estilo 4 frente a 5. Ninguna de las nuestras fue reconocida como moderna |
| Kit a ciegas: nuestra obra frente a la real | El usuario no las distingue (≤ azar) y no prefiere la real | Imitaciones lentas (h8b): 2 de 4, como el azar, y nuestras sacan más nota. Obras originales rápidas: ⏳ |
| Preferencia del usuario | Sube obra a obra | Rondó > Tarantela > Humoresque |

**Lo que falta para medirlo:** obras reales de los caracteres que componemos (tarantela, rondó,
Humoresque, csárdás, scherzo), en dominio público. El corpus actual (19 obras) es todo de tiempos
lentos. Hacen falta para tres cosas:
1. anclar al crítico;
2. calibrar los avisos para el tempo rápido;
3. montar los kits a ciegas.

### Qué hemos aprendido (y no hay que olvidar)

| Lección | De dónde sale |
|---|---|
| **El tempo rápido tiene techo**: hacia ♩ ≈ 144 en 2/4. Si se pasa, «es una locura». El vértigo sale de la escritura, no del metrónomo | Escucha de la Csárdás (friss hasta 160 y Presto hasta 192) |
| **No le gusta el lento largo en el grave**: el violonchelo en la cuerda Do como apertura, ni el clímax grave | Csárdás (lassú) y Humoresque (la que menos le gustó) |
| Lo que da entidad a la obra es global (la idea germinal, la promesa, la particella, el contraste), no el detalle | Rondó, el primero hecho así: el usuario lo prefiere a todo lo anterior |
| El usuario prefiere lo brillante y con desarrollo: Rondó > Tarantela > Humoresque | Escuchas del 14-12-2026 |
| El sonido limita lo que se puede juzgar; la cadena nueva (sala real y sfizz) se oye mejor | Escucha A/B del 14-12-2026 |
| Ninguna métrica predice el enganche de un tema; solo lo decide el oído del usuario | Palanca 1 (estudio negativo) |
| «Memorable» no basta: lo que se recuerda puede ser «simplón» | Cuaderno piloto |
| El crítico se equivoca a veces y el compositor también explica mal un error: hay que verificar en las notas | Rondas de crítica de H9 |
| Las licencias pueden esconder errores: unas 10 de 61 en la 1.ª versión del rondó | Crítica 1 del rondó |
| **Lo que más nos separa de las obras reales es la repetición**: ellas repiten literal el 35 % de los compases (nosotros el 11 %) y devuelven el tema literal en el 71 % de sus regresos (nosotros el 13 %). Tres reglas nuestras («nunca literal», «literal < 20 %», «A′ = A» como vicio) empujaban al revés; ya están corregidas. La melodía vuelve y cambia **una** capa | `anatomia-obras-redondas-corpus.md`, `anatomia-obras-redondas-suzuki.md`, `oficio-escucha-global.md`; `obra-completa.md` §4 |
| **Estrenamos demasiado**: 2,5 ideas nuevas por minuto frente a 1,2, y una sección cada 19 s frente a una cada 37 s. Una obra de 3 minutos tiene 3–4 ideas | Los mismos; `obra-completa.md` §2 |
| **Nuestras codas ya duran lo que las reales** (mediana 16 %, medida en 9 obras; el «3–5 %» era falso). Lo que falla es que se llenan de tempos, tonalidades y material nuevos | Medida del 14-12-2026, `obra-completa.md` §10 |
| El tema se expone **cuadrado** (4 + 4 u 8 + 8), dos veces antes del contraste; la irregularidad va después. La cima del tema puede volver con él (mediana de 2 ataques) | Corpus y Suzuki; `obra-completa.md` §3 y §9 |
| El piano cambia de figura cada 1,8 compases (el corpus, cada 2,9): es «catálogo». Se sostiene la figura una frase, o el piano es socio | `obra-completa.md` §11 |
| La melodía y el bajo nacen juntos, y la particella es el centro de la obra, en varias pasadas. Nuestro F4 (cifrado antes del tema) va al revés | `oficio-proceso-compositores.md`; síntesis §3 |
| **El juez que lee detecta daños, pero no distingue la calidad.** Ve siempre una lesión en una obra dada (10/10 sin reconocerla): retorno, orden, cima, plan tonal, «oom-pah». Pero prefiere el pastiche competente a la obra maestra en 0 de 24 juicios, con o sin rúbrica, tratado o lecturas. En maestra frente a nuestra, sin reconocer la obra, está en el azar. La rúbrica global lo empeora (32 % frente a 65 %): premia lo que cumple las reglas. Lo de leer no es nuestra rúbrica: el modelo ya prefiere el arco, la cima y la variedad. El «alma» solo la mide el oído del usuario | `docs/calibracion-discriminacion/resultados.md` (experimentos 1 y 2) |
| **Las revisiones no se arbitran leyendo una sola vez.** Revisión: 3/8 de aciertos y 50 % de estabilidad al invertir el orden (los jueces sin rúbrica, 72 %). Una versión nueva entra por la **compuerta de revisión**: un diff acotado a 1–2 defectos con nombre, 3 juicios a ciegas en los dos órdenes, aceptarla con 3/3 (o 2/3 con confianza ≥ 3 en órdenes distintos); en otro caso, el analizador o el oído. Las revisiones de H8 guiadas por el falsificador (Romanza v7, Largo v5 y v6) pierden frente a la anterior en casi todos los juicios | `resultados.md` §6 y §8 |
| **Los sistemas públicos de composición con LLM están en la banda del menor**: music-skill, music.build, music-composition-skills y Claude sin skill pierden los 24 duelos con m24 (J2, a ciegas) y empatan con el compositor menor. Pierden por bajo clavado, melodía de arpegio y regresos calcados. De ellos: la deriva de FluidSynth (corregida) y 10 propuestas para el examen | `docs/investigacion/repos-externos/comparacion.md` (15-12-2026) |

### Defectos que se repiten en las críticas (prioridad alta)

| Defecto | Obras | Plan |
|---|---|---|
| **Originalidad 3 y estilo 3: «superficie de catálogo»** (Alberti, un Cad64 en cada cadencia, trémolo de 7.ª disminuida sobre el pedal, 6.ª alemana al V) | Tarantela, Humoresque, Rondó | 🔄 La Csárdás prueba un color armónico propio del género y un piano sin fórmulas. ✅ Aviso `[fórmulas]` (`analisis_global.py`): Cad64, Alberti, dim7 sobre pedal, 6.ª aum. → V y secuencias por minuto; avisa si pasa a la vez el umbral por minuto y el de cada 100 negras: lento 3,5/min y 6,8; rápido 7,2/min y 4,8, calibrados con 9 obras rápidas reales. Salta en el Rondó (7,3/min y 5,7). Medido igual, nuestra densidad por negra está dentro del corpus: lo «de catálogo» es más el tipo de fórmula que su número (`calibracion-h9.md`, «Avisos globales»). ⏳ Una guía de «color armónico por estilo» en `references/` |
| **El clímax se queda sin registro libre**: la cima ya se ha tocado o rozado antes | Tarantela (ronda 2), Rondó (rondas 1 y 2) | ✅ Aviso `[cima reservada]`: nombra los compases que tocan la zona de la cima (≤ 2 semitonos) antes del clímax, en el mismo instrumento, sin contar la subida final; umbral > 3 compases (máx. del corpus); informa de las cimas por sección. Salta en la Tarantela (La6 en c. 74, 76, 89 y 91). Clímax grave (Humoresque) con la zona por abajo |
| **El tema avanza compás a compás**, con relleno genérico (escalas de semicorcheas) | Humoresque, Rondó | ✅ Aviso `[línea larga]`: % de frases sin cambio de figura antes de la cadencia o con 3 eslabones de secuencia; umbral 25 % (corpus ≤ 20 %); la culminante por frase se informa. No salta en las versiones actuales (6–11 %): ya corregidas; el «avanza compás a compás» del crítico no se reduce a estos tres rasgos (ver la calibración) |
| **Ritmo previsible**: la misma célula en todas las secciones (IC rítmico 1,14 frente a 1,74 del corpus) | Rondó, Tarantela | ⏳ Medir el IC rítmico por sección en F8 con `expectativa.py` y fijar un objetivo cercano al corpus |
| **La promesa se gasta** si aparece en demasiados sitios | Rondó | ✅ Regla en `composicion-global.md`. ⏳ Que el analizador cuente sus apariciones |
| **La misma sorpresa repetida**: la cadencia rota 4 veces | Tarantela | ✅ Aviso `[cadencias]` (`analisis_global.py`): % de cadencias auténticas con la misma fórmula (Cad64, 7.ª, predominante, grado, voz superior y ritmo) o el mismo camino armónico, sin contar las frases que vuelven enteras; umbrales lento > 50 %, rápido > 30 % y > 40 %. No salta en ninguna obra nuestra ni del corpus. ⏳ Detectar también las cadencias rotas en las notas (`calibracion-h9.md`, «Recalibración con obras rápidas») |
| **Licencias que esconden errores o con justificación falsa** | Rondó | ⏳ Licencias **por tipo de aviso**, no por compás (hoy una licencia tapa todos los avisos del compás). ⏳ El crítico revisa siempre las licencias (ya se le pide) |
| **La obra no es redonda**: material nuevo sin parar, ningún regreso literal, el tramo final lleno de novedades (33 % de compases nuevos en el 60–80 %, frente al 11 %) | Rondó, Tarantela, Humoresque, Csárdás | ✅ Tratado `obra-completa.md` y referencias corregidas (14-12-2026). ⏳ Avisos `[regreso literal]`, `[ideas por minuto]`, `[reexposición nueva]` y `[tempo]`. ⏳ Probarlo en una obra |

### Lo que dice el anclaje a ciegas (14-12-2026): prioridades nuevas

| Defecto (en las tres obras, a ciegas) | Plan |
|---|---|
| El **piano** hace «oom-pah», dobla la melodía o tapa la cuerda en el mismo registro | ✅ Aviso `[piano socio]` (`analisis_piano.py`, calibrado con las 10 obras de cuerda y piano del corpus: `calibracion-h9.md`, «Piano socio»). Lo que separa es el **«oom-pah»** (Beethoven 0–9 % de los compases, Dvořák ≤ 2,5 %; nosotros 24–27 %) y, en lo rápido, el **piano socio** (Beethoven 25–41 %; Rondó 9 %, Tarantela 5 %). El doblaje y el enmascaramiento no separan: Beethoven dobla y escribe en el registro de la cuerda más que nosotros. El aviso salta en las tres obras y nombra los cinco sitios de los críticos. ⏳ Una regla de textura en F6, con la cifra del corpus: en lo rápido, el piano es socio (contracanto, imitación, el tema) en al menos el 25 % de los compases, y el «oom-pah» no pasa del 10 % |
| **Un solo recurso de intensificación**, repetido (bajo cromático, secuencia larga) | ⏳ En el plan, una ruta distinta a la dominante en cada regreso (`composicion-global.md`). ⏳ Aviso de secuencias de 4 o más eslabones |
| **Originalidad 3**: el idioma del género bien aplicado, sin voz propia | ⏳ Es la palanca que separa de Beethoven (5). La idea germinal y la promesa ya ayudan (el «hilo del Fa♮» fue «la mejor idea de la obra»). Falta un rasgo de **voz propia** constante entre obras: un rasgo armónico o rítmico personal elegido y cultivado obra a obra |

### Composición: técnicas y repertorio

| Elemento | Estado |
|---|---|
| Método de arriba abajo (`composicion-global.md`): idea germinal, promesa, línea de fondo, línea larga, matriz de contraste, particella y modelado de forma | ✅ en la skill, probado con el Rondó |
| Caracteres: lento, Humoresque, tarantela, rondó | ✅ |
| Csárdás (lassú y friss), violonchelo y piano | 🔄 |
| Otros caracteres: scherzo, moto perpetuo, barcarola, vals de concierto, nocturno, marcha, tema con variaciones, fugato dentro de una obra | ⏳ uno por obra, alternando lento y rápido, siguiendo el gusto por lo brillante |
| **Obra mayor**: sonata en 3 movimientos (o suite) con material compartido entre movimientos | ⏳ la verdadera prueba; cuando dos obras seguidas pasen de 3,6 |
| Otras plantillas: piano solo, trío con piano, cuarteto | ⏳ |
| Modelado de forma de obras maestras (`esqueleto.py`) usado en F1 de forma sistemática | ⏳ |
| Esquemas galantes y partimento (palanca 2) | ❌ como detector; ✅ como referencia para planificar frases |
| Cuaderno de bocetos (palanca 3) | ✅ en F5 |
| **Tratado de la obra completa** (`references/obra-completa.md`): economía, repetición, tema, funciones, costuras, plan tonal, llegadas, clímax, coda, piano, tempo, superficie, plantillas de género y proceso, con cifras de obras reales | ✅ 14-12-2026 |
| **Flujo propuesto** (síntesis §3): modelo real y mapa de repetición en F1; Anlage en F2; temas con su bajo en F3; particella v1 en F4; revisión global en F5 (prueba de Brahms, crítico en modo particella); cifrado y textura en F6; compuerta de revisión con juez a ciegas | ⏳ decidir los cambios de `SKILL.md` y del crítico con los resultados del juez |
| `rubrica.md` premia «el regreso transforma» y penaliza «algún regreso literal», al revés que las obras reales | ⏳ con la decisión anterior; no tocar antes |

### Oficio y analizador

| Elemento | Estado |
|---|---|
| Aviso de **tempo excesivo**: el máximo del mapa de tempos por encima de ♩ ≈ 144 en 2/4 (o su equivalente por pulso), o una aceleración de más del 15 % sobre el tempo base | ⏳ barato; en `validar_plan.py` y en el analizador. Ampliado como `[tempo]`: tempo base ≥ 75 %, una zona contrastante ≤ 25 %, un escalón final, ≤ 6 marcas, y cambios de tempo y de tonalidad tras el 80 % (`obra-completa.md` §10 y §12.1) |
| **`[regreso literal]`**, **`[ideas por minuto]`** y **`[reexposición nueva]`**, sobre la clase de compás de `anatomia-corpus/anatomia.py` (síntesis §5, prioridades 1–3) | ⏳ la prioridad del analizador: ~250 líneas, un día con la calibración |
| **`autosimilitud.py`**: matriz de autosimilitud, mapa de repetición frente al modelo, banda media del desarrollo | ⏳ tras los tres avisos; 400–600 líneas |
| Índice de cierre de la cadencia final; compases por figura del piano | ⏳ baratos |
| Aviso de **registro grave sostenido**: la melodía por debajo de ~Sol2 durante más de 4 compases en un tempo lento | ⏳ |
| Avisos calibrados con el corpus (H9, dos tandas) | ✅ |
| Avisos globales (cima reservada, fórmulas, línea larga), calibrados con el corpus lento | ✅ |
| `[piano socio]`: «oom-pah», socio, doblaje y enmascaramiento, con las obras de cuerda y piano del corpus | ✅ (`calibracion-h9.md`, «Piano socio»). ⏳ Recalibrar con lentas de diálogo (Andante del op. 69, Brahms) para poner un mínimo de socio en lo lento. ⏳ El `[registro relativo]` no veía el piano de Dvořák (pentagramas `up` y `down`): su «Dvořák 0 %» no es un dato |
| Recalibrar los avisos globales con obras **rápidas** reales en `corpus.toml` (`caracter = "rapido"`, `tempo_negra`) | ✅ Con 9 rápidas y una moderada (`calibracion-h9.md`, «Recalibración con obras rápidas»); se repite con `python -m herramientas.calibrar_global`. ⏳ Un tercer carácter, moderado, cuando haya más obras |
| Paralelas de la Tarantela c. 7–8 que el analizador no vio (la causa no es el silencio) | ⏳ reproducir y arreglar (`inventario-defectos.md`) |
| El 6/4 que solo resuelve en la melodía y no en la m.d. del piano | ⏳ aviso |
| Unísonos y cruces entre la cuerda y la m.d. del piano | 🔄 Los tramos de doblaje (unísono, 8.ª o 15.ª en el mismo ritmo, ≥ 2 compases) y de enmascaramiento ya se nombran en la tabla «Piano socio». ⏳ Los cruces de voces |
| Tensión medida frente al plan: el compositor subió una vez el plan para que cuadrara (R1 del Rondó) | ⏳ regla: el plan de tensión se fija en F2 y no se toca para aprobar |

### Crítica, escucha y evaluación

| Elemento | Estado |
|---|---|
| El crítico prioriza lo global en las 3 mejoras | ✅ |
| Escucha A/B dirigida de temas sueltos (palanca 5), 5 minutos por sesión | ⏳ |
| Repetir el estudio de memorabilidad con el recuerdo del usuario (30–40 temas valorados) | ⏳ |
| Calibrar el crítico con el usuario: ¿ordena las obras igual? (hoy el crítico da 3,6 a la Humoresque y al Rondó, y el usuario los separa claramente) | ⏳ añadir una dimensión de «brillo y energía» o revisar los pesos |
| Kit a ciegas periódico: nuestras obras frente a obras reales del mismo carácter | ⏳ cuando haya 3 obras nuevas |
| **Juez comparativo a ciegas por pares** (compuerta de revisión: una versión nueva solo entra si el juez la prefiere a la anterior) | ✅ Calibrado (`docs/calibracion-discriminacion/resultados.md`): sirve como **detector de lesiones** y como compuerta de revisiones con diff acotado (§6); no sirve como juez de calidad entre obras distintas. ⏳ Aplicar la «comprobación de lesión» a nuestras obras (Rondó, Csárdás). ⏳ Repetir la condición «lector» con una `gramatica.md` sin citas de las obras del banco y pares sin alma nuevos |
| **Crítico en modo particella**: juzga solo lo global antes de la textura | ⏳ tras el juez |

### Sonido e interpretación

| Elemento | Estado |
|---|---|
| Salamander, Sonatina, intérprete, sala real, mezcla por pistas, sfizz y Sonatina 4.0 SFZ, vibrato por CC21 y portamento | ✅ |
| Violín algo oscuro: realce de +2 dB hacia 3 kHz o violín 1 | ⏳ probar y pedir A/B |
| Valle de volumen en el legato (2,5–7 dB) | ✅ violín: CC7 por nota ligada, mediana 6,2 → 3,0 dB (`interpretacion-y-sonido.md` §10.3); el violonchelo no lo tiene |
| El portamento desafina la nota que se apaga (pitch bend por canal): una voz por canal | ✅ dos voces sfizz alternas (`sfz.partir_portamentos`) |
| El piano entra unos 12 ms tarde (silencio inicial del Salamander): compensar | ✅ −13 ms en la mezcla: queda en ±2 ms |
| Salamander en SFZ con muestras de release (707 MB, CC BY 3.0) | ⏳ pedir permiso de descarga |
| Capas de dinámica reales para la cuerda (Iowa MIS) | ⏳ proyecto aparte |
| Agógica por carácter: rubato rapsódico (lassú), accelerando por oleadas (friss), stretta | ✅ perfiles por sección, jerarquía de fronteras, vals y techo de stretta (+15 %) (§10); ⏳ oleadas del friss y la escucha de los pares antes/después |

### Infraestructura y cierre

| Elemento | Estado |
|---|---|
| PR de la rama `h9` a `main` | ⏳ preguntar al usuario |
| Actualizar el resumen visual (artifact) con las obras nuevas y el sonido | ⏳ |
| Verificar la transcripción de la Sicilienne (H7) | ⏳ |

## Estado al 16-12-2026, noche (séptima revisión: medir sin juez)

- **G1 sin cuota hasta el 22-12.** Juez G2 (Gemini 3.8 Flash por la API de AI Studio, nivel gratuito), en validación
  con el anclaje maestro–menor; inventa atribuciones en todas las respuestas (no hay modo estricto).
- **Estudios del día** (sin jueces): `repeticion-frente-a-maestros.md`, `que-predice-g1.md`, `perfil-fuera-de-banda.md`,
  `disminucion-y-economia.md`. Lo que nos separa de los maestros, siempre hacia el mismo lado: el regreso (cambiamos lo de
  debajo y no la melodía), la **economía de figuras** (estrenamos célula en cada compás y copiamos frases enteras; el maestro
  al revés), la **melodía lenta larga y por grados sin disminución** (16 de 17 obras; 3 de 60 maestros), las cadencias
  demasiado variadas y los roces largos en el violín lento. G1 reprocha sobre todo el **acompañamiento de fórmula**.
- **Experimentos:** m30 (regreso transformado; gana en el violín), m31 (melodía recompuesta + piano quieto) y m31b (melodía
  de m31 con el piano de m29), por juzgar; m32 (disminución en los lentos, economía en el vals), en composición.
- **Reglas en revisión** (no se tocan hasta el examen): `rep.regreso-literal`, `bajo.regreso`, P5, `mel.grados`,
  `mel.olas`, `mel.motivo` (umbral 40 % frente al P10 de 79 %), `sup.suelos-rapido`, `cad.formula`, umbral de
  `[repetición rearmonizada]` en lo rápido.

## Estado al 16-12-2026 (tras el examen con G1 y m24–m29)

- **La escala que cuenta es la de G1** (Gemini, prompt neutro) frente a las obras reales del examen; Opus aislado con
  ejemplos es el segundo juez frente a los maestros. J2 y el crítico Claude comparten nuestro gusto. La meta es acortar
  la distancia a los maestros, no ganarles.
- **Método actual:** 2.4 + crítico G1 en F9 (`proc.critica`, dos rondas frente a obras del corpus fuera del examen) +
  repetición con otra textura (`rep.inmediata`) + técnicas de concepción P1–P5 (`references/concepcion.md`).
- **Curva en los lentos:** de −3,1 (m24) a −1,4 y −1,1 (m29, desde cero), al nivel de la versión pulida a mano (m27).
- **En curso:** m30, el regreso con la melodía transformada (lo único que G1 sigue castigando).
- **Siguiente:** m29 en los otros cuatro encargos con el kit normalizado (nueva línea base); fricciones del analizador;
  un juez de otra familia que confirme P1–P5. Revisión: `docs/investigacion/vision-de-conjunto.md`, sexta.

## Estado al 15-12-2026, noche (tras el Vals y el método 2.2)

- **Obras con el método nuevo.** Scherzo del reloj v2 (pierde con el Rondó) → v3 (pierde 1–3) → **Vals del último
  baile** (método 2.1): empata con el Rondó en J2 y en el evaluador; crítico 3,5 frente a 3,6.
- **Escucha del usuario**, por su cuenta y sin cuestionario: «vas por el buen camino… veo una mejora» respecto al Rondó
  y la Csárdás. Es la primera vez que una obra medida solo con evaluadores independientes se confirma después al oído.
- **Cuarta visión de conjunto:** la forma ya está en banda; el cuello de botella pasa al **tema** y a la **gramática
  local**.
- ✅ **Método 2.2:**
  - ancla del tema frente a temas reales, con control positivo: Rondó 4/4, Tarantela 2/4, H0 0/2;
  - escala de cada regla (`references/escalas.md`);
  - clímax con carácter.
- ✅ **Avisos de gramática local** (`analisis_gramatica.py`): salto de manual, piano cambiante, cadencia de fórmula,
  sin apoyaturas, y diatonismo o cromatismo fuera de banda.
- ✅ **Vals v3 y v4**:
  - v3: el tema pasa el ancla y no hay ningún salto de manual;
  - v4: tres materiales, y todos vuelven; el trío lleva su propio ritmo;
  - **la v4 gana al Rondó 2–0 con J2 y a Brahms op. 39/15**; el crítico le da 3,6.
- ✅ **Avisos de forma**: `[forma de catálogo]` (se cuentan los materiales que no vuelven, no las secciones) y `[un solo ritmo]`.
- ✅ **Interpretación que sigue la forma**:
  - respiraciones por niveles;
  - un perfil por carácter;
  - arreglados la latencia del piano, el valle del legato y el portamento.
- ✅ **Panel de jueces validado con el banco FLIP/STAY** (`docs/investigacion/panel-jueces.md`):
  - J2 decide;
  - el audio (Antigravity) desempata en forma, regresos y clímax;
  - el evaluador no vota en el clímax, los regresos ni el bajo;
  - Codex queda descartado;
  - Audiobox solo sirve como alarma.
- **Siguiente**, según la quinta visión de conjunto:
  1. una obra de **otro carácter** (lento cantabile) como prueba de generalidad;
  2. J2 en el banco con más obras (en curso);
  3. el ritmo dentro del tema;
  4. la obra mayor.

## Orden propuesto (revisado el 15-12-2026, tras el evaluador de banda y el método 2)

El usuario sale del bucle de revisión (14-12-2026): todo se valida con evaluadores independientes; su
escucha de la obra terminada es el veredicto de gusto, no una compuerta. La investigación de estos dos
días está resumida en `docs/investigacion/vision-de-conjunto.md` (tres revisiones).

Hecho:
- ✅ **Avisos de la obra redonda**: economía, piano socio y tempo; recalibrados con el corpus corregido.
- ✅ **El discriminador de superficie y el evaluador de banda.** El maestro está entre el LLM y el compositor
  menor. `evaluador.py`: 20/20 frente al LLM; frente al menor decide el juez J2 (71 %).
- ✅ **El bajo como línea**, la capa decisiva: avisos de banda (`analisis_bajo.py`) y plan `[secciones.bajo]`.
- ✅ **Corpus corregido** (repeticiones, *da capo*, tempo) y corpus pedagógico de 51 piezas.
- ✅ **Método 2 en la skill**: dúo primero, repetición en bloque, la melodía del maestro, elegir entre
  versiones; crítico con autenticidad y ejemplos de los dos lados (`docs/investigacion/integracion-metodo-2.md`).

Lo siguiente, en este orden:
1. **La primera obra con el método 2**, en modo autónomo. Se mide sin el usuario:
   - con `evaluador.py` y los avisos;
   - con el juez J2 frente a una obra real del mismo carácter y frente al Rondó, en los dos órdenes;
   - con el crítico.
   Objetivo: dentro de la banda en todas las familias, y J2 sin preferir a la obra anterior.
2. **Lo que falle en esa obra, al método**, no a la obra: corregir la skill y repetir.
3. **Huecos del evaluador**: ritmo y metro, el carácter y la forma global, la cima ganada, y la complementariedad
   entre capas (L4 le sube la nota).
4. **Interpretación por frases** (`interpretar.py`): arco de dinámica y tempo por frase.
5. **Cámara romántica de cuerda y piano** en el corpus (OpenScore CC0), para calibrar lo nuestro.
6. **Obra mayor** cuando dos obras seguidas queden dentro de la banda y J2 las iguale a las reales.

## Orden anterior (revisado el 14-12-2026, tras los estudios de la obra completa)

Hecho antes:
- ✅ **Csárdás** con el método global (v1 escuchada: por debajo del Rondó).
- ✅ **Avisos globales baratos**: cima reservada, fórmulas y línea larga (`analisis_global.py`).
- ✅ **Tratado de la obra completa** y referencias corregidas (`obra-completa.md`).

Lo siguiente, en este orden:
1. **Los avisos de la obra redonda**: `[regreso literal]`, `[ideas por minuto]`, `[reexposición
   nueva]` y `[tempo]`. Cuestan un día, se calibran con el corpus y fijan la lección mayor. Pasarlos
   a las 4 obras de H9 como prueba.
2. ✅ **Calibración del juez a ciegas** (`docs/calibracion-discriminacion/resultados.md`). Detecta
   lesiones; no ve la calidad (sin alma 0/24). La compuerta de revisión, con sus umbrales, está en §6.
   Para lo que separa a un maestro de un pastiche, lo único que mide es el kit a ciegas del usuario.
3. **Decidir los cambios de `SKILL.md` y del crítico** con esos resultados:
   - el flujo propuesto (síntesis §3);
   - la rúbrica, que hoy penaliza el regreso literal;
   - «Clímax único».
4. **Una obra brillante con el flujo nuevo**, sobre un modelo real y con su mapa de repetición:
   - un tempo base y un solo escalón;
   - un regreso literal de ≥ 8 c.;
   - ≤ 2 ideas por minuto;
   - una coda sin novedades.

   Kit a ciegas frente al Rondó y frente a la obra real. Es la prueba de la hipótesis «más
   repetición literal gusta más a este oyente».
5. **Revisar la Csárdás o el Rondó con la compuerta de revisión** (cortar y vaciar la coda), si la
   obra nueva confirma la hipótesis.
6. **`autosimilitud.py`** y el crítico en modo particella.
7. **Pulido de sonido**: violín, latencia del piano y legato, con A/B corto al usuario.
8. **Obra mayor**: sonata en 3 movimientos, cuando dos obras seguidas superen 3,6.

Cada palanca termina con una validación medida, como en H9:
- contra el corpus;
- con una prueba sembrada;
- y, cuando toque, con la escucha a ciegas.
