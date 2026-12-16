# El examen fijo de encargos (H2.4)

Es la **prueba de regresión del método**. Seis encargos cortos y fijos; cada versión del método los compone todos, y
J2 los juzga a ciegas frente a obras reales del mismo carácter. **Una regla nueva solo entra en el método si el
examen no empeora en ningún encargo** (§5). Es lo que separa «aprender de una obra» de «sobreajustarse a una obra»
(`docs/investigacion/revision-experta-sistema.md`, H2.4 y §5).

| Fichero | Qué hay |
|---|---|
| `encargos.toml` | Los seis encargos: tonalidad, compás, tempo, plantilla, forma y longitud fijos; el texto para el compositor y el carácter para el juez |
| `referencias.toml` | Las referencias reales de cada encargo (maestros y menores), con su estado, corte, fuente y licencia. **Es la lista que no puede repetir la bóveda** |
| `obras.toml` | Las obras del examen, una por versión del método y encargo |
| `claves/<encargo>/<ronda>.json` | Qué pieza es A y B en cada carpeta del kit; `.prompts.md`, el encargo de cada juez |
| `respuestas/<encargo>/<ronda>/` | Las respuestas de los jueces (copiadas del kit) |
| `informe.md` | La escala por encargo y la regla por versión (`examen.py informe`) |
| `herramientas/examen.py` | `estado`, `montar`, `recoger`, `informe`, `coste`, `independencia` |
| `herramientas/pruebas/test_examen.py` | Las pruebas |

Los juicios van al registro común `evaluacion/juicios.jsonl` con `pregunta = "examen"`, `nivel = "obra"`, kit
`examen/<encargo>/<ronda>` e ids `examen-<encargo>@<versión>` y `real:<id>`. Los kits (los textos que leen los
jueces) van en `tools/kit-examen/<ficha aleatoria>/pNN/o1|o2/`, fuera de git.

## 1. Los encargos

| Id | Carácter | Plantilla | Tonalidad | Compás y tempo | Compases | Forma |
|---|---|---|---|---|---|---|
| `lento-chelo` | Lento cantabile (nocturno o romanza) | violonchelo y piano | re menor | 6/8, ♩. = 50 | 40 (36–44) | A 16 – B 12 – A′ 8–12 |
| `vals` | Tempo di valse | violín y piano | la menor | 3/4, ♩ = 144 | 48 (40–48) | A 16 – B 16 en do – A′ 16 |
| `rapido-brillante` | Allegro brillante (principio de rondó) | violín y piano | la mayor | 2/4, ♩ = 132 | 48 (40–48) | estribillo 16 – copla 16 – estribillo 16 |
| `danza-compuesta` | Giga o tarantela | violín y piano | sol menor | 6/8, ♩. = 112, anacrusa | 40 (36–44) | A 16 – B 12–16 en si♭ – A′ 8–12 |
| `lento-violin` | Andante cantabile (romanza) | violín y piano | mi♭ mayor | 4/4, ♩ = 66 | 32 (32–36) | a a′ b a″ (8 × 4) |
| `neoclasico` | Gavota neoclásica (Allegretto) | violín y piano | re mayor | 4/4, ♩ = 104, anacrusa de ½ compás | 32 (32–36) | gavota 16 – musette 8–12 – gavota 8 |

Nada se sortea: el compositor recibe el campo `encargo` tal cual, con `modo = "autonomo"`, y la versión del método
que lo compone (`version_metodo` del plan). Hay dos en mayor (el catálogo tiene 9 de 13 en menor), uno de violonchelo
y cinco de violín (lo que prefiere el usuario), y el neoclásico que aprobó el usuario. **El neoclásico necesita antes
un `references/estilos/neoclasico.md`** (hoy solo existe `romantico.md`): hasta entonces, ese encargo mide también la
falta del estilo.

## 2. Cómo se usa, versión a versión

