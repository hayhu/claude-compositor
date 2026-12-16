# Síntesis: el oficio de la obra completa y el flujo que lo aplica (14-12-2026)

Encargo: reunir los siete estudios de oficio del 14-12-2026 en tres cosas:
- un tratado operativo, que es
  [`references/obra-completa.md`](../../.claude/skills/compositor/references/obra-completa.md);
- las correcciones de las referencias que contradecían las medidas;
- una propuesta de flujo, compuertas y herramientas.

Este documento es la propuesta. **No toca `SKILL.md` ni el agente crítico**: eso se decide después,
con los resultados del juez comparativo (`docs/calibracion-discriminacion/`).

Estudios de partida, todos en esta carpeta:
- `anatomia-obras-redondas-corpus.md`;
- `anatomia-obras-redondas-suzuki.md`;
- `oficio-forma-global.md`;
- `oficio-escucha-global.md`;
- `oficio-modelos-de-genero.md`;
- `oficio-proceso-compositores.md`;
- `oficio-estructura-maquina.md`.

## 1. El diagnóstico, en una frase

Nuestras obras son correctas frase a frase, pero:
- **estrenan material sin parar**: 2,5 ideas por minuto frente a 1,2;
- **no dejan que el tema vuelva igual**: 13 % de regresos literales frente a 71 %;
- **cambian la figura del piano cada 1,8 compases**, frente a 2,9;
- **llenan el tramo final de novedades**: el 33 % de compases nuevos en el 60–80 % de la obra,
  frente al 11 %, y codas con tempos y tonalidades nuevos.

El flujo actual favorece todo eso:
- tres reglas de las referencias pedían lo contrario de lo que hacen las obras reales: «nunca
  literal», «literal < 20 %» y el anticliché «A′ = A»;
- el orden de las fases pone el cifrado antes del tema;
- la particella llega tarde y se revisa con una sola pasada.

## 2. La duración de la coda, medida

Los estudios se contradecían. `oficio-forma-global.md` T32 decía que nuestras codas son «a menudo el
3–5 %», y `anatomia-obras-redondas-suzuki.md` medía el 14–25 % «tras el último regreso». Lo he medido
en las 9 obras con eventos:
- con los compases y los cambios de tempo de `salida/<obra>/<slug>.eventos.tsv`;
- con dos definiciones: todo lo que sigue al último regreso del tema, y la sección del plan llamada
  «coda».

La tabla completa está en `obra-completa.md` §10.

| | Tras el último regreso (c. / tiempo) | Sección «coda» (c. / tiempo) |
|---|---|---|
| Mediana de nuestras 9 obras | 16 % / 17 % | 16 % / 16 % |
| Rango | 9–25 % / 10–26 % | 8–19 % / 6–21 % |
| Corpus (13 obras) | 16 % (9–27) | — |

**Conclusión.** El 3–5 % no se cumple en ninguna obra. La longitud es la de las obras reales. El
defecto es el contenido:
- **Tarantela**: Adagio, stretta Più presto y martillos, con tres tempos en el 20 % final;
- **Rondó**: cadenza, Fa mayor, B transportado y stretta, con una tonalidad y dos tempos nuevos en
  el 26 % final;
- **Csárdás**: Vivace con stringendo.

La regla nueva no pide alargar la coda. Pide **vaciarla de novedades**. Hace falta corregir la frase
de T32 en ese estudio; no la he tocado porque es investigación guardada, y queda anotada aquí.

## 3. El flujo: actual frente a propuesto

Se conserva la numeración F0–F11 para no romper los artefactos. Lo que cambia es el contenido y el
orden. La base es la propuesta E0–E11 de `oficio-proceso-compositores.md` §12, ajustada con los
demás estudios.

