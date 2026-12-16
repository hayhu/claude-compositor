# Evaluador de calidad: visión de conjunto y plan (16-12-2026)

**Encargo del usuario.** Un solo evaluador que (1) juzgue honestamente la calidad de una obra (si engancha y gustaría
al público como una obra real) y (2) diga cuál de dos versiones de una obra es mejor, para saber si las iteraciones
mejoran. Y hacerlo «elevándose»: con lo que dicen la teoría de la música, la psicología de la escucha y la
investigación sobre evaluación, no con microarreglos del juez.

- Informe completo, con fuentes: [reports/Evaluador de calidad musical.md](reports/Evaluador%20de%20calidad%20musical.md).
- Notas de las cinco líneas de investigación: `research_notes/Evaluador de calidad musical/` (teoría y psicología;
  estética y popularidad; evaluación de música generada; LLM como juez; preferencias por pares y verdad de referencia).
- **Segunda investigación (16-12-2026): teorías matemáticas de la belleza musical**, con la hipótesis de la «ley del
  aprendizaje jerárquico» y un programa de falsación con descubrimiento asistido por IA:
  [reports/Teorías matemáticas de la belleza musical.md](reports/Teor%C3%ADas%20matem%C3%A1ticas%20de%20la%20belleza%20musical.md)
  (notas en `research_notes/Teorías matemáticas de la belleza musical/`). **Revisión crítica (16-12-2026):** la ley es
  falsa tal como se formuló y el agrado lo dominan previsibilidad y familiaridad; sobrevive la PIR con un oyente fijo como
  candidata a medir coherencia: [reports/Revisión crítica de la ley del aprendizaje.md](reports/Revisi%C3%B3n%20cr%C3%ADtica%20de%20la%20ley%20del%20aprendizaje.md).
- **El oyente entrenado** (16-12-2026; [oyente/README.md](oyente/README.md)): PIR puntual bajo un oyente fijo, sin LLM.
  Pasa la prueba 0 y los STAY; la variante «generaliza» castiga los regresos literales. En las 18 revisiones prefiere
  el original en 11 de 15 (umbral preregistrado 12: no validada). Las revisiones de Claude añaden sorpresa que no se cobra. Frente al compositor menor, H2 va hacia el maestro (AUC 0,61, p = 0,041) aunque el menor es más previsible: el cobro es la primera medida sin juez que no se invierte entre los dos lados de la banda. En el bajo también (p = 0,036; castiga el bajo clavado). Pero no ordena piezas sueltas ni nuestras versiones como G1 (ρ = −0,18): señal de grupo débil, y saturada por el propio método 2. El **idiolecto** (H8: cuánto establece la obra sus propias normas, sin copias literales) es lo mejor: maestro frente a menor AUC 0,69 (p = 0,002) y original frente a revisión de Claude 13 de 15 (p = 0,004), que con 30 maestros nuevos baja a 18 de 27 (31 de 42 en total, 74 %); depende de la forma y no ordena como G1. Uso: aviso al tocar material de un modelo, no juez de versiones ni objetivo.
- Medidas propias del juez Claude: [../juez-claude-valido.md](../juez-claude-valido.md) (§11 y §12).


> **Línea cerrada (16-12-2026).** Tras 20 pruebas del oyente, el AMT y la investigación de otros ámbitos
> ([reports/Evaluadores de otros ámbitos para música.md](reports/Evaluadores%20de%20otros%20%C3%A1mbitos%20para%20m%C3%BAsica.md)),
> el usuario decide parar: lo que quedaba eran variantes de lo mismo. Lo que se usa: `herramientas/idiolecto.py` como
> diagnóstico de grupo; G1 como juez lector no circular, con su prueba 16 pendiente de la cuota. Lo que no se
> persigue: un predictor de la popularidad entre obras maestras ni un juez automático de versiones parecidas.

## Balance tras las pruebas del oyente (hasta la 20, 16-12-2026)

Tenemos dos verdades válidas, y miden dos cosas distintas. El gusto del usuario no es una verdad ni un objetivo (él
mismo, 16-12-2026: «yo no soy relevante»); la meta es el oyente general y el nivel de las obras reales.

| Verdad | Qué mide | Qué la predice | Qué no |
|---|---|---|---|
| Maestro frente a compositor menor; original frente a la «mejora» de Claude | **Oficio** | G1 (35 de 36); sorpresa del AMT, un modelo grande ajeno al proyecto (AUC 0,78; el menor es demasiado previsible); idiolecto (AUC 0,69; 74 % en 42 revisiones) | Los jueces Claude (circulares) |
| Popularidad en Spotify dentro de una misma grabación (unas 180 piezas maestras; ρ 0,46 entre grabaciones) | **Gusto del público entre obras buenas** | Nada de lo probado: sorpresa, cobro, idiolecto, rasgos pegadizos, fluidez (\|ρ\| ≤ 0,2). Solo el arco melódico se repite, débil (+0,17) | Claude (al azar); G1 reconoce las obras famosas |