```powershell
python -m herramientas.examen estado                        # qué hay: referencias listas, anclaje, obras y juicios
python -m herramientas.examen montar anclaje                # UNA VEZ por encargo: las referencias entre sí
python -m herramientas.examen montar m24                    # ronda 1 de la versión m24 en todos los encargos
python -m herramientas.examen recoger                       # tras los jueces: respuestas → registro
python -m herramientas.examen montar m24 --pares 2          # rondas 2+: pares adaptativos
python -m herramientas.examen informe                       # escala por encargo y regla de aceptación
python -m herramientas.examen informe --laxo                # con los juicios que atribuyen un nombre falso
python -m herramientas.examen coste                         # intervalos esperados según el número de juicios
python -m herramientas.examen independencia                 # ninguna referencia en lo que lee el compositor
python -m herramientas.pruebas.test_examen
```

1. **Componer.** Con la versión nueva del método, una obra por encargo, en `examen/obras/<version>/<encargo>/` (sus
   artefactos completos, como cualquier obra), y una entrada en `obras.toml` con `version`, `encargo`, `ly` y `orden`
   (la posición de la versión en la historia del método). Las obras del examen no se revisan después de la crítica
   más que lo que la versión del método mande: se mide el método, no el pulido.
2. **Montar.** `montar <version>` escribe, por encargo:
   - el texto de `partitura_texto.py` **sin `--plan`**, con la cabecera neutra;
   - el fragmento de `compases` (tramos «1-18,42-65»), renumerado desde 1;
   - **transportado a la tonalidad del encargo**, conservando la grafía (intervalo diatónico);
   - con la **grafía igualada**: solo el primer ♩ (las nuestras escriben los rit. como cambios de ♩; las reales, no)
     y las indicaciones sin el pentagrama al que se atribuyen (cada fuente lo nombra a su manera);
   - **sin pistas de formato** (por defecto desde el 16-12-2026; `montar … --sin-normalizar` reproduce lo de antes):
     el solista se llama «Solista» en las dos y, si la fuente es de otra plantilla, va en el registro del instrumento
     del encargo (salvo que así cruce el bajo del piano); sin ningún tempo; sin indicaciones repetidas en el compás y
     con las dinámicas en cuatro grados; los pentagramas en el mismo orden. La clave lleva `normalizado = true` y
     cómo se trató cada pieza (`normalizacion`); G1 y `montar_lote.py` no vuelven a normalizar. Qué delataba a la
     nuestra y qué queda: `docs/investigacion/kit-sin-pistas.md`.
   - los **dos órdenes** de cada par, en carpetas neutras `pNN/o1|o2` bajo una ficha aleatoria;
   - la clave y el encargo de cada juez, en `claves/`, fuera de la carpeta del juez.

   La **ronda 1** enfrenta la obra a cada referencia lista y a la obra de la versión anterior (una vez cada par, en los
   dos órdenes). Las **rondas siguientes son adaptativas**: con la escala del momento, `elegir_adaptativos` escoge los
   rivales que más reducen la varianza de lo que se quiere medir (la posición frente a los maestros y la diferencia
   con la versión anterior). En la práctica, el rival de fuerza parecida y, cuando hay versión anterior, ella misma.
3. **Juzgar.** Un subagente nuevo por juicio, con el texto de `claves/<encargo>/<ronda>.prompts.md` y nada más
   (`instrucciones-J2.md`, la carpeta, el carácter del encargo). Antes, la búsqueda de `elegir-versiones.md` §4 paso 2
   sobre `tools/kit-examen/<ficha>` tiene que salir vacía.
4. **Recoger** e **informe**.

**El anclaje** (las referencias entre sí: cada maestro con cada menor y los maestros en ciclo, en los dos órdenes) se
juzga una vez y sirve a todas las versiones: fija la escala de las reales para que la posición de cada obra no
dependa solo de sus propios juicios. Si se cambia una referencia, se monta el anclaje que falte (`montar anclaje` no
repite pares ya juzgados).

## 3. Las referencias