| Fase actual | Fase propuesta | Qué se quita | Qué se añade | Qué se reordena |
|---|---|---|---|---|
| F0 Encargo | F0 Encargo y género | — | Elegir la plantilla de género (`obra-completa.md` §13), con su tempo, sus compases y su coda | — |
| F1 Investigación | **F1 Modelo y andamio** | Los «3 rasgos técnicos» como único producto | Una obra real del mismo género, obligatoria: `esqueleto.py` (proporciones, plan tonal, clímax, coda) y `anatomia.py` (**mapa de repetición**: clase de cada compás) | — |
| F2 Concepto y arco | **F2 Anlage** (concepto, forma y plan tonal) | «Clímax único»; las tres fases separadas | Idea germinal con prueba de fecundidad (≥ 3 ideas derivadas); **tabla de ideas** (≤ 2/min, ≥ 40 s cada una); mapa `material`, `de`, `cambia` por sección; regiones y % de tónica (≥ 50 %); longitudes de los regresos que menguan; clímax con el tema y ≥ 15 s de subida; mapa de tempo (≤ 6 marcas, una zona contrastante y un escalón) | F2 y F3 se funden, con el plan tonal de F4 |
| F3 Plan formal | (dentro de F2) | — | Laxitud por sección; una sola cesura media; retransición proporcional | — |
| F4 Plan armónico | **F3 Temas con su bajo** | El cifrado compás a compás **antes** del tema | El tema se escribe con su bajo, cuadrado (4 + 4 u 8 + 8), ≤ 9 clases de altura, ≤ 22 semitonos; y un **tráiler** de 16–24 compases (tema, repetición y arranque de la transición) para juzgarlo en contexto | El antiguo F5 sube aquí; el cifrado detallado baja a F6 |
| F5 Material temático | **F4 Particella v1** | — | Toda la obra, coda incluida, de un tirón: melodía y bajo, con el mapa de repetición ya aplicado (los regresos se **copian** y se cambia una capa) | La particella pasa de F6 a F4: es el centro de la obra |
| F6 Textura | **F5 Revisión global** (nueva) | La revisión con una sola pasada | Pasadas v2 (proporción, costuras, Koch) y v3 (clímax y final); lectura en frío; **prueba de Brahms**; crítico en modo particella; `anatomia.py` frente al mapa del modelo; elegir entre versiones con el juez (compuerta de revisión). Hasta 3 pasadas. Se lleva ~35 % del esfuerzo | — |
| — | **F6 Cifrado y textura** | — | Cifrado **deducido** de la particella; figura del piano sostenida (≥ 2,5 c.; lento ≥ 4) o socio ≥ 25 %; «oom-pah» ≤ 10 % | El antiguo F4 (cifrado) y el F6 (textura) se juntan aquí, después de la particella |
| F7 Escritura | F7 Escritura | — | Comprobar que la textura respeta la particella: mismos compases, mismos regresos literales | — |
| F8 Verificación | F8 Verificación | — | Avisos nuevos: `[regreso literal]`, `[ideas por minuto]`, `[reexposición nueva]`, `[tempo]` | — |
| F9 Crítica | F9 Crítica de pulido + compuerta de revisión | La versión nueva aceptada solo porque la nota sube | 1–2 rondas; **cada versión nueva pasa por el juez a ciegas frente a la anterior**; lista protegida (lo que gustó no se toca) | Las 3 mejoras del crítico, primero en lo global |
| F10 Entrega | F10 Entrega | — | — | — |
| F11 Aprendizaje | F11 Revisión tras la escucha y aprendizaje | — | Si el usuario oye un problema de forma: una revisión de uno de los cinco tipos (cortar, rehacer el final, soldar, restaurar el carácter, cambiar la proporción), juez a ciegas y otra escucha | — |

**El cambio de fondo:**
- la forma y la repetición se deciden en F1–F2, prestadas de una obra real;
- la melodía y el bajo nacen juntos en F3–F4;
- la obra se juzga entera, en la particella, antes de gastar tiempo en la textura (F5);
- las revisiones se aceptan por comparación a ciegas, no por la nota absoluta del crítico.

## 4. Compuertas nuevas y su medida

| Compuerta | Fase | Medida | Umbral |
|---|---|---|---|
| **Mapa de repetición prestado** | F1–F2 | El plan lleva `material`, `de` y `cambia` en cada sección, tomados de una obra real con `anatomia.py`. Tras F4, `anatomia.py` sobre la particella | Literal 25–50 %, variado ≤ 40 %; ≥ 1 regreso literal de ≥ 8 c. en el instrumento original y la tónica; clases a ≤ 15 puntos de las del modelo |
| **Economía** | F2 y F5 | Tabla de ideas del plan; recuento en la particella | ≤ 2,0 ideas nuevas por minuto; ≥ 40 s por idea; ≤ 2 secciones por minuto |
| **Tema** | F3 | Plan y bocetos | Exposición 4 + 4 u 8 + 8, dicha dos veces antes del contraste; ≤ 9 clases de altura; ≤ 22 semitonos |
| **Prueba de Brahms** | F5 | Solo la particella (melodía y bajo, en MIDI y en texto). El crítico en modo particella responde tres preguntas: ¿se oyen la forma, el tema que vuelve y el clímax? ¿el tramo del 60–80 % es ya oído? ¿la coda sale de la obra? | Las tres, «sí»; compases nuevos en el 60–80 % ≤ 20 %; coda del 10–20 %, sin tonalidad ni tempo nuevos; ≤ 6 marcas de metrónomo. Si falla, otra pasada (máximo 3) |
| **Compuerta de revisión** | F5, F9 y F11 | La versión nueva y la anterior, anónimas y en los dos órdenes, ante el juez comparativo a ciegas, con la lista protegida | **Umbrales pendientes de `docs/calibracion-discriminacion/`** (ver abajo) |