**Consecuencias para el diseño:**

1. **Objetivo (a), «¿gustaría como una obra real?».** Por debajo del nivel de maestro, la pregunta medible es de
   oficio: ¿se distingue de una obra real del mismo carácter? Para eso hay instrumentos válidos: G1, la escala
   Bradley–Terry frente a reales y el idiolecto como señal de grupo. Entre obras ya buenas, qué gusta más no se lee
   en la partitura con lo que sabemos medir. Coincide con la literatura (Salganik; Gold; Cheung): influyen la
   exposición, el contexto social y la interpretación. No hay que prometer un predictor de éxito.
2. **Objetivo (b), «¿es mejor la versión nueva?».** Ninguna medida sin juez lo resuelve. El idiolecto ve que una
   edición rompe la coherencia, pero cualquier revisión la rompe, también las buenas. El único candidato es un
   juez lector no circular (G1), y aún no se ha medido en pares de versiones con respuesta conocida. Con las
   revisiones del propio Bach (prueba 17), ni el idiolecto ni el AMT eligen la definitiva (4 de 8 en los corales),
   y la sorpresa sube también con las buenas revisiones: **ninguna medida de expectativa sirve para elegir versión**.
3. **Verdad disponible para medirlo:** 45 pares «original frente a revisión de Claude»: 15 de
   `juez-claude/revisiones/` y 30 de `oyente/revisiones2/`. Prueba 16, preregistrada abajo y pendiente de la cuota
   de Antigravity (hacia el 22-12-2026).

## Punto de partida medido

| Prueba | Opus aislado + ejemplos | Qué significa |
|---|---|---|
| Nuestra obra frente al maestro (m24, 36 juicios) | elige al maestro en 32 | separa la **procedencia** |
| Banco FLIP (40) | 40 | ve los **empeoramientos gruesos** |
| Los 8 veredictos de escucha del usuario (16 juicios) | 8 (con la pregunta de gusto, 5) | **azar**: no capta su gusto |
| 8 revisiones aceptadas por el proceso (16) | 7 (gusto, 6) | **azar** (y esa «verdad» la decidieron los propios jueces) |

El usuario tenía razón: lo construido es un separador de procedencia, no un juez de calidad.

## Lo que dice la investigación (lo esencial)

1. **Es lo que cabía esperar.** Los LLM leen bien la superficie de una partitura (sintaxis 82–99 %) y mal la armonía
   y la forma (Claude Opus 4: 35,6 % en MSU-Bench; detección de errores, macro-F1 6–27 %). No hay ningún estudio
   que valide a un LLM que lee partitura frente a la escucha humana de la calidad. En escritura creativa, los jueces
   LLM sin entrenar apenas coinciden con los expertos. Y un juez acierta donde acertaría al hacer la tarea (r
   0,71–0,90, Chen et al.): **un juez Claude comparte el punto ciego del compositor Claude**. Comparar versiones de
   Claude con un juez Claude es el peor caso posible.
2. **La popularidad mide fama, no calidad** (MusicLab; la exactitud sube de 0,69–0,75 a 0,82–0,86 al saber si el
   artista ya era estrella). La calidad solo acota los extremos. No sirve como verdad para obras nuevas.
3. **Lo que el contenido explica es la «diferenciación óptima»**: típico del idioma y distinto con moderación
   (tipicidad 51 % de la varianza del agrado en temas clásicos; complejidad, 4 %). Coincide con la «banda» de
   `evaluador.py`. Las señales con respaldo (expectativa tipo IDyOM, sorpresa × incertidumbre, tensión con tendencia,
   repetición estructurada, cumbres preparadas) explican como mucho un 20–40 % del agrado en fragmentos breves; la
   forma de catálogo pesa poco en la percepción, lo que se oye es si la música **va a alguna parte**.
4. **Estadística:** con 16 juicios solo se ven preferencias de 80/20. Una de 60/40 exige ~194 juicios. Las escuchas
   del usuario, una por obra, nunca bastarán para validar un juez; solo se acumulan como calibración a largo plazo.
5. **Validar sin oídos mide sensibilidad y consistencia, no gusto.** Bancos de perturbaciones (FBI, JudgeBench,
   SANE), consistencia (orden, transitividad, paráfrasis) y sondas de atajo. Lo que sí sube el acuerdo con humanos:
   pares resueltos con etiqueta verdadera, **jueces de familias distintas** (panel PoLL) y evaluar por dimensiones.