**Reglas** (cabecera de `referencias.toml`):
- dominio público o licencia libre; las que faltan se traen con la tubería de `repertorio/corpus/` (Scheme revisado,
  una carpeta por obra, Python con `-I`). OpenScore Lieder (CC0) es la fuente más rica para lo lento con piano: la voz,
  como violonchelo o violín;
- 3–4 maestros y 1–2 menores por encargo, del mismo carácter y de longitud parecida (32–48 c., desde el comienzo hasta
  un cierre de frase);
- **independencia (H1.5)**: ninguna está en lo que lee el compositor (`.claude/skills/compositor/` entero: lecturas,
  ADN, modelos, caracteres, ejemplos) ni en los ejemplos resueltos de J2. `examen.py independencia` lo comprueba con
  grep (compositor + número de catálogo con su número dentro del opus; o `buscar`): hoy las 54 salen limpias;
- **y al revés: las referencias del examen no pueden entrar después en `references/` (lecturas, ADN, modelos,
  caracteres…), ni en las anclas del tema (`repertorio/corpus-anclas.toml`), ni en los ejemplos de J2.** Si una entra,
  se cambia por otra y se rehace su anclaje. La bóveda (H1.2) recibe esta lista para no repetirla.

**Estado, anclaje y reconocimiento**: en `claves/referencias-estado.md`, que **el compositor no lee** (nombra las
referencias). Hasta el 15-12-2026 estaba aquí, y un compositor de la línea base m24 leyó los nombres; declaró no
haberlos usado. `examen.py independencia` revisa ahora también este README y `encargos.toml`.

## 4. Cuánto cuesta

Simulación (`examen.py coste`, 150 repeticiones; 3 maestros y 1 menor con el anclaje juzgado una vez; la escala de
`escala_bt.py` con su prior). «Juicios por versión y encargo» = frente a las referencias + directos con la versión
anterior. Semianchos del IC al 95 %, en logits (1 logit ≈ pasar de ganar el 50 % a ganar el 73 %).

| Juicios por versión y encargo | Frente a los maestros | Nueva − anterior | P(«empeora») sin cambio | … si cae 1 logit | … si cae 1,5 logits |
|---|---:|---:|---:|---:|---:|
| 8 + 0 | ±1,47 | ±1,98 | 0,00 | 0,07 | 0,11 |
| 16 + 0 | ±1,09 | ±1,46 | 0,02 | 0,20 | 0,44 |
| 8 + 8 | ±1,23 | ±1,18 | 0,01 | 0,28 | 0,55 |
| 12 + 8 | ±1,04 | ±1,09 | 0,03 | 0,35 | 0,67 |
| 16 + 8 | ±0,96 | ±1,03 | 0,04 | 0,49 | 0,65 |
| 24 + 8 | ±0,81 | ±0,92 | 0,02 | 0,51 | 0,82 |
| 24 + 16 | ±0,77 | ±0,77 | 0,01 | 0,65 | 0,94 |

- **Los juicios directos con la versión anterior valen más que los juicios frente a las referencias** para la regla:
  8 + 8 da una diferencia más estrecha (±1,18) que 16 + 0 (±1,46) con los mismos 16 juicios.
- **Presupuesto propuesto: 12 + 8 = 20 juicios válidos por encargo y versión**, es decir, unos **120 por versión del
  método** (6 encargos), más el anclaje una sola vez (6 pares × 2 = 12 por encargo, unos 70). Con lo medido en la
  prueba de humo, cada juicio J2 cuesta unos 95 000 tokens de subagente: **unos 11 millones por versión**. Si las
  referencias se reconocen tanto como los nocturnos de Chopin (68 % de descartes en la prueba de humo), el coste se duplica: de ahí el
  criterio del §3.