**El hueco de la compuerta de revisión.** Se rellena cuando termine la calibración del juez:

| Parámetro | Valor |
|---|---|
| El juez discrimina: aciertos con pares de calibración (obra real frente a versión «sin alma», SA1–SA3) | ⟨por fijar⟩ |
| Número de juicios por par (órdenes A/B y B/A, repeticiones) | ⟨por fijar⟩ |
| Proporción de preferencias para aceptar la versión nueva | ⟨por fijar⟩ |
| Qué hacer con el empate o con preferencias que dependen del orden | ⟨por fijar⟩; mientras tanto, se queda la versión anterior |
| Si el juez no llega al mínimo de discriminación | La compuerta no se usa; manda la escucha del usuario |

## 5. Herramientas nuevas, por prioridad

| Pri. | Herramienta | Qué cura | Coste | Cómo se valida |
|---|---|---|---|---|
| 1 | **`[regreso literal]`** en el analizador. Reutiliza la clase de compás de `docs/investigacion/anatomia-corpus/anatomia.py` | La distancia mayor: 11 % de compases literales frente a 35 % | ~150 líneas, medio día | No salta en ninguna de las 13 obras del corpus; salta en las 4 de H9; prueba sembrada |
| 2 | **`[ideas por minuto]`** (> 2,0, solo si también falla `[regreso literal]`) | Material estrenado sin parar | ~60 líneas, sobre lo mismo | Igual; el corpus de Mendelssohn (9 % literal) no debe saltar si el motor cubre ≥ 75 % |
| 3 | **`[reexposición nueva]`** (> 25 % de compases nuevos en el 60–80 %) | Tramo final lleno de novedades (33 % frente a 11 %) | ~40 líneas | Igual |
| 4 | **`[tempo]`** y la coda en `validar_plan.py` y el analizador: zonas, marcas, techo ♩ ≈ 144, cambios de tempo y de tonalidad tras el 80 %, compresión de los regresos y % de tónica | Csárdás con 43 marcas; codas con tonalidades y tempos nuevos; regresos que no menguan | ~120 líneas, medio día | Las 9 obras nuestras (tabla del §2) y las del corpus con tempo |
| 5 | **Crítico en modo particella**: instrucciones para juzgar solo lo global (forma, tema que vuelve, economía, clímax, coda) con la particella en texto y en MIDI | Problemas de forma que hoy se descubren con la obra ya escrita | Una página de instrucciones y la calibración con dos particellas existentes (Rondó) | El crítico debe señalar en la particella del Rondó los defectos que luego vio en la obra |
| 6 | **Juez comparativo a ciegas por pares**: dos versiones anónimas, en los dos órdenes, contra la lista protegida; responde cuál «suena más a obra real» y por qué | Revisiones que pulen sin mejorar; la nota absoluta del crítico, que no ordena como el usuario | Un agente y un script de anonimato y orden; calibración en curso en `docs/calibracion-discriminacion/` | Los umbrales del §4 |
| 7 | **`autosimilitud.py`** (`oficio-estructura-maquina.md` §6): matriz por compás con melodía, ritmo, armonía, bajo y textura; bandas literal, variado y nuevo; novedad de Foote; forma inferida frente a la planificada; subcomando `modelo` | Comprueba el mapa de repetición frente al modelo y la «banda media»: el desarrollo que ni calca ni estrena | 400–600 líneas, un día más la calibración | Hipótesis H1–H4 preregistradas en ese estudio |
| 8 | Índice de cierre de la cadencia final (6 rasgos) y piano: compases por figura y figuras que cubren el 80 % | Finales que no pesan más que las cadencias anteriores; el piano «de catálogo» | ~50 líneas cada uno | El corpus: la cadencia final con el índice máximo |

Orden recomendado: 1–4 enseguida (un día entre todas, y fijan la lección principal); 5 y 6 cuando el
juez esté calibrado; 7 después, para medir el desarrollo.

## 6. Referencias corregidas (Tarea 2)

Cada cambio es mínimo y lleva su fecha, su motivo y un enlace a `obra-completa.md`:

| Fichero | Qué cambia |
|---|---|
| `enganche.md` | §1: «repetir variando» → la melodía vuelve literal y cambia una capa. §2.2: el tema ≥ 3 veces, la cabeza ≥ 8, y un regreso literal de ≥ 8 c. §4: el clímax al 60–80 % (en lo brillante, en la coda), con el tema; la cima puede volver con él. §5: la coda del 10–20 %, sin novedades. §6: «literal < 20 %» → 25–50 % literal, ≤ 40 % variado, ≤ 2 ideas por minuto |
| `forma.md` | §4: coda del 10–20 % (antes 8–15 %), regresos que menguan y el clímax brillante en la coda. §5: el regreso es «reconocible», no «transformado». §6: «nunca literal, al menos dos procedimientos» → la melodía vuelve y cambia **una** capa. §7: la irregularidad, fuera de la primera exposición del tema. §9: la lista de comprobación, con todo lo anterior |
| `anticliches.md` | El vicio ya no es «A′ = A», sino el regreso sin ningún cambio o con todo cambiado. Nuevos: la idea nueva cada 20–25 s, la coda con novedades y la figura de piano distinta cada compás. Matizados: la célula repetida y la cima |
| `composicion-global.md` | Remite a `obra-completa.md`. §3: la cima del tema puede volver. §4: el tema, cuadrado. §5: 3–4 personajes, y el regreso repite su fila con una columna cambiada. §6: la pregunta 3 cambia y se añade una 6.ª. §7: el modelo da también su mapa de repetición |
| `caracteres.md` | El estribillo del rondó vuelve con la melodía literal y una capa nueva, y cada vuelta es más corta. El error ya no es «el estribillo literal», sino el estribillo idéntico en todas sus capas |
| `piano.md` | La figura se sostiene una frase (≥ 2,5 c.) o el piano es socio ≥ 25 % |
| `melodia-y-motivo.md` | §3: la célula en el 45–68 % de los compases es normal |
| `adn/grupo-cine.md` | Ya no cita la regla «literal < 20 %» |
| `docs/diseno-skillflow-compositor.md` | La fila «Repetición frente a novedad» de la tabla de comprobaciones |

## 7. Lo que no he tocado y hay que decidir

Lo dejo apuntado aquí porque el encargo prohíbe tocarlo, o porque es investigación o memoria:

- **`SKILL.md`**:
  - F2 dice «Clímax único»; debería decir «clímax con el tema, que puede volver».
  - F6 pide «las 5 preguntas de §6», y ahora son 6.
  - El orden F4 (cifrado) → F5 (tema) es el que la evidencia desaconseja.
  - `obra-completa.md` no aparece en la columna «Lee» de ninguna fase: debería ir en F1–F9.
- **Agente crítico y `rubrica.md`**:
  - en «Coherencia formal», el nivel 3 penaliza «algún regreso literal» y el 5 pide que «el regreso
    transforme»;
  - el crítico ya bajó a Rieding por su regreso literal (`docs/calibracion-obras-reales/`);
  - va contra las obras reales y empujaría al compositor de vuelta al defecto. Debería premiar el
    regreso reconocible con una capa nueva y castigar el regreso que no cambia nada o lo cambia
    todo.
- **`memoria/errores-frecuentes.md`**:
  - «Regreso de A copiado una octava más alto → 2 procedimientos de forma §6»: con la regla nueva,
    la 8.ª es una capa válida si es la única que cambia;
  - «Frases siempre de 4 compases → irregularidad cada 16–24»: falta «salvo en la exposición del
    tema».
- **`oficio-modelos-de-genero.md`**:
  - §3 («en las líricas, nunca vuelve igual»), §4.1 («A″ literal» como error) y §4.5 («estribillo
    literal tres veces» como error) contradicen sus propias fichas, como *Liebesleid* y *Après un
    rêve*, y el corpus;
  - es investigación guardada: conviene una nota que remita a `obra-completa.md` §4.
- **`oficio-forma-global.md` T32**: «la nuestra, a menudo, el 3–5 %» es falso (§2).

## 8. Cómo validar el flujo nuevo

1. La próxima obra, brillante y del gusto del usuario, se compone con el flujo propuesto y un modelo
   real.
2. Medidas antes de la entrega:
   - `anatomia.py`, para el literal, las ideas por minuto y el tramo del 60–80 %;
   - las compuertas del §4;
   - el crítico.
3. Kit a ciegas con el Rondó, nuestra mejor obra hasta hoy, y con una obra real del mismo género.
4. Se da por bueno si el usuario la prefiere al Rondó y no la distingue de la real.
5. Si el usuario no la prefiere, la hipótesis de que «más repetición literal gusta más a este
   oyente» queda en duda, y hay que separar el efecto de la repetición del de la textura.