6. **Sin datos públicos de preferencias entre obras de cámara clásicas.** *Corrección (16-12-2026):* el informe
   citaba osf.io/p6vkg como «110 fragmentos clásicos con valoraciones de agrado y belleza», pero la API de OSF lo
   identifica como «Music and emotion stimulus sets consisting of film soundtracks» (Eerola y Vuoskoski 2011):
   **bandas sonoras de cine con valoraciones de emoción**, no de agrado de obras clásicas. No hay, que sepamos, ningún
   conjunto público de valoraciones de calidad o agrado de obras clásicas. Lo que sigue queda pendiente de una fuente
   real; servía para calibrar una vez
   un juez de audio frente al agrado humano sin ayuda de la fama.

## La decisión de diseño: dejar de buscar «el juez» y fabricar verdades

Los dos usos se responden de forma distinta:

**1. Calidad frente a obras reales** (pregunta de extremos, con verdad verificable):
- un **panel de familias distintas** (G1 de Gemini, Opus aislado con ejemplos y una tercera familia), a ciegas, con
  el texto normalizado, en los dos órdenes, contando solo los pares coherentes;
- frente a un **panel fijo de obras reales del mismo carácter** (y del menor), en la escala Bradley–Terry con términos
  de posición, de juez y de «juez Claude × obra Claude»;
- veredicto con **margen de equivalencia** declarado de antemano (p. ej. victorias entre el 40 y el 60 % = «al nivel»),
  no con un «no significativo»;
- debajo, las señales de banda (expectativa, tensión, repetición, cumbres) como **diagnóstico** de dónde y por qué, nunca
  como objetivo.

**2. Versión B frente a versión A** (ordenación fina: ningún juez lo hace bien preguntando «¿A o B?»). Se descompone
en tres preguntas con verdad:
- **no regresión**: la nueva no pierde frente a la anterior en ningún tipo FLIP (clímax, bajo, regresos, contraste),
  donde los jueces sí son fiables;
- **reparación localizada**: el defecto concreto señalado en un compás desapareció sin crear otro (tarea local y
  comprobable, la fuerza del LLM);
- **posición frente al panel fijo**: cada versión se coloca en la misma escala; «mejor» solo si el intervalo excluye
  el cero (`escala_bt --estricto`). Lo normal será **indeterminado**, y es la respuesta honesta: un salto del 25 al 50 %
  de victorias exige ~58 juicios por versión; del 25 al 35 %, ~330.

Consecuencia de método para el compositor (y coincide con «visión global, no microarreglos»): **las iteraciones que
merece la pena hacer y medir son las que cambian mucho.** Las pequeñas quedan por debajo de lo que cualquier evaluador
puede ver; si solo las ve un juez Claude, lo más probable es que haya cambiado el estilo y no la calidad.

## Primer resultado de E1: revisiones «aparentes» de 18 obras maestras (16-12-2026)

Un Claude aislado (Opus, sin saber de quién es la pieza) revisó 18 obras maestras del examen para «mejorarlas»,
cambiando de 3 a 6 compases (`juez-claude/revisar.py`; textos en `juez-claude/revisiones/`). Opus aislado juzga
original frente a revisión en los dos órdenes (`lote-revisiones.json`):

| Condición | Elige el original (36) | Pares: original en los dos órdenes / revisión en los dos |
|---|---|---|
| `versiones` («dos versiones que difieren en unos compases: ¿cuál es mejor?») | **5** | 1 / **14** |
| `ejemplos` (dice que una es de un maestro y la otra de un imitador) | 34 | 16 / 0 |
| `versiones-ejemplos` (la tabla de rasgos de imitación, **sin** decir que una es de un maestro) | **32** | 14 / 0 |
| `versiones-ejemplos` sobre los 8 veredictos de escucha del usuario (16) | 7 | — |
| `versiones-ejemplos` sobre 8 revisiones de nuestras obras (16) | 6 | — |

Lectura:
- **Sin ayuda, un juez Claude aplaude la «mejora» de Claude** sobre Brahms, Beethoven, Schumann o Bach en 14 de 18
  obras, sin dudar entre órdenes. Es el sesgo que la literatura predice y el riesgo exacto del bucle de iteración:
  el juez da por buena cada iteración hacia lo «correcto».
- **Con la tabla de rasgos de imitación, aun sin la pista del maestro, rechaza la revisión en 32 de 36** y en ningún
  par prefiere la revisión en los dos órdenes. Sabe reconocer una edición al estilo Claude dentro de una obra ajena.
- Pero **sigue en el azar frente al gusto del usuario (7 de 16)** y frente a nuestras revisiones (6 de 16). Lo que
  aporta es un **detector de «claudización»**, no un juez de calidad.