- **Lo alcanzable** con ese presupuesto: la posición de cada obra frente a los maestros, a **±1 logit**; la diferencia
  entre versiones, a **±1,1**. El examen detecta una caída de 1,5 logits (de empatar con la versión anterior a perder
  4 de cada 5 juicios) dos veces de cada tres, y una de 1 logit, una de cada tres. **No ve caídas pequeñas**: «no
  empeora» quiere decir «no empeora mucho», no «es igual». Con la cifra de `escala-y-ruido.md` (17 juicios para
  afirmar P = 0,75), afirmar una mejora pequeña en un encargo cuesta más que el examen entero de una versión.
- Para estrechar sin más juicios J2 hace falta el **juez no-Claude** (H1.3) como segunda familia: sus juicios entran en
  la misma escala.

## 5. La regla de aceptación

Para la versión nueva N frente a la anterior V, **en cada encargo**, con la escala del examen (modo estricto):

1. **Rechazo:** si en **algún** encargo el IC al 95 % de (N − V) queda entero por debajo de 0, la regla nueva no entra.
2. **Alarma:** si en algún encargo el IC al 80 % queda entero por debajo de 0 (y el del 95 %, no), se juzgan 8 juicios
   directos más N–V en ese encargo (`montar N --encargo E --pares 4`) y se vuelve a aplicar el paso 1. Si sigue en
   alarma, no entra hasta que otra obra lo desempate.
3. **Aceptación:** sin rechazo ni alarma en los seis encargos, y con todos los encargos juzgados (`regla()` da
   «incompleta» si falta uno).
4. Una **mejora** solo se afirma en un encargo si el IC al 95 % de (N − V) queda entero por encima de 0. La meta del
   método es que el intervalo de N **frente a los maestros** se solape con 0 en cada encargo (la meta de la revisión,
   §4 H1, «cambio de objetivo»).

**Kits normalizados (16-12-2026).** Hasta m31, todos los kits (anclaje incluido) se montaron sin normalizar: el
juez podía distinguir la nuestra por el formato (el nombre «Violonchelo» frente a «Violín» en lento-chelo, el tempo
exacto del encargo, las dinámicas repetidas y los mp/mf; `docs/investigacion/kit-sin-pistas.md`). **Desde la próxima
línea base, los kits van normalizados** (`normalizado = true` en la clave). Los juicios viejos no se rehacen, pero
**no se mezclan con los nuevos en la misma comparación sin decirlo**: una diferencia entre una versión juzgada con
kits viejos y otra con kits nuevos puede deberse al formato y no a la música. Para la regla, N y V se juzgan con el
mismo formato (si V se juzgó con el viejo, se vuelven a montar los pares N–V y los de V que hagan falta, normalizados);
el informe que mezcle los dos lo dice en su cabecera. El anclaje viejo se puede seguir usando para fijar la escala de
las reales entre sí (las dos piezas del par son reales: el formato no favorece a ninguna), diciéndolo.

Es más exigente que «el intervalo de N queda entero por debajo del de V»: esa regla, con ±1 logit en cada uno, solo
salta con una caída de unos 2 logits (de empatar a perder casi 9 de cada 10), porque compara dos intervalos en vez
del intervalo de la diferencia. Con 6 encargos, la probabilidad de un rechazo falso es de un 2–4 % por encargo en la
simulación (§4): la alarma con confirmación es la que lo frena.

## 6. Prueba de humo (15-12-2026)

En `claves/referencias-estado.md` (nombra referencias).

## 7. Límites

- **Un solo juez** (J2, familia Claude). La escala admite otros (`juez`, `familia` en el registro): el juez no-Claude
  (H1.3) es lo que más independencia y precisión añadiría.
- **Referencias provisionales de otra instrumentación**: hasta que lleguen las de cuerda o voz con piano, el lento y
  el lento de violín comparan una melodía de cuerda con piezas de piano solo.
- **El examen mide fragmentos de 32–48 c.**, no obras enteras: la forma grande (H4) queda fuera.
- **Las obras del examen son del compositor, no de la sesión que lo mide**: la regla no vale si se pulen a la vista
  de los juicios.