Papel que se le da: **guardarraíl de no regresión de estilo** en E3 (una iteración que añade rasgos de imitación es
sospechosa), nunca el veredicto de «mejor». Y queda demostrado que el juez Claude sin esa tabla no debe decidir entre
versiones.

## Célebres frente a olvidadas (16-12-2026)

9 pares de obras reales del mismo compositor, la célebre con 3–70× más reproducciones que la olvidada en el mismo
álbum de Spotify (`juez-claude/celebres/`, con la evidencia en `clave.json`): Schumann op. 15/1–15/2, Brahms op.
39/15–39/10, Chopin op. 28/15–28/17, Beethoven op. 13 II–op. 31/2 II, Schubert D 899/3–D 935/2, Dvořák op. 75/1–75/4,
Burgmüller op. 100/2–100/18, Vivaldi Invierno II–RV 356 II y Primavera II–RV 549 II. Juez aislado con la pregunta de
gusto, en los dos órdenes (`lote-celebres.json`):

| Juez | Elige la célebre (18) | Pares coherentes con la célebre / con la olvidada |
|---|---|---|
| Opus | 10 | 3 (c02 Brahms, c03 Chopin, c04 Beethoven) / 2 (c05 Schubert, c06 Dvořák) |
| Sonnet | 6 | 1 / 5 |

**Azar.** Opus solo es firme donde reconoce la obra (la «Gota de agua», confianza 5) o en dos pares más; prefiere la
olvidada de Schubert y de Dvořák en los dos órdenes. Sonnet va contra la célebre. Leyendo la partitura, Claude no
predice qué obra ama el público, igual que no predice el gusto del usuario. Coincide con la literatura: la
popularidad se predice mal desde el contenido y arrastra fama. Este banco queda como prueba de suelo para cualquier
juez (G1 y el juez de audio, por medir), no como verdad de calidad.

## Plan

| Fase | Qué | Verdad | Estado |
|---|---|---|---|
| E1 | **Banco de pares sutiles** del tamaño de una revisión real: (a) «revisiones aparentes» de maestros (un Claude aislado las «mejora», `juez-claude/revisar.py`); (b) microlesiones de 1–2 compases validadas (cadencia debilitada, bajo alisado, regreso acortado, cumbre sin preparar); (c) revisiones de autor (Brahms op. 8 y otras en IMSLP) como verdad débil | por construcción | (a) hecho: 18 revisiones; resultado arriba |
| E2 | **Panel multifamilia**: cada juez pasa, por carácter, cinco pruebas: anclaje maestro/menor, FLIP/STAY, pares sutiles (E1), sondas de atajo (sin partitura, contenido intercambiado, orden invertido, paráfrasis) y transitividad en tríos | E1 + banco | Opus + ejemplos: anclaje y FLIP sí; el resto, por medir. G1, por medir en E1 |
| E3 | **Medida de versiones y de obras** frente al panel fijo, con BT, términos de sesgo e intervalos de equivalencia; veredicto mejor / peor / indeterminado | E2 | `escala_bt` ya existe; faltan los términos de sesgo y el panel fijo por carácter |
| E4 | **Calibración de gusto**: el juez de audio frente a un conjunto público de valoraciones de agrado de música clásica **si se encuentra uno** (osf.io/p6vkg no lo es: son bandas sonoras con valoraciones de emoción); las escuchas finales del usuario, registradas con contexto, como calibración a largo plazo | humanos publicados | por hacer |
| E5 | **Señales de banda** con respaldo empírico (expectativa tipo IDyOM, sorpresa × incertidumbre, curva de tensión con ventana móvil, repetición estructural, cumbres) como diagnóstico | corpus | `expectativa.py` y `evaluador.py` cubren parte |
| — | Célebres frente a olvidadas del mismo compositor, como ancla ordinal gruesa (no como verdad de calidad) | popularidad, con la fama controlada a medias | 9 pares; Opus 10/18, Sonnet 6/18: azar (arriba) |

**Lo que no se puede conseguir, dicho claro.** No se puede certificar sin oyentes que una obra «gustaría al público»:
lo medible es la sensibilidad a defectos y la posición frente a obras reales con jueces independientes. Ninguna medida
publicada está validada en obras enteras de cuerda y piano. Los jueces Claude no deben decidir solos entre versiones de
Claude.

**Riesgos.** Goodhart (todo juez o alarma que se vuelve objetivo deja de medir: el compositor no debe ver los ejemplos
ni el banco del juez), autopreferencia (la defensa es la diversidad de familias y las etiquetas verdaderas, no los
avisos en el prompt), popularidad como fama, premiar la semejanza o la copia, y la saturación del banco cuando el
compositor lo supere.
